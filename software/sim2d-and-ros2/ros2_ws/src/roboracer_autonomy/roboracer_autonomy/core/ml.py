"""LiDAR -> (steer, speed) neural driver. Inference is plain numpy so the car's Jetson needs
no deep-learning framework at runtime; training lives in tools/train_bc.py.

v2 (what changed and why):
  * features: beams with no return are filled from their neighbours (glass / black walls used to
    read as "10 m of free space"), each of the 108 sectors is the mean of its 3 closest beams
    (a plain minimum amplifies sensor noise into steering jitter), plus speed and yaw rate
  * the model is an ensemble of small MLPs whose outputs are averaged (lower variance = more
    accurate and smoother), trained on many random tracks with sensor / grip / latency randomisation
  * MLDriver wraps the net in the same robustness layer as the classical stack: output smoothing,
    sight-distance speed limit, raw-LiDAR wall guard, grip estimation, servo trim

Input  : 108 sectors / 10 m, v / v_max, yaw_rate / 4        (110 features)
Output : steer = tanh(z0) * max_steer,  speed = sigmoid(z1) * v_max
"""
from __future__ import annotations

import numpy as np

from .robust import clean_ranges, WallGuard, GripMonitor, TrimEstimator, ServoModel, LatencyEstimator

N_SECTORS = 108
N_FEAT = N_SECTORS + 2


def featurize(ranges, v, yaw_rate: float = 0.0, v_max: float = 8.0, max_range: float = 10.0):
    r, _ = clean_ranges(ranges, max_range)
    n = (len(r) // N_SECTORS) * N_SECTORS
    blocks = np.partition(r[:n].reshape(N_SECTORS, -1), 2, axis=1)[:, :3]
    return np.r_[blocks.mean(axis=1) / max_range, v / v_max, np.clip(yaw_rate / 4.0, -1.5, 1.5)].astype(np.float32)


def featurize_v1(ranges, v, v_max: float = 8.0, max_range: float = 10.0):
    """Original features (kept so old .npz models still run)."""
    r = np.nan_to_num(np.asarray(ranges, float), nan=0.0, posinf=max_range)
    r = np.clip(r, 0, max_range)
    n = (len(r) // N_SECTORS) * N_SECTORS
    pooled = r[:n].reshape(N_SECTORS, -1).min(axis=1) / max_range
    return np.r_[pooled, v / v_max].astype(np.float32)


def mirror(X, Y):
    """Left-right flipped copy of a dataset (halves the data needed, removes any left/right bias)."""
    Xm = X.copy()
    Xm[:, :N_SECTORS] = X[:, :N_SECTORS][:, ::-1]
    Xm[:, N_SECTORS + 1] = -X[:, N_SECTORS + 1]
    Ym = Y.copy()
    Ym[:, 0] = -Y[:, 0]
    return Xm, Ym


class MLP:
    def __init__(self, sizes=(N_FEAT, 256, 256, 2), seed: int = 0):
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

    def predict(self, X):
        z = self.forward(np.atleast_2d(X))
        return np.column_stack([np.tanh(z[:, 0]) * self.max_steer, self.v_max / (1 + np.exp(-z[:, 1]))])

    def act(self, feat):
        st, sp = self.predict(feat)[0]
        return float(st), float(sp)


class Ensemble:
    """Average of several MLPs. File format: W{m}_{i}, b{m}_{i} (+ legacy single-net W{i}, b{i})."""

    def __init__(self, nets, version: int = 2):
        self.nets, self.version = list(nets), version
        self.max_steer, self.v_max = nets[0].max_steer, nets[0].v_max

    def predict(self, X):
        return np.mean([n.predict(X) for n in self.nets], axis=0)

    def act(self, feat):
        st, sp = self.predict(feat)[0]
        return float(st), float(sp)

    def save(self, path):
        d = {}
        for m, n in enumerate(self.nets):
            d.update({f"W{m}_{i}": w for i, w in enumerate(n.W)})
            d.update({f"b{m}_{i}": b for i, b in enumerate(n.b)})
        np.savez_compressed(path, max_steer=self.max_steer, v_max=self.v_max, version=self.version, n_models=len(self.nets), **d)

    @classmethod
    def load(cls, path):
        z = np.load(path)
        nets = []
        if "n_models" in z.files:
            for m in range(int(z["n_models"])):
                net = MLP.__new__(MLP)
                k = len([f for f in z.files if f.startswith(f"W{m}_")])
                net.W = [z[f"W{m}_{i}"] for i in range(k)]
                net.b = [z[f"b{m}_{i}"] for i in range(k)]
                nets.append(net)
            version = int(z["version"])
        else:                                   # v1 file: one net, old features
            net = MLP.__new__(MLP)
            k = len([f for f in z.files if f.startswith("W")])
            net.W = [z[f"W{i}"] for i in range(k)]
            net.b = [z[f"b{i}"] for i in range(k)]
            nets, version = [net], 1
        for n in nets:
            n.max_steer, n.v_max = float(z["max_steer"]), float(z["v_max"])
        return cls(nets, version)


class MLDriver:
    """Controller interface wrapper: obs -> (steer, speed), with the robustness layer around the net."""

    def __init__(self, model_path: str, speed_scale: float = 1.0, car=None, shield: bool = True,
                 smooth: float = 0.5, a_brake: float = 5.0):
        from .controllers import CarParams
        self.net = Ensemble.load(model_path)
        self.car = car or CarParams()
        self.speed_scale, self.shield, self.smooth, self.a_brake = speed_scale, shield, smooth, a_brake
        self.guard = WallGuard(self.car)
        self.grip = GripMonitor(self.car.wheelbase)
        self.trim = TrimEstimator(self.car.wheelbase)
        self.servo = ServoModel()
        self.lat = LatencyEstimator(self.car.wheelbase)
        self.prev = None
        self.sent = 0.0
        self.mode = "ml"
        self._stall_t, self._reverse_until, self._gap_until, self._reverse_steer = None, -1.0, -1.0, 0.0
        self._gap = None

    def raw(self, obs):
        if self.net.version == 1:
            return self.net.act(featurize_v1(obs["ranges"], obs["v"], self.net.v_max))
        return self.net.act(featurize(obs["ranges"], obs["v"], obs.get("yaw_rate", 0.0), self.net.v_max))

    def step(self, obs):
        st, sp = self.raw(obs)
        sp *= self.speed_scale
        if self.net.version == 1 or not self.shield:
            return st, sp
        if self.prev is not None:                         # low-pass: the servo cannot follow scan-rate jitter anyway
            st = self.smooth * st + (1 - self.smooth) * self.prev[0]
            sp = min(sp, self.prev[1] + 0.25)             # speed may drop instantly but rises at <= 12 m/s^2
        self.prev = (st, sp)
        # never outdrive what the LiDAR can see: be able to stop within the free distance straight ahead
        r, ok = clean_ranges(obs["ranges"])
        ang = obs["angle_min"] + obs["angle_inc"] * np.arange(len(r))
        kappa = np.tan(st) / self.car.wheelbase
        x, y = self.car.lidar_x + r * np.cos(ang), r * np.sin(ang)
        ahead = (np.abs(y - 0.5 * kappa * x * x) < self.car.width / 2 + 0.05) & (x > self.car.length - 0.1) & (np.abs(ang) < 1.2)
        if ahead.any():
            free = max(float(np.partition(x[ahead], min(2, ahead.sum() - 1))[min(2, ahead.sum() - 1)]) - self.car.length - 0.15, 0.0)
            sp = min(sp, float(np.sqrt(2 * self.a_brake * free)) + 0.6)
        t = obs.get("t", 0.0)
        wheel = self.servo.update(t, self.sent)
        w = obs.get("yaw_rate")
        bias = 0.0
        if w is not None:
            self.lat.update(obs["v"], w, wheel + self.trim.bias, valid=not self.grip.slipping)
            wheel_then = float(np.arctan(self.lat.delayed_cmd_curvature() * self.car.wheelbase)) - self.trim.bias
            bias = self.trim.update(obs["v"], w, wheel_then)
            sp *= self.grip.update(t, obs["v"], w, wheel_then + bias, self.lat.steady())
            if self.grip.slipping:
                sp = min(sp, 0.9 * obs["v"])
        st, sp = self.guard(obs, st, sp, self.lat.latency)
        # The net can stall in front of a box sitting dead centre ("left or right?" averages to "straight").
        # Winners keep a reactive fallback for exactly this: back up, let follow-the-gap pick a side,
        # then hand the car back to the net.
        if abs(obs["v"]) < 0.3 and sp < 0.5 and t >= self._gap_until:
            self._stall_t = t if self._stall_t is None else self._stall_t
            if t - self._stall_t > 0.6:
                left = float(np.mean(r[(ang > 0.25) & (ang < 1.3)]))
                right = float(np.mean(r[(ang < -0.25) & (ang > -1.3)]))
                self._reverse_steer = -0.3 if left > right else 0.3      # reversing: wheels right swings the nose left
                self._reverse_until, self._gap_until, self._stall_t = t + 0.8, t + 3.3, None
        else:
            self._stall_t = None
        if t < self._reverse_until:
            self.mode, self.prev = "recover", None
            self.sent = float(self._reverse_steer)
            return self.sent, -1.0
        if t < self._gap_until:
            if self._gap is None:
                from .controllers import GapFollower
                self._gap = GapFollower(self.car)
            self.mode = "gap"
            st, sp_gap = self._gap.step(dict(obs, ranges=r))
            st, sp = self.guard(obs, st, min(sp_gap, 2.0), self.lat.latency)
            self.prev = (st, sp)
        else:
            self.mode = "ml"
        self.sent = float(np.clip(st - bias, -self.car.max_steer, self.car.max_steer))
        return self.sent, sp
