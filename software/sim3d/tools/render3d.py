#!/usr/bin/env python3
"""Pictures and videos of a run: top-down shaded terrain, grip surfaces, cars, speed-coloured line.

  python3 tools/render3d.py --track rr3d_hall --scenario race4 --out videos/hall_race4
Writes <out>.png (terrain + planned line coloured by speed) and <out>.mp4 (needs ffmpeg) or <out>.gif.
"""
from __future__ import annotations

import argparse
import os
import shutil
import subprocess
import sys

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.dirname(HERE))
sys.path.insert(0, HERE)
import matplotlib  # noqa: E402

matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402
from matplotlib.colors import LightSource  # noqa: E402

import evaluate3d as E  # noqa: E402
from rr3d.sim import CARS  # noqa: E402


def base(ter, ax):
    h, mu, edge = ter.maps[0], ter.maps[6], ter.maps[7]
    ls = LightSource(azdeg=315, altdeg=35)
    shade = ls.hillshade(h, vert_exag=6, dx=ter.res, dy=ter.res)
    rgb = plt.cm.YlGn_r((mu - 0.3) / 0.7)[..., :3] * (0.45 + 0.55 * shade[..., None])
    rgb[edge < 0] = rgb[edge < 0] * 0.35 + 0.1
    H, W = h.shape
    ext = [ter.x0, ter.x0 + W * ter.res, ter.y0, ter.y0 + H * ter.res]
    ax.imshow(rgb, origin="lower", extent=ext)
    ax.contour(h, levels=np.arange(-0.5, 0.8, 0.08), colors="k", linewidths=0.25, alpha=0.5, origin="lower", extent=ext)
    ax.set_aspect("equal")
    ax.set_xticks([]); ax.set_yticks([])


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--track", default="rr3d_hall")
    ap.add_argument("--car", default="offroad10")
    ap.add_argument("--driver", default="stack3d")
    ap.add_argument("--scenario", default="time_trial")
    ap.add_argument("--stress", default="nominal")
    ap.add_argument("--seed", type=int, default=0)
    ap.add_argument("--laps", type=int, default=2)
    ap.add_argument("--out", default=None)
    ap.add_argument("--fps", type=int, default=25)
    ap.add_argument("--no-video", action="store_true")
    a = ap.parse_args()
    out = a.out or os.path.join(os.path.dirname(HERE), "videos", f"{a.track}_{a.car}_{a.driver}_{a.scenario}")
    os.makedirs(os.path.dirname(out), exist_ok=True)
    ter, tmap, plan = E.get_plan(a.track, a.car, a.driver != "flat")
    cp = CARS[a.car]()
    fig, ax = plt.subplots(figsize=(9, 7), dpi=110)
    base(ter, ax)
    sc = ax.scatter(plan.xy[:, 0], plan.xy[:, 1], c=plan.v, s=3, cmap="plasma")
    fig.colorbar(sc, ax=ax, shrink=0.7, label="planned speed m/s")
    ax.set_title(f"{a.track} ({a.car}): terrain, grip (green = low), planned line, lap {plan.lap_time:.1f} s")
    fig.tight_layout()
    fig.savefig(out + ".png")
    plt.close(fig)
    if a.no_video:
        return
    rec = []
    r = E.run(a.track, a.car, a.driver, a.scenario, a.stress, a.seed, a.laps, 150.0, record=rec)
    step = max(int(round(1 / (0.04 * a.fps))), 1)
    rec = rec[::step]
    tmp = out + "_frames"
    os.makedirs(tmp, exist_ok=True)
    fig, ax = plt.subplots(figsize=(8, 6.4), dpi=90)
    base(ter, ax)
    n = len(rec[0]["cars"])
    cols = ["#e11"] if n == 1 else ["#39f", "#3c6", "#fa0", "#e11"]
    dots = [ax.plot([], [], "o", ms=7, color=cols[i % len(cols)], mec="w")[0] for i in range(n)]
    heads = [ax.plot([], [], "-", lw=2, color=cols[i % len(cols)])[0] for i in range(n)]
    trail, = ax.plot([], [], "-", lw=1, color="#e11", alpha=0.6)
    txt = ax.text(0.01, 0.99, "", transform=ax.transAxes, va="top", color="w", fontsize=10, family="monospace")
    tx, ty = [], []
    fig.tight_layout()
    for k, q in enumerate(rec):
        for i, c in enumerate(q["cars"]):
            dots[i].set_data([c[0]], [c[1]])
            dots[i].set_markersize(11 if c[5] else 7)       # bigger while airborne
            heads[i].set_data([c[0], c[0] + cp.length * np.cos(c[2])], [c[1], c[1] + cp.length * np.sin(c[2])])
        e = q["cars"][-1]
        tx.append(e[0]); ty.append(e[1])
        trail.set_data(tx[-150:], ty[-150:])
        txt.set_text(f"t {q['t']:5.1f} s   ego (red) {q['v']:4.1f} m/s   {q['mode']}{'   AIR' if e[5] else ''}")
        fig.savefig(os.path.join(tmp, f"f{k:05d}.png"))
    plt.close(fig)
    if shutil.which("ffmpeg"):
        subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-framerate", str(a.fps), "-i", os.path.join(tmp, "f%05d.png"),
                        "-pix_fmt", "yuv420p", "-vf", "pad=ceil(iw/2)*2:ceil(ih/2)*2", out + ".mp4"], check=True)
        print("wrote", out + ".mp4", r["status"], r["laps"], "laps")
    else:
        from PIL import Image
        fr = [Image.open(os.path.join(tmp, f)).convert("P", palette=Image.ADAPTIVE) for f in sorted(os.listdir(tmp))[::2]]
        fr[0].save(out + ".gif", save_all=True, append_images=fr[1:], duration=int(2000 / a.fps), loop=0)
        print("wrote", out + ".gif", r["status"], r["laps"], "laps")
    shutil.rmtree(tmp)


if __name__ == "__main__":
    main()
