"""Numerical checks of the kit: fit on the bed, 3D interference, support gaps, joint continuity, car checks, loads."""
import math
import numpy as np
import trimesh

import params as P
from geom import Surface
import parts as PT

D = P.DEG


def _inter_vol(a, b):
    if not (np.all(a.bounds[0] <= b.bounds[1] + 1e-6) and np.all(b.bounds[0] <= a.bounds[1] + 1e-6)):
        return 0.0
    try:
        i = trimesh.boolean.intersection([a, b], engine="manifold")
        return float(abs(i.volume)) if i is not None and len(i.faces) else 0.0
    except Exception as e:
        return float("nan")


def interference(meshes_by_id, label):
    ids = list(meshes_by_id)
    out = []
    for i in range(len(ids)):
        for j in range(i + 1, len(ids)):
            v = _inter_vol(meshes_by_id[ids[i]], meshes_by_id[ids[j]])
            if v > 1.0 or v != v:
                out.append((ids[i], ids[j], round(v, 1), _kind(ids[i], ids[j], v)))
    out.sort(key=lambda t: -t[2] if t[2] == t[2] else -1e9)
    return out


def _kind(a, b, v):
    """classify an overlap: the mid-rib / stringer half-laps are meant to overlap (press fit)."""
    a, b = a.split(":")[-1], b.split(":")[-1]
    names = {a.split("-")[1][:2], b.split("-")[1][:2]}
    if v != v:
        return "CHECK (boolean failed)"
    if "R1" in names and any(n.startswith("S") for n in names) and a.split("-")[0] == b.split("-")[0]:
        return "half-lap press fit (intended)"
    if v < 15 and all(n.startswith("D") for n in names):
        return "deck seam mesh sliver (meshing, not geometry)"
    return "CHECK"


def support_gaps(info):
    surf = info["surf"]
    res = {}
    for k, ri in info["ribs"].items():
        rg = ri["rg"]
        us = np.linspace(ri["u0"] + 1, ri["u1"] - 1, 300)
        gaps = []
        for w in (rg.w0, rg.w1):
            x = us * rg.xhat[0] + w * rg.nhat[0]
            y = us * rg.xhat[1] + w * rg.nhat[1]
            gaps.append(surf.zu_xy(x, y) - rg.top(us))
        g = np.array(gaps)
        res[f"R{k}"] = dict(min=round(float(g.min()), 3), max=round(float(g.max()), 3))
    for s in info["strs"]:
        xs = np.linspace(s["xa"], s["xb"], 300)
        gaps = []
        for w in (s["d"] - P.T / 2, s["d"] + P.T / 2):
            X = w * PT.B_HAT[0] + xs * PT.T_HAT[0]
            Y = w * PT.B_HAT[1] + xs * PT.T_HAT[1]
            gaps.append(surf.zu_xy(X, Y) - s["top"](xs))
        g = np.array(gaps)
        res[f"S{s['j'] + 1}"] = dict(min=round(float(g.min()), 3), max=round(float(g.max()), 3))
    return res


class Corner:
    """the full hairpin as one height function z_top(x, y) in the corner frame (module 0 starts at +x)."""

    def __init__(self, seq=P.HAIRPIN):
        self.seq = seq
        self.surfs = {m: Surface(m) for m in P.MODULE_ORDER}

    def z(self, x, y):
        x = np.asarray(x, float)
        y = np.asarray(y, float)
        r = np.hypot(x, y)
        phi = np.mod(np.arctan2(y, x), 2 * np.pi)
        out = np.zeros_like(r)
        span = P.MODULE_DEG * D
        n = len(self.seq)
        for i, name in enumerate(self.seq):
            m = name.rstrip("'")
            lo, hi = i * span, (i + 1) * span
            sel = (phi >= lo) & (phi < hi) & (r >= P.R_I) & (r <= P.R_O)
            if not sel.any():
                continue
            pl = phi[sel] - lo
            if name.endswith("'"):
                pl = span - pl
            s = self.surfs[m]
            xl, yl = r[sel] * np.cos(pl), r[sel] * np.sin(pl)
            out[sel] = s.ztop_xy(xl, yl)
        # on the deck but below the inner edge: floor. outside the deck: floor (0)
        return out


def car_checks(corner, car, lane_offsets=(-300, -150, 0, 150, 300), step_deg=0.5):
    """drive the car along concentric lines through the whole hairpin; wheel contacts on the deck top."""
    L = car["wheelbase"]
    t = car["track"]
    res = dict(warp_max=0.0, clearance_min=1e9, grade_max=0.0, roll_max=0.0)
    n_total = len(corner.seq) * P.MODULE_DEG
    for off in lane_offsets:
        R = 1700.0 + off
        for a in np.arange(-10, n_total + 10, step_deg):
            ar = a * D
            # car centre at angle a on radius R, heading tangential (CCW)
            c = np.array([R * math.cos(ar), R * math.sin(ar)])
            fwd = np.array([-math.sin(ar), math.cos(ar)])
            left = -np.array([math.cos(ar), math.sin(ar)])   # towards the corner centre
            wh = {}
            for nm, (sx, sy) in dict(FL=(+1, +1), FR=(+1, -1), RL=(-1, +1), RR=(-1, -1)).items():
                p = c + sx * L / 2 * fwd + sy * t / 2 * left
                wh[nm] = (p, float(corner.z([p[0]], [p[1]])[0]))
            # deck top is only valid on the deck: floor elsewhere (z=0) handled in corner.z
            zFL, zFR, zRL, zRR = (wh[k][1] for k in ("FL", "FR", "RL", "RR"))
            warp = (zFL - zFR) - (zRL - zRR)
            res["warp_max"] = max(res["warp_max"], abs(warp))
            grade = ((zFL + zFR) - (zRL + zRR)) / 2 / L
            res["grade_max"] = max(res["grade_max"], abs(math.degrees(math.atan(grade))))
            roll = ((zFL + zRL) - (zFR + zRR)) / 2 / t
            res["roll_max"] = max(res["roll_max"], abs(math.degrees(math.atan(roll))))
            # chassis plane through the wheel contacts (least squares), terrain bumps under the footprint
            A = np.array([[wh[k][0][0], wh[k][0][1], 1.0] for k in wh])
            zz = np.array([wh[k][1] for k in wh])
            coef, *_ = np.linalg.lstsq(A, zz, rcond=None)
            us = np.linspace(-L / 2 + 20, L / 2 - 20, 9)
            vs = np.linspace(-t / 2 + 30, t / 2 - 30, 5)
            worst = -1e9
            for u in us:
                for v in vs:
                    p = c + u * fwd + v * left
                    zt = float(corner.z([p[0]], [p[1]])[0])
                    zp = coef[0] * p[0] + coef[1] * p[1] + coef[2]
                    worst = max(worst, zt - zp)
            res["clearance_min"] = min(res["clearance_min"], car["lowest"] - worst)
    return {k: round(v, 2) for k, v in res.items()}


def banked_speed(R_m, theta_deg, mu):
    th = theta_deg * D
    g = 9.81
    num = math.sin(th) + mu * math.cos(th)
    den = math.cos(th) - mu * math.sin(th)
    vmax = math.sqrt(R_m * g * num / den)
    v_flat = math.sqrt(R_m * g * mu)
    v_neutral = math.sqrt(R_m * g * math.tan(th))
    return dict(v_flat=round(v_flat, 2), v_banked=round(vmax, 2), gain_pct=round(100 * (vmax / v_flat - 1), 1),
                v_neutral=round(v_neutral, 2))


def deck_loads():
    """6 mm MDF deck cell between ribs and stringers, 5 kg car, 3 g bump, one wheel at the centre."""
    E, t, nu = P.E_MDF, P.T, 0.3
    Dp = E * t ** 3 / (12 * (1 - nu ** 2))
    Pw = P.RULE_MAX_MASS * 9.81 / 4 * 3.0
    # worst cell: outer band, ribs 7.5 deg apart at r = 2140, stringers S3-S4 205 mm apart
    a = 2140 * 7.5 * D - P.T
    b = (P.STRINGER_D[3] - P.STRINGER_D[2]) / math.cos(12 * D)
    a, b = max(a, b), min(a, b)
    # Roark: simply supported rectangular plate, central load: deflection = alpha P b^2 / D
    ratio = a / b
    alpha = np.interp(ratio, [1.0, 1.2, 1.4, 1.6, 1.8, 2.0], [0.01160, 0.01353, 0.01484, 0.01570, 0.01620, 0.01651])
    defl = alpha * Pw * b ** 2 / Dp
    r0 = 10.0   # tyre contact patch radius (mm)
    beta = np.interp(ratio, [1.0, 1.2, 1.4, 1.6, 1.8, 2.0], [0.435, 0.650, 0.789, 0.875, 0.927, 0.958])
    stress = 3 * Pw / (2 * math.pi * t ** 2) * ((1 + nu) * math.log(2 * b / (math.pi * r0)) + beta)
    # one-way span check (no stringer support) as a bound
    I = 100.0 * t ** 3 / 12
    defl_oneway = Pw * (2190 * 7.5 * D) ** 3 / (48 * E * I)
    return dict(wheel_load_N=round(Pw, 1), cell_mm=[round(a, 1), round(b, 1)], deflection_mm=round(float(defl), 2),
                stress_MPa=round(float(stress), 2), safety_factor=round(P.MOR_MDF / float(stress), 1),
                oneway_bound_deflection_mm=round(defl_oneway, 2))


def warp_formula(car, R_mm=1700.0):
    """chassis warp from the peak twist rate of the bank ramp on the lane of radius R_mm."""
    ph = np.linspace(0, P.TRANS_DEG, 901)
    rate = P.bank_rate(ph)
    i = int(np.argmax(rate))
    k = rate[i] / R_mm                                   # rad of bank per mm along the lane
    w = car["track"] * car["wheelbase"] * k / math.cos(float(P.bank_deg(ph[i])) * D) ** 2
    out = dict(warp_mm=round(w, 1))
    if car.get("roll_k_f"):
        kf, kr = car["roll_k_f"], car["roll_k_r"]
        Tq = (w / 1000 / (car["track"] / 1000)) * (kf * kr / (kf + kr))
        dF = Tq / (car["track"] / 1000)
        Fw = car["mass"] * 9.81 / 4
        out.update(diag_load_change_N=round(dF, 2), pct_of_wheel_load=round(100 * dF / Fw, 1))
    return out


def run_all(all_parts, meshes, module_info, corner_meshes, outdir):
    rep = {}
    rep["bed_fit"] = {pid: True for pid in all_parts}
    bad = []
    for pid, p in all_parts.items():
        g = p.poly
        mrr = g.minimum_rotated_rectangle
        c = list(mrr.exterior.coords)
        a, b = math.dist(c[0], c[1]), math.dist(c[1], c[2])
        if max(a, b) + P.KERF > P.MAX_PART[0] or min(a, b) + P.KERF > P.MAX_PART[1]:
            bad.append(pid)
    rep["bed_fit"] = dict(all_fit=not bad, too_big=bad)
    rep["flattening"] = {f"{m}-D{b + 1}": dict(max_edge_err_mm=round(F.edge_err_max, 4),
                                                max_strain_pct=round(100 * F.edge_strain_max, 4))
                         for m, info in module_info.items() for b, F in enumerate(info["flats"])}
    rep["support_gaps_mm"] = {m: support_gaps(info) for m, info in module_info.items()}
    print("interference ...", flush=True)
    rep["interference_in_module_mm3"] = {m: interference(meshes[m], m) for m in meshes}
    # across module joints (placed in the hairpin)
    by_mod = {}
    for (i, name, pid, mm) in corner_meshes:
        by_mod.setdefault(i, {})[f"{i:02d}{name}:{pid}"] = mm
    joints = {}
    for (i, j) in [(0, 1), (1, 2), (2, 3), (3, 4), (8, 9), (9, 10), (10, 11)]:
        out = []
        for ka, a in by_mod[i].items():
            for kb, b in by_mod[j].items():
                v = _inter_vol(a, b)
                if v > 1.0 or v != v:
                    out.append((ka, kb, round(v, 1), "CHECK" if (v > 15 or v != v or not (ka.split(":")[-1].split("-")[1].startswith("D") and kb.split(":")[-1].split("-")[1].startswith("D"))) else "deck seam mesh sliver"))
        joints[f"{i}-{j}"] = out
    rep["interference_across_joints_mm3"] = joints
    # deck continuity across module boundaries
    cont = {}
    rs = np.linspace(P.R_I + 1, P.R_O - 25, 200)
    span = P.MODULE_DEG * D
    Rz = np.array([[math.cos(span), -math.sin(span), 0], [math.sin(span), math.cos(span), 0], [0, 0, 1]])
    for a, b in [("floor", "T1"), ("T1", "T2"), ("T2", "T3"), ("T3", "C"), ("C", "C")]:
        sb = Surface(b)
        if a == "floor":   # the floor before the first module: z = 0, normal straight up, same frame
            za = np.zeros_like(rs)
            na = np.tile([0.0, 0.0, 1.0], (len(rs), 1))
            zb = sb.zu(rs, np.zeros_like(rs))
            nb = sb.normal(rs, np.zeros_like(rs))
        else:
            sa = Surface(a)
            za = sa.zu(rs, np.full_like(rs, span))
            na = sa.normal(rs, np.full_like(rs, span))
            # module b's frame is module a's frame turned by one module span about z
            zb = sb.zu(rs, np.zeros_like(rs))
            nb = sb.normal(rs, np.zeros_like(rs)) @ Rz.T
        kink = np.degrees(np.arccos(np.clip(np.einsum("ij,ij->i", na, nb), -1, 1)))
        cont[f"{a}->{b}"] = dict(step_mm=round(float(np.max(np.abs(za - zb))), 4),
                                 surface_kink_deg_max=round(float(kink.max()), 2))
    rep["deck_continuity"] = cont
    print("car checks ...", flush=True)
    corner = Corner()
    rep["cars"] = {}
    for name, car in P.CARS.items():
        rep["cars"][name] = dict(drive=car_checks(corner, car),
                                 warp_formula_peak=warp_formula(car, 1700.0),
                                 corner_speed_R1700=banked_speed(1.70, P.THETA_MAX, car["mu_lat"]),
                                 turn_radius_ok=car["r_min"] < P.R_I,
                                 static_roll_margin=dict(tan_bank=round(math.tan(P.THETA_MAX * D), 3),
                                                         rollover_t_over_2h=round(car["track"] / (2 * car["cog_h"]), 2)))
    rep["deck_load"] = deck_loads()
    # masses
    mass = {}
    for m in P.MODULE_ORDER:
        mass[m] = round(sum(p.poly.area for p in all_parts.values() if p.module == m) * P.T * P.RHO_MDF, 2)
    rep["module_mass_kg"] = mass
    return rep
