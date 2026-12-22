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
    def add_car(self, s: float = 0.0, d: float = 0.0, params: CarParams = CarParams()) -> Car:
        x, y, yaw = self.track.pose_at(s, d)
        c = Car(x, y, yaw, params)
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
                    angle_min=self.angle_min, angle_inc=self.angle_inc)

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
        car.v = max(0.0, car.v + a * dt)
        yaw_rate = car.v * np.tan(car.steer) / p.wheelbase
        a_lat_max = sp.mu * 9.81
        if abs(yaw_rate * car.v) > a_lat_max:      # friction circle: understeer
            yaw_rate = np.sign(yaw_rate) * a_lat_max / max(car.v, 1e-3)
            car.v *= 0.995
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
