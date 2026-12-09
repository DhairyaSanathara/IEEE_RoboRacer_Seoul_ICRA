#!/usr/bin/env python3
"""Train the LiDAR -> (steer, speed) neural driver by imitation learning + DAgger (v2).

Why imitation first: reinforcement learning from scratch on a race car takes millions of
steps and usually learns to crash in creative ways. Copying a good classical driver (the
RaceStack) gives a working network in minutes; DAgger then fixes the classic imitation
problem (the network drifts into states the expert never visited and has no data for).

What makes v2 accurate on tracks it has never seen:
  * it trains on dozens of random tracks (tools/make_tracks.random_track) plus our own, and is
    tested on tracks that were held out (rr_technical and gen_900..)
  * every rollout randomises what differs on the real car: LiDAR noise and dropouts, lost scans,
    latency, grip, servo trim, start pose (the same Stress model as tools/evaluate.py)
  * the learner sees the noisy / late observation, the expert labels the TRUE state, so the net
    learns to do the right thing despite the imperfections
  * mirrored copies of all data, an ensemble of 3 networks, and a robustness layer at run time

  round 0 : expert drives (with steering noise so we see recoveries)
  round k : the NETWORK drives, the expert labels every state it visits      (DAgger, Ross 2011)

Pure numpy (no PyTorch needed).  ~15-25 min on a 4-core CPU with the defaults.

  python3 tools/train_bc.py
  python3 tools/train_bc.py --n-gen 60 --rounds 6 --out models/bc_policy.npz
  python3 tools/train_bc.py --report-only          # accuracy of an existing model on held-out tracks
"""
from __future__ import annotations

import argparse
import json
import os
import sys
import time

for _v in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS"):   # one thread per worker process
    os.environ.setdefault(_v, "1")

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
sys.path.insert(0, os.path.join(ROOT, "ros2_ws", "src", "roboracer_autonomy"))
sys.path.insert(0, HERE)

from roboracer_autonomy.core.ml import MLP, Ensemble, featurize, featurize_v1, mirror, MLDriver  # noqa: E402
from roboracer_autonomy.core.controllers import RaceStack, RaceStackConfig, AEB  # noqa: E402
from roboracer_autonomy.core.sim2d import Sim2D, SimParams, Stress, EgoIO  # noqa: E402
from evaluate import load_track  # noqa: E402

HELD_OUT = ["rr_technical"] + [f"gen_{k}" for k in range(900, 906)]      # never used for training


def random_stress(rng) -> Stress:
    if rng.random() < 0.25:
        return Stress("clean")
    return Stress("random", lidar_noise=rng.uniform(0.01, 0.03), beam_dropout=rng.choice([0.0, rng.uniform(0, 0.15)]),
                  sector_dropout=rng.choice([0.0, 0.5]), scan_drop=rng.choice([0.0, rng.uniform(0, 0.15)]),
                  sense_delay=rng.choice([0.0, 0.02]), act_delay=rng.choice([0.0, 0.02, 0.04]),
                  mu=rng.uniform(0.78, 0.95), steer_bias=rng.uniform(-0.02, 0.02),
                  start_d=rng.uniform(0, 0.4), start_yaw=rng.uniform(-0.3, 0.3))


def rollout(job):
    """Drive `policy` (None = expert) and record expert labels on every state the learner visits."""
    track, model, steps, noise, seed, obstacles, speed_scale, v1 = job
    tr, rl, v = load_track(track)
    rng = np.random.default_rng(seed)
    st = random_stress(rng)
    sim = Sim2D(tr, SimParams(mu=st.mu if st.mu is not None else SimParams.mu), seed=seed)
    car = sim.add_car(rng.uniform(0, tr.length), rng.choice([-1, 1]) * st.start_d, dyaw=st.start_yaw)
    if obstacles:
        for s in rng.uniform(0, tr.length, 3):
            if abs((s - tr.project([car.x, car.y])[0] + tr.length / 2) % tr.length - tr.length / 2) > 4.0:
                sim.add_obstacle(s, rng.uniform(-0.4, 0.4), 0.17)
    # label expert: the pure planner on the true state (its own robustness layer is not needed on truth)
    ex = RaceStack(tr, rl, v, cfg=RaceStackConfig(speed_scale=speed_scale, refine_pose=False, adapt_grip=False,
                                                  learn_trim=False, learn_latency=False, latency=0.0, wall_guard=False))
    io = EgoIO(sim, car, st, seed)
    pol = MLDriver(model) if model else None
    aeb = AEB()
    X, Y = [], []
    kick = 0.0
    for k in range(steps):
        truth = sim.obs(car)
        es, ev = ex.step(truth)
        if k % 60 == 0:                                   # every 1.2 s a short steering kick -> recovery data
            kick = rng.normal(0, noise) if rng.random() < 0.5 else 0.0

        def act(o):
            a = pol.step(o) if pol is not None else (es, ev)
            return a[0] + kick, aeb(o, a[1])
        cmd = io.control(act)
        o = io.last_obs
        if o is not None and k > 5:
            X.append(featurize_v1(o["ranges"], o["v"]) if v1 else featurize(o["ranges"], o["v"], o.get("yaw_rate", 0.0)))
            Y.append((es, ev))
        sim.step([cmd])
        if car.crashed:
            break
    return np.array(X, np.float32).reshape(-1, len(X[0]) if X else 110), np.array(Y, np.float32).reshape(-1, 2), bool(car.crashed)


class Adam:
    def __init__(self, params, lr=1e-3):
        self.p, self.lr = params, lr
        self.m = [np.zeros_like(x) for x in params]
        self.v = [np.zeros_like(x) for x in params]
        self.t = 0

    def step(self, grads):
        self.t += 1
        for i, g in enumerate(grads):
            self.m[i] = 0.9 * self.m[i] + 0.1 * g
            self.v[i] = 0.999 * self.v[i] + 0.001 * g * g
            mh = self.m[i] / (1 - 0.9 ** self.t)
            vh = self.v[i] / (1 - 0.999 ** self.t)
            self.p[i] -= self.lr * mh / (np.sqrt(vh) + 1e-8)


def train(net: MLP, X, Y, epochs=30, batch=512, lr=1e-3, w_speed=0.5, seed=0, feat_noise=0.004):
    rng = np.random.default_rng(seed)
    ts = np.clip(Y[:, 0] / net.max_steer, -0.995, 0.995)
    tv = np.clip(Y[:, 1] / net.v_max, 0.005, 0.995)
    params = net.W + net.b
    opt = Adam(params, lr)
    nW = len(net.W)
    for ep in range(epochs):
        opt.lr = lr * (0.5 * (1 + np.cos(np.pi * ep / epochs)) * 0.95 + 0.05)     # cosine decay
        perm = rng.permutation(len(X))
        tot = 0.0
        for k in range(0, len(X), batch):
            b = perm[k:k + batch]
            xb = X[b] + rng.normal(0, feat_noise, (len(b), X.shape[1])).astype(np.float32)
            out, acts = net.forward(xb, keep=True)
            ps, pv = np.tanh(out[:, 0]), 1 / (1 + np.exp(-out[:, 1]))
            es, evv = ps - ts[b], pv - tv[b]
            tot += (np.mean(es ** 2) + w_speed * np.mean(evv ** 2)) * len(b)
            g = np.zeros_like(out)
            g[:, 0] = 2 * es * (1 - ps ** 2) / len(b)
            g[:, 1] = w_speed * 2 * evv * pv * (1 - pv) / len(b)
            gW, gb = [None] * nW, [None] * nW
            for i in range(nW - 1, -1, -1):
                gW[i] = acts[i].T @ g
                gb[i] = g.sum(0)
                if i > 0:
                    g = (g @ net.W[i].T) * (acts[i] > 0)
            opt.step(gW + gb)
        net.W, net.b = params[:nW], params[nW:]
    return tot / len(X)


def _train_one(args):
    X, Y, seed, epochs, init = args
    net = MLP(seed=seed)
    if init is not None:
        net.W, net.b = [w.copy() for w in init[0]], [b.copy() for b in init[1]]
    loss = train(net, X, Y, epochs=epochs, seed=seed, lr=1e-3 if init is None else 5e-4)
    return net, loss


def holdout_error(model_path, pool, speed_scale, tracks=HELD_OUT, steps=1200):
    """Imitation accuracy on tracks the model never saw: expert drives, compare the net's answer."""
    v1 = Ensemble.load(model_path).version == 1
    jobs = [(t, None, steps, 0.06, 7000 + i, i % 2 == 1, speed_scale, v1) for i, t in enumerate(tracks)]
    data = pool.map(rollout, jobs)
    X, Y = np.concatenate([d[0] for d in data]), np.concatenate([d[1] for d in data])
    P = Ensemble.load(model_path).predict(X)
    return dict(samples=int(len(X)), steer_rmse_deg=float(np.degrees(np.sqrt(np.mean((P[:, 0] - Y[:, 0]) ** 2)))),
                steer_mae_deg=float(np.degrees(np.mean(np.abs(P[:, 0] - Y[:, 0])))),
                speed_rmse=float(np.sqrt(np.mean((P[:, 1] - Y[:, 1]) ** 2))))


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--tracks", nargs="*", default=["rr_oval", "rr_hall_a"], help="our own tracks to train on")
    ap.add_argument("--n-gen", type=int, default=40, help="number of random training tracks (gen_1..N)")
    ap.add_argument("--rounds", type=int, default=5)
    ap.add_argument("--steps", type=int, default=1200, help="control steps (50 Hz) per rollout")
    ap.add_argument("--speed-scale", type=float, default=0.88, help="expert pace the net copies")
    ap.add_argument("--ensemble", type=int, default=3)
    ap.add_argument("--workers", type=int, default=os.cpu_count() or 2)
    ap.add_argument("--out", default=os.path.join(ROOT, "models", "bc_policy.npz"))
    ap.add_argument("--report-only", action="store_true")
    a = ap.parse_args()
    from multiprocessing import Pool
    os.makedirs(os.path.dirname(a.out), exist_ok=True)
    t0 = time.time()
    tracks = list(a.tracks) + [f"gen_{k}" for k in range(1, a.n_gen + 1)]
    with Pool(a.workers) as pool:
        if a.report_only:
            print(json.dumps(holdout_error(a.out, pool, a.speed_scale), indent=1))
            return
        pool.map(load_track, tracks + HELD_OUT)           # build + cache every track once
        print(f"{len(tracks)} training tracks ready ({time.time() - t0:.0f} s)", flush=True)
        jobs = [(tk, None, a.steps, noise, 10 * i + j, obst, a.speed_scale, False)
                for i, tk in enumerate(tracks) for j, (noise, obst) in enumerate([(0.0, False), (0.10, False), (0.12, True)])]
        data = pool.map(rollout, jobs)                    # round 0: noisy expert demonstrations
        X, Y = np.concatenate([d[0] for d in data]), np.concatenate([d[1] for d in data])
        nets = None
        tmp = a.out.replace(".npz", "_tmp.npz")
        for r in range(a.rounds + 1):
            Xa, Ya = mirror(X, Y)
            Xa, Ya = np.concatenate([X, Xa]), np.concatenate([Y, Ya])
            last = r == a.rounds
            n_net = a.ensemble if last else 1             # DAgger rounds use one net, the final fit the ensemble
            res = pool.map(_train_one, [(Xa, Ya, 100 * r + m, 40 if last else 14,
                                         None if (nets is None or last) else (nets[0].W, nets[0].b)) for m in range(n_net)])
            nets = [n for n, _ in res]
            Ensemble(nets).save(tmp if not last else a.out)
            if last:
                print(f"final: {len(X)} samples (x2 mirrored), loss {np.mean([l for _, l in res]):.5f}  ({time.time() - t0:.0f} s)", flush=True)
                break
            jobs = [(tk, tmp, a.steps, 0.05, 1000 * (r + 1) + 10 * i + j, j == 1, a.speed_scale, False)
                    for i, tk in enumerate(tracks) for j in range(2)]
            data = pool.map(rollout, jobs)                # DAgger: network drives, expert labels
            crashes = sum(d[2] for d in data)
            X = np.concatenate([X] + [d[0] for d in data])
            Y = np.concatenate([Y] + [d[1] for d in data])
            print(f"round {r}: loss {res[0][1]:.5f}, learner crashed in {crashes}/{len(jobs)} rollouts, "
                  f"{len(X)} samples  ({time.time() - t0:.0f} s)", flush=True)
        if os.path.exists(tmp):
            os.remove(tmp)
        acc = holdout_error(a.out, pool, a.speed_scale)
        print("held-out accuracy:", json.dumps(acc))
        with open(a.out.replace(".npz", "_accuracy.json"), "w") as f:
            json.dump(dict(acc, train_tracks=len(tracks), samples=int(len(X)), held_out=HELD_OUT), f, indent=1)
    print("saved", a.out)


if __name__ == "__main__":
    main()
