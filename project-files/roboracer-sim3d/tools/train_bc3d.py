#!/usr/bin/env python3
"""Train the camera-patch driver (rr3d/ml.py) by imitation of the terrain-aware race stack.

  python3 tools/train_bc3d.py --tracks 40 --dagger 3

1. Expert laps on N random 3D tracks (random ramps, waves, hills, banks, jumps, surfaces) with random
   sensor / grip / delay errors and steering kicks, so the data contains recoveries.
2. DAgger rounds: the net drives, the expert labels every state the net reaches, retrain on all data.
3. Report steering / speed error and laps on held-out tracks the net has never seen.
"""
from __future__ import annotations

import argparse
import json
import os
import sys
import time
from multiprocessing import Pool

for _v in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS"):
    os.environ.setdefault(_v, "1")
import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
sys.path.insert(0, ROOT)
sys.path.insert(0, HERE)

import evaluate3d as E  # noqa: E402
from rr3d.ml import MLP, Ensemble, MLDriver3D, featurize, mirror, N_FEAT  # noqa: E402
from rr3d.sim import CARS, EgoIO, Sim3D, Stress, STATUS, OK  # noqa: E402
from rr3d.stack import Stack3D, StackConfig  # noqa: E402


def random_stress(rng) -> Stress:
    if rng.random() < 0.3:
        return Stress("clean")
    return Stress("random", mu_scale=rng.uniform(0.8, 1.0), elev_noise=rng.uniform(0, 2.5),
                  frame_drop=float(rng.choice([0.0, rng.uniform(0, 0.12)])), sense_delay=float(rng.choice([0.0, 0.02, 0.04])),
                  act_delay=float(rng.choice([0.0, 0.02])), steer_bias=rng.uniform(-0.015, 0.015),
                  pose_noise=0.01)


def rollout(job):
    track, car_name, model, steps, kick_sd, seed, speed_scale = job
    cp = CARS[car_name]()
    ter, tmap, plan = E.get_plan(track, car_name, True)
    rng = np.random.default_rng(seed)
    st = random_stress(rng)
    sim = Sim3D(ter, seed=seed)
    L = ter.track.length
    ego = sim.add_car_on(plan.xy, E.start_s(plan) + float(rng.uniform(0, 3.0)), 0.0, cp)
    ex = Stack3D(ter, cp, StackConfig(speed_scale=speed_scale, overtake=False, refine_pose=False, adapt_grip=False,
                                      check_patch=False), plan=plan)
    io = EgoIO(sim, ego, st, seed)
    pol = MLDriver3D(model, cp, shield=False) if model else None
    Xs, Ys = [], []
    state = dict(kick=0.0, k=0)

    def act(o):
        truth = sim.obs(ego, patch=False)
        es, ev = ex.step(truth)                    # label: what the expert would do from the true state now
        state["k"] += 1
        if state["k"] % 2 == 0 and o["patch_v"].sum() > 30 and not truth["air"]:
            Xs.append(featurize(o, cp))
            Ys.append((es, ev))
        a = pol.step(o) if pol is not None else (es, ev)
        return a[0] + state["kick"], a[1]

    for k in range(steps):
        if k % 60 == 0:                              # a short steering disturbance now and then -> recovery data
            state["kick"] = float(rng.normal(0, kick_sd)) if rng.random() < 0.4 else 0.0
        elif k % 60 == 12:
            state["kick"] = 0.0
        sim.step([io.control(act)])
        if sim.states[ego][STATUS] != OK:
            break
    X = np.array(Xs, np.float32).reshape(-1, N_FEAT)
    Y = np.array(Ys, np.float32).reshape(-1, 2)
    return X, Y, bool(sim.states[ego][STATUS] != OK), float(sim.progress[ego] / L)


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


def train(net, X, Y, epochs=12, batch=512, lr=1e-3, w_speed=0.5, seed=0):
    rng = np.random.default_rng(seed)
    ts = np.clip(Y[:, 0] / net.max_steer, -0.995, 0.995)
    tv = np.clip(Y[:, 1] / net.v_max, 0.005, 0.995)
    params = net.W + net.b
    opt = Adam(params, lr)
    nW = len(net.W)
    tot = 0.0
    for ep in range(epochs):
        opt.lr = lr * (0.5 * (1 + np.cos(np.pi * ep / epochs)) * 0.95 + 0.05)
        perm = rng.permutation(len(X))
        tot = 0.0
        for k in range(0, len(X), batch):
            b = perm[k:k + batch]
            xb = X[b]
            fl = rng.random(len(b)) < 0.5                    # left-right mirrored copies, made per batch
            if fl.any():
                xm, ym = mirror(xb[fl], np.column_stack([ts[b][fl], tv[b][fl]]))
                xb = xb.copy()
                xb[fl] = xm
            tsb, tvb = ts[b].copy(), tv[b]
            tsb[fl] = -tsb[fl]
            out, acts = net.forward(xb, keep=True)
            ps, pv = np.tanh(out[:, 0]), 1 / (1 + np.exp(-out[:, 1]))
            es, evv = ps - tsb, pv - tvb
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


def _train_one(a):
    X, Y, seed, epochs, init, ms, vm = a
    net = MLP(seed=seed, max_steer=ms, v_max=vm)
    if init is not None:
        net.W, net.b = [w.copy() for w in init[0]], [b.copy() for b in init[1]]
    return net, train(net, X, Y, epochs=epochs, seed=seed, lr=1e-3 if init is None else 5e-4)


def fit(pool, X, Y, cp, epochs, prev=None, n=3):
    Xa, Ya = X, Y
    jobs = [(Xa, Ya, 10 + m, epochs, None if prev is None else (prev.nets[m].W, prev.nets[m].b), cp.max_steer, cp.max_speed) for m in range(n)]
    res = pool.map(_train_one, jobs)
    return Ensemble([r[0] for r in res]), [float(r[1]) for r in res]


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--car", default="offroad10")
    ap.add_argument("--tracks", type=int, default=40)
    ap.add_argument("--dagger", type=int, default=3)
    ap.add_argument("--steps", type=int, default=1500)
    ap.add_argument("--epochs", type=int, default=12)
    ap.add_argument("--speed-scale", type=float, default=0.90)
    ap.add_argument("--out", default=os.path.join(ROOT, "models", "bc3d_policy.npz"))
    ap.add_argument("--jobs", type=int, default=os.cpu_count())
    a = ap.parse_args()
    cp = CARS[a.car]()
    names = [f"gen3d_{k}" for k in range(a.tracks)] + E.TRACKS
    t0 = time.time()
    log = dict(car=a.car, tracks=len(names), rounds=[])
    with Pool(a.jobs) as pool:
        pool.map(_plan, [(n, a.car) for n in names + E.HELD_OUT])
        print(f"plans ready {time.time() - t0:.0f}s", flush=True)
        jobs = [(n, a.car, None, a.steps, 0.08, 100 * r + i, a.speed_scale) for r in range(2) for i, n in enumerate(names)]
        res = pool.map(rollout, jobs)
        X = np.vstack([r[0] for r in res])
        Y = np.vstack([r[1] for r in res])
        print(f"expert data {len(X)} samples, expert crashes {sum(r[2] for r in res)}/{len(res)}  {time.time() - t0:.0f}s", flush=True)
        ens, loss = fit(pool, X, Y, cp, a.epochs)
        ens.save(a.out)
        for rnd in range(a.dagger):
            jobs = [(n, a.car, a.out, a.steps, 0.05, 1000 * (rnd + 1) + i, a.speed_scale) for i, n in enumerate(names)]
            res = pool.map(rollout, jobs)
            crashes = sum(r[2] for r in res)
            X = np.vstack([X] + [r[0] for r in res])
            Y = np.vstack([Y] + [r[1] for r in res])
            ens, loss = fit(pool, X, Y, cp, max(a.epochs // 2, 4), prev=ens)
            ens.save(a.out)
            log["rounds"].append(dict(round=rnd + 1, samples=int(len(X)), learner_crashes=int(crashes), runs=len(res), loss=loss))
            print(f"dagger {rnd + 1}: learner crashed {crashes}/{len(res)}, samples {len(X)}, loss {np.mean(loss):.4f}  {time.time() - t0:.0f}s", flush=True)
        # held-out accuracy: expert-driven states on unseen tracks
        res = pool.map(rollout, [(n, a.car, None, 1200, 0.05, 7000 + i, a.speed_scale) for i, n in enumerate(E.HELD_OUT)])
        Xh, Yh = np.vstack([r[0] for r in res]), np.vstack([r[1] for r in res])
        P = ens.predict(Xh)
        log["held_out"] = dict(samples=int(len(Xh)), steer_rmse_deg=float(np.degrees(np.sqrt(np.mean((P[:, 0] - Yh[:, 0]) ** 2)))),
                               speed_rmse=float(np.sqrt(np.mean((P[:, 1] - Yh[:, 1]) ** 2))))
        print("held-out:", log["held_out"], flush=True)
    log["train_minutes"] = (time.time() - t0) / 60
    with open(a.out.replace(".npz", "_training.json"), "w") as f:
        json.dump(log, f, indent=1)


def _plan(a):
    E.get_plan(a[0], a[1], True)
    return 0


if __name__ == "__main__":
    main()
