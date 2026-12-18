"""RoboRacer GP: an F1-style 3D training circuit for the ICRA 2027 3D race.

The layout is built from exact primitives (straights, constant-radius arcs, clothoid
transitions) instead of free spline points, so every corner has the radius it was designed
for. Two straight lengths and the last corner's angle are solved so the loop closes.

Each corner radius comes from the car's cornering limit:
    v_corner = sqrt(mu_plan * g * R),  mu_plan = mu_surface * mu_safety (0.90 * 0.64 = 0.58 on carpet)
which is below the measured ICRA 2026 floor grip (~0.54-0.6) and well below the
rollover limit of the RR27 car (1.24 g, design-lead package 16 Dec 2026), so grip, not
rollover, sets the corner speeds. See docs in tracks/rr3d_gp/README.md.

3D features use the sizes of the organisers' own off-road environments
(autowarefoundation/autoware_off-road_sim, iv26 + pumptrack_simple): mini top-flat ramp
0.17 m, jumbo top-flat 0.43 m, wave 0.20 m, jump 0.30 m with a flat lane beside it,
curbs 0.04 m, artificial turf, banked and off-camber corners, rolling hills.
"""
from __future__ import annotations

import math
from dataclasses import dataclass, field

import numpy as np
from scipy.optimize import fsolve

from .terrain import Terrain, Feature
from .track import Track

# ------------------------------------------------------------------ layout primitives
# (name, kind, params). kind "S": straight length; "C": corner (angle_deg, radius, clothoid_len)
# Positive angle = left turn. The circuit runs clockwise (net -360 deg) like most F1 tracks.
# Widths are full track widths (m) for that element; transitions are blended over 3 m.
LAYOUT = [
    ("main_straight", "S", dict(L=None, w=2.4)),                    # solved (closure, east-west)
    ("T1_hairpin", "C", dict(a=-180, R=1.9, lc=1.2, w=2.8)),
    ("T1_exit", "S", dict(L=3.0, w=2.4)),
    ("T2_carousel", "C", dict(a=180, R=3.4, lc=1.5, w=2.4)),
    ("T2_exit", "S", dict(L=3.0, w=2.2)),
    ("T3_esses_L", "C", dict(a=35, R=6.0, lc=1.5, w=2.2)),
    ("T4_esses_R", "C", dict(a=-65, R=5.5, lc=1.5, w=2.2)),
    ("crest_run", "S", dict(L=2.5, w=2.2)),
    ("T5_right", "C", dict(a=-60, R=4.0, lc=1.5, w=2.2)),
    ("south_run", "S", dict(L=None, w=2.2)),                        # solved (closure, north-south)
    ("T6_right", "C", dict(a=-90, R=3.0, lc=1.2, w=2.4)),
    ("back_straight", "S", dict(L=11.0, w=2.4)),
    ("T7_chicane_L", "C", dict(a=55, R=2.2, lc=0.8, w=1.9)),
    ("chicane_mid", "S", dict(L=0.5, w=1.9)),
    ("T8_chicane_R", "C", dict(a=-55, R=2.2, lc=0.8, w=1.9)),
    ("T8_exit", "S", dict(L=4.0, w=2.2)),
    ("T9_sweeper", "C", dict(a=-90, R=8.5, lc=2.0, w=2.4)),
    ("west_run", "S", dict(L=3.0, w=2.2)),
    ("T10_offcamber", "C", dict(a=50, R=3.0, lc=1.0, w=2.4)),
    ("pre_final", "S", dict(L=2.0, w=2.2)),
    ("T11_final", "C", dict(a=None, R=4.2, lc=1.5, w=2.4)),        # solved (closes the heading)
]


SF_OFFSET = 6.0          # start/finish line, metres after the start of the main straight


@dataclass
class Element:
    name: str
    kind: str
    s0: float = 0.0
    s1: float = 0.0
    params: dict = field(default_factory=dict)


def _kappa_profile(layout, Ls1, Ls2, a9, ds):
    """Curvature and width per arc-length sample for the given free variables."""
    ks, ws, elems = [], [], []
    s = 0.0
    free = iter([Ls1, Ls2])
    for name, kind, p in layout:
        p = dict(p)
        if kind == "S":
            L = p["L"] if p["L"] is not None else next(free)
            n = max(int(round(L / ds)), 1)
            ks.append(np.zeros(n))
        else:
            a = p["a"] if p["a"] is not None else a9
            ang = math.radians(a)
            R, lc = p["R"], p["lc"]
            k0 = math.copysign(1.0 / R, ang)
            # clothoid in + arc + clothoid out: angle = k0 * (lc + L_arc)
            L_arc = abs(ang) * R - lc
            if L_arc < 0:                       # tiny corner: pure clothoids with reduced peak
                lc = abs(ang) * R
                L_arc = 0.0
            nc = max(int(round(lc / ds)), 1)
            na = int(round(L_arc / ds))
            ramp = (np.arange(nc) + 0.5) / nc
            prof = np.concatenate([k0 * ramp, np.full(na, k0), k0 * ramp[::-1]])
            # fix the angle exactly after rounding
            prof *= ang / (prof.sum() * ds) if abs(prof.sum()) > 1e-9 else 1.0
            ks.append(prof)
            L = len(prof) * ds
            p["a"], p["L_arc"] = a, L_arc
        n = len(ks[-1])
        ws.append(np.full(n, p["w"]))
        elems.append(Element(name, kind, s, s + n * ds, p))
        s += n * ds
    return np.concatenate(ks), np.concatenate(ws), elems


def _integrate(k, ds):
    th = np.concatenate([[0.0], np.cumsum(k * ds)])[:-1] + 0.5 * k * ds
    x = np.concatenate([[0.0], np.cumsum(np.cos(th) * ds)])
    y = np.concatenate([[0.0], np.cumsum(np.sin(th) * ds)])
    return x, y, th


def build_layout(layout=LAYOUT, ds: float = 0.02, guess=(20.0, 14.0)):
    """Solve the free straight lengths and the T9 angle so the loop closes; return the centreline."""
    fixed_angle = sum(math.radians(p["a"]) for _, kd, p in layout if kd == "C" and p["a"] is not None)
    a9 = math.degrees(-2 * math.pi - fixed_angle)

    # straights do not change heading, so the end point is linear in the two free lengths:
    # end(L1, L2) = end(0, 0) + L1 * u1 + L2 * u2  ->  a 2x2 linear solve
    k0, _, el0 = _kappa_profile(layout, 0.0, 0.0, a9, ds)
    x0, y0, th0 = _integrate(k0, ds)
    free_idx = [i for i, (_, kd, p) in enumerate(layout) if kd == "S" and p["L"] is None]
    u = []
    for i in free_idx:
        j = min(int(round(el0[i].s0 / ds)), len(th0) - 1)
        u.append([math.cos(th0[j]), math.sin(th0[j])])
    A = np.array(u).T
    sol = np.linalg.solve(A, -np.array([x0[-1], y0[-1]]))
    if min(sol) < 2.0:
        raise RuntimeError(f"layout does not close with positive straights: {sol}")
    k, w, elems = _kappa_profile(layout, sol[0], sol[1], a9, ds)
    x, y, th = _integrate(k, ds)
    xy = np.column_stack([x[:-1], y[:-1]])
    err = math.hypot(x[-1], y[-1])
    # distribute the tiny numeric closure error
    xy -= np.outer(np.arange(len(xy)) / len(xy), [x[-1], y[-1]])
    # smooth width changes over 3 m (no steps in the walls)
    from scipy.ndimage import uniform_filter1d
    w = uniform_filter1d(w, int(3.0 / ds), mode="wrap")
    # start/finish line SF_OFFSET metres into the main straight: make it s = 0
    n0 = int(round(SF_OFFSET / ds))
    xy, k, w = np.roll(xy, -n0, axis=0), np.roll(k, -n0), np.roll(w, -n0)
    xy = xy - xy[0]
    Ltot = len(xy) * ds
    for e in elems:
        e.s0, e.s1 = (e.s0 - SF_OFFSET) % Ltot, (e.s1 - SF_OFFSET) % Ltot
        if e.s1 < e.s0:
            e.s1 += Ltot
    return dict(xy=xy, kappa=k, width=w, elements=elems, free=dict(main_straight=sol[0], south_run=sol[1], final_angle=a9),
                closure_err=err, ds=ds)


def _el(elems, name):
    for e in elems:
        if e.name == name:
            return e
    raise KeyError(name)


def gp_features(elems, width_of):
    """3D features placed by element. Returns (features, notes). width_of(s) -> full width."""
    E = lambda n: _el(elems, n)
    f, notes = [], []

    def add(feat, why):
        f.append(feat)
        notes.append((feat, why))

    ms, hp, t1x = E("main_straight"), E("T1_hairpin"), E("T1_exit")
    car2, t2x, es3, es4, crest = E("T2_carousel"), E("T2_exit"), E("T3_esses_L"), E("T4_esses_R"), E("crest_run")
    t5, south, back = E("T5_right"), E("south_run"), E("back_straight")
    c7, c8, t8x = E("T7_chicane_L"), E("T8_chicane_R"), E("T8_exit")
    sw, t10, fin = E("T9_sweeper"), E("T10_offcamber"), E("T11_final")
    hw = lambda s: width_of(s) / 2

    def apex_kerb(c, h=0.025, length=2.0, where=0.5, outside=False):
        m = c.s0 + where * (c.s1 - c.s0)
        left = (c.params["a"] > 0) != outside           # which side the kerb is on
        lo, hi = (hw(m) - 0.40, hw(m) + 0.2) if left else (-hw(m) - 0.2, -hw(m) + 0.40)
        return Feature("kerb", m - length / 2, length, h, d_lo=lo, d_hi=hi)

    # main straight: flat for the speed trap; a gentle crest just before the hairpin braking zone
    add(Feature("hill", ms.s1 - 8.0, 5.0, 0.08), "crest before the T1 braking zone: the car goes light, so braking starts after it settles")
    # T1 hairpin (right): apex kerb inside, exit kerb outside
    add(apex_kerb(hp, length=2.4), "T1 apex kerb: a late apex may clip it")
    add(apex_kerb(hp, length=2.4, where=0.95, outside=True), "T1 exit kerb: use all the road on the way out")
    # mini top-flat ramp on the short T1 exit, full width: cannot be avoided
    add(Feature("flat_top", t1x.s0 + 0.5, 1.9, 0.17), "mini top-flat ramp (organiser size, 0.17 m) on the T1 exit, full width")
    # T2 carousel (180 deg left): banked 11.5 deg towards the inside (left side lower)
    add(Feature("bank", car2.s0 - 1.0, car2.s1 - car2.s0 + 2.0, -0.20), "banked carousel: the bank adds grip, the plan carries more speed")
    # esses climb 0.40 m; the top is at the crest run (blind crest), then downhill through T5
    L_hill = t5.s1 - t2x.s0 + 2.0
    add(Feature("hill", t2x.s0, L_hill, 0.40), "esses climb 0.40 m to a blind crest, then drop through T5")
    add(apex_kerb(es4, length=1.6), "T4 apex kerb")
    # south run: wave section, full width
    add(Feature("wave", south.s0 + 0.6, 1.82, 0.20), "wave ramp (organiser size, 0.20 m), full width, between two corners")
    # back straight: 0.30 m jump on the left half with a flat lane on the right
    add(Feature("jump", back.s0 + 3.5, 1.82, 0.30, d_lo=-0.05, d_hi=hw(back.s0 + 3.5) + 0.2, gap=0.30),
        "jump (organiser size, 0.30 m) on the left half, flat lane on the right: lane choice and landing check")
    # chicane: kerbs on both apexes, 1.9 m wide
    add(apex_kerb(c7, h=0.03, length=1.6), "chicane apex kerb (left): straight-line the chicane over the kerbs")
    add(apex_kerb(c8, h=0.03, length=1.6), "chicane apex kerb (right)")
    # jumbo top-flat on the left half of the T8 exit with turf skin: high road or the flat lane
    add(Feature("flat_top", t8x.s0 + 0.5, 3.0, 0.43, d_lo=0.0, d_hi=hw(t8x.s0 + 0.5) + 0.2, surface="turf"),
        "jumbo top-flat ramp (organiser size, 0.43 m) on the left half, turf skin: the planner should take the flat lane")
    # T9 fast sweeper on artificial turf (grip 0.60 vs 0.90 carpet)
    add(Feature("surface", sw.s0 - 1.0, sw.s1 - sw.s0 + 2.0, surface="turf"), "fast sweeper on turf: lower grip mid-corner, commit early")
    # T10 off-camber left (inside higher), in a dip
    add(Feature("bank", t10.s0 - 0.5, t10.s1 - t10.s0 + 1.0, 0.12), "off-camber: the road falls away to the outside, less grip than it looks")
    add(Feature("hill", t10.s0 - 3.0, t10.s1 - t10.s0 + 6.0, -0.15), "dip through T10: compression, then a rise into the final corner")
    # T11 final corner (140 deg right): exit kerb, then the main straight (exit speed = straight speed)
    add(apex_kerb(fin, length=2.4, where=0.95, outside=True), "final-corner exit kerb")
    return f, notes


def rr3d_gp(scale: float = 1.0, bounded: bool = True, ds: float = 0.1):
    lay = build_layout()
    xy, w = lay["xy"] * scale, lay["width"] * scale
    step = max(int(round(ds / lay["ds"])), 1)
    xy, w = xy[::step], w[::step]
    tr = Track(xy, w / 2, w / 2, "rr3d_gp")
    s_dense = np.arange(len(lay["width"])) * lay["ds"]
    width_of = lambda s: float(np.interp(s % s_dense[-1], s_dense, lay["width"]))
    feats, _ = gp_features(lay["elements"], width_of)
    ter = Terrain(tr, feats, "carpet", bounded=bounded, name="rr3d_gp")
    ter.layout = lay
    return ter
