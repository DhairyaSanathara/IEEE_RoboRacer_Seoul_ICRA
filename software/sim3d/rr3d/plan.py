"""Terrain-aware race plan: where to drive (which side of a ramp, over or around) and how fast.

Input is only the car's own map (Terrain): height, grip, drivable area. Steps:
  1. Lane grid in track coordinates; per lane a rough speed limit from grip, crests and cliffs.
  2. Dynamic programming picks the fastest lane sequence -> a corridor that keeps the car on
     consistent terrain (e.g. all the way beside a ramp, or all the way on it, never on its edge).
  3. Minimum-curvature path inside that corridor (same solver as the flat stack).
  4. 3D speed profile on that path:
        normal accel   n = g cos(slope) + v^2 * kappa_v        (kappa_v < 0 on a crest)
        cornering      |v^2 kappa + g * cross_slope| <= mu * n
        crest          n >= keep_n * g   (stay on the ground; wheels in the air cannot steer or brake)
        jumps          where the path crosses a gap, the take-off speed is chosen by simulating the
                       flight on the map: clear the gap, land on the down ramp, landing speed in limits
        slopes         gravity added to the acceleration / braking passes
"""
from __future__ import annotations

from dataclasses import dataclass, field

import numpy as np
from scipy.ndimage import uniform_filter1d, minimum_filter1d, maximum_filter1d

from .raceline import min_curvature_path, curvature, speed_profile
from .sim import CarParams, G
from .terrain import Terrain
from .track import Track, resample_closed


@dataclass
class PlanConfig:
    mu_safety: float = 0.64         # plan with this fraction of the mapped grip
    keep_n: float = 0.50            # keep at least this fraction of the weight on the wheels over crests
    wall_margin: float = 0.18       # extra distance to walls / corridor edges beyond half the car width
    impact_frac: float = 0.60       # allowed landing speed as a fraction of the car's limit
    speed_scale: float = 1.0
    terrain_aware: bool = True      # False = the old flat-track plan (for comparison)
    lane_step: float = 0.10


@dataclass
class Plan:
    xy: np.ndarray
    v: np.ndarray
    s: np.ndarray
    kappa: np.ndarray
    z: np.ndarray
    d_lo: np.ndarray                # lateral room to the right of the path (<= 0), inside the safe corridor
    d_hi: np.ndarray                # lateral room to the left (>= 0)
    fixed: np.ndarray = None        # True where the speed is dictated by a jump (approach + flight)
    jumps: list = field(default_factory=list)   # (index of take-off, take-off speed, flight length m, landing speed)
    lap_time: float = 0.0
    feasible: bool = True
    notes: list = field(default_factory=list)


def _path_terrain(ter: Terrain, xy: np.ndarray, half_w: float):
    """Terrain quantities along a path (closed): z, slope along, slope across, vertical curvature, grip."""
    nxt, prv = np.roll(xy, -1, axis=0), np.roll(xy, 1, axis=0)
    t = nxt - prv
    t /= np.linalg.norm(t, axis=1, keepdims=True)
    nrm = np.column_stack([-t[:, 1], t[:, 0]])
    m = ter.sample(xy[:, 0], xy[:, 1]).astype(float)
    gs = m[1] * t[:, 0] + m[2] * t[:, 1]
    gl = m[1] * nrm[:, 0] + m[2] * nrm[:, 1]
    kv = m[3] * t[:, 0] ** 2 + 2 * m[4] * t[:, 0] * t[:, 1] + m[5] * t[:, 1] ** 2
    mu = m[6].copy()
    for off in (-half_w, half_w):
        q = xy + nrm * off
        mu = np.minimum(mu, ter.sample(q[:, 0], q[:, 1])[6])
    return m[0], gs, gl, kv, mu, nrm


FINE = 5       # the vertical model runs on a 5x finer grid than the path


def _vertical(zf, zraw, dsf, vf, k0, k1, wheel_r, hw=0):
    """Drive along the fine height profile zf (already averaged over the two axles) from index k0 to k1
    at speeds vf with the simulator's vertical model (the body cannot fall faster than gravity).
    Returns a list of flights: (take-off index, landing index, landing speed, hit_face)."""
    nf = len(zf)
    k = k0 % nf
    z, vz, air, t_air, k_to = zf[k], 0.0, False, 0.0, k
    out = []
    nw = max(int(round(wheel_r / dsf)), 1)
    for _ in range((k1 - k0) % nf if k1 != k0 else nf):
        kp = k
        k = (k + 1) % nf
        v = max(vf[k], 0.3)
        dt = dsf / v
        vz_ff = vz - G * dt
        z_ff = z + vz_ff * dt
        h = zf[k]
        vzg = (h - zf[kp]) / dt
        if z_ff > h + 0.015 and v > 0.8:
            if not air:
                k_to, t_air = kp, 0.0
            air, t_air = True, t_air + dt
            z, vz = z_ff, vz_ff
            continue
        if air:
            if t_air > 0.06:
                out.append((k_to, k, vzg - vz_ff, (h - z_ff) > 0.10))
            air = False
        if z_ff > h:
            z, vz = z_ff, vz_ff
        else:
            z, vz = h, vzg
        kf = (k + hw) % nf                       # front axle: a step taller than the wheel radius stops the car
        if zraw[(kf + nw) % nf] - zraw[kf] > wheel_r:
            out.append((k, k, 99.0, True))
    return out


def speed_profile_3d(ter: Terrain, xy: np.ndarray, car: CarParams, cfg: PlanConfig, v_cap=None):
    n = len(xy)
    ds = np.linalg.norm(np.roll(xy, -1, axis=0) - xy, axis=1)
    dsm = float(ds.mean())
    z, gs_pt, gl, kv_pt, mu, _ = _path_terrain(ter, xy, car.track_w / 2)
    # fine height profile, averaged over the two axles (what the body follows)
    nf = n * FINE
    tt = np.arange(nf) / FINE
    xf = np.interp(tt, np.arange(n + 1), np.r_[xy[:, 0], xy[0, 0]])
    yf = np.interp(tt, np.arange(n + 1), np.r_[xy[:, 1], xy[0, 1]])
    zraw = ter.height(xf, yf).astype(float)
    dsf = dsm / FINE
    hw = int(round(0.5 * car.wheelbase / dsf))
    zf = zraw                              # the simulator's body follows the ground under its centre
    zc = zf[::FINE]
    gs = (np.roll(zc, -1) - np.roll(zc, 1)) / (2 * dsm)
    kv = (np.roll(zc, -1) - 2 * zc + np.roll(zc, 1)) / dsm ** 2
    k = curvature(xy)
    k = np.convolve(np.r_[k[-2:], k, k[:2]], np.ones(5) / 5, mode="valid")
    kv_s = uniform_filter1d(kv, 3, mode="wrap")
    mu_p = mu * cfg.mu_safety
    cosn = 1.0 / np.sqrt(1 + gs ** 2 + gl ** 2)
    num = np.maximum(mu_p * G * cosn - G * gl * np.sign(k) * cosn, 0.3)
    den = np.abs(k) - mu_p * kv_s
    v_lat = np.where(den > 1e-4, np.sqrt(num / np.maximum(den, 1e-4)), car.max_speed)
    v_free = np.minimum(np.sqrt(mu_p * G / np.maximum(np.abs(k), 1e-3)), car.max_speed)   # flat-ground limit
    if v_cap is not None:
        v_lat = np.minimum(v_lat, v_cap)
        v_free = np.minimum(v_free, v_cap)
    crest = kv_s < -1e-3
    v_lim = np.where(crest, np.minimum(v_lat, np.sqrt((1 - cfg.keep_n) * G * cosn / np.maximum(-kv_s, 1e-3))), v_lat)
    v_lim = np.minimum(v_lim, car.max_speed)
    hold = np.zeros(n, bool)            # speed dictated by a jump (approach + flight + landing)
    fixed = np.zeros(n, bool)           # in the air: no acceleration possible
    notes, jumps, feasible = [], [], True
    imp_max = cfg.impact_frac * car.v_impact_max

    def passes(v):
        v = v.copy()
        for _ in range(2):
            for i in range(n):
                j = (i + 1) % n
                nn = max(G * cosn[i] + v[i] ** 2 * kv_s[i], 0.2 * G)
                cap = mu_p[i] * nn
                ay = abs(v[i] ** 2 * k[i] + G * gl[i] * cosn[i])
                ax = min(car.a_max, cap) * np.sqrt(max(0.0, 1 - (ay / max(cap, 1e-6)) ** 2)) - G * gs[i] * cosn[i] - car.c_rr * G
                if fixed[i]:
                    ax = min(ax, 0.0)
                v[j] = min(v[j], np.sqrt(max(v[i] ** 2 + 2 * ax * ds[i], 0.25)))
            for i in range(n - 1, -1, -1):
                j = (i - 1) % n
                nn = max(G * cosn[i] + v[i] ** 2 * kv_s[i], 0.2 * G)
                cap = mu_p[i] * nn
                ay = abs(v[i] ** 2 * k[i] + G * gl[i] * cosn[i])
                bx = min(car.b_max, cap) * np.sqrt(max(0.0, 1 - (ay / max(cap, 1e-6)) ** 2)) * 0.85 + G * gs[i] * cosn[i]
                if fixed[j]:
                    bx = 0.0
                v[j] = min(v[j], np.sqrt(max(v[i] ** 2 + 2 * max(bx, 0.3) * ds[j], 0.25)))
        return v

    v = passes(v_lim)
    # ---- flights: run the vertical model over the lap at the planned speed; fix every bad landing
    for _round in range(6):
        flights = _vertical(zf, zraw, dsf, np.repeat(v, FINE), 0, 0, car.wheel_r, hw)
        bad = [f for f in flights if (f[3] or f[2] > imp_max) and not hold[(f[0] // FINE) % n]]
        if not bad:
            break
        k_to, k_ld, _, _ = bad[0]
        i_to, i_ld = k_to // FINE, k_ld // FINE
        span = (i_ld - i_to) % n
        a0 = k_to - int(1.0 / dsf)
        a1 = k_to + int((span * dsm + 2.5) / dsf)
        ok_v = {}
        vmax_here = float(v_free[i_to])
        for vt in np.arange(1.0, vmax_here + 1e-6, 0.125):
            fl = _vertical(zf, zraw, dsf, np.full(nf, vt), a0, a1, car.wheel_r, hw)
            if all((not f[3]) and f[2] <= imp_max for f in fl):
                far = max([max((f[1] - a0) % nf - (k_to - a0), 0) for f in fl], default=0)
                ok_v[round(float(vt), 2)] = (float(vt), far, max([f[2] for f in fl], default=0.0))
        best = None
        for vt in sorted(ok_v, reverse=True):       # fastest speed that also works 0.25 m/s faster and slower
            if all(round(vt + q, 2) in ok_v for q in (-0.25, -0.125, 0.125, 0.25)):
                best = ok_v[vt]
                break
        if best is None and ok_v:
            ks = sorted(ok_v)                    # middle of the longest run of working speeds
            runs, cur = [], [ks[0]]
            for a_, b_ in zip(ks[:-1], ks[1:]):
                if abs(b_ - a_ - 0.125) < 1e-6 or abs(b_ - a_ - 0.12) < 0.011 or abs(b_ - a_ - 0.13) < 0.011:
                    cur.append(b_)
                else:
                    runs.append(cur)
                    cur = [b_]
            runs.append(cur)
            run = max(runs, key=len)
            best = ok_v[run[len(run) // 2]]
            notes.append(f"narrow speed window for the jump at s={i_to * dsm:.1f} m")
        if best is None:
            feasible = False
            notes.append(f"no safe way over the drop at s={i_to * dsm:.1f} m")
            best = (1.0, 0, 0.0)
        vt, far, imp = best
        i_end = i_to + far // FINE + 3
        idx = np.arange(i_to - 10, i_end + 1) % n
        v_lim[idx] = np.minimum(v_free[idx], vt)
        hold[idx] = True
        fixed[np.arange(i_to, i_to + far // FINE + 1) % n] = True
        jumps.append((int(i_to), float(vt), float(far * dsf), float(imp)))
        v = passes(v_lim)
        if v[i_to % n] < vt - 0.3:
            feasible = False
            notes.append(f"cannot reach the jump speed {vt:.1f} m/s at s={i_to * dsm:.1f} m")
    v = np.where(hold, v, v * cfg.speed_scale)
    return v, k, z, jumps, feasible, notes, hold


def _lane_grid(ter: Terrain, car: CarParams, cfg: PlanConfig, ds: float = 0.1):
    tr = ter.track
    xy, w = resample_closed(tr.center, ds, np.column_stack([tr.w_right, tr.w_left]))
    c = Track(xy, w[:, 0], w[:, 1])
    dmax = float(max(c.w_left.max(), c.w_right.max()))
    lanes = np.arange(-dmax, dmax + 1e-6, cfg.lane_step)
    P = c.center[:, None, :] + lanes[None, :, None] * c.normal[:, None, :]
    m = ter.sample(P[..., 0].ravel(), P[..., 1].ravel()).astype(float).reshape(8, len(c.center), len(lanes))
    # slopes along / across the track from the map gradient (catches short ramp faces between samples)
    gs = m[1] * c.tangent[:, 0:1] + m[2] * c.tangent[:, 1:2]
    gd = m[1] * c.normal[:, 0:1] + m[2] * c.normal[:, 1:2]
    return c, lanes, m, gs, gd


def build_plan(ter: Terrain, car: CarParams = CarParams(), cfg: PlanConfig = PlanConfig()) -> Plan:
    tr = ter.track
    half = car.width / 2 + cfg.wall_margin
    if not cfg.terrain_aware:           # old stack: flat world, constant grip
        xy = min_curvature_path(tr, margin=half)
        v = speed_profile(xy, mu=0.9 * cfg.mu_safety / 0.8, v_max=car.max_speed, a_accel=car.a_max, a_brake=car.b_max * 0.85) * cfg.speed_scale
        z = ter.height(xy[:, 0], xy[:, 1]).astype(float)
        rl = Track(xy, np.zeros(len(xy)), np.zeros(len(xy)))
        lo, hi = _room(ter, xy, half)
        from .raceline import lap_time
        return Plan(xy, v, rl.s, curvature(xy), z, lo, hi, np.zeros(len(xy), bool), [], lap_time(xy, v))
    c, lanes, m, g_s, g_d = _lane_grid(ter, car, cfg)
    ns, nl = m.shape[1], len(lanes)
    ds = float(c.seg_len.mean())
    h, mu, edge = m[0], m[6] * cfg.mu_safety, m[7]
    dzs = (np.roll(h, -1, axis=0) - np.roll(h, 1, axis=0)) / (2 * ds)
    dzd = np.gradient(h, cfg.lane_step, axis=1)
    kvs = uniform_filter1d((np.roll(h, -1, axis=0) - 2 * h + np.roll(h, 1, axis=0)) / ds ** 2, 3, axis=0, mode="wrap")
    kc = np.abs(curvature(c.center))[:, None] / np.maximum(1 - lanes[None, :] * curvature(c.center)[:, None], 0.3)
    vl = np.minimum(car.max_speed, np.sqrt(mu * G / np.maximum(kc, 1e-3)))
    vl = np.where(kvs < -1e-3, np.minimum(vl, np.sqrt((1 - cfg.keep_n) * G / np.maximum(-kvs, 1e-3))), vl)
    cliff_side = np.abs(g_d) > 0.6
    cliff_long = np.abs(g_s) > 0.9
    cliff_long = cliff_long | np.roll(cliff_long, 1, axis=0) | np.roll(cliff_long, -1, axis=0)
    kvs = np.where(cliff_long | np.roll(cliff_long, 1, axis=0) | np.roll(cliff_long, -1, axis=0), 0.0, kvs)
    bad = cliff_side | (edge < half)
    k_w = int(np.ceil(half / cfg.lane_step))
    bad_side = maximum_filter1d(cliff_side.astype(np.uint8), 2 * k_w + 1, axis=1) > 0     # keep the whole car off ramp edges
    bad = bad_side | (edge < half)
    # a drop/face across a lane is allowed only if every usable lane has it (then the plan must jump) --
    # otherwise prefer lanes without it
    vl = np.where(cliff_long, np.minimum(vl, 2.0), vl)
    # lanes that cross a drop / ramp face (a jump): avoid them whenever a flat lane exists
    cl = maximum_filter1d(cliff_long.astype(np.uint8), 2 * k_w + 1, axis=1) > 0
    lam = 0.6
    trans = lam * ((lanes[:, None] - lanes[None, :]) / ds) ** 2 * ds      # (to, from)
    trans = np.where(np.abs(lanes[:, None] - lanes[None, :]) > cfg.lane_step + 1e-9, 1e6, trans)   # one lane per step at most
    for avoid_jumps in (True, False):
        bad_now = bad | cl if avoid_jumps else bad
        cost = np.where(bad_now, 1e3, ds / np.maximum(vl, 0.3))
        best = cost[0].copy()                   # DP over a doubled lap so the loop closes
        back = np.zeros((2 * ns, nl), int)
        for i in range(1, 2 * ns):
            tot = best[None, :] + trans
            back[i] = np.argmin(tot, axis=1)
            best = tot[np.arange(nl), back[i]] + cost[i % ns]
        j = int(np.argmin(best))
        lane_idx = np.zeros(2 * ns, int)
        for i in range(2 * ns - 1, -1, -1):
            lane_idx[i] = j
            j = back[i][j]
        import os
        if os.environ.get('RRDBG'):
            bb = np.where(bad_now[np.arange(ns), lane_idx[ns:]])[0]
            print('DP avoid', avoid_jumps, 'bad cells on path', len(bb), bb[:10] * ds, lanes[lane_idx[ns:]][bb[:10]])
        if not np.any(bad_now[np.arange(ns), lane_idx[ns:]]):
            break
    bad = bad_now
    lane_idx = lane_idx[ns:]
    # corridor: contiguous lanes around the DP lane that are not bad and not much slower
    lo_i, hi_i = lane_idx.copy(), lane_idx.copy()
    good = (~bad) & (vl >= 0.8 * vl[np.arange(ns), lane_idx][:, None])
    for i in range(ns):
        while lo_i[i] > 0 and good[i, lo_i[i] - 1]:
            lo_i[i] -= 1
        while hi_i[i] < nl - 1 and good[i, hi_i[i] + 1]:
            hi_i[i] += 1
    win = max(3, int(1.6 / ds) | 1)
    lo_d = maximum_filter1d(lanes[lo_i], win, mode="wrap")
    hi_d = minimum_filter1d(lanes[hi_i], win, mode="wrap")
    dstar = lanes[lane_idx]
    lo_d = np.minimum(lo_d, dstar - 0.02)
    hi_d = np.maximum(hi_d, dstar + 0.02)
    mid = 0.5 * (lo_d + hi_d)
    halfw = 0.5 * (hi_d - lo_d)
    cen = c.center + c.normal * mid[:, None]
    corr = Track(cen, halfw, halfw)       # the corridor already excludes the car half-width and margins
    xy = min_curvature_path(corr, margin=0.0)
    rl = Track(xy, np.zeros(len(xy)), np.zeros(len(xy)))
    lo, hi = _room(ter, xy, half, corridor=(c, lo_d, hi_d))
    v_cap = 2.2 + 7.0 * (hi - lo)          # threading a narrow lane (beside a ramp): slow enough to hold +-0.1 m
    v, k, z, jumps, feas, notes, hold = speed_profile_3d(ter, xy, car, cfg, v_cap)
    from .raceline import lap_time
    return Plan(xy, v, rl.s, k, z, lo, hi, hold, jumps, lap_time(xy, v), feas, notes)


def _room(ter: Terrain, xy: np.ndarray, half: float, corridor=None):
    """Lateral room either side of the path: to the track edge and, if given, to the corridor edge."""
    nxt, prv = np.roll(xy, -1, axis=0), np.roll(xy, 1, axis=0)
    t = nxt - prv
    t /= np.linalg.norm(t, axis=1, keepdims=True)
    nrm = np.column_stack([-t[:, 1], t[:, 0]])
    offs = np.arange(0.0, 2.6, 0.05)
    hi = np.zeros(len(xy))
    lo = np.zeros(len(xy))
    for sign, arr in ((1, hi), (-1, lo)):
        alive = np.ones(len(xy), bool)
        for o in offs[1:]:
            q = xy + nrm * (sign * o)
            m = ter.sample(q[:, 0], q[:, 1])
            ok = (m[7] > half) & (np.hypot(m[1], m[2]) < 0.6)
            alive &= ok
            arr[alive] = sign * o
    if corridor is not None:
        c, lo_d, hi_d = corridor
        from scipy.spatial import cKDTree
        _, idx = cKDTree(c.center).query(xy)
        d = ((xy - c.center[idx]) * c.normal[idx]).sum(1)
        hi = np.minimum(hi, np.maximum(hi_d[idx] - d, 0.0))
        lo = np.maximum(lo, np.minimum(lo_d[idx] - d, 0.0))
    return lo, hi
