"""Driving algorithms (pure numpy, no ROS) used by both the ROS 2 nodes and the 2D test sim.

    obs = dict(x, y, yaw, v, ranges, angle_min, angle_inc)  # pose of base_link = rear axle
    steer, speed = controller.step(obs)

* PurePursuit   - tracks a raceline with a speed profile (time-trial driver)
* GapFollower   - reactive "follow the gap" on raw LiDAR, no map needed (fallback / unknown track)
* RaceStack     - raceline + Frenet lateral-offset planner that dodges obstacles and overtakes
                  other cars, adaptive cruise behind a car it cannot pass, and AEB on top
* AEB           - closing-speed time-to-collision emergency brake applied to every controller
* aeb_speed     - simpler static version (gap / own speed)
"""
from __future__ import annotations

from dataclasses import dataclass, field

import numpy as np
from scipy.spatial import cKDTree

from .track import Track, MapDistance


@dataclass
class CarParams:
    wheelbase: float = 0.324        # rear axle -> front axle (chassis thread value)
    max_steer: float = 0.4189       # rad (24 deg)
    width: float = 0.30
    length: float = 0.54
    lidar_x: float = 0.302          # LiDAR position ahead of the rear axle
    max_speed: float = 8.0


def wrap(a):
    return (a + np.pi) % (2 * np.pi) - np.pi


def scan_points(obs, car: CarParams, max_range: float = 9.5):
    """LiDAR hits in the car (rear-axle) frame and the world frame."""
    r = np.asarray(obs["ranges"], float)
    ang = obs["angle_min"] + obs["angle_inc"] * np.arange(len(r))
    ok = np.isfinite(r) & (r > 0.05) & (r < max_range)
    r, ang = r[ok], ang[ok]
    pc = np.column_stack([car.lidar_x + r * np.cos(ang), r * np.sin(ang)])
    x0, y0, yaw0 = obs.get("scan_pose", (obs["x"], obs["y"], obs["yaw"]))   # where the scan was taken
    c, s = np.cos(yaw0), np.sin(yaw0)
    pw = np.column_stack([x0 + c * pc[:, 0] - s * pc[:, 1], y0 + s * pc[:, 0] + c * pc[:, 1]])
    return pc, pw


def _corridor_gap(obs, car: CarParams):
    """Distance from the front bumper to the nearest LiDAR hit inside the car's swept corridor."""
    r = np.asarray(obs["ranges"], float)
    ang = obs["angle_min"] + obs["angle_inc"] * np.arange(len(r))
    ok = np.isfinite(r) & (r > 0.05) & (np.abs(ang) < np.pi / 2)
    x = car.lidar_x + r[ok] * np.cos(ang[ok])
    y = r[ok] * np.sin(ang[ok])
    curv = np.tan(obs.get("steer", 0.0)) / car.wheelbase
    y_arc = y - 0.5 * curv * x * x
    hit = (np.abs(y_arc) < car.width / 2 + 0.03) & (x > car.length - 0.1)
    return float(np.min(x[hit]) - (car.length - 0.1)) if np.any(hit) else None


class AEB:
    """Emergency brake on the *closing* speed (range rate) of whatever is in our corridor.

    A static time-to-collision (gap / own speed) brakes for a car driving away in front of us,
    which makes it impossible to close in and overtake. Here the closing speed is measured from
    how fast the corridor gap shrinks between scans, so following 1 m behind a car at the same
    speed is fine, while a wall or a stopped car still triggers the brake.
    """

    def __init__(self, ttc_brake: float = 0.30, car: CarParams = CarParams(), min_gap: float = 0.12):
        self.ttc, self.car, self.min_gap = ttc_brake, car, min_gap
        self.prev = None          # (t, gap)
        self.closing = None
        self.triggered = False

    def __call__(self, obs, speed_cmd: float) -> float:
        v = obs["v"]
        gap = _corridor_gap(obs, self.car)
        t = obs.get("t", 0.0)
        if gap is None:
            self.prev, self.closing, self.triggered = None, None, False
            return speed_cmd
        if self.prev is not None and t > self.prev[0] and abs(gap - self.prev[1]) < 0.5:
            c = (self.prev[1] - gap) / (t - self.prev[0])
            self.closing = c if self.closing is None else 0.6 * self.closing + 0.4 * c
        else:
            self.closing = v                       # new object: assume it is standing still
        self.prev = (t, gap)
        closing = float(np.clip(self.closing, 0.0, v + 0.5))
        self.triggered = v > 0.3 and (gap < self.min_gap or gap < self.ttc * closing)
        return 0.0 if self.triggered else speed_cmd


def aeb_speed(obs, speed_cmd: float, ttc_brake: float = 0.30, car: CarParams = CarParams()) -> float:
    """Emergency brake: time-to-collision of LiDAR hits inside the car's own swept corridor.

    (The textbook iTTC over a wide cone false-triggers on side walls in fast corners, so we
    only look at points the car would actually hit if it kept going along its current arc.)
    """
    v = obs["v"]
    if v < 0.3:
        return speed_cmd
    r = np.asarray(obs["ranges"], float)
    ang = obs["angle_min"] + obs["angle_inc"] * np.arange(len(r))
    ok = np.isfinite(r) & (r > 0.05) & (np.abs(ang) < np.pi / 2)
    x = car.lidar_x + r[ok] * np.cos(ang[ok])
    y = r[ok] * np.sin(ang[ok])
    curv = np.tan(obs.get("steer", 0.0)) / car.wheelbase
    y_arc = y - 0.5 * curv * x * x                    # lateral offset from the predicted path
    hit = (np.abs(y_arc) < car.width / 2 + 0.03) & (x > car.length - 0.1)
    if not np.any(hit):
        return speed_cmd
    gap = np.min(x[hit]) - (car.length - 0.1)
    if gap / v < ttc_brake:
        return 0.0
    return speed_cmd


class PurePursuit:
    def __init__(self, path_xy: np.ndarray, speeds: np.ndarray, car: CarParams = CarParams(),
                 la_base: float = 0.55, la_gain: float = 0.20, la_min: float = 0.7, la_max: float = 3.0,
                 speed_scale: float = 1.0):
        self.path = np.asarray(path_xy, float)
        self.speeds = np.asarray(speeds, float)
        self.car = car
        self.la_base, self.la_gain, self.la_min, self.la_max = la_base, la_gain, la_min, la_max
        self.speed_scale = speed_scale
        self.tree = cKDTree(self.path)
        self.idx = None
        self.last_target = None

    def nearest(self, x, y):
        _, i = self.tree.query([x, y])
        self.idx = int(i)
        return self.idx

    def lookahead(self, v):
        return float(np.clip(self.la_base + self.la_gain * v, self.la_min, self.la_max))

    def steer_to(self, obs, path, i0, Ld):
        n = len(path)
        p = np.array([obs["x"], obs["y"]])
        j = i0
        for _ in range(n):
            if np.linalg.norm(path[j % n] - p) >= Ld:
                break
            j += 1
        tgt = path[j % n]
        self.last_target = tgt
        dx, dy = tgt - p
        c, s = np.cos(obs["yaw"]), np.sin(obs["yaw"])
        lx, ly = c * dx + s * dy, -s * dx + c * dy
        alpha = np.arctan2(ly, lx)
        Ld_eff = max(np.hypot(lx, ly), 1e-3)
        steer = np.arctan2(2.0 * self.car.wheelbase * np.sin(alpha), Ld_eff)
        return float(np.clip(steer, -self.car.max_steer, self.car.max_steer)), j % n

    def step(self, obs):
        i = self.nearest(obs["x"], obs["y"])
        Ld = self.lookahead(obs["v"])
        steer, _ = self.steer_to(obs, self.path, i, Ld)
        speed = self.speeds[i] * self.speed_scale
        return steer, float(min(speed, self.car.max_speed))


class GapFollower:
    """Follow-the-gap with a safety bubble around the closest point (no map needed)."""

    def __init__(self, car: CarParams = CarParams(), bubble: float = 0.40, max_range: float = 5.0,
                 fov_deg: float = 180.0, v_fast: float = 4.5, v_mid: float = 3.0, v_slow: float = 1.8):
        self.car, self.bubble, self.max_range = car, bubble, max_range
        self.fov = np.radians(fov_deg) / 2
        self.v_fast, self.v_mid, self.v_slow = v_fast, v_mid, v_slow

    def step(self, obs):
        r = np.nan_to_num(np.asarray(obs["ranges"], float), nan=0.0, posinf=self.max_range)
        ang = obs["angle_min"] + obs["angle_inc"] * np.arange(len(r))
        m = np.abs(ang) <= self.fov
        r, ang = np.clip(r[m], 0, self.max_range), ang[m]
        r = np.convolve(r, np.ones(5) / 5, mode="same")
        # safety bubble around the closest point
        i_min = int(np.argmin(r))
        d_min = r[i_min]
        if d_min > 0.05:
            half = np.arcsin(min(1.0, self.bubble / max(d_min, self.bubble)))
            r[np.abs(ang - ang[i_min]) < half] = 0.0
        # disparity extender: grow every range edge by half the car width
        dr = np.diff(r)
        for k in np.where(np.abs(dr) > 0.4)[0]:
            near = min(r[k], r[k + 1])
            if near < 0.05:
                continue
            n_ext = int(np.ceil((self.car.width / 2 + 0.08) / max(near * obs["angle_inc"], 1e-4)))
            if r[k] < r[k + 1]:
                r[k + 1:k + 1 + n_ext] = np.minimum(r[k + 1:k + 1 + n_ext], near)
            else:
                lo = max(0, k - n_ext + 1)
                r[lo:k + 1] = np.minimum(r[lo:k + 1], near)
        free = r > 1.0
        best, cur, start = (0, 0), 0, 0
        for k, f in enumerate(free):
            if f:
                if cur == 0:
                    start = k
                cur += 1
                if cur > best[1] - best[0]:
                    best = (start, k + 1)
            else:
                cur = 0
        if best[1] - best[0] < 2:
            return 0.0, 0.5
        seg = slice(best[0], best[1])
        # aim at the deepest point of the gap, pulled toward the gap centre
        k_far = best[0] + int(np.argmax(r[seg]))
        k_mid = (best[0] + best[1] - 1) // 2
        k_aim = int(0.5 * k_far + 0.5 * k_mid)
        steer = float(np.clip(ang[k_aim], -self.car.max_steer, self.car.max_steer))
        a = abs(steer)
        ahead = r[np.abs(ang) < 0.1].min() if np.any(np.abs(ang) < 0.1) else 0
        speed = self.v_fast if (a < 0.10 and ahead > 3.0) else self.v_mid if a < 0.25 else self.v_slow
        return steer, speed


@dataclass
class RaceStackConfig:
    horizon: float = 5.0           # m of path checked for obstacles (grows when passing a moving car)
    max_horizon: float = 16.0
    a_accel: float = 4.0
    ramp: float = 1.8              # m to blend into a new lateral offset
    n_offsets: int = 15
    clearance: float = 0.45        # required obstacle-to-path distance, centre line to obstacle surface (m)
    wall_margin: float = 0.20      # keep the car side this far from walls
    wall_filter: float = 0.20      # LiDAR points closer than this to a known wall are "wall"
    w_offset: float = 0.15         # cost (s per m): mean distance from raceline
    w_change: float = 0.30         # cost (s per m): change vs last plan (hysteresis)
    w_side: float = 0.6            # cost (s): switching overtaking side close to the other car
    a_brake: float = 5.0
    mu: float = 0.85               # friction used for off-raceline speed limits (a bit under the 0.9 plan)
    car_margin: float = 0.10       # extra sideways margin when passing a moving car
    follow_gap: float = 0.9        # m, bumper-to-bumper distance kept when we cannot pass
    speed_scale: float = 1.0
    h_gain: float = 2.0            # planning horizon = h_gain * v + 4 m
    drift_tau: float = 1.0         # s for an opponent to return to its raceline (prediction)
    frame: str = "raceline"         # planning frame: "raceline" or "centerline"
    push_to_pass: bool = True      # full acceleration when fighting another car
    a_pass: float = 6.0
    v_squeeze: float = 3.0         # m/s through a gap with less than 15 cm to spare
    squeeze_wall_margin: float = 0.10   # margins used only when a box blocks every path at the normal ones
    squeeze_obst_margin: float = 0.07
    w_tight: float = 1.5           # cost (s): passing with less than 15 cm to spare beyond the required clearance
    union_band: bool = False       # block both where the opponent is and where it is going
    # ---- robustness layer (core/robust.py)
    latency: float = 0.02          # s, scan-to-wheel delay we plan ahead for (starting value, measured online)
    learn_latency: bool = True
    refine_pose: bool = True       # align each scan with the map to correct localisation jitter / drift
    adapt_grip: bool = True        # estimate tyre grip from understeer and scale speeds to it
    learn_trim: bool = True        # learn the steering servo offset on straights
    wall_guard: bool = True        # raw-LiDAR corridor guard on top of the planner
    mu_plan: float = 0.9           # grip the raceline speed profile was computed for


class OpponentTracker:
    """Clusters obstacle points (Frenet) and tracks each cluster's speed along the track."""

    def __init__(self, track_length: float):
        self.L = track_length
        self.tracks: list[dict] = []      # dict(s, d, v, seen)

    def update(self, obst_abs: np.ndarray, t: float):
        clusters = []
        if len(obst_abs):
            o = obst_abs[np.argsort(obst_abs[:, 0])]
            start = 0
            for k in range(1, len(o) + 1):
                if k == len(o) or o[k, 0] - o[k - 1, 0] > 0.35 or abs(o[k, 1] - o[k - 1, 1]) > 0.35:
                    c = o[start:k]
                    if len(c) < 3:          # single stray points = noise / map edges
                        start = k
                        continue
                    clusters.append(dict(s=float(c[:, 0].min()), sc=float(c[:, 0].mean()), d=float(c[:, 1].mean()),
                                         dmin=float(c[:, 1].min()), dmax=float(c[:, 1].max()), n=len(c)))
                    start = k
        new, used = [], set()
        for c in clusters:
            best, bd = None, 0.8
            for tr in self.tracks:
                ds = abs((c["s"] - (tr["s"] + tr["v"] * (t - tr["t"])) + self.L / 2) % self.L - self.L / 2)
                dist = np.hypot(ds, c["d"] - tr["d"])
                if dist < bd:
                    best, bd = tr, dist
            if best is not None and t > best["t"]:
                # alpha-beta filter on the cluster centre (a light Kalman filter): the visible
                # part of a car changes as we drive past it, so raw differences are very noisy
                dt = t - best["t"]
                s_pred = best["sf"] + best["v"] * dt
                res = (c["sc"] - s_pred + self.L / 2) % self.L - self.L / 2
                res = float(np.clip(res, -0.3, 0.3))
                sf = s_pred + 0.5 * res
                age = best.get("age", 0) + 1
                young = age < 15                     # converge fast first, then trust physics
                v = float(np.clip(best["v"] + (0.3 if young else 0.08) * res / dt, -1.0, 12.0))
                if not young:                        # cars accelerate / brake < 6-8 m/s^2
                    v = float(np.clip(v, best["v"] - 8.0 * dt, best["v"] + 6.0 * dt))
            else:
                sf, v, age = c["sc"], (best["v"] if best is not None else 0.0), 0
            if best is not None:
                used.add(id(best))
            new.append(dict(c, v=v, t=t, sf=sf, age=age, seen=t))
        # coast: an object we tracked does not vanish because one scan was lost or a sector went blind
        # (a box stays put for 1 s, a car keeps its speed for 0.4 s); it is dropped once that runs out
        for tr in self.tracks:
            if id(tr) in used or tr.get("age", 0) < 3:
                continue
            seen = tr.get("seen", tr["t"])
            if t - seen < (1.0 if abs(tr["v"]) < 0.8 else 0.4) and t > tr["t"]:
                ds = tr["v"] * (t - tr["t"])
                new.append(dict(tr, s=tr["s"] + ds, sc=tr["sc"] + ds, sf=tr["sf"] + ds, t=t, seen=seen))
        self.tracks = new
        return new


class RaceStack:
    """Raceline following + obstacle / opponent avoidance in Frenet coordinates.

    Each control step:
      1. LiDAR hits not explained by the known walls -> obstacles; clustered and tracked so we
         know how fast each one moves along the track.
      2. Moving opponents are predicted along the raceline to where we would actually meet them
         (s_meet = gap * v_ego / (v_ego - v_opp)).
      3. Candidate paths = raceline shifted sideways by different offsets, blended in smoothly.
         Paths that pass too close to an (predicted) obstacle get a huge cost; the rest pay for
         leaving the raceline and for switching sides. Cheapest path wins.
      4. Pure pursuit on the chosen path. Speed = raceline profile, capped by the chosen path's
         curvature off the raceline, and by an adaptive-cruise rule when every path is blocked.
    """

    def __init__(self, track: Track, race_xy: np.ndarray, race_v: np.ndarray, car: CarParams = CarParams(),
                 cfg: RaceStackConfig = RaceStackConfig(), wall_dist: MapDistance | None = None):
        self.track, self.car, self.cfg = track, car, cfg
        self.wall_dist = wall_dist if wall_dist is not None else MapDistance(track)
        self.race_xy = np.asarray(race_xy, float)
        self.race_v = np.asarray(race_v, float)
        self.pp = PurePursuit(self.race_xy, self.race_v, car, speed_scale=cfg.speed_scale)
        # Planning frame = the raceline itself (not the centerline): on tight hairpins the centerline
        # frame folds over on the inside of the bend, which made inside lines look impossibly sharp.
        self.world_track = track
        if cfg.frame == "raceline":
            self.track = self._raceline_frame(track, self.race_xy, self.race_v)
            self.ctree = cKDTree(self.track.center)
            self.race_d_on_c = np.zeros(len(self.track.center))
            self.race_v_on_c = self.track.v_ref
        else:
            self.ctree = cKDTree(track.center)
            n = len(track.center)
            _, ci = self.ctree.query(self.race_xy)
            d = np.einsum("ij,ij->i", self.race_xy - track.center[ci], track.normal[ci])
            cnt = np.bincount(ci, minlength=n).astype(float)
            filled = cnt > 0
            idx = np.arange(n)
            self.race_d_on_c = np.interp(idx, idx[filled], (np.bincount(ci, d, n) / np.maximum(cnt, 1))[filled], period=n)
            self.race_v_on_c = np.interp(idx, idx[filled], (np.bincount(ci, self.race_v, n) / np.maximum(cnt, 1))[filled], period=n)
            track.w_right_raw, track.w_left_raw = track.w_right, track.w_left
        self.gap = GapFollower(car)
        self.tracker = OpponentTracker(self.track.length)
        self.target_off = 0.0
        self.mode = "race"
        self.obstacles_frenet = np.zeros((0, 2))
        self.t = 0.0
        self.pass_s, self.pass_side, self.pass_d = None, 0, 0.0
        self.plan_off, self.plan = 0.0, {}
        self.aeb = AEB(car=car)
        self.candidates = None
        from .robust import PoseRefiner, ServoModel, TrimEstimator, GripMonitor, WallGuard, LatencyEstimator
        self.refiner = PoseRefiner(self.wall_dist, car.lidar_x)
        self.servo = ServoModel()
        self.trim = TrimEstimator(car.wheelbase)
        self.grip = GripMonitor(car.wheelbase, cfg.mu_plan)
        self.guard = WallGuard(car)
        self.lat = LatencyEstimator(car.wheelbase, cfg.latency)
        self._sent_steer = 0.0
        self.has_moving = False
        self._stuck_t, self._reverse_until, self._reverse_steer = None, -1.0, 0.0
        self._squeeze_s = None             # s of a box that left no path at normal margins (None = normal margins)

    def _raceline_frame(self, track, race_xy, race_v, ds=0.1):
        from .track import resample_closed
        xy, ex = resample_closed(race_xy, ds, np.asarray(race_v, float)[:, None])
        ref = Track(xy, np.ones(len(xy)), np.ones(len(xy)), name=track.name + "_raceline")
        w, raw = [], []
        for sgn in (-1.0, 1.0):                            # march along the normal until we touch a wall
            t = np.zeros(len(xy))
            for _ in range(40):
                dd = self.wall_dist(xy + ref.normal * (sgn * t)[:, None])
                t = t + np.where(dd > 0.02, dd, 0.0)
            # map-pixel noise -> jagged lane limits -> fake curvature: take a conservative,
            # smooth envelope (rolling min over ~0.9 m, then a ~0.9 m moving average)
            from scipy.ndimage import minimum_filter1d, uniform_filter1d
            raw.append(t.copy())
            t = uniform_filter1d(minimum_filter1d(t, 9, mode="wrap"), 9, mode="wrap")
            w.append(t)
        ref = Track(xy, w[0], w[1], name=track.name + "_raceline")
        ref.v_ref = ex[:, 0]
        ref.w_right_raw, ref.w_left_raw = raw
        return ref

    def frenet(self, pts):
        _, ci = self.ctree.query(pts)
        rel = pts - self.track.center[ci]
        d = np.einsum("ij,ij->i", rel, self.track.normal[ci])
        s = self.track.s[ci] + np.einsum("ij,ij->i", rel, self.track.tangent[ci])
        return s, d, ci

    def _v_ref_at(self, s_abs):
        tr = self.track
        i = (np.searchsorted(tr.s, np.asarray(s_abs) % tr.length, side="right") - 1) % len(tr.s)
        return self.race_v_on_c[i]

    def _predict_progress(self, s_start, v_now, t_max, dt=0.05, acc=5.0):
        """Time grid and predicted arc length of a car that keeps its current pace fraction."""
        pace = float(np.clip(v_now / max(self._v_ref_at(s_start + 0.3), 0.5), 0.3, 1.3))
        n = int(t_max / dt) + 2
        tg = np.arange(n) * dt
        sg = np.empty(n)
        s_, v_ = s_start, v_now
        for k in range(n):
            sg[k] = s_
            v_t = pace * self._v_ref_at(s_ + 0.5)
            v_ += float(np.clip(v_t - v_, -acc * dt, acc * dt))
            s_ += v_ * dt
        return tg, sg

    def _d_race_at(self, s_abs):
        tr = self.track
        i = (np.searchsorted(tr.s, np.asarray(s_abs) % tr.length, side="right") - 1) % len(tr.s)
        return self.race_d_on_c[i]

    def step(self, obs):
        """Robustness wrapper around the planner: fix the pose, look ahead by the latency, plan,
        then apply servo trim, grip scaling and the raw-LiDAR wall guard to the command."""
        from .robust import compensate_latency
        cfg = self.cfg
        t = obs.get("t", self.t + 0.02)
        o = dict(obs)
        if cfg.refine_pose:
            o["x"], o["y"], o["yaw"] = self.refiner(obs)
        o["scan_pose"] = (o["x"], o["y"], o["yaw"])
        o["x"], o["y"], o["yaw"] = compensate_latency(o, self.lat.latency)
        steer, speed = self._plan(o)
        if cfg.refine_pose and self.refiner.health < 0.6:        # scan does not fit the map: do not trust the plan at speed
            speed *= 0.5 + 0.5 * self.refiner.health / 0.6
        wheel = self.servo.update(t, self._sent_steer)
        w = obs.get("yaw_rate")
        bias = 0.0
        if w is not None:
            if cfg.learn_latency:
                self.lat.update(obs["v"], w, wheel + self.trim.bias, valid=not self.grip.slipping)
            wheel_then = float(np.arctan(self.lat.delayed_cmd_curvature() * self.car.wheelbase)) - self.trim.bias
            if cfg.learn_trim:                                   # compare the IMU with the wheel angle of `latency` ago
                bias = self.trim.update(obs["v"], w, wheel_then)
            if cfg.adapt_grip:
                speed *= self.grip.update(t, obs["v"], w, wheel_then + bias, self.lat.steady())
                if self.grip.slipping:                           # sliding right now: scrub speed first
                    speed = min(speed, 0.9 * obs["v"])
        if cfg.wall_guard and not self.has_moving:               # around other cars the planner keeps its own margins
            steer, speed = self.guard(obs, steer, speed, self.lat.latency if cfg.learn_latency else cfg.latency)
        else:
            self.guard.active = False
        # stuck (nose against a box / wall, every plan blocked): back up half a metre and plan again
        if abs(obs["v"]) < 0.15 and speed < 0.3 and t > 1.0:
            self._stuck_t = self._stuck_t or t
            if t - self._stuck_t > 0.7 and self._reverse_until < t:
                self._reverse_until, self._reverse_steer = t + 0.9, -np.sign(steer if abs(steer) > 0.05 else self.plan_off or 1.0) * 0.3
        else:
            self._stuck_t = None
        if t < self._reverse_until:
            self.mode = "recover"
            self._sent_steer = float(self._reverse_steer)
            return self._sent_steer, -1.0
        self._sent_steer = float(np.clip(steer - bias, -self.car.max_steer, self.car.max_steer))
        return self._sent_steer, speed

    def _plan(self, obs):
        tr, cfg, car = self.track, self.cfg, self.car
        self.t = obs.get("t", self.t + 0.02)
        p = np.array([[obs["x"], obs["y"]]])
        s0, d0, c0 = self.frenet(p)
        s0, d0, c0 = float(s0[0]), float(d0[0]), int(c0[0])
        wr, wl = tr.w_right[c0], tr.w_left[c0]
        if d0 > wl + 0.5 or d0 < -wr - 0.5:       # lost / off track -> purely reactive
            self.mode = "gap"
            st, sp = self.gap.step(obs)
            return st, self.aeb(obs, sp)
        v_ego = max(obs["v"], 0.5)
        half = car.width / 2

        # ---- 1. obstacles: LiDAR points inside the track and away from the known walls
        _, pw = scan_points(obs, car)
        obst_abs = np.zeros((0, 2))
        if len(pw):
            s_o, d_o, ci = self.frenet(pw)
            inside = ((self.wall_dist(pw) > cfg.wall_filter) &
                      (d_o < tr.w_left_raw[ci] + 0.05) & (d_o > -tr.w_right_raw[ci] - 0.05))
            ds_o = (s_o - s0 + tr.length / 2) % tr.length - tr.length / 2
            keep = inside & (ds_o > -1.2) & (ds_o < cfg.max_horizon)
            obst_abs = np.column_stack([s0 + ds_o[keep], d_o[keep]])
        objs = self.tracker.update(obst_abs, self.t)

        # ---- 2. what is around us: objects from just behind (alongside) to the far horizon
        n = len(tr.center)
        step_c = float(np.mean(tr.seg_len))
        rels = [((o["s"] - s0 + tr.length / 2) % tr.length - tr.length / 2, o) for o in objs]
        near = sorted([(r, o) for r, o in rels if -1.2 < r < cfg.max_horizon], key=lambda q: q[0])
        self.obstacles_frenet = np.array([[r, o["d"]] for r, o in near]).reshape(-1, 2)

        # nothing around: plain raceline tracking (exactly the time-trial behaviour)
        S_h = float(np.clip(cfg.h_gain * v_ego + 4.0, 6.0, cfg.max_horizon))
        k_h = int(S_h / step_c)
        idx = (c0 + np.arange(1, k_h + 1)) % n
        s_rel = np.arange(1, k_h + 1) * step_c
        d_race = self.race_d_on_c[idx]
        lo = -tr.w_right[idx] + half + cfg.wall_margin
        hi = tr.w_left[idx] - half - cfg.wall_margin
        lo, hi = np.minimum(lo, 0.0), np.maximum(hi, 0.0)   # the raceline itself is always allowed
        sm = lambda u: (lambda c: c * c * (3 - 2 * c))(np.clip(u, 0, 1))
        rel_objs = [(r, o) for r, o in near if r < S_h + 1.0]
        self.has_moving = any(o["v"] > 0.8 for _, o in rel_objs)
        # a box that blocks every path at the normal safety margins (e.g. parked beside the apex of a
        # narrow corner): rather than park behind it for the rest of the race, thread the gap that
        # is physically there, slowly, with reduced margins. Latched until that box is behind us.
        squeeze = self._squeeze_s is not None and any(
            abs((o["s"] - self._squeeze_s + tr.length / 2) % tr.length - tr.length / 2) < 0.6 for _, o in rel_objs)
        if not squeeze:
            self._squeeze_s = None
        else:
            lo = np.minimum(-tr.w_right[idx] + half + cfg.squeeze_wall_margin, 0.0)
            hi = np.maximum(tr.w_left[idx] - half - cfg.squeeze_wall_margin, 0.0)
        if not rel_objs:
            self.mode, self.pass_side, self.plan_off = "race", 0, 0.0
            self.candidates = None
            dpath = np.clip(d_race + (d0 - self.race_d_on_c[c0]) * (1 - sm(s_rel / cfg.ramp)), lo, hi)
            return self._track_path(obs, idx, dpath, float(self.race_v_on_c[c0]) * cfg.speed_scale, 1.0)

        # ---- 3. candidate trajectories: raceline shifted by an offset, reached over a blend length
        width = float(np.max(tr.w_left[idx] + tr.w_right[idx]))
        offs = np.linspace(-width, width, cfg.n_offsets)
        offs = np.unique(np.concatenate([offs, [0.0, self.plan_off]]))
        blends = [max(1.5, 0.45 * v_ego), max(2.5, 0.8 * v_ego), max(3.5, 1.1 * v_ego)]
        # each lane is held, then (optionally) handed back to the raceline: a pass is
        # "move over, get past, rejoin", not a parallel line through the next corner
        rets = [None] + [r_ for r_ in (0.35 * S_h, 0.6 * S_h) if r_ > blends[0] + 1.0]
        D, OFF = [], []
        # lateral speed we already have (heading vs lane direction): every candidate starts with it, so
        # a plan stays valid from one control step to the next instead of restarting flat each time
        m0 = float(np.tan(np.clip(wrap(obs["yaw"] - tr.heading[c0]), -0.5, 0.5)))
        for Lb in blends:
            w = sm(s_rel / Lb)
            u = np.clip(s_rel / Lb, 0, 1)
            lead_in = m0 * Lb * u * (1 - u) ** 2
            for s_ret in rets:
                back = 0.0 if s_ret is None else sm((s_rel - s_ret) / 3.0)
                for off in offs:
                    D.append(np.clip(d0 * (1 - w) + (d_race + off * (1 - back)) * w + lead_in, lo, hi))
                    OFF.append(off)
        D, OFF = np.array(D), np.array(OFF)                      # K x N lateral offsets
        K = len(D)
        X = tr.center[idx][None] + tr.normal[idx][None] * D[:, :, None]   # K x N x 2

        # speed limit of each candidate: raceline speed, capped by its own curvature where it leaves the raceline
        a_, b_, c_ = X[:, :-2], X[:, 1:-1], X[:, 2:]
        cr = np.abs((b_ - a_)[..., 0] * (c_ - b_)[..., 1] - (b_ - a_)[..., 1] * (c_ - b_)[..., 0])
        den = (np.linalg.norm(b_ - a_, axis=2) * np.linalg.norm(c_ - b_, axis=2) * np.linalg.norm(c_ - a_, axis=2))
        kap = 2 * cr / np.maximum(den, 1e-9)
        kap = np.pad(kap, ((0, 0), (1, 1)), mode="edge")
        kap = np.apply_along_axis(lambda q: np.convolve(q, np.ones(5) / 5, mode="same"), 1, kap)
        v_ref = np.broadcast_to(self.race_v_on_c[idx] * cfg.speed_scale, D.shape).copy()
        off_line = np.abs(D - d_race) > 0.05
        v_cap = np.sqrt(cfg.mu * 9.81 / np.maximum(kap, 1e-4)) * cfg.speed_scale
        v_ref[off_line] = np.minimum(v_ref[off_line], v_cap[off_line])
        if self.has_moving and cfg.push_to_pass:
            # racing another car: use all the grip and motor there is, not the raceline's gentle
            # acceleration ramp (the planned profile leaves ~40 % of the drive force unused on exits)
            v_ref = np.where(off_line, v_cap, np.maximum(v_ref, v_cap))
        v_ref = np.minimum(v_ref, car.max_speed)
        ds = np.linalg.norm(np.diff(np.concatenate([np.repeat([[[obs["x"], obs["y"]]]], K, 0), X], 1), axis=1), axis=2)
        v_b = v_ref.copy()                                        # backward pass: can we brake in time
        for k in range(k_h - 2, -1, -1):
            v_b[:, k] = np.minimum(v_b[:, k], np.sqrt(v_b[:, k + 1] ** 2 + 2 * cfg.a_brake * ds[:, k + 1]))
        v_f = np.empty_like(v_b)                                  # forward pass: how fast can we get there
        vp = np.full(K, float(obs["v"]))
        for k in range(k_h):
            vp = np.minimum(v_b[:, k], np.sqrt(vp ** 2 + 2 * (cfg.a_pass if self.has_moving and cfg.push_to_pass else cfg.a_accel) * ds[:, k]))
            v_f[:, k] = vp
        T = np.cumsum(ds / np.maximum(0.5 * (v_f + np.concatenate([np.full((K, 1), max(obs["v"], 0.3)), v_f[:, :-1]], 1)), 0.2), axis=1)

        # ---- 4. predict every object along the track and find where each candidate would hit it
        e_back, e_front = 0.25, 0.60                              # ego body around the rear axle (m)
        first_hit = np.full(K, np.inf)                            # s of first contact
        hit_v = np.zeros(K)
        hit_tf = np.full(K, np.nan)                               # time to the horizon end when trailing the object we hit
        hit_obj = [None] * K
        tight = np.zeros(K)                                       # how marginal the closest pass of each candidate is
        movers = []                                               # (r, o, v_o, r_t, length, t_follow) of every moving car
        for r, o in rel_objs:
            moving = o["v"] > 0.8
            v_o = max(o["v"], 0.0) if moving else 0.0
            length = 0.58 if moving else max(0.35, o["dmax"] - o["dmin"])
            m_lat = half + (0.16 if moving else (cfg.squeeze_obst_margin if squeeze else 0.12))
            if moving:
                # pace model: the other car drives its own speed profile ~ a fixed fraction of
                # the raceline speeds (it brakes for corners too), estimated from what we see now
                tg, sg = self._predict_progress(s0 + r, v_o, 2.5 * float(T.max()))
                r_t = np.interp(T, tg, sg) - s0
                # when would we reach the end of the horizon if we stayed behind it? (it brakes for the
                # corners too: assuming it keeps its current speed made following look faster than passing)
                s_goal = s0 + S_h - 0.9
                t_follow = (float(np.interp(s_goal, sg, tg)) if sg[-1] >= s_goal
                            else tg[-1] + (s_goal - sg[-1]) / max((sg[-1] - sg[-2]) / (tg[-1] - tg[-2]), 0.5))
            else:
                r_t = r + 0.0 * T                                 # K x N: object's rear at our time there
            if moving:                                            # it drifts toward its own raceline
                drift = self._d_race_at(s0 + r_t) - self._d_race_at(s0 + r)
                wgt = np.clip(T / cfg.drift_tau, 0, 1)
                lo_o, hi_o = o["dmin"] + drift * wgt, o["dmax"] + drift * wgt
                if cfg.union_band:
                    lo_o, hi_o = np.minimum(lo_o, o["dmin"]), np.maximum(hi_o, o["dmax"])
            else:
                lo_o, hi_o = o["dmin"], o["dmax"]
            lon = (s_rel + e_front + 0.10 > r_t) & (s_rel - e_back - 0.10 < r_t + length)
            # Schmitt trigger: the side we already committed to needs 5 cm less clearance than a new
            # one, so sensor noise on a marginal gap cannot make the plan flip sides every scan
            ctr = 0.5 * (lo_o + hi_o)
            commit = 0.11 if (not moving and -0.9 < r < max(1.5, 0.6 * v_ego)) else 0.05   # too late to change: squeeze through
            m_k = m_lat - commit * ((np.sign(D - ctr) == self.pass_side) & (self.pass_side != 0))
            lat = (D > lo_o - m_k) & (D < hi_o + m_k)
            if moving:
                movers.append((r, o, v_o, r_t, length, t_follow))
            hit = lon & lat
            room = np.where(lon, np.minimum(np.abs(D - (lo_o - m_k)), np.abs(D - (hi_o + m_k))), np.inf).min(axis=1)
            tight = np.maximum(tight, np.clip(1.0 - room / 0.15, 0.0, 1.0))
            any_hit = hit.any(1)
            s_hit = np.where(any_hit, s_rel[np.argmax(hit, axis=1)], np.inf)
            better = s_hit < first_hit
            first_hit[better] = s_hit[better]
            hit_v[better] = v_o
            hit_tf[better] = t_follow if moving else np.nan
            for k in np.nonzero(better)[0]:
                hit_obj[k] = (r, o, v_o)

        # ---- 4b. never start a pass we cannot finish: if a candidate gets past car A but is then held up
        # by car B before there is room to slot in between them, we would sit beside A going into the
        # next corner. Treat that candidate as blocked by A (stay behind it) instead.
        if len(movers) > 1:
            for k in np.nonzero(np.isfinite(first_hit))[0]:
                if hit_obj[k] is None or hit_obj[k][2] <= 0:
                    continue
                kh = min(k_h - 1, max(0, int(first_hit[k] / step_c) - 1))
                for r_a, o_a, v_a, rt_a, len_a, tf_a in movers:
                    if o_a is hit_obj[k][1] or not (0.3 < r_a < hit_obj[k][0]):
                        continue
                    if first_hit[k] - (rt_a[k, kh] + len_a) < 1.6 and r_a < first_hit[k]:
                        first_hit[k], hit_v[k], hit_tf[k], hit_obj[k] = max(r_a - 0.1, 0.3), v_a, tf_a, (r_a, o_a, v_a)
                        break

        # ---- 5. cost: time to the end of the horizon (a blocked candidate = follow the object at its speed)
        k_hit = np.clip((np.where(np.isfinite(first_hit), first_hit, 0.0) / step_c).astype(int) - 1, 0, k_h - 1)
        t_end = T[:, -1].copy()
        blocked = np.isfinite(first_hit)
        bi = np.nonzero(blocked)[0]
        t_end[bi] = (T[bi, k_hit[bi]] + (S_h - first_hit[bi]) / np.maximum(hit_v[bi], 0.25)
                     + 0.3 + 1.0 / np.maximum(first_hit[bi], 0.3))
        tf = np.isfinite(hit_tf) & blocked
        t_end[tf] = np.maximum(T[tf, k_hit[tf]], hit_tf[tf]) + 0.3 + 1.0 / np.maximum(first_hit[tf], 0.3)
        dev = np.mean(np.abs(D - d_race), axis=1)
        J = t_end + cfg.w_offset * dev + cfg.w_change * np.abs(OFF - self.plan_off)
        J += cfg.w_tight * tight * ~blocked                       # prefer the side with room to spare over a squeeze
        # the car cannot drive tighter than its steering lock (r ~ 0.73 m); keep a 25 % reserve for tracking error
        k_max = np.tan(car.max_steer) / car.wheelbase
        J += 50.0 * np.maximum(0.0, np.max(kap[:, 2:], axis=1) / k_max - 0.75)
        lead_r, lead_o = rel_objs[0]
        lead_c = 0.5 * (lead_o["dmin"] + lead_o["dmax"])
        k_lead = min(k_h - 1, max(0, int(lead_r / step_c)))
        side = np.sign(D[:, k_lead] - lead_c)
        if self.pass_side != 0:
            J += cfg.w_side * (side != self.pass_side)                          # do not dither between sides
            # committed: inside ~0.6 s of the object there is no room left to change sides
            J += 100.0 * (side != self.pass_side) * (-0.9 < lead_r < max(1.5, 0.6 * v_ego))
        best = int(np.argmin(J))
        if blocked.all() and not self.has_moving and not squeeze:
            self._squeeze_s = float(hit_obj[best][1]["s"])
        self.dbg = dict(J=J, t_end=t_end, OFF=OFF, blocked=blocked, first_hit=first_hit, kapmax=np.max(kap[:, 2:], axis=1), tight=tight, S_h=S_h, T=T[:, -1], hit_v=hit_v, D=D)
        # for RViz / videos: every candidate trajectory and whether it hits something
        self.candidates = (X[:, ::4], np.isfinite(first_hit) | (J > 40.0))
        self.plan_off = float(OFF[best])
        dpath = D[best]
        if np.isfinite(first_hit[best]):
            self.mode = "follow"
            if lead_r > 1.5:                     # not alongside any more: free to pick either side
                self.pass_side = 0
        elif abs(self.plan_off) < 1e-6 and np.max(np.abs(dpath - d_race)[int(blends[0] / step_c):]) < 0.05:
            self.mode, self.pass_side = "race", 0
        else:
            self.mode = "overtake"
            self.pass_side = int(side[best])
        self.plan = dict(T=float(t_end[best]), n_cand=K, blocked=int(blocked.sum()))

        v = float(v_b[best, 0])
        if tight[best] > 0.3 and not self.has_moving:
            # threading a narrow gap past a box: arrive slowly enough to place the car precisely
            v_gap = min(cfg.v_squeeze, 2.0) if squeeze else cfg.v_squeeze
            v = min(v, float(np.sqrt(v_gap ** 2 + 2 * 0.7 * cfg.a_brake * max(lead_r - 0.8, 0.0))))
        if self.mode == "follow":
            r_l, o_l, v_l = hit_obj[best]
            # only back off from a car whose tail is ahead of ours; if we are already level or
            # ahead, braking would just put us in its way - keep the pace and finish the move
            beside = [o["v"] for r, o in rel_objs if 0.0 < r < e_front + 0.2]
            if beside:
                # side by side and the move does not work out: back off decisively and tuck in
                # behind (no emergency stop: that is how cars get rear-ended)
                vb = min(beside)
                v = min(v, max(vb - 1.0, 0.4 * vb))
            if r_l >= e_front + 0.2 and not (r_l < 0.0):
                gap = r_l - e_front - cfg.follow_gap
                v = min(v, max(0.0, v_l + np.sign(gap) * np.sqrt(2 * cfg.a_brake * abs(gap)) * 0.7))
        # squeeze guard: a car level with us is closing in sideways (it does not see us, or the
        # lane runs out) -> if its tail is ahead of ours, drop back hard; never brake when we lead
        for r, o in rel_objs:
            if 0.0 < r < e_front + 0.2 and o["v"] > 0.8:
                body_gap = min(abs(d0 - o["dmin"]), abs(d0 - o["dmax"])) - half
                if body_gap < 0.18:
                    v = min(v, 0.6 * o["v"])
        return self._track_path(obs, idx, dpath, v, 1.0 if self.mode == "race" else 0.7)

    def _track_path(self, obs, idx, dpath, v, ld_scale):
        tr, car = self.track, self.car
        step_c = float(np.mean(tr.seg_len))
        k_r = min(len(dpath) - 1, int(self.cfg.ramp / step_c))
        self.target_off = float(dpath[k_r] - self.race_d_on_c[idx[k_r]])
        path_xy = tr.center[idx] + tr.normal[idx] * dpath[:, None]
        path_xy = np.vstack([[obs["x"], obs["y"]], path_xy])
        self.last_path = path_xy                       # kept for visualisation (RViz / videos)
        # shorter lookahead off the raceline: pure pursuit cuts corners by ~Ld^2*kappa/8
        Ld = self.pp.lookahead(obs["v"]) * ld_scale
        steer, _ = self.pp.steer_to(obs, path_xy, 0, max(Ld, 0.6))
        v = min(v, car.max_speed)
        return steer, self.aeb(obs, v)
