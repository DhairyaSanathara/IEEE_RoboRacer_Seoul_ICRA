"""Robustness layer: the things that decide races on a real car but never show up in a clean sim.

Each class is small, independent and has no ROS in it, so it runs unchanged in the 2D sim, in
Gazebo and on the car.

* PoseRefiner   - aligns every LiDAR scan with the known map and corrects the localisation pose
                  (particle filters jitter and drift a few cm; at 0.27 m wall clearance that matters)
                  and reports a health score (-> slow down / reactive fallback when lost)
* TrimEstimator - learns the steering servo offset from the IMU on straights
* GripMonitor   - detects understeer (IMU yaw rate below what the steering asks for), estimates
                  the real tyre grip and scales every speed to it (event floors are never the
                  grip you tuned for at home)
* WallGuard     - map-free last line of defence: raw LiDAR says a wall / car is inside our
                  swept corridor -> steer away and slow down, whatever the map and planner believe
* compensate_latency - the scan is old when we act on it: plan from where the car will be
"""
from __future__ import annotations

import numpy as np


def clean_ranges(ranges, max_range: float = 10.0):
    """Fill beams with no return (inf / nan / 0) from their neighbours instead of 'free space'.

    Glass, black plastic and sunlight give no echo; treating that as 'nothing there' steers
    reactive drivers straight into the wall. Returns (filled ranges, valid mask).
    """
    r = np.asarray(ranges, float)
    ok = np.isfinite(r) & (r > 0.05)
    if ok.all():
        return np.minimum(r, max_range), ok
    if not ok.any():
        return np.full(len(r), 0.0), ok
    idx = np.arange(len(r))
    return np.minimum(np.interp(idx, idx[ok], r[ok]), max_range), ok


def compensate_latency(obs, latency: float):
    """Pose the car will have when the command we compute now reaches the wheels."""
    if latency <= 0:
        return obs["x"], obs["y"], obs["yaw"]
    v, w = obs["v"], obs.get("yaw_rate", 0.0)
    yaw_mid = obs["yaw"] + 0.5 * w * latency
    return (obs["x"] + v * np.cos(yaw_mid) * latency, obs["y"] + v * np.sin(yaw_mid) * latency,
            obs["yaw"] + w * latency)


class PoseRefiner:
    """Correlative scan-to-map alignment around the pose the localiser gives us."""

    def __init__(self, wall_dist, lidar_x: float, span: float = 0.20, step: float = 0.04,
                 yaw_span: float = 0.03, yaw_step: float = 0.01, gain: float = 0.5):
        self.wall_dist, self.lidar_x, self.gain = wall_dist, lidar_x, gain
        g = np.arange(-span, span + 1e-9, step)
        self.dx, self.dy = [q.ravel() for q in np.meshgrid(g, g)]
        self.dyaw = np.arange(-yaw_span, yaw_span + 1e-9, yaw_step)
        self.prior = 0.08 * np.hypot(self.dx, self.dy)        # prefer "no correction" when the scan cannot tell
        self.corr = np.zeros(3)                               # filtered correction (x, y, yaw)
        self.health = 1.0                                     # 1 = scan fits the map, 0 = lost
        self.residual = 0.0

    def __call__(self, obs):
        r = np.asarray(obs["ranges"], float)[::6]
        ang = (obs["angle_min"] + obs["angle_inc"] * np.arange(len(obs["ranges"])))[::6]
        ok = np.isfinite(r) & (r > 0.1) & (r < 8.0)
        if ok.sum() < 30:                                     # nearly blind: keep the last correction
            self.health = max(0.0, self.health - 0.1)
            return obs["x"] + self.corr[0], obs["y"] + self.corr[1], obs["yaw"] + self.corr[2]
        r, ang = r[ok], ang[ok]
        px, py = self.lidar_x + r * np.cos(ang), r * np.sin(ang)
        best = (1e9, 0.0, 0.0, 0.0)
        x0, y0 = obs["x"] + self.corr[0], obs["y"] + self.corr[1]     # search around the last answer
        for dyaw in self.dyaw:
            yaw = obs["yaw"] + self.corr[2] + dyaw
            c, s = np.cos(yaw), np.sin(yaw)
            wx, wy = x0 + c * px - s * py, y0 + s * px + c * py
            pts = np.stack([wx[None, :] + self.dx[:, None], wy[None, :] + self.dy[:, None]], axis=2)
            d = np.minimum(self.wall_dist(pts.reshape(-1, 2)).reshape(len(self.dx), -1), 0.25)
            cost = d.mean(axis=1) + self.prior + 0.3 * abs(dyaw)
            k = int(np.argmin(cost))
            if cost[k] < best[0]:
                best = (float(cost[k]), self.dx[k], self.dy[k], dyaw, float(d[k].mean()))
        self.residual = best[4]
        self.health = float(np.clip(0.8 * self.health + 0.2 * (1.0 - np.clip((best[4] - 0.06) / 0.08, 0, 1)), 0, 1))
        self.corr += self.gain * np.array([best[1], best[2], best[3]])
        self.corr[:2] = np.clip(self.corr[:2], -0.5, 0.5)
        self.corr[2] = np.clip(self.corr[2], -0.15, 0.15)
        return obs["x"] + self.corr[0], obs["y"] + self.corr[1], obs["yaw"] + self.corr[2]


class ServoModel:
    """What the front wheels are probably doing: the command, rate-limited like the servo."""

    def __init__(self, rate: float = 3.0):
        self.rate, self.steer, self.t = rate, 0.0, None

    def update(self, t, cmd):
        dt = 0.02 if self.t is None else float(np.clip(t - self.t, 0.0, 0.1))
        self.t = t
        self.steer += float(np.clip(cmd - self.steer, -self.rate * dt, self.rate * dt))
        return self.steer


class TrimEstimator:
    """Steering offset (rad) learned on straights: wheels say 'straight', IMU says we are turning."""

    def __init__(self, wheelbase: float, gain: float = 0.03, limit: float = 0.08):
        self.L, self.gain, self.limit, self.bias = wheelbase, gain, limit, 0.0

    def update(self, v, yaw_rate, steer_model):
        if v > 1.5 and abs(steer_model) < 0.10 and abs(yaw_rate * v) < 3.0:
            actual = np.arctan(self.L * yaw_rate / v)
            self.bias += self.gain * ((actual - steer_model) - self.bias)
            self.bias = float(np.clip(self.bias, -self.limit, self.limit))
        return self.bias


class GripMonitor:
    """Online tyre-grip estimate from understeer.

    Kinematics say yaw_rate = v * tan(steer) / L. When the tyres saturate the car turns less than
    that. The lateral acceleration it still reaches (yaw_rate * v) IS the grip of this floor, so
    every planned speed is scaled by sqrt(mu_real / mu_planned) from then on.
    """

    def __init__(self, wheelbase: float, mu_plan: float = 0.9, margin: float = 0.96, min_scale: float = 0.55):
        self.L, self.mu_plan, self.margin, self.min_scale = wheelbase, mu_plan, margin, min_scale
        self.scale = 1.0
        self.mu_est = mu_plan
        self.count = 0
        self.slipping = False
        self.t = None

    def update(self, t, v, yaw_rate, steer_model, steady=True):
        dt = 0.02 if self.t is None else float(np.clip(t - self.t, 0.0, 0.1))
        self.t = t
        w_exp = v * np.tan(steer_model) / self.L
        a_exp, a_meas = abs(w_exp * v), abs(yaw_rate * v)
        eff = np.arctan(self.L * abs(yaw_rate) / max(v, 0.5))          # wheel angle the car behaves like
        lack = abs(steer_model) - eff                                 # steering that produced no turning
        slip = (steady and a_exp > 3.0 and lack > max(0.015, 0.12 * abs(steer_model))
                and np.sign(w_exp) == np.sign(yaw_rate))
        self.count = self.count + 1 if slip else 0
        self.slipping = self.count >= 3                       # 60 ms: not a servo-lag artefact
        if self.slipping:
            self.mu_est = float(np.clip(a_meas / 9.81, 0.25, self.mu_plan))
            self.scale = min(self.scale, max(self.min_scale, self.margin * np.sqrt(self.mu_est / self.mu_plan)))
        else:
            self.scale = min(1.0, self.scale + 0.0005 * dt)   # re-probe very slowly (5 % per 100 s)
        return self.scale


class WallGuard:
    """Raw-LiDAR corridor check along the arc we are about to drive (no map, no localisation)."""

    def __init__(self, car, margin: float = 0.07, gain: float = 2.5):
        self.car, self.margin, self.gain = car, margin, gain
        self.active = False

    def __call__(self, obs, steer, speed, latency: float = 0.0):
        car = self.car
        r = np.asarray(obs["ranges"], float)
        ang = obs["angle_min"] + obs["angle_inc"] * np.arange(len(r))
        ok = np.isfinite(r) & (r > 0.05) & (r < 4.0)
        if ok.sum() < 5:
            self.active = False
            return steer, speed
        x = car.lidar_x + r[ok] * np.cos(ang[ok])
        y = r[ok] * np.sin(ang[ok])
        v = obs["v"]
        if latency > 0:                                       # the scan is old and the command lands later still:
            dx, dth = v * latency, obs.get("yaw_rate", 0.0) * latency   # check the corridor from where the car will be then
            c, s_ = np.cos(dth), np.sin(dth)
            x, y = c * (x - dx) + s_ * y, -s_ * (x - dx) + c * y
        reach = car.length + 0.15 + 0.14 * v              # what we could no longer steer around; further out is the planner's job
        kappa = np.tan(steer) / car.wheelbase
        y_arc = y - 0.5 * kappa * np.clip(x, 0, None) ** 2
        near = (x > 0.0) & (x < reach)
        half = car.width / 2
        push = 0.0
        for side in (1.0, -1.0):                              # left wall pushes right and vice versa
            m = near & (side * y_arc > 0.4 * half) & (side * y_arc < half + self.margin)   # side-swipe zone only; head-on is the AEB's job
            if m.sum() >= 3:
                clear = np.partition(side * y_arc[m], 2)[2] - half     # 3rd closest: ignore single noisy beams
                push -= side * self.gain * (self.margin - clear)
        self.active = push != 0.0
        if self.active:
            steer = float(np.clip(steer + np.clip(push, -0.25, 0.25), -car.max_steer, car.max_steer))
            speed = min(speed, max(1.5, 0.85 * v))
        return steer, speed


class LatencyEstimator:
    """Measures the scan-to-wheel delay while driving: how many control steps after a steering
    command does the IMU show the matching turn? (Latency compensation with the wrong number is
    worse than none: 40 ms too much turns in 0.3 m early at 8 m/s.)"""

    def __init__(self, wheelbase: float, init: float = 0.02, dt: float = 0.02, n: int = 100, max_lag: int = 10):
        self.L, self.dt, self.n, self.max_lag = wheelbase, dt, n, max_lag
        self.cmd = np.zeros(n)          # curvature the (modelled) wheels ask for
        self.meas = np.zeros(n)         # curvature the IMU sees
        self.ok = np.zeros(n, bool)
        self.k = 0
        self.latency = init

    def update(self, v, yaw_rate, wheel, valid=True):
        self.cmd = np.roll(self.cmd, -1)
        self.meas = np.roll(self.meas, -1)
        self.ok = np.roll(self.ok, -1)
        self.cmd[-1] = np.tan(wheel) / self.L
        self.meas[-1] = yaw_rate / max(v, 0.5)
        self.ok[-1] = valid and v > 1.5
        self.k += 1
        if self.k % 25 == 0 and self.k >= self.n:
            m, c = self.meas[self.max_lag:], self.cmd
            ok = self.ok[self.max_lag:]
            if ok.sum() > 50 and np.std(c[ok.nonzero()[0]]) > 0.08:        # only when we are actually steering
                err = [np.mean((m[ok] - c[self.max_lag - k:self.n - k][ok]) ** 2) for k in range(self.max_lag + 1)]
                self.latency += 0.25 * (int(np.argmin(err)) * self.dt - self.latency)
        return self.latency

    def delayed_cmd_curvature(self):
        k = int(round(self.latency / self.dt))
        return self.cmd[-1 - min(k, self.n - 1)]

    def steady(self, tol: float = 0.12, span: int = 4):
        """True when the steering command around the delayed sample was not changing (so a yaw-rate
        mismatch is a tyre effect, not a timing artefact)."""
        k = int(round(self.latency / self.dt))
        seg = self.cmd[max(0, self.n - 1 - k - span):self.n - max(0, k - span)]
        return float(seg.max() - seg.min()) < tol
