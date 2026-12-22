"""Stack3D: the terrain-aware race driver (classical, model-based).

    obs = Sim3D.obs() / EgoIO  ->  steer, speed = stack.step(obs)

  plan (rr3d.plan)   : terrain-aware raceline + 3D speed profile + safe corridor
  localisation       : visual-inertial pose, corrected by matching the camera's elevation / track
                       patch against the map (ramps and track edges are the landmarks)
  tracking           : pure pursuit on the planned path + lateral offset; in the air: wheels
                       straight along the flight direction, no throttle change
  opponents          : detections -> track coordinates -> constant-speed prediction; a lateral
                       offset is chosen that stays inside the safe corridor and clear of every
                       predicted car; if none exists, follow at a safe gap; emergency brake on top
  unknown obstacles  : anything in the camera patch that stands > 10 cm above the map
  grip               : speed scale adapts when the car turns less than commanded (low grip)
"""
from __future__ import annotations

from dataclasses import dataclass

import numpy as np

from .plan import Plan, PlanConfig, build_plan
from .sim import CarParams, GX0, GDX, NX, GY0, GDY, NY
from .terrain import Terrain
from .track import Track


def wrap(a):
    return (a + np.pi) % (2 * np.pi) - np.pi


import os as _os
_LD0 = float(_os.environ.get('RR_LD0', 0.45)); _LD1 = float(_os.environ.get('RR_LD1', 0.22))
_KD = float(_os.environ.get('RR_KD', 0.45)); _KB = float(_os.environ.get('RR_KB', 0.0))


@dataclass
class StackConfig:
    speed_scale: float = 1.0
    overtake: bool = True
    refine_pose: bool = True
    adapt_grip: bool = True
    check_patch: bool = True
    latency: float = 0.03           # s, assumed sensing + actuation delay
    horizon: float = 3.0            # s, opponent prediction
    follow_gap: float = 0.55        # m bumper to bumper when stuck behind (plus 0.25 s of travel)
    offset_pace: float = 0.92       # speed factor while off the planned line


class Stack3D:
    def __init__(self, ter_map: Terrain, car: CarParams = CarParams(), cfg: StackConfig = StackConfig(),
                 plan: Plan | None = None, plan_cfg: PlanConfig = PlanConfig()):
        self.map, self.car, self.cfg = ter_map, car, cfg
        self.plan = plan or build_plan(ter_map, car, plan_cfg)
        p = self.plan
        self.rl = Track(p.xy, np.zeros(len(p.xy)), np.zeros(len(p.xy)))
        self.n = len(p.xy)
        self.ds = float(self.rl.seg_len.mean())
        self.hint = None
        self.d_target = 0.0
        self.d_cmd = 0.0
        self.grip = 1.0
        self.pose_fix = np.zeros(2)
        self.slow_until = -1.0
        self.last = (0.0, 0.0)
        self.mode = "race"
        self.side_hold = 0.0
        self.t_prev = None
        # offsets tried when passing, scaled with the car
        w = car.width
        self.cands = np.array([0.0, 0.5, -0.5, 1.0, -1.0, 1.5, -1.5, 2.0, -2.0, 2.6, -2.6, 3.2, -3.2]) * w
        ii = (np.arange(NX) * GDX + GX0)[:, None] * np.ones((1, NY))
        jj = np.ones((NX, 1)) * (np.arange(NY) * GDY + GY0)[None, :]
        self.px, self.py = ii.ravel(), jj.ravel()

    # ------------------------------------------------------------------ localisation
    def _refine(self, obs, x, y, yaw):
        """Shift the pose by up to +-0.25 m so the camera patch fits the map (height + track mask)."""
        vis = obs["patch_v"].ravel() > 0.5
        if vis.sum() < 60:
            return
        c, s = np.cos(yaw), np.sin(yaw)
        lx, ly = self.px[vis], self.py[vis]
        ph = obs["patch_h"].ravel()[vis]
        pd = obs["patch_d"].ravel()[vis]
        wx0 = x + lx * c - ly * s
        wy0 = y + lx * s + ly * c
        dets = obs.get("dets", np.zeros((0, 4)))
        if len(dets):                                # other cars are not part of the map: leave their cells out
            dd = np.min(np.hypot(wx0[:, None] - dets[None, :, 0], wy0[:, None] - dets[None, :, 1]), axis=1)
            keep = dd > 0.7 * self.car.length + 0.3
            if keep.sum() < 60:
                return
            wx0, wy0, ph, pd = wx0[keep], wy0[keep], ph[keep], pd[keep]
        best, arg = None, (0.0, 0.0)
        z0 = float(self.map.height(x + 0.5 * self.car.wheelbase * np.cos(yaw), y + 0.5 * self.car.wheelbase * np.sin(yaw))[0])
        for dx in (-0.12, -0.06, 0.0, 0.06, 0.12):
            for dy in (-0.12, -0.06, 0.0, 0.06, 0.12):
                m = self.map.sample(wx0 + dx, wy0 + dy)
                eh = np.abs((m[0] - z0) - ph)
                eh = np.minimum(eh, 0.15)            # other cars / unknown objects must not drag the fit
                ed = np.abs((m[7] > 0).astype(np.float32) - pd)
                cost = float(eh.mean() + 0.08 * ed.mean()) + 0.004 * (abs(dx) + abs(dy))
                if best is None or cost < best:
                    best, arg = cost, (dx, dy)
        self.pose_fix += 0.25 * np.array(arg)
        self.pose_fix = np.clip(self.pose_fix, -0.6, 0.6)
        self.fit = best

    # ------------------------------------------------------------------ main
    def step(self, obs):
        p, car, cfg = self.plan, self.car, self.cfg
        t = obs["t"]
        dt = 0.02 if self.t_prev is None else max(t - self.t_prev, 1e-3)
        self.t_prev = t
        x, y, yaw, v = obs["x"] + self.pose_fix[0], obs["y"] + self.pose_fix[1], obs["yaw"], max(obs["v"], 0.0)
        have_cam = "patch_v" in obs and obs.get("camera_ok", True)
        if cfg.refine_pose and have_cam and not obs["air"]:
            self._refine(obs, x, y, yaw)
            x, y = obs["x"] + self.pose_fix[0], obs["y"] + self.pose_fix[1]
        x_cam, y_cam, yaw_cam = x, y, yaw           # pose at which the camera frame was taken
        # latency compensation: act for where the car will be
        x += v * np.cos(yaw) * cfg.latency
        y += v * np.sin(yaw) * cfg.latency
        yaw += obs["yaw_rate"] * cfg.latency
        s, d, idx = self.rl.project([x, y], self.hint, window=80)
        if self.hint is None or abs(d) > 3.0:
            s, d, idx = self.rl.project([x, y])
        self.hint = idx
        if obs["air"]:                              # flying: nothing the tyres can do; land straight
            head = self.rl.heading[(idx + int(0.6 / self.ds)) % self.n]
            self.last = (float(np.clip(wrap(head - yaw), -0.2, 0.2)), self.last[1])
            return self.last
        # ---- grip adaptation (understeer detection)
        if cfg.adapt_grip and v > 1.5:               # front tyres sliding = less grip than the map promised
            a_f = obs["steer"] - np.arctan2(obs.get("vy", 0.0) + 0.5 * car.wheelbase * obs["yaw_rate"], v)
            if abs(a_f) > 0.26 and abs(obs["steer"]) < 0.95 * car.max_steer:
                self.grip = max(0.6, self.grip - 0.30 * dt)
            else:
                self.grip = min(1.0, self.grip + 0.03 * dt)
        scale = cfg.speed_scale * self.grip
        # ---- opponents and obstacles in path coordinates
        dets = obs.get("dets", np.zeros((0, 4)))
        self.d_now = d
        objs = self._track_objects(dets, s, t, obs.get("camera_ok", True))
        if cfg.check_patch and have_cam:
            objs += self._patch_obstacles(obs, x_cam, y_cam, yaw_cam, s, dets)
        d_goal, v_cap, brake = self._choose_offset(s, d, idx, v, objs, scale)
        # shrink the offset BEFORE the corridor narrows, smoothly (max lateral speed ~1 m/s, slower at speed)
        win = (idx + np.arange(0, int((0.8 + 1.0 * v) / self.ds) + 1, 2)) % self.n
        lo_w, hi_w = min(float(p.d_lo[win].max()), 0.0), max(float(p.d_hi[win].min()), 0.0)
        d_goal = float(np.clip(d_goal, lo_w, hi_w))
        kap = float(np.max(np.abs(p.kappa[win[: max(len(win) // 2, 1)]])))
        corner = min(1.0, kap / 0.30)                # in a corner the tyres are busy: move sideways slowly
        rate = min(0.9, 0.35 + 1.6 / max(v, 1.0)) * (1.0 - 0.7 * corner) * dt
        d_before = self.d_cmd
        self.d_cmd += float(np.clip(d_goal - self.d_cmd, -rate, rate))
        moving = abs(self.d_cmd - d_before) > 1e-4 or abs(self.d_cmd) > 0.05
        late = self.d_cmd > hi_w + 0.05 or self.d_cmd < lo_w - 0.05     # still out wide where the room is about to end
        # ---- pure pursuit on the offset path
        Ld = float(np.clip(_LD0 + _LD1 * v, 0.6, 3.0)) * (car.wheelbase / 0.325) ** 0.5
        j = (idx + int(round(Ld / self.ds))) % self.n
        nrm = self.rl.normal[j]
        tx, ty = p.xy[j, 0] + nrm[0] * self.d_cmd, p.xy[j, 1] + nrm[1] * self.d_cmd
        beta = float(np.arctan2(obs.get("vy", 0.0), max(v, 1.0))) if v > 1.5 else 0.0   # the car slides a little: aim with the course, not the nose
        alpha = wrap(np.arctan2(ty - y, tx - x) - yaw - _KB * beta)
        dist = max(np.hypot(tx - x, ty - y), 0.3)
        steer = float(np.arctan(2 * car.wheelbase * np.sin(alpha) / dist))
        steer -= float(np.clip(_KD * (d - self.d_cmd), -0.10, 0.10))    # cross-track correction
        # ---- speed
        ja = (idx + int(round(v * 0.10 / self.ds))) % self.n
        jump_zone = bool(p.fixed[ja] or p.fixed[idx])
        if jump_zone:                                # take-off speed is not negotiable: too slow is as bad as too fast
            v_ref = float(p.v[ja])
        else:
            v_ref = float(p.v[ja]) * scale
            if t < self.slow_until:
                v_ref *= 0.75
            if late:
                v_ref = min(v_ref, max(0.7 * v, 1.5))
            if float(self.map.sample(x + 0.5 * car.wheelbase * np.cos(yaw), y + 0.5 * car.wheelbase * np.sin(yaw))[7][0]) < 0.0:   # off the course surface: get back on before going faster
                v_ref = min(v_ref, max(0.6 * v, 1.5))
            if moving:                               # changing line: keep grip in hand for it
                v_ref *= 0.90 - 0.20 * corner
        speed = min(v_ref, v_cap) if not jump_zone or v_cap < 0.5 * v_ref else v_ref
        if brake and not (jump_zone and v > 0.7 * v_ref):
            speed = 0.0
        if not brake:                                # never ask the tyres for more than the grip left over from cornering
            mu_here = float(self.map.sample(x, y)[6][0]) * 0.85 * self.grip
            cap = mu_here * max(obs.get("nf", 9.81), 2.0)
            ay = abs(v * obs["yaw_rate"])
            a_room = float(np.sqrt(max(cap * cap - ay * ay, 0.0))) * 0.9 + 0.5
            speed = float(np.clip(speed, v - a_room * car.speed_tau, v + a_room * car.speed_tau))
        if speed > 0.3:                              # slope feed-forward: the speed loop alone sags on climbs
            speed += car.speed_tau * (9.81 * np.sin(obs["pitch"]) + 0.3)
        self.last = (float(np.clip(steer, -car.max_steer, car.max_steer)), float(max(speed, 0.0)))
        return self.last

    # ------------------------------------------------------------------ opponent tracking
    def _track_objects(self, dets, s, t, camera_ok):
        """Detections -> smoothed tracks in path coordinates. A car that leaves the camera's field of view
        while we are alongside it is remembered (moved on at its last speed) until we are clearly past."""
        L = self.rl.length
        car = self.car
        if not hasattr(self, "tracks"):
            self.tracks = []                         # [s_abs, d, v, t_seen, t_update]
        for tr in self.tracks:                       # predict; an unseen car is assumed to slow where the course slows
            vp = tr[2]
            if t - tr[3] > 0.08 and len(tr) > 5:
                vp = min(tr[2], tr[5] * float(self.plan.v[int(tr[0] / self.ds) % self.n]))
            tr[0] = (tr[0] + vp * (t - tr[4])) % L
            tr[4] = t
        for q in dets:
            so, do, io = self.rl.project(q[:2] + self.pose_fix)
            so = (so + 0.5 * car.wheelbase) % L      # centre of the other car
            vo = max(q[3] * np.cos(wrap(q[2] - self.rl.heading[io])), 0.0) if q[3] > 0.2 else 0.0
            best, bd = None, 1.2
            for tr in self.tracks:
                dsd = abs((so - tr[0] + L / 2) % L - L / 2)
                if dsd < bd and abs(do - tr[1]) < 0.7:
                    best, bd = tr, dsd
            if best is None:
                self.tracks.append([so, do, vo, t, t, min(vo / max(float(self.plan.v[io]), 0.5), 1.0)])
            else:
                dso = (so - best[0] + L / 2) % L - L / 2
                best[0] = (best[0] + 0.5 * dso) % L
                best[1] += 0.35 * (do - best[1])
                best[2] += 0.35 * (vo - best[2])
                best[3] = t
                best[5] += 0.2 * (min(vo / max(float(self.plan.v[io]), 0.5), 1.0) - best[5])
        out, keep = [], []
        for tr in self.tracks:
            rel = (tr[0] - s + L / 2) % L - L / 2
            age = t - tr[3]
            # a car we cannot see right now (beside us, just behind, or diagonally ahead outside the camera's
            # field of view) is remembered and moved on at its last speed; it is only forgotten when the
            # camera looks at where it should be and finds nothing, or after 4 s
            lat = tr[1] - getattr(self, "d_now", 0.0)
            visible = car.fov > 6.0 or (rel > 1.0 and abs(np.arctan2(lat, rel)) < 0.5 * car.fov - 0.40)
            nearby = -car.length - 1.8 < rel < 3.5
            if age < 0.5 or (nearby and not visible and age < 4.0):
                keep.append(tr)
                out.append((rel, tr[1], tr[2]))
        self.tracks = keep
        return out

    # ------------------------------------------------------------------ perception check
    def _patch_obstacles(self, obs, x, y, yaw, s, dets):
        vis = obs["patch_v"].ravel() > 0.5
        if vis.sum() < 30:
            return []
        c, sn = np.cos(yaw), np.sin(yaw)
        lx, ly = self.px[vis], self.py[vis]
        wx = x + lx * c - ly * sn
        wy = y + lx * sn + ly * c
        m = self.map.sample(wx, wy)
        z0 = float(self.map.height(x + 0.5 * self.car.wheelbase * np.cos(yaw), y + 0.5 * self.car.wheelbase * np.sin(yaw))[0])
        err = obs["patch_h"].ravel()[vis] - (m[0] - z0)
        near = lx < 4.0
        if np.sum(near) > 20 and float(np.median(np.abs(err[near]))) > 0.05:
            self.slow_until = obs["t"] + 0.5         # the ground ahead is not what the map says
        tall = (err > 0.10) & near & (m[7] > 0.05)
        out = []
        if np.sum(tall) >= 2:
            pts = np.column_stack([wx[tall], wy[tall]])
            if len(dets):                            # already known as cars
                dd = np.linalg.norm(pts[:, None] - dets[None, :, :2], axis=2).min(axis=1)
                pts = pts[dd > 0.6]
            for q in pts[:: max(1, len(pts) // 6)]:
                so, do, _ = self.rl.project(q)
                dso = (so - s + self.rl.length / 2) % self.rl.length - self.rl.length / 2
                out.append((dso, do, 0.0))
        return out

    # ------------------------------------------------------------------ overtaking planner
    def _choose_offset(self, s, d, idx, v, objs, scale):
        p, car, cfg = self.plan, self.car, self.cfg
        Lc, Wc = car.length, car.width
        ahead = [o for o in objs if -Lc - 1.8 < o[0] < 3.0 + 2.5 * v]
        if not ahead:
            self.mode = "race"
            return 0.0, 1e9, False
        T = cfg.horizon
        ts = np.linspace(0.0, T, 16)
        # ego progress along the plan at plan speed (from now)
        steps = np.minimum((np.cumsum(np.r_[0.0, np.diff(ts) * 1.0])), T)
        se = np.zeros(len(ts))
        vv = v
        for k in range(1, len(ts)):
            j = (idx + int(se[k - 1] / self.ds)) % self.n
            vt = float(p.v[j]) * scale * cfg.offset_pace
            vv = min(vt, vv + car.a_max * 0.7 * (ts[k] - ts[k - 1])) if vt > vv else max(vt, vv - car.b_max * 0.7 * (ts[k] - ts[k - 1]))
            se[k] = se[k - 1] + vv * (ts[k] - ts[k - 1])
        jj = (idx + (se / self.ds).astype(int)) % self.n
        lo, hi = p.d_lo[jj], p.d_hi[jj]
        blend = np.clip(se / max(1.0 + 0.7 * v, 1.5), 0.0, 1.0)
        # opponents keep their pace relative to the plan: they slow for the same ramps and corners we do
        preds = []
        for (dso, do, vo) in ahead:
            j0 = (idx + int(dso / self.ds)) % self.n
            ratio = float(np.clip(vo / max(p.v[j0], 0.5), 0.0, 1.3))
            so_t = np.zeros(len(ts))
            so_t[0] = dso
            for k in range(1, len(ts)):
                jk = (idx + int(so_t[k - 1] / self.ds)) % self.n
                so_t[k] = so_t[k - 1] + min(vo, ratio * float(p.v[jk])) * (ts[k] - ts[k - 1]) if vo > 0.3 else so_t[k - 1]
            preds.append(so_t)
        best, best_cost = None, 1e18
        safe_w = Wc + 0.30
        # cars we are alongside right now, or just in front of: do not move over on them until well clear
        beside = [o for o in ahead if -Lc - 0.7 - 0.6 * max(o[2] - v, 0.0) < o[0] < Lc + 0.5]
        # the offset is only needed until we are clear in front of every car ahead; after that we rejoin the line
        need = np.zeros(len(ts), bool)
        for so_t in preds:
            need |= se < so_t + Lc + 0.9
        if not need.any():
            need[:2] = True
        last = int(np.max(np.where(need)[0]))
        need[: last + 1] = True
        for dc in self.cands:
            de = d + (dc - d) * blend
            chk = need & (blend >= 1.0)
            if np.any(de[chk] > hi[chk] + 1e-6) or np.any(de[chk] < lo[chk] - 1e-6):
                continue
            if dc > hi[0] + 0.3 or dc < lo[0] - 0.3:
                continue
            clear, clr = True, 9.0
            for (dso, do, vo), so_t in zip(ahead, preds):
                gap_s = np.abs(se - so_t)
                closing = max(v - vo, 0.0)
                safe_l = Lc + 0.25 + 0.12 * closing
                near = gap_s < safe_l
                if np.any(near):
                    c_min = float(np.min(np.abs(de - do)[near]))
                    clr = min(clr, c_min)
                    if c_min < safe_w:
                        clear = False
                        break
            if not clear:
                continue
            # never cross in front of / behind a car we are alongside
            if any((d - o[1]) * (dc - o[1]) < 0 or abs(dc - o[1]) < safe_w for o in beside):
                continue
            cost = abs(dc) * 1.0 + abs(dc - self.d_target) * 1.5 - 0.8 * min(clr - safe_w, 0.3)
            if cost < best_cost:
                best, best_cost = dc, cost
        brake = False
        v_cap = 1e9
        if best is not None and cfg.overtake:
            self.d_target = best
            self.mode = "pass" if abs(best) > 1e-6 else "race"
            goal = best
        else:                                        # no free lane: hold our lane and follow the nearest car in it
            self.mode = "follow"
            goal = self.d_target
            if beside:                               # alongside and squeezed: keep away from that car, lift
                o = min(beside, key=lambda o: abs(o[0]))
                side = 1.0 if d >= o[1] else -1.0
                goal = float(np.clip(o[1] + side * (safe_w + 0.05), lo[0], hi[0]))
                v_cap = max(o[2] - 0.8, 0.5) if o[0] > -0.2 else 1e9
            inlane = [o for o in ahead if o[0] > 0.3 * Lc and abs(o[1] - d) < safe_w + 0.1]
            if inlane:
                dso, do, vo = min(inlane, key=lambda o: o[0])
                gap = dso - Lc
                k_o = ahead.index((dso, do, vo))
                vo_soon = float(preds[k_o][3] - preds[k_o][0]) / float(ts[3] - ts[0])      # its speed over the next 0.6 s
                v_cap = min(v_cap, max(0.0, min(vo, vo_soon) + 1.2 * (gap - cfg.follow_gap - 0.25 * v)))
            self.d_target = goal
        sel = se <= 1.2 + 0.9 * v                   # whatever we do, stay inside the safe corridor just ahead
        goal_c = float(np.clip(goal, min(lo[sel].max(), 0.0), max(hi[sel].min(), 0.0)))
        squeezed = [o for o in beside if abs(goal_c - o[1]) < safe_w - 0.05 or (d - o[1]) * (goal_c - o[1]) < 0]
        if squeezed:                                 # the corridor closes while we are alongside: give the place back
            o = min(squeezed, key=lambda o: abs(o[0]))
            side = 1.0 if d >= o[1] else -1.0
            goal = float(np.clip(o[1] + side * (safe_w + 0.05), lo[0], hi[0]))
            self.mode = "yield"
            if o[0] > -0.5 * Lc:                     # it is level with us or ahead: drop behind it
                v_cap = min(v_cap, max(o[2] - 1.5, 0.3))
        else:
            goal = goal_c
        self.d_target = goal
        # emergency brake: something in our swept lane and too close to stop behind
        for (dso, do, vo) in ahead:
            gap = dso - Lc
            if 0.3 * Lc < dso and abs(do - d) < Wc + 0.05:
                closing = v - vo
                if closing > 0.3 and gap < closing * closing / (2 * car.b_max * 0.5) + 0.25 + 0.08 * v:
                    brake = True
        return goal, v_cap, brake
