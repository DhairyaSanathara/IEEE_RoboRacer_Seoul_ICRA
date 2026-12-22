"""Race tracks for the 3D sim: three named layouts in the style of the organisers' environments
plus a random generator for training / held-out testing.

  rr3d_hall   indoor hall, walls, carpet, ramp sets + artificial turf (like the IV 2026 demo track
              `iv26` in autoware_off-road_sim): top-flat ramps, wave, jump, curbs, part-width ramps
  rr3d_pump   outdoor pump track: asphalt ribbon over rolling hills with banked corners, grass
              outside (like `pumptrack_simple`), no walls
  rr3d_wild   mixed: gravel / dust / wet patches, rough ground, hills, a jump, off-camber corner
"""
from __future__ import annotations

import numpy as np

from .terrain import Terrain, Feature
from .track import Track, closed_spline


def _track(ctrl, width, name, ds=0.1):
    c = closed_spline(np.asarray(ctrl, float), ds)
    return Track(c, np.full(len(c), width / 2), np.full(len(c), width / 2), name)


def rr3d_hall(scale: float = 1.0) -> Terrain:
    ctrl = np.array([[0, 0], [9, 0], [14, 1.5], [15, 6], [11, 8.5], [6, 7], [2, 9.5], [-3, 8.5], [-5, 4], [-3, 0.5]]) * scale
    tr = _track(ctrl, 2.4 * scale, "rr3d_hall")
    L = tr.length
    f = [
        Feature("flat_top", 0.07 * L, 1.9, 0.17),                            # mini top-flat, full width
        Feature("surface", 0.15 * L, 4.0, surface="turf"),                    # artificial turf through a corner
        Feature("flat_top", 0.27 * L, 3.0, 0.43, d_lo=-0.1, d_hi=1.3, surface="turf"),   # jumbo ramp on the left half
        Feature("curb", 0.40 * L, 0.2, 0.04),
        Feature("curb", 0.41 * L, 0.2, 0.04),
        Feature("wave", 0.50 * L, 1.82, 0.20),
        Feature("jump", 0.63 * L, 1.82, 0.30, d_lo=-1.3, d_hi=0.1),          # jump on the right half, flat lane on the left
        Feature("surface", 0.74 * L, 3.0, surface="turf"),
        Feature("flat_top", 0.86 * L, 1.9, 0.17, d_lo=-1.3, d_hi=0.0),
    ]
    return Terrain(tr, f, "carpet", bounded=True, name="rr3d_hall")


def rr3d_pump() -> Terrain:
    ctrl = np.array([[0, 0], [10, -1], [18, 2], [20, 9], [15, 14], [8, 11], [3, 15], [-4, 13], [-7, 6], [-4, 1]])
    tr = _track(ctrl, 2.2, "rr3d_pump")
    L = tr.length
    f = [
        Feature("hill", 0.02 * L, 9.0, 0.28, n=3),                            # rollers on the main straight
        Feature("bank", 0.17 * L, 9.0, 0.20),                                 # banked right-left corners
        Feature("hill", 0.33 * L, 6.0, 0.45),                                 # one big hill
        Feature("bank", 0.44 * L, 7.0, 0.22),
        Feature("hill", 0.56 * L, 8.0, 0.22, n=4),                            # short rollers
        Feature("bank", 0.70 * L, 8.0, -0.18),
        Feature("hill", 0.84 * L, 7.0, -0.25),                                # a dip
    ]
    return Terrain(tr, f, "asphalt", bounded=False, off_surface="grass", name="rr3d_pump")


def rr3d_wild() -> Terrain:
    ctrl = np.array([[0, 0], [8, 1], [14, -2], [20, 1], [21, 8], [16, 12], [10, 9], [5, 13], [-2, 12], [-5, 6], [-3, 1]])
    tr = _track(ctrl, 2.6, "rr3d_wild")
    L = tr.length
    f = [
        Feature("rough", 0.00 * L, 0.30 * L, 0.012),
        Feature("surface", 0.05 * L, 6.0, surface="gravel"),
        Feature("hill", 0.12 * L, 7.0, 0.35, n=2),
        Feature("bank", 0.24 * L, 6.0, -0.12),                                # off-camber corner
        Feature("surface", 0.30 * L, 5.0, surface="wet"),
        Feature("jump", 0.42 * L, 1.82, 0.30, d_lo=-0.2, d_hi=1.4),
        Feature("rough", 0.50 * L, 0.20 * L, 0.018),
        Feature("surface", 0.52 * L, 8.0, surface="dust"),
        Feature("flat_top", 0.62 * L, 3.0, 0.43, d_lo=-1.4, d_hi=0.0),
        Feature("hill", 0.74 * L, 6.0, -0.22),
        Feature("wave", 0.86 * L, 1.82, 0.20),
        Feature("surface", 0.90 * L, 5.0, surface="gravel"),
    ]
    return Terrain(tr, f, "asphalt", bounded=False, off_surface="grass", name="rr3d_wild")


def random_terrain(seed: int, scale: float = 1.0) -> Terrain:
    """Random closed track with random terrain features (training and held-out test tracks)."""
    rng = np.random.default_rng(seed)
    for _ in range(3000):
        n = int(rng.integers(8, 13))
        ang = np.sort(rng.uniform(0, 2 * np.pi, n))
        if np.min(np.diff(np.r_[ang, ang[0] + 2 * np.pi])) < 0.3:
            continue
        rad = rng.uniform(5.0, 11.0, n) * scale
        ctrl = np.column_stack([rad * np.cos(ang) * 1.3, rad * np.sin(ang)])
        width = rng.uniform(2.0, 2.8) * scale
        tr = _track(ctrl, width, f"gen3d_{seed}")
        from .raceline import curvature
        if np.max(np.abs(curvature(tr.center))) > 1.0 / (width * 0.75):
            continue
        # no self-crossing: left/right borders must stay apart from far-away parts of the centre line
        from scipy.spatial import cKDTree
        tree = cKDTree(tr.center)
        ok = True
        for i in range(0, len(tr.center), 15):
            idx = tree.query_ball_point(tr.center[i], width * 1.25)
            far = [j for j in idx if min(abs(j - i), len(tr.center) - abs(j - i)) > 60 * scale + 20]
            if far:
                ok = False
                break
        if ok:
            break
    L = tr.length
    hw = width / 2
    bounded = bool(rng.random() < 0.5)
    feats = []
    s = rng.uniform(2, 6)
    while s < L - 4:
        kind = rng.choice(["flat_top", "flat_top", "wave", "jump", "curb", "hill", "hill", "bank", "rough", "surface", "surface", "none"])
        part = rng.random() < 0.45
        if part:
            side = rng.choice([-1, 1])
            span = (-hw - 0.2, rng.uniform(-0.2, 0.2)) if side < 0 else (rng.uniform(-0.2, 0.2), hw + 0.2)
        else:
            span = (-99.0, 99.0)
        if kind == "flat_top":
            hgt = float(rng.choice([0.17, 0.17, 0.30, 0.43]))
            ln = 1.9 if hgt < 0.2 else 3.0
            feats.append(Feature("flat_top", s, ln * scale, hgt * scale, *span, surface=str(rng.choice(["", "turf"]))))
        elif kind == "wave":
            ln = 1.82
            feats.append(Feature("wave", s, ln * scale, float(rng.uniform(0.12, 0.22)) * scale, *span))
        elif kind == "jump":
            ln = 1.82
            if not part:                       # a jump always leaves a flat lane (as on the organisers' track)
                span = (-hw - 0.2, 0.1) if rng.random() < 0.5 else (-0.1, hw + 0.2)
            feats.append(Feature("jump", s, ln * scale, float(rng.uniform(0.2, 0.3)) * scale, *span, gap=0.3 * scale))
        elif kind == "curb":
            ln = 0.2
            feats.append(Feature("curb", s, ln, 0.04 * scale))
        elif kind == "hill":
            ln = float(rng.uniform(4, 9))
            feats.append(Feature("hill", s, ln, float(rng.uniform(-0.3, 0.45)) * scale, n=int(rng.integers(1, 4))))
        elif kind == "bank":
            ln = float(rng.uniform(4, 8))
            feats.append(Feature("bank", s, ln, float(rng.uniform(-0.15, 0.22))))
        elif kind == "rough":
            ln = float(rng.uniform(4, 10))
            feats.append(Feature("rough", s, ln, float(rng.uniform(0.006, 0.02))))
        elif kind == "surface":
            ln = float(rng.uniform(2, 7))
            feats.append(Feature("surface", s, ln, surface=str(rng.choice(["turf", "gravel", "wet", "dust"]))))
        else:
            ln = 0.0
        s += ln + rng.uniform(1.5, 5.0)
    base = str(rng.choice(["carpet", "asphalt"]))
    return Terrain(tr, feats, base, bounded=bounded, name=f"gen3d_{seed}", seed=seed)


def rr3d_gp(scale: float = 1.0) -> Terrain:
    """F1-style 3D training circuit (see rr3d/gp.py and tracks/rr3d_gp/README.md)."""
    from .gp import rr3d_gp as _gp
    return _gp(scale)


TRACKS = {"rr3d_hall": rr3d_hall, "rr3d_pump": rr3d_pump, "rr3d_wild": rr3d_wild, "rr3d_gp": rr3d_gp}


def load(name: str, car_scale: float = 1.0) -> Terrain:
    if name in TRACKS:
        return TRACKS[name](car_scale) if name in ("rr3d_hall", "rr3d_gp") else TRACKS[name]()
    if name.startswith("gen3d_"):
        return random_terrain(int(name.split("_")[1]), car_scale)
    raise KeyError(name)
