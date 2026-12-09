#!/usr/bin/env python3
"""Build every track asset from one source of truth.

For each track this writes into ros2_ws/src/roboracer_gazebo/tracks/<name>/ :
    <name>_centerline.csv   x, y, w_right, w_left (f1tenth_racetracks format)
    <name>_raceline.csv     min-curvature raceline + friction-limited speed profile
    <name>_map.png/.yaml    occupancy map (f1tenth_gym, f1tenth_gym_ros, Nav2, particle filter)
    <name>_preview.png      picture of track + raceline coloured by speed
and into ros2_ws/src/roboracer_gazebo/worlds/ :
    <name>.sdf / _race.sdf / _race2.sdf / _obstacles.sdf   Gazebo worlds (solo, 1v1, 1v2, static obstacles)
    <name>*_bridge.yaml                                    matching ros_gz_bridge configs

Usage:
    python3 tools/make_tracks.py                      # all built-in tracks
    python3 tools/make_tracks.py --racetracks ~/f1tenth_racetracks --import Spielberg Monza
    python3 tools/make_tracks.py --csv my_track.csv   # e.g. the event track you mapped with SLAM
"""
from __future__ import annotations

import argparse
import os
import sys

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
sys.path.insert(0, os.path.join(ROOT, "ros2_ws", "src", "roboracer_autonomy"))
sys.path.insert(0, HERE)

from roboracer_autonomy.core.track import Track, closed_spline, save_centerline_csv  # noqa: E402
from roboracer_autonomy.core.raceline import (min_curvature_path, speed_profile, lap_time,  # noqa: E402
                                              save_raceline_csv)
import gazebo_world as gw  # noqa: E402

# Event-style tracks: RoboRacer races are run indoors inside ~1.5-3 m wide corridors made
# of flexible barriers. These are original layouts at that scale (lap 45-110 m) covering
# the features seen in past events: long straight, hairpin, chicane, sweepers, narrow bits.
EVENT_TRACKS = {
    "rr_oval": dict(width=(1.1, 1.1), pts=[(0, 0), (10, 0), (14, 3), (10, 6), (0, 6), (-4, 3)]),
    "rr_hall_a": dict(width=(1.0, 1.0), narrow=((0.55, 0.70), 0.8),
                      pts=[(0, 0), (9, 0), (15, 0.3), (18.5, 2.5), (18.8, 6.0), (16.0, 8.0), (12.5, 7.0),
                           (10.0, 8.6), (7.0, 10.6), (2.5, 10.4), (-1.5, 9.0), (-3.2, 5.5), (-2.6, 2.0)]),
    "rr_technical": dict(width=(0.95, 0.95), narrow=((0.30, 0.45), 0.75),
                         pts=[(0, 0), (11, 0), (14.5, 1.8), (14.5, 5.0), (11.5, 6.3), (8.5, 5.0), (6.0, 6.5),
                              (6.5, 9.5), (10.0, 11.0), (15.0, 11.0), (18.0, 13.5), (16.5, 16.5), (11.0, 17.0),
                              (3.0, 17.0), (-1.5, 15.0), (-2.8, 10.5), (-1.0, 7.0), (-2.8, 3.5)]),
}

CAR_COLORS = [(0.85, 0.1, 0.1), (0.1, 0.6, 0.2), (0.95, 0.75, 0.1), (0.5, 0.2, 0.8)]


def event_track(name, spec, ds=0.1) -> Track:
    xy = closed_spline(np.array(spec["pts"], float), ds)
    n = len(xy)
    wr = np.full(n, spec["width"][0])
    wl = np.full(n, spec["width"][1])
    if "narrow" in spec:
        (a, b), w = spec["narrow"]
        u = np.arange(n) / n
        mask = (u > a) & (u < b)
        wr[mask] = wl[mask] = w
        # smooth the width change over ~1.5 m
        k = np.ones(15) / 15
        wr = np.convolve(np.r_[wr[-7:], wr, wr[:7]], k, mode="valid")
        wl = np.convolve(np.r_[wl[-7:], wl, wl[:7]], k, mode="valid")
    return Track(xy, wr, wl, name)


def random_track(seed: int, ds: float = 0.1):
    """A random closed track at RoboRacer scale (35-110 m, 1.6-2.3 m wide) for ML training and for
    testing on layouts nobody tuned for. Deterministic in `seed`. Returns None if the shape is invalid."""
    from scipy.spatial import cKDTree
    rng = np.random.default_rng(seed)
    for _ in range(40):
        n = int(rng.integers(7, 14))
        th = np.sort(np.linspace(0, 2 * np.pi, n, endpoint=False) + rng.uniform(-0.25, 0.25, n) * (2 * np.pi / n))
        R = rng.uniform(4.5, 10.0)
        amp = rng.uniform(0.25, 0.5)
        rad = R * (1 + rng.uniform(-amp, amp, n))
        pts = np.column_stack([rad * np.cos(th) * rng.uniform(1.0, 1.9), rad * np.sin(th)])
        w = float(rng.uniform(0.8, 1.15))
        spec = dict(width=(w, w), pts=pts)
        if rng.random() < 0.4:
            a = rng.uniform(0.1, 0.7)
            spec["narrow"] = ((a, a + rng.uniform(0.1, 0.2)), max(0.72, w - rng.uniform(0.1, 0.3)))
        tr = event_track(f"gen_{seed}", spec, ds)
        if not 35 < tr.length < 110:
            continue
        t = cKDTree(tr.center)
        ok = all(np.all(t.query(side)[0] >= ww - 0.05) for side, ww in ((tr.left, tr.w_left), (tr.right, tr.w_right)))
        # no part of the track may come back within a wall thickness of another part
        far = t.query(tr.center, k=2, distance_upper_bound=2 * w + 0.6)
        idx = np.arange(len(tr.center))
        nb = t.query_ball_point(tr.center, 2 * w + 0.5)
        ok = ok and all(all(min(abs(j - i), len(idx) - abs(j - i)) < 60 for j in js) for i, js in enumerate(nb))
        if ok:
            return tr
    return None


def check_track(tr: Track):
    """Reject layouts whose walls overlap (track too tight for its width)."""
    from scipy.spatial import cKDTree
    t = cKDTree(tr.center)
    for side, w in ((tr.left, tr.w_left), (tr.right, tr.w_right)):
        d, _ = t.query(side)
        bad = d < w - 0.05      # some other part of the centreline is closer than this wall's own width
        if np.any(bad):
            print(f"WARNING {tr.name}: walls overlap near s = {tr.s[np.where(bad)[0][0]]:.1f} m "
                             f"(curve radius smaller than track half-width); check the preview")
            return


def build(tr: Track, out_tracks: str, out_worlds: str, v_max: float, mu: float):
    check_track(tr)
    d = os.path.join(out_tracks, tr.name)
    os.makedirs(d, exist_ok=True)
    save_centerline_csv(os.path.join(d, f"{tr.name}_centerline.csv"), tr.to_csv_array())
    rl = min_curvature_path(tr, margin=0.42)
    v = speed_profile(rl, mu=mu, v_max=v_max)
    save_raceline_csv(os.path.join(d, f"{tr.name}_raceline.csv"), rl, v)
    tr.write_map(os.path.join(d, f"{tr.name}_map"))
    t_lap = lap_time(rl, v)
    t_center = lap_time(tr.center, speed_profile(tr.center, mu=mu, v_max=v_max))

    try:
        import matplotlib
        matplotlib.use("Agg")
        import matplotlib.pyplot as plt
        fig, ax = plt.subplots(figsize=(8, 6))
        ax.fill(*tr.left.T, color="#dde4ee")
        ax.fill(*tr.right.T, color="white")
        ax.plot(*np.vstack([tr.left, tr.left[:1]]).T, "k-", lw=1.5)
        ax.plot(*np.vstack([tr.right, tr.right[:1]]).T, "k-", lw=1.5)
        ax.plot(*tr.center.T, "--", color="#999", lw=0.8)
        sc = ax.scatter(*rl.T, c=v, s=4, cmap="turbo")
        x0, y0, yaw = tr.pose_at(0)
        ax.annotate("start", (x0, y0), xytext=(x0 + 1.2 * np.cos(yaw + 1.6), y0 + 1.2 * np.sin(yaw + 1.6)),
                    arrowprops=dict(arrowstyle="->"))
        plt.colorbar(sc, label="planned speed (m/s)")
        ax.set_aspect("equal")
        ax.set_title(f"{tr.name}: {tr.length:.0f} m, raceline lap {t_lap:.2f} s (centreline {t_center:.2f} s)")
        fig.tight_layout()
        fig.savefig(os.path.join(d, f"{tr.name}_preview.png"), dpi=110)
        plt.close(fig)
    except ImportError:
        pass

    os.makedirs(out_worlds, exist_ok=True)
    L = tr.length
    variants = {
        "": dict(cars=[("ego", 0.0, 0.0)], obstacles=[]),
        "_race": dict(cars=[("ego", 0.0, 0.0), ("opp1", 3.0, 0.4)], obstacles=[]),          # 1 v 1 like the event
        "_race2": dict(cars=[("ego", 0.0, 0.0), ("opp1", 3.0, 0.4), ("opp2", 6.0, -0.4)], obstacles=[]),
        "_obstacles": dict(cars=[("ego", 0.0, 0.0)],
                           obstacles=[(L * 0.18, 0.35, 0.3), (L * 0.42, -0.4, 0.3), (L * 0.65, 0.3, 0.3),
                                      (L * 0.85, -0.3, 0.3)]),
    }
    for suffix, spec in variants.items():
        cars = [(n, s, dd, CAR_COLORS[i % 4]) for i, (n, s, dd) in enumerate(spec["cars"])]
        with open(os.path.join(out_worlds, f"{tr.name}{suffix}.sdf"), "w") as f:
            f.write(gw.world_sdf(tr, cars, spec["obstacles"]))
        with open(os.path.join(out_worlds, f"{tr.name}{suffix}_bridge.yaml"), "w") as f:
            f.write(gw.bridge_yaml([c[0] for c in cars]))
        np.savetxt(os.path.join(d, f"{tr.name}{suffix}_obstacles.csv"),
                   np.array(spec["obstacles"]).reshape(-1, 3), delimiter=", ", fmt="%.3f",
                   header="s_m, d_m, size_m") if suffix == "_obstacles" else None
    print(f"{tr.name:16s} length {tr.length:6.1f} m  raceline lap {t_lap:5.2f} s  centreline lap {t_center:5.2f} s")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--racetracks", help="path to a clone of github.com/f1tenth/f1tenth_racetracks")
    ap.add_argument("--import", dest="imports", nargs="*", default=[], help="track names from f1tenth_racetracks")
    ap.add_argument("--csv", nargs="*", default=[], help="extra centerline CSVs")
    ap.add_argument("--v-max", type=float, default=8.0)
    ap.add_argument("--mu", type=float, default=0.9)
    ap.add_argument("--only", nargs="*")
    a = ap.parse_args()
    out_tracks = os.path.join(ROOT, "ros2_ws", "src", "roboracer_gazebo", "tracks")
    out_worlds = os.path.join(ROOT, "ros2_ws", "src", "roboracer_gazebo", "worlds")
    tracks = []
    for name, spec in EVENT_TRACKS.items():
        if not a.only or name in a.only:
            tracks.append(event_track(name, spec))
    for name in a.imports:
        tracks.append(Track.from_csv(os.path.join(a.racetracks, name, f"{name}_centerline.csv"), name=name))
    for p in a.csv:
        tracks.append(Track.from_csv(p))
    for tr in tracks:
        build(tr, out_tracks, out_worlds, a.v_max, a.mu)


if __name__ == "__main__":
    main()
