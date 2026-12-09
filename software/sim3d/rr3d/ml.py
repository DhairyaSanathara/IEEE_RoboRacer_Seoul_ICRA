"""Camera elevation patch -> (steer, speed) neural driver for non-planar tracks.

This is the map-free driver: it needs no track map, no localisation and no planned line, only what a
forward stereo camera + elevation mapping gives (height / drivable / visible on a car-frame grid) and
the car's own motion (speed, side slip, yaw rate, pitch, roll). It is trained by imitation (behaviour
cloning + DAgger) of the terrain-aware race stack on many random tracks; see tools/train_bc3d.py.
Inference is plain numpy so the car's computer needs no deep-learning framework.

Input  : 30 x 21 grid (0.4..6.2 m ahead, +-2 m sideways, 0.2 m cells) x 3 channels
         [height (0 where not visible), drivable (0 where not visible), visible]  + 7 motion values
Output : steer = tanh(z0) * max_steer,  speed = sigmoid(z1) * v_max
"""
from __future__ import annotations

import numpy as np

from .sim import GDX, GDY, GX0, GY0, NX, NY, CarParams

N_CELL = NX * NY
N_FEAT = 3 * N_CELL + 7


def featurize(o, car: CarParams):
    v = o["patch_v"].astype(np.float32)
    h = np.clip(o["patch_h"] / 0.5, -1.5, 1.5).astype(np.float32) * v
    d = o["patch_d"].astype(np.float32) * v
    sc = np.array([o["v"] / car.max_speed, np.clip(o.get("vy", 0.0), -2, 2), np.clip(o["yaw_rate"] / 4.0, -1.5, 1.5),
                   np.clip(o["pitch"] / 0.4, -1.5, 1.5), np.clip(o["roll"] / 0.4, -1.5, 1.5),
                   o.get("steer", 0.0) / car.max_steer, 1.0 if o["air"] else 0.0], np.float32)
    return np.concatenate([h.ravel(), d.ravel(), v.ravel(), sc])


def mirror(X, Y):
    """Left-right flipped copy of a dataset."""
    Xm = X.copy()
    for c in range(3):
        blk = X[:, c * N_CELL:(c + 1) * N_CELL].reshape(-1, NX, NY)[:, :, ::-1]
        Xm[:, c * N_CELL:(c + 1) * N_CELL] = blk.reshape(-1, N_CELL)
    b = 3 * N_CELL
    for k in (1, 2, 4, 5):                      # vy, yaw rate, roll, steer change sign
        Xm[:, b + k] = -X[:, b + k]
    Ym = Y.copy()
    Ym[:, 0] = -Y[:, 0]
    return Xm, Ym


class MLP:
    def __init__(self, sizes=(N_FEAT, 256, 128, 2), seed: int = 0, max_steer: float = 0.40, v_max: float = 8.0):
        rng = np.random.default_rng(seed)
        self.W = [rng.normal(0, np.sqrt(2 / a), (a, b)).astype(np.float32) for a, b in zip(sizes[:-1], sizes[1:])]
        self.b = [np.zeros(b, np.float32) for b in sizes[1:]]
        self.max_steer, self.v_max = max_steer, v_max

    def forward(self, X, keep=False):
        acts = [X]
        h = X
        for i, (W, b) in enumerate(zip(self.W, self.b)):
            h = h @ W + b
            if i < len(self.W) - 1:
                h = np.maximum(h, 0)
            acts.append(h)
        return (h, acts) if keep else h

    def predict(self, X):
        z = self.forward(np.atleast_2d(X))
        return np.column_stack([np.tanh(z[:, 0]) * self.max_steer, self.v_max / (1 + np.exp(-z[:, 1]))])


class Ensemble:
    def __init__(self, nets):
        self.nets = list(nets)
        self.max_steer, self.v_max = nets[0].max_steer, nets[0].v_max

    def predict(self, X):
        return np.mean([n.predict(X) for n in self.nets], axis=0)

    def save(self, path):
        d = {}
        for m, n in enumerate(self.nets):
            d.update({f"W{m}_{i}": w for i, w in enumerate(n.W)})
            d.update({f"b{m}_{i}": b for i, b in enumerate(n.b)})
        np.savez_compressed(path, max_steer=self.max_steer, v_max=self.v_max, n_models=len(self.nets), **d)

    @classmethod
    def load(cls, path):
        z = np.load(path)
        nets = []
        for m in range(int(z["n_models"])):
            net = MLP.__new__(MLP)
            k = len([f for f in z.files if f.startswith(f"W{m}_")])
            net.W = [z[f"W{m}_{i}"] for i in range(k)]
            net.b = [z[f"b{m}_{i}"] for i in range(k)]
            net.max_steer, net.v_max = float(z["max_steer"]), float(z["v_max"])
            nets.append(net)
        return cls(nets)


class MLDriver3D:
    """obs -> (steer, speed). Around the net: steering smoothing, a sight-distance speed limit along the
    arc the car is about to drive (never faster than it can stop before ground it cannot see or drive on),
    hold the wheels straight in the air, and keep the last good frame when the camera drops out."""

    def __init__(self, model_path: str, car: CarParams | None = None, speed_scale: float = 1.0, shield: bool = True,
                 smooth: float = 0.5, a_brake: float = 4.0):
        self.net = Ensemble.load(model_path)
        self.car = car or CarParams()
        self.speed_scale, self.shield, self.smooth, self.a_brake = speed_scale, shield, smooth, a_brake
        self.prev = 0.0
        self.last = None
        self.mode = "ml"
        self.arc_s = np.arange(0.5, 6.0, 0.2)

    def _sight(self, o, steer):
        k = np.tan(steer) / self.car.wheelbase
        s = self.arc_s
        if abs(k) < 1e-3:
            lx, ly = s, np.zeros_like(s)
        else:
            lx, ly = np.sin(k * s) / k, (1 - np.cos(k * s)) / k
        i = np.round((lx - GX0) / GDX).astype(int)
        j = np.round((ly - GY0) / GDY).astype(int)
        ok = (i >= 0) & (i < NX) & (j >= 0) & (j < NY) & (np.abs(k * s) < 1.4)
        dist = float(s[-1])
        seen_any = False
        for q in range(len(s)):
            if not ok[q]:
                dist = float(s[q]) if seen_any else dist
                break
            if o["patch_v"][i[q], j[q]] > 0.5:
                seen_any = True
                if o["patch_d"][i[q], j[q]] < 0.5:
                    dist = float(s[q])
                    break
        return dist

    def step(self, o):
        if not o.get("camera_ok", True) and self.last is not None:
            o = dict(o, patch_h=self.last[0], patch_d=self.last[1], patch_v=self.last[2])
        elif o["patch_v"].sum() > 30:
            self.last = (o["patch_h"], o["patch_d"], o["patch_v"])
        st, sp = self.net.predict(featurize(o, self.car))[0]
        st, sp = float(st), float(sp) * self.speed_scale
        st = self.smooth * self.prev + (1 - self.smooth) * st
        self.prev = st
        self.mode = "ml"
        if o["air"]:
            return 0.0, sp
        if self.shield and o["patch_v"].sum() > 30:
            dist = self._sight(o, st)
            cap = float(np.sqrt(2 * self.a_brake * max(dist - 0.45, 0.02)))
            if cap < sp:
                sp, self.mode = cap, "ml-sight"
        return st, sp
