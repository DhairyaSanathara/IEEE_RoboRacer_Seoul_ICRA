"""Preview pictures of the RoboRacer GP circuit: annotated map, elevation/speed profile, 3D view.

    python3 tools/render_gp_preview.py --out <dir>
"""
import argparse
import csv
import math
import os
import sys

import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.collections import LineCollection

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
sys.path.insert(0, ROOT)
sys.path.insert(0, os.path.join(ROOT, "tools"))
from rr3d.terrain import SURFACES  # noqa: E402

SHORT = {"T1_hairpin": "T1 hairpin", "T2_carousel": "T2 banked carousel", "T3_esses_L": "T3", "T4_esses_R": "T4 blind crest",
         "T5_right": "T5 downhill", "T6_right": "T6", "T7_chicane_L": "T7", "T8_chicane_R": "T8 chicane",
         "T9_sweeper": "T9 turf sweeper", "T10_offcamber": "T10 off-camber", "T11_final": "T11 final corner"}


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--out", required=True)
    ap.add_argument("--tracks", default="")
    a = ap.parse_args()
    os.makedirs(a.out, exist_ok=True)
    import evaluate3d as ev
    ter, _, plan = ev.get_plan("rr3d_gp", "offroad10")
    tr = ter.track
    L = tr.length
    els = ter.layout["elements"]

    # ---------------- 1. annotated map
    fig, ax = plt.subplots(figsize=(14, 9.5), dpi=110)
    ext = [ter.x0, ter.x0 + ter.W * ter.res, ter.y0, ter.y0 + ter.H * ter.res]
    h = np.where(ter.drivable, ter.h, np.nan)
    im = ax.imshow(h, origin="lower", extent=ext, cmap="terrain", vmin=-0.35, vmax=0.5)
    turf = np.where(ter.drivable & (ter.maps[6] < 0.75), 1.0, np.nan)
    ax.imshow(turf, origin="lower", extent=ext, cmap="Greens", alpha=0.35, vmin=0, vmax=1.5)
    ax.plot(*np.vstack([tr.left, tr.left[:1]]).T, color="#222", lw=1.6)
    ax.plot(*np.vstack([tr.right, tr.right[:1]]).T, color="#222", lw=1.6)
    pts = plan.xy.reshape(-1, 1, 2)
    segs = np.concatenate([pts[:-1], pts[1:]], axis=1)
    lc = LineCollection(segs, cmap="plasma", norm=plt.Normalize(1.5, 8.0), lw=2.4)
    lc.set_array(plan.v[:-1])
    ax.add_collection(lc)
    for e in els:
        if e.kind != "C":
            continue
        m = (0.5 * (e.s0 + e.s1)) % L
        x, y, yaw = tr.pose_at(m)
        n = np.array([-math.sin(yaw), math.cos(yaw)])
        side = -1 if e.params["a"] > 0 else 1           # label on the outside of the corner
        p = np.array([x, y]) + n * side * 2.4
        ax.annotate(f"{SHORT.get(e.name, e.name)}\nR {e.params['R']} m", p, ha="center", va="center", fontsize=8.5,
                    bbox=dict(boxstyle="round,pad=0.25", fc="white", ec="#555", alpha=0.9))
    # gates
    for name, s, col in (("START / FINISH", 0.0, "k"),):
        x, y, yaw = tr.pose_at(s)
        n = np.array([-math.sin(yaw), math.cos(yaw)])
        ax.plot([x - n[0] * 1.3, x + n[0] * 1.3], [y - n[1] * 1.3, y + n[1] * 1.3], color="white", lw=5)
        ax.plot([x - n[0] * 1.3, x + n[0] * 1.3], [y - n[1] * 1.3, y + n[1] * 1.3], color="black", lw=2, ls=(0, (2, 2)))
        ax.annotate("START / FINISH\n(clockwise)", (x, y + 1.9), ha="center", fontsize=9, weight="bold")
    E = {e.name: e for e in els}
    for lbl, s in (("sector 1", E["south_run"].s0), ("sector 2", E["T8_exit"].s0 + 0.2), ("speed trap", (E["main_straight"].s1 - 8.5))):
        x, y, yaw = tr.pose_at(s % L)
        n = np.array([-math.sin(yaw), math.cos(yaw)])
        ax.plot([x - n[0] * 1.3, x + n[0] * 1.3], [y - n[1] * 1.3, y + n[1] * 1.3], color="#1f5fd0", lw=3)
        ax.annotate(lbl, (x - n[0] * 1.9, y - n[1] * 1.9), color="#1f5fd0", fontsize=8, ha="center")
    feats_lbl = [("mini ramp 0.17 m", E["T1_exit"].s0 + 1.4, 0), ("wave 0.20 m", E["south_run"].s0 + 1.5, 0),
                 ("jump 0.30 m (left half)", E["back_straight"].s0 + 4.4, 0.6), ("jumbo ramp 0.43 m (left half)", E["T8_exit"].s0 + 2.0, 0.6),
                 ("crest", E["main_straight"].s1 - 5.5, 0)]
    for lbl, s, d in feats_lbl:
        x, y, yaw = tr.pose_at(s % L, d)
        ax.plot(x, y, marker="^", color="#8a4b08", ms=8)
        ax.annotate(lbl, (x, y), xytext=(6, -12), textcoords="offset points", fontsize=7.5, color="#5a3000")
    cb = fig.colorbar(lc, ax=ax, fraction=0.025, pad=0.01)
    cb.set_label("racing-line speed, m/s (sim car, 8 m/s cap)")
    cb2 = fig.colorbar(im, ax=ax, fraction=0.025, pad=0.06)
    cb2.set_label("track height, m")
    ax.set_aspect("equal")
    ax.set_xlabel("x, m")
    ax.set_ylabel("y, m")
    ax.set_title(f"RoboRacer GP 3D training circuit: {L:.1f} m lap, 1.9-2.8 m wide, height -0.29 to +0.43 m, "
                 f"planned lap {plan.lap_time:.2f} s", fontsize=11)
    ax.grid(alpha=0.25)
    fig.tight_layout()
    fig.savefig(os.path.join(a.out, "rr3d_gp_map_annotated.png"))
    plt.close(fig)

    # ---------------- 2. profile along the lap
    z = ter.sample(tr.center[:, 0], tr.center[:, 1])[0]
    from scipy.spatial import cKDTree
    _, j = cKDTree(plan.xy).query(tr.center)
    fig, (a1, a2) = plt.subplots(2, 1, figsize=(14, 6), dpi=110, sharex=True)
    a1.fill_between(tr.s, -0.35, z, color="#c9a46a")
    a1.plot(tr.s, z, color="#5a3000")
    a1.set_ylabel("centre-line height, m")
    a1.set_ylim(-0.35, 0.55)
    a2.plot(tr.s, plan.v[j], color="#c2185b")
    a2.set_ylabel("planned speed, m/s")
    a2.set_xlabel("distance from the start/finish line, m")
    for e in els:
        if e.kind == "C":
            for axx in (a1, a2):
                axx.axvspan(e.s0 % L, (e.s0 % L) + (e.s1 - e.s0), color="#ddd", alpha=0.5, lw=0)
            a2.annotate(e.name.split("_")[0], ((e.s0 % L) + 0.5, 0.3), fontsize=8)
    a1.set_title("Elevation and planned speed along the lap (grey = corners)")
    for axx in (a1, a2):
        axx.grid(alpha=0.3)
    fig.tight_layout()
    fig.savefig(os.path.join(a.out, "rr3d_gp_profile.png"))
    plt.close(fig)

    # ---------------- 3. 3D view
    from mpl_toolkits.mplot3d.art3d import Poly3DCollection
    step = 4
    s_idx = np.arange(0, len(tr.center), step)
    nd = 9
    tt = np.linspace(-1, 1, nd)
    P = tr.center[s_idx][:, None, :] + tr.normal[s_idx][:, None, :] * (tt[None, :, None] * tr.w_left[s_idx][:, None, None])
    Z = ter.sample(P[..., 0].ravel(), P[..., 1].ravel())[0].reshape(P.shape[:2])
    MU = ter.sample(P[..., 0].ravel(), P[..., 1].ravel())[6].reshape(P.shape[:2])
    polys, cols = [], []
    for i in range(len(s_idx)):
        i2 = (i + 1) % len(s_idx)
        for k in range(nd - 1):
            q = [(*P[i, k], Z[i, k]), (*P[i2, k], Z[i2, k]), (*P[i2, k + 1], Z[i2, k + 1]), (*P[i, k + 1], Z[i, k + 1])]
            polys.append(q)
            zz = Z[i, k]
            base = np.array([0.33, 0.34, 0.36]) if MU[i, k] > 0.75 else np.array([0.25, 0.6, 0.25])
            cols.append(np.clip(base + zz * 0.9, 0, 1))
    walls = []
    for side in (tr.left, tr.right):
        zs = ter.sample(side[:, 0], side[:, 1])[0]
        for i in range(0, len(side), step):
            i2 = (i + step) % len(side)
            walls.append([(*side[i], zs[i]), (*side[i2], zs[i2]), (*side[i2], zs[i2] + 0.08), (*side[i], zs[i] + 0.08)])
    fig = plt.figure(figsize=(14, 8), dpi=110)
    ax = fig.add_subplot(111, projection="3d")
    ax.add_collection3d(Poly3DCollection(polys, facecolors=cols, edgecolors="none"))
    ax.add_collection3d(Poly3DCollection(walls, facecolors=(0.95, 0.78, 0.1, 0.9), edgecolors="none"))
    ax.set_xlim(tr.center[:, 0].min() - 2, tr.center[:, 0].max() + 2)
    ax.set_ylim(tr.center[:, 1].min() - 2, tr.center[:, 1].max() + 2)
    ax.set_zlim(-0.4, 1.6)
    ax.set_box_aspect((1.6, 1.1, 0.30), zoom=1.35)
    ax.view_init(elev=32, azim=-60)
    ax.set_axis_off()
    ax.set_title("RoboRacer GP: 3D view (heights exaggerated about 4x, barriers drawn low)", fontsize=11)
    fig.tight_layout()
    fig.savefig(os.path.join(a.out, "rr3d_gp_3d.png"))
    plt.close(fig)
    print("previews in", a.out)


if __name__ == "__main__":
    main()
