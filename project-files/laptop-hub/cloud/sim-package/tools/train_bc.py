#!/usr/bin/env python3
"""Train the LiDAR -> (steer, speed) neural driver by imitation learning + DAgger.

Why imitation first: reinforcement learning from scratch on a race car takes millions of
steps and usually learns to crash in creative ways. Copying a good classical driver (the
RaceStack) gives a working network in minutes; DAgger then fixes the classic imitation
problem (the network drifts into states the expert never visited and has no data for).

  round 0 : expert drives (with random steering noise so we see recoveries), record
            (scan, speed) -> expert action
  round k : the NETWORK drives, the expert labels every state it visits, add to dataset,
            retrain                                        (DAgger, Ross et al. 2011)

Pure numpy (no PyTorch needed); a 109-128-128-2 MLP trains in a few minutes on a laptop CPU.

  python3 tools/train_bc.py                                  # default: 3 tracks, 4 DAgger rounds
  python3 tools/train_bc.py --tracks rr_oval rr_hall_a --rounds 6 --out models/bc_policy.npz
Then test it on a track it never saw:
  python3 tools/evaluate.py --track rr_technical --driver ml --model models/bc_policy.npz
"""
from __future__ import annotations

import argparse
import os
import sys
import time

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
sys.path.insert(0, os.path.join(ROOT, "ros2_ws", "src", "roboracer_autonomy"))
sys.path.insert(0, HERE)

from roboracer_autonomy.core.ml import MLP, featurize, MLDriver  # noqa: E402
from roboracer_autonomy.core.controllers import RaceStack, RaceStackConfig, aeb_speed  # noqa: E402
from roboracer_autonomy.core.sim2d import Sim2D  # noqa: E402
from evaluate import load_track  # noqa: E402


def rollout(track, policy, expert, steps, noise=0.0, seed=0, obstacles=False):
    """Drive `policy` (None = expert) and record expert labels on every visited state."""
    tr, rl, v = load_track(track)
    sim = Sim2D(tr, seed=seed)
    rng = np.random.default_rng(seed)
    car = sim.add_car(rng.uniform(0, tr.length), rng.uniform(-0.3, 0.3))
    if obstacles:
        for s in rng.uniform(0, tr.length, 3):
            sim.add_obstacle(s, rng.uniform(-0.4, 0.4), 0.17)
    ex = expert(tr, rl, v)
    X, Y = [], []
    for _ in range(steps):
        o = sim.obs(car)
        es, ev = ex.step(o)
        X.append(featurize(o["ranges"], o["v"]))
        Y.append((es, ev))
        if policy is None:
            st, sp = es, ev
        else:
            st, sp = policy.step(o)
        st += rng.normal(0, noise)
        sim.step([(st, aeb_speed(o, sp))])
        if car.crashed:
            break
    return np.array(X, np.float32), np.array(Y, np.float32), car.crashed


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


def train(net: MLP, X, Y, epochs=30, batch=256, lr=1e-3, w_speed=0.5, seed=0):
    rng = np.random.default_rng(seed)
    # targets in the network's output space
    ts = np.clip(Y[:, 0] / net.max_steer, -0.995, 0.995)
    tv = np.clip(Y[:, 1] / net.v_max, 0.005, 0.995)
    params = net.W + net.b
    opt = Adam(params, lr)
    nW = len(net.W)
    for ep in range(epochs):
        perm = rng.permutation(len(X))
        tot = 0.0
        for k in range(0, len(X), batch):
            b = perm[k:k + batch]
            out, acts = net.forward(X[b], keep=True)
            ps, pv = np.tanh(out[:, 0]), 1 / (1 + np.exp(-out[:, 1]))
            es, evv = ps - ts[b], pv - tv[b]
            loss = np.mean(es ** 2) + w_speed * np.mean(evv ** 2)
            tot += loss * len(b)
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


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--tracks", nargs="*", default=["rr_oval", "rr_hall_a"])
    ap.add_argument("--rounds", type=int, default=4)
    ap.add_argument("--steps", type=int, default=1500, help="control steps (50 Hz) per rollout")
    ap.add_argument("--speed-scale", type=float, default=0.8, help="expert speed (start below the limit)")
    ap.add_argument("--out", default=os.path.join(ROOT, "models", "bc_policy.npz"))
    a = ap.parse_args()
    os.makedirs(os.path.dirname(a.out), exist_ok=True)
    expert = lambda tr, rl, v: RaceStack(tr, rl, v, cfg=RaceStackConfig(speed_scale=a.speed_scale))
    t0 = time.time()
    Xs, Ys = [], []
    for i, tk in enumerate(a.tracks):            # round 0: noisy expert demonstrations
        for j, (noise, obst) in enumerate([(0.0, False), (0.08, False), (0.12, True)]):
            X, Y, _ = rollout(tk, None, expert, a.steps, noise, seed=10 * i + j, obstacles=obst)
            Xs.append(X)
            Ys.append(Y)
    X, Y = np.concatenate(Xs), np.concatenate(Ys)
    net = MLP()
    loss = train(net, X, Y, epochs=40)
    print(f"round 0: {len(X)} samples, loss {loss:.4f}  ({time.time() - t0:.0f} s)")
    for r in range(1, a.rounds + 1):             # DAgger: network drives, expert labels
        net.save(a.out)
        pol = MLDriver(a.out)
        crashes = 0
        for i, tk in enumerate(a.tracks):
            for j in range(2):
                Xn, Yn, crashed = rollout(tk, pol, expert, a.steps, 0.03, seed=100 * r + 10 * i + j, obstacles=j == 1)
                crashes += crashed
                X, Y = np.concatenate([X, Xn]), np.concatenate([Y, Yn])
        loss = train(net, X, Y, epochs=25, seed=r)
        print(f"round {r}: {len(X)} samples, loss {loss:.4f}, learner crashes this round {crashes}  "
              f"({time.time() - t0:.0f} s)")
    net.save(a.out)
    print("saved", a.out)


if __name__ == "__main__":
    main()
