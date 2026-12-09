"""Small, fast 2D multi-car simulator (no ROS, no GPU) for testing and ML data.

It is NOT a replacement for Gazebo: it exists so you can run thousands of laps per hour
to tune controllers, collect training data and run CI checks. Gazebo is then the
"does it work with real physics and sensors" check.

Vehicle: kinematic single-track (rear-axle reference) with steering-rate, accel/brake
limits, first-order speed lag, and a friction-circle limit (too much lateral accel ->
the car understeers / yaw rate is capped), which is what hurts real F1TENTH cars.
LiDAR: 1080 beams / 270 deg / 10 m, sphere-traced on the map distance field, sees
other cars (modelled as 3 circles each), gaussian noise.
"""
from __future__ import annotations

from dataclasses import dataclass

import numpy as np
from scipy.ndimage import distance_transform_edt

from .controllers import CarParams
from .track import Track

try:                                    # optional: ~15x faster LiDAR ray casting
    from numba import njit
except Exception:                       # pragma: no cover - numpy fallback below
    njit = None


def _trace_py(dist, res, ox, oy, lx, ly, cs, sn, circ, max_range, t):
    """Sphere tracing on the wall distance field + circles (python body, numba-compiled if possible)."""
    H, W = dist.shape
    for b in range(cs.shape[0]):
        tb = 0.02
        for _ in range(60):
            px = lx + cs[b] * tb
            py = ly + sn[b] * tb
            ix = int((px - ox) / res)
            iy = int((py - oy) / res)
            if px < ox or py < oy or ix >= W or iy >= H:
                d = 0.0
            else:
                d = dist[iy, ix]
            for c in range(circ.shape[0]):
                dc = ((px - circ[c, 0]) ** 2 + (py - circ[c, 1]) ** 2) ** 0.5 - circ[c, 2]
                if dc < d:
                    d = dc
            if d < 0.02 or tb > max_range:
                break
            tb += d if d > 0.01 else 0.01
        t[b] = tb if tb < max_range else max_range


_trace = njit(cache=True)(_trace_py) if njit is not None else None


@dataclass
class Stress:
    """Everything that is worse on the real car than in a clean simulation (applied to the ego car).

    The defaults are the clean sim. tools/evaluate.py --suite stress runs a named set of these.
    """
    name: str = "nominal"
    lidar_noise: float = 0.01       # m, gaussian per beam (UST-10LX spec: +-40 mm)
    beam_dropout: float = 0.0       # fraction of beams with no return (inf) each scan
    sector_dropout: float = 0.0     # chance per second that a 15-45 deg sector goes blind for 0.1-0.5 s
    scan_drop: float = 0.0          # fraction of scans lost completely (driver holds the last command)
    sense_delay: float = 0.0        # s, age of scan + pose when the controller sees them
    act_delay: float = 0.0          # s, command -> servo / motor
    mu: float | None = None         # tyre grip of the floor (None = SimParams.mu, the value we planned for)
    pose_noise: float = 0.0         # m, localisation jitter (gaussian per step)
    yaw_noise: float = 0.0          # rad
    pose_drift: float = 0.0         # m, slowly wandering localisation bias (particle filter drift)
    v_noise: float = 0.0            # fraction, odometry speed error (wheel slip / wrong ERPM gain)
    steer_bias: float = 0.0         # rad, servo trim error
    start_d: float = 0.0            # m, start position off the centre line
    start_yaw: float = 0.0          # rad, start heading error


@dataclass
class SimParams:
    dt: float = 0.01
    mu: float = 0.9
    a_max: float = 7.0
    b_max: float = 8.0
    steer_rate: float = 3.2         # rad/s
    speed_tau: float = 0.08         # s, motor / ESC lag
    lidar_beams: int = 1080
    lidar_fov: float = np.radians(270)
    lidar_range: float = 10.0
    lidar_noise: float = 0.01
    lidar_hz: float = 40.0


class Car:
    def __init__(self, x, y, yaw, params: CarParams = CarParams()):
        self.p = params
        self.x, self.y, self.yaw = float(x), float(y), float(yaw)
        self.v = 0.0
        self.steer = 0.0
        self.yaw_rate = 0.0
        self.crashed = False

    def circles(self):
        """Centres of 3 collision circles along the body (radius = half width + 2 cm)."""
        offs = np.array([-0.06, self.p.wheelbase / 2, self.p.wheelbase + 0.08])
        return np.column_stack([self.x + offs * np.cos(self.yaw), self.y + offs * np.sin(self.yaw)])

    @property
    def radius(self):
        return self.p.width / 2 + 0.02


class Sim2D:
    def __init__(self, track: Track, sp: SimParams = SimParams(), resolution: float = 0.05, seed: int = 0):
        self.track, self.sp = track, sp
        self.rng = np.random.default_rng(seed)
        img, origin = track.occupancy(resolution)
        self.res, self.origin = resolution, np.array(origin)
        occ = img[::-1] < 128           # flip so row 0 = y0
        self.H, self.W = occ.shape
        self.dist = distance_transform_edt(~occ) * resolution   # metres to nearest wall
        self.cars: list[Car] = []
        self.static_obstacles = np.zeros((0, 3))   # x, y, radius
        self.t = 0.0
        ang = np.linspace(-sp.lidar_fov / 2, sp.lidar_fov / 2, sp.lidar_beams)
        self.angles = ang
        self.angle_min, self.angle_inc = float(ang[0]), float(ang[1] - ang[0])

    # ------------------------------------------------------------ world
    def add_car(self, s: float = 0.0, d: float = 0.0, params: CarParams = CarParams(), dyaw: float = 0.0) -> Car:
        x, y, yaw = self.track.pose_at(s, d)
        c = Car(x, y, yaw + dyaw, params)
        self.cars.append(c)
        return c

    def add_obstacle(self, s: float, d: float, radius: float = 0.2):
        x, y, _ = self.track.pose_at(s, d)
        self.static_obstacles = np.vstack([self.static_obstacles, [x, y, radius]])

    def wall_dist(self, pts):
        ij = ((pts - self.origin) / self.res).astype(int)
        ix = np.clip(ij[:, 0], 0, self.W - 1)
        iy = np.clip(ij[:, 1], 0, self.H - 1)
        out = self.dist[iy, ix]
        outside = (ij[:, 0] < 0) | (ij[:, 0] >= self.W) | (ij[:, 1] < 0) | (ij[:, 1] >= self.H)
        out[outside] = 0.0
        return out

    # ------------------------------------------------------------ sensors
    def scan(self, car: Car) -> np.ndarray:
        sp = self.sp
        lx = car.x + car.p.lidar_x * np.cos(car.yaw)
        ly = car.y + car.p.lidar_x * np.sin(car.yaw)
        th = car.yaw + self.angles
        dirs = np.column_stack([np.cos(th), np.sin(th)])
        circ = [(o[:2], o[2]) for o in self.static_obstacles]
        for other in self.cars:
            if other is not car:
                for c in other.circles():
                    circ.append((c, other.radius))
        if _trace is not None:
            ca = np.array([[c[0], c[1], r] for c, r in circ], float).reshape(-1, 3)
            t = np.empty(len(th))
            _trace(self.dist, self.res, self.origin[0], self.origin[1], lx, ly,
                   np.ascontiguousarray(dirs[:, 0]), np.ascontiguousarray(dirs[:, 1]), ca, sp.lidar_range, t)
            return t + self.rng.normal(0, sp.lidar_noise, len(t))
        t = np.full(len(th), 0.02)
        done = np.zeros(len(th), bool)
        origin = np.array([lx, ly])
        for _ in range(60):
            pts = origin + dirs * t[:, None]
            d = self.wall_dist(pts)
            for c, r in circ:
                d = np.minimum(d, np.linalg.norm(pts - c, axis=1) - r)
            hit = d < 0.02
            done |= hit | (t > sp.lidar_range)
            t = np.where(done, t, t + np.maximum(d, 0.01))
            if done.all():
                break
        t = np.minimum(t, sp.lidar_range)
        return t + self.rng.normal(0, sp.lidar_noise, len(t))

    def obs(self, car: Car):
        return dict(t=self.t, x=car.x, y=car.y, yaw=car.yaw, v=car.v, steer=car.steer, ranges=self.scan(car),
                    yaw_rate=car.yaw_rate, angle_min=self.angle_min, angle_inc=self.angle_inc)

    # ------------------------------------------------------------ dynamics
    def apply(self, car: Car, steer_cmd: float, speed_cmd: float, dt: float):
        sp, p = self.sp, car.p
        if car.crashed:
            car.v = 0.0
            return
        steer_cmd = np.clip(steer_cmd, -p.max_steer, p.max_steer)
        car.steer += np.clip(steer_cmd - car.steer, -sp.steer_rate * dt, sp.steer_rate * dt)
        a = (speed_cmd - car.v) / sp.speed_tau
        a = np.clip(a, -sp.b_max, sp.a_max)
        car.v = max(-1.5 if speed_cmd < 0 else 0.0, car.v + a * dt)      # reverse only when asked for
        yaw_rate = car.v * np.tan(car.steer) / p.wheelbase
        a_lat_max = sp.mu * 9.81
        if abs(yaw_rate * car.v) > a_lat_max:      # friction circle: understeer
            yaw_rate = np.sign(yaw_rate) * a_lat_max / max(car.v, 1e-3)
            car.v *= 0.995
        car.yaw_rate = float(yaw_rate)
        car.x += car.v * np.cos(car.yaw) * dt
        car.y += car.v * np.sin(car.yaw) * dt
        car.yaw = (car.yaw + yaw_rate * dt + np.pi) % (2 * np.pi) - np.pi

    def collisions(self):
        for car in self.cars:
            cc = car.circles()
            if np.any(self.wall_dist(cc) < car.radius):
                car.crashed = True
            for o in self.static_obstacles:
                if np.any(np.linalg.norm(cc - o[:2], axis=1) < car.radius + o[2]):
                    car.crashed = True
        for i, a in enumerate(self.cars):
            for b in self.cars[i + 1:]:
                d = np.linalg.norm(a.circles()[:, None] - b.circles()[None], axis=2)
                if np.any(d < a.radius + b.radius):
                    a.crashed = b.crashed = True

    def step(self, commands, control_dt: float = 0.02):
        """commands: list of (steer, speed) per car, held for control_dt (50 Hz control loop)."""
        n = max(1, int(round(control_dt / self.sp.dt)))
        for _ in range(n):
            for car, (st, sp) in zip(self.cars, commands):
                self.apply(car, st, sp, self.sp.dt)
            self.collisions()
            self.t += self.sp.dt


class EgoIO:
    """The imperfect wiring between the world and the ego controller: sensor noise, LiDAR
    dropouts, lost scans, localisation error, sensing and actuation latency, servo trim.

        io = EgoIO(sim, car, stress)
        steer, speed = io.control(lambda obs: ctrl.step(obs))   # what actually reaches the car
    """

    def __init__(self, sim: Sim2D, car: Car, stress: Stress = Stress(), seed: int = 0, control_dt: float = 0.02):
        self.sim, self.car, self.st = sim, car, stress
        self.rng = np.random.default_rng(1000 + seed)
        self.n_sense = int(round(stress.sense_delay / control_dt))
        self.n_act = int(round(stress.act_delay / control_dt))
        self.obs_q: list = []
        self.cmd_q: list = []
        self.last_cmd = (0.0, 0.0)
        self.drift = np.zeros(2)
        self.blind = None               # (i0, i1, t_end)
        self.dt = control_dt
        self.v_gain = 1.0 + stress.v_noise * self.rng.choice([-1.0, 1.0]) if stress.v_noise else 1.0
        self.last_obs = None            # the observation the controller saw this step (None = lost scan)

    def _sense(self):
        st, rng = self.st, self.rng
        o = self.sim.obs(self.car)
        r = o["ranges"]
        if st.lidar_noise != self.sim.sp.lidar_noise:
            r = r + rng.normal(0, np.sqrt(max(st.lidar_noise ** 2 - self.sim.sp.lidar_noise ** 2, 0.0)), len(r))
        if st.beam_dropout > 0:
            r = np.where(rng.random(len(r)) < st.beam_dropout, np.inf, r)
        if st.sector_dropout > 0:
            if self.blind is None and rng.random() < st.sector_dropout * self.dt:
                w = int(rng.uniform(15, 45) / 270 * len(r))
                i0 = int(rng.integers(0, len(r) - w))
                self.blind = (i0, i0 + w, o["t"] + rng.uniform(0.1, 0.5))
            if self.blind is not None:
                r = r.copy()
                r[self.blind[0]:self.blind[1]] = np.inf
                if o["t"] > self.blind[2]:
                    self.blind = None
        o["ranges"] = r
        if st.pose_drift > 0:           # Ornstein-Uhlenbeck bias, ~2 s time constant
            self.drift += -self.drift * self.dt / 2.0 + rng.normal(0, st.pose_drift * np.sqrt(self.dt), 2)
            o["x"] += self.drift[0]
            o["y"] += self.drift[1]
        if st.pose_noise > 0:
            o["x"] += rng.normal(0, st.pose_noise)
            o["y"] += rng.normal(0, st.pose_noise)
        if st.yaw_noise > 0:
            o["yaw"] += rng.normal(0, st.yaw_noise)
        o["v"] *= self.v_gain
        o["steer"] = self.last_cmd[0]       # a real car has no steering feedback: the driver only knows its last command
        if st.yaw_noise > 0:
            o["yaw_rate"] += rng.normal(0, 0.02)
        return o

    def control(self, policy):
        st = self.st
        self.obs_q.append(self._sense())
        if len(self.obs_q) > self.n_sense + 1:
            self.obs_q.pop(0)
        lost = st.scan_drop > 0 and self.rng.random() < st.scan_drop
        if lost or len(self.obs_q) <= self.n_sense:
            cmd, self.last_obs = self.last_cmd, None     # no scan callback: the last command stays on the wire
        else:
            self.last_obs = self.obs_q[0]
            cmd = policy(self.last_obs)
            self.last_cmd = cmd
        self.cmd_q.append(cmd)
        if len(self.cmd_q) > self.n_act + 1:
            self.cmd_q.pop(0)
        out = self.cmd_q[0] if len(self.cmd_q) > self.n_act else (0.0, 0.0)
        return out[0] + st.steer_bias, out[1] / self.v_gain     # the motor controller closes its loop on the (wrong) odometry
