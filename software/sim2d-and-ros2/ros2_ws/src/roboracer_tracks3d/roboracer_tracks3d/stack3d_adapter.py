"""Runs the 3D race stack (software/sim3d, rr3d.stack.Stack3D) on Gazebo odometry. No ROS imports.

Gazebo gives ground-truth pose; the stack still gets a camera-style elevation patch built from the
track's elevation map (what a depth camera + elevation mapping would give), and other cars as
detections when they are inside the front camera's field of view. Commands come back as
(steering angle rad, speed m/s); `to_twist` turns them into what the Gazebo AckermannSteering
plugin wants (linear.x, angular.z).
"""
from __future__ import annotations

import math
import os
import pickle
import sys


def find_sim3d(path: str = "") -> str:
    cands = [path, os.environ.get("RR_SIM3D_PATH", ""),
             os.path.expanduser("~/IEEE_RoboRacer_Seoul_ICRA/software/sim3d"),
             os.path.expanduser("~/roboracer/IEEE_RoboRacer_Seoul_ICRA/software/sim3d"),
             os.path.expanduser("~/roboracer/roboracer-sim3d")]
    for c in cands:
        if c and os.path.isfile(os.path.join(c, "rr3d", "stack.py")):
            return os.path.abspath(c)
    raise FileNotFoundError("software/sim3d not found: pass sim3d_path:=<repo>/software/sim3d or export RR_SIM3D_PATH")


class Stack3DAdapter:
    def __init__(self, track: str = "rr3d_gp", sim3d_path: str = "", pace: float = 1.0, overtake: bool = True,
                 cache_dir: str = os.path.expanduser("~/.cache/roboracer_tracks3d")):
        root = find_sim3d(sim3d_path)
        if root not in sys.path:
            sys.path.insert(0, root)
        import numpy as np
        from rr3d.tracks import load
        from rr3d.plan import build_plan
        from rr3d.sim import CarParams, elevation_patch, GX0, GDX, NX, GY0, GDY, NY
        from rr3d.stack import Stack3D, StackConfig
        self.np = np
        self.ter = load(track)
        self.car = CarParams()
        os.makedirs(cache_dir, exist_ok=True)
        key = os.path.join(cache_dir, f"{track}_plan_v1.pkl")
        if os.path.exists(key):
            with open(key, "rb") as f:
                plan = pickle.load(f)
        else:
            plan = build_plan(self.ter, self.car)          # ~30 s once, then cached
            with open(key, "wb") as f:
                pickle.dump(plan, f)
        if pace != 1.0:
            import copy
            plan = copy.copy(plan)
            plan.v = np.where(plan.fixed, plan.v, plan.v * pace) if plan.fixed is not None else plan.v * pace
        self.plan = plan
        self.stack = Stack3D(self.ter, self.car, StackConfig(overtake=overtake), plan=plan)
        self._patch = (elevation_patch, GX0, GDX, NX, GY0, GDY, NY)
        self.steer = 0.0
        self.last_v = 0.0
        self.last_t = None

    def step(self, t, x, y, z, yaw, pitch, roll, vx, vy, yaw_rate, others=()):
        """others: [(x, y, yaw, v), ...] of the other cars (ground truth; filtered by camera FOV here)."""
        np = self.np
        p = self.car
        ax = 0.0 if self.last_t is None else (vx - self.last_v) / max(t - self.last_t, 1e-3)
        self.last_t, self.last_v = t, vx
        dets = []
        for (ox, oy, oyaw, ov) in others:
            rx, ry = ox - x, oy - y
            dist = math.hypot(rx, ry)
            bearing = (math.atan2(ry, rx) - yaw + math.pi) % (2 * math.pi) - math.pi
            if dist < p.sense_range and abs(bearing) < p.fov / 2:
                dets.append((ox, oy, oyaw, ov))
        ter = self.ter
        # elevation is referenced to the ground under the middle of the wheelbase (as the 3D sim and an
        # elevation-mapping node do), not to the odometry frame height
        zg = float(ter.height(x + 0.5 * p.wheelbase * math.cos(yaw), y + 0.5 * p.wheelbase * math.sin(yaw))[0])
        air = (z - float(ter.height(x, y)[0])) > 0.06            # rear axle well above the ground: airborne
        obs = dict(t=t, x=x, y=y, yaw=yaw, z=zg, v=vx, vy=vy, yaw_rate=yaw_rate, pitch=pitch, roll=roll, air=bool(air),
                   nf=9.81 * math.cos(pitch) * math.cos(roll), steer=self.steer, ax=ax, dets=np.array(dets, float).reshape(-1, 4))
        ep, GX0, GDX, NX, GY0, GDY, NY = self._patch
        oh, od, ov = (np.empty((NX, NY), np.float32) for _ in range(3))
        oth = np.array([[d[0] + 0.5 * p.wheelbase * math.cos(d[2]), d[1] + 0.5 * p.wheelbase * math.sin(d[2])] for d in dets],
                       float).reshape(-1, 2)
        ep(ter.maps, ter.x0, ter.y0, ter.res, x, y, yaw, zg, p.cam_x, p.cam_h, p.fov, p.sense_range,
           GX0, GDX, NX, GY0, GDY, NY, oth, 0.28, 0.18, oh, od, ov)
        obs["patch_h"], obs["patch_d"], obs["patch_v"] = oh, od, ov
        steer, speed = self.stack.step(obs)
        self.steer = float(steer)
        return float(steer), float(speed)

    def to_twist(self, steer, speed):
        v = speed if abs(speed) > 1e-3 else 1e-3
        return speed, v * math.tan(steer) / self.car.wheelbase


def quat_to_rpy(qx, qy, qz, qw):
    roll = math.atan2(2 * (qw * qx + qy * qz), 1 - 2 * (qx * qx + qy * qy))
    pitch = math.asin(max(-1.0, min(1.0, 2 * (qw * qy - qz * qx))))
    yaw = math.atan2(2 * (qw * qz + qx * qy), 1 - 2 * (qy * qy + qz * qz))
    return roll, pitch, yaw
