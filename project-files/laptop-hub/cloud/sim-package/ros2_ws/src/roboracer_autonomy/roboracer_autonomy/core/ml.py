"""LiDAR -> (steer, speed) neural driver. Inference is plain numpy so the car's Jetson needs
no deep-learning framework at runtime; training lives in tools/train_bc.py.

Input  : 1080-beam scan, min-pooled to 108 sectors, clipped to 10 m and scaled to [0,1],
         plus current speed / v_max  (109 features)
Output : steer = tanh(z0) * max_steer,  speed = sigmoid(z1) * v_max
"""
from __future__ import annotations

import numpy as np

N_SECTORS = 108


def featurize(ranges, v, v_max: float = 8.0, max_range: float = 10.0):
    r = np.nan_to_num(np.asarray(ranges, float), nan=0.0, posinf=max_range)
    r = np.clip(r, 0, max_range)
    n = (len(r) // N_SECTORS) * N_SECTORS
    pooled = r[:n].reshape(N_SECTORS, -1).min(axis=1) / max_range
    return np.r_[pooled, v / v_max].astype(np.float32)


class MLP:
    def __init__(self, sizes=(N_SECTORS + 1, 128, 128, 2), seed: int = 0):
        rng = np.random.default_rng(seed)
        self.W = [rng.normal(0, np.sqrt(2 / a), (a, b)).astype(np.float32) for a, b in zip(sizes[:-1], sizes[1:])]
        self.b = [np.zeros(b, np.float32) for b in sizes[1:]]
        self.max_steer, self.v_max = 0.4189, 8.0

    def forward(self, X, keep=False):
        acts = [X]
        h = X
        for i, (W, b) in enumerate(zip(self.W, self.b)):
            h = h @ W + b
            if i < len(self.W) - 1:
                h = np.maximum(h, 0)
            acts.append(h)
        return (h, acts) if keep else h

    def act(self, feat):
        z = self.forward(feat[None])[0]
        steer = float(np.tanh(z[0]) * self.max_steer)
        speed = float(self.v_max / (1 + np.exp(-z[1])))
        return steer, speed

    def save(self, path):
        d = {f"W{i}": w for i, w in enumerate(self.W)}
        d.update({f"b{i}": b for i, b in enumerate(self.b)})
        np.savez(path, max_steer=self.max_steer, v_max=self.v_max, **d)

    @classmethod
    def load(cls, path):
        z = np.load(path)
        n = len([k for k in z.files if k.startswith("W")])
        m = cls.__new__(cls)
        m.W = [z[f"W{i}"] for i in range(n)]
        m.b = [z[f"b{i}"] for i in range(n)]
        m.max_steer, m.v_max = float(z["max_steer"]), float(z["v_max"])
        return m


class MLDriver:
    """Controller interface wrapper: obs -> (steer, speed)."""

    def __init__(self, model_path: str, speed_scale: float = 1.0):
        self.net = MLP.load(model_path)
        self.speed_scale = speed_scale

    def step(self, obs):
        f = featurize(obs["ranges"], obs["v"], self.net.v_max)
        st, sp = self.net.act(f)
        return st, sp * self.speed_scale
