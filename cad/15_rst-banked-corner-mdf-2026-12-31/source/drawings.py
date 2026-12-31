"""Set-out drawing (plan of the hairpin with the numbers needed to place it on the floor) and the bank profile.

Run:  python drawings.py ../out/drawings
Writes A_setout_plan.png/.pdf, B_bank_profile.png/.pdf, setout_table.csv
"""
import csv
import math
import os
import sys

import numpy as np
import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt

import params as P

D = P.DEG
R_CORNER = P.R_O          # outer corner radius at module joints (wall inner face meets the joint line)
D_WALL = 2171.26          # wall inner face: chord at this distance from the centre (module mid)


def deck_top_h(r, th_deg):
    th = th_deg * D
    return (r - P.R_I) * math.tan(th) + P.T / math.cos(th)


def table():
    rows = []
    n = len(P.HAIRPIN)
    for k in range(n + 1):
        ang = k * P.MODULE_DEG
        phig = min(ang, 180 - ang)          # position on the ramp from the nearer free end
        th = float(P.bank_deg(phig))
        a = ang * D
        rows.append(dict(joint=k, angle_deg=ang, bank_deg=round(th, 2),
                         inner_x=round(P.R_I * math.cos(a)), inner_y=round(P.R_I * math.sin(a)),
                         outer_x=round(R_CORNER * math.cos(a)), outer_y=round(R_CORNER * math.sin(a)),
                         outer_deck_top_mm=round(deck_top_h(R_CORNER, th), 1) if th > 0 else round(P.T, 1),
                         lane_deck_top_mm=round(deck_top_h(1700.0, th), 1) if th > 0 else round(P.T, 1)))
    return rows


def plan(outdir, rows):
    fig, ax = plt.subplots(figsize=(16.5, 11.7))     # A3 landscape
    t = np.linspace(0, math.pi, 400)
    for r, st, lw, lab in [(P.R_I, "-", 1.6, "inner edge R 1210 (deck touches the floor)"),
                           (1700, "--", 1.0, "lane centre R 1700"),
                           (R_CORNER, "-", 1.6, "outer edge R 2190 at the joints")]:
        ax.plot(r * np.cos(t), r * np.sin(t), st, color="k", lw=lw)
    # wall chords (polygonal)
    for k in range(len(P.HAIRPIN)):
        a0, a1 = k * P.MODULE_DEG * D, (k + 1) * P.MODULE_DEG * D
        ax.plot([R_CORNER * math.cos(a0), R_CORNER * math.cos(a1)], [R_CORNER * math.sin(a0), R_CORNER * math.sin(a1)],
                color="#7d3c98", lw=3.5, solid_capstyle="butt")
    cols = {"T1": "#fdebd0", "T2": "#f8c471", "T3": "#e59866", "C": "#cd6155"}
    for k, name in enumerate(P.HAIRPIN):
        m = name.rstrip("'")
        a0, a1 = k * P.MODULE_DEG * D, (k + 1) * P.MODULE_DEG * D
        tt = np.linspace(a0, a1, 30)
        xs = np.concatenate([P.R_I * np.cos(tt), R_CORNER * np.cos(tt[::-1])])
        ys = np.concatenate([P.R_I * np.sin(tt), R_CORNER * np.sin(tt[::-1])])
        ax.fill(xs, ys, color=cols[m], alpha=0.55, lw=0)
        am = (a0 + a1) / 2
        ax.text(1880 * math.cos(am), 1880 * math.sin(am), name, ha="center", va="center", fontsize=15, weight="bold",
                rotation=math.degrees(am) - 90)
        ax.text(1400 * math.cos(am), 1400 * math.sin(am), f"#{k + 1}", ha="center", va="center", fontsize=10,
                color="#444", rotation=math.degrees(am) - 90)
    for r in rows:
        a = r["angle_deg"] * D
        ax.plot([P.R_I * math.cos(a), R_CORNER * math.cos(a)], [P.R_I * math.sin(a), R_CORNER * math.sin(a)], color="k", lw=0.9)
        ax.plot([0, P.R_I * math.cos(a)], [0, P.R_I * math.sin(a)], color="#999", lw=0.4, ls=":")
        ax.text(2420 * math.cos(a), 2420 * math.sin(a),
                f"J{r['joint']}  {r['angle_deg']:.0f}°\nbank {r['bank_deg']:.1f}°\nouter top {r['outer_deck_top_mm']:.0f} mm",
                ha="center", va="center", fontsize=8.5)
    ax.plot(0, 0, "k+", ms=18, mew=2)
    ax.text(0, -110, "CORNER CENTRE (mark this first)", ha="center", va="top", fontsize=11, weight="bold")
    # chord dimensions
    ch_o = 2 * R_CORNER * math.sin(P.MODULE_DEG / 2 * D)
    ch_i = 2 * P.R_I * math.sin(P.MODULE_DEG / 2 * D)
    ax.annotate("", xy=(R_CORNER, 0), xytext=(P.R_I, 0), arrowprops=dict(arrowstyle="<->", lw=1.2))
    ax.text((P.R_I + R_CORNER) / 2, -60, "980 mm (horizontal)", ha="center", va="top", fontsize=10)
    ax.annotate("", xy=(P.R_I, -260), xytext=(0, -260), arrowprops=dict(arrowstyle="<->", lw=1.0))
    ax.text(P.R_I / 2, -290, "R 1210", ha="center", va="top", fontsize=10)
    ax.annotate("", xy=(R_CORNER, -420), xytext=(0, -420), arrowprops=dict(arrowstyle="<->", lw=1.0))
    ax.text(R_CORNER / 2, -450, "R 2190", ha="center", va="top", fontsize=10)
    ax.text(-2900, -380,
            "Set-out checks (tape measure):\n"
            f"  joint to joint along the outer edge: {ch_o:.1f} mm (straight line)\n"
            f"  joint to joint along the inner edge: {ch_i:.1f} mm\n"
            "  every joint line points at the corner centre\n"
            f"  entry joint J0 to exit joint J12 across the centre: {2 * R_CORNER:.0f} mm (outer), {2 * P.R_I:.0f} mm (inner)\n"
            "Car drives counter-clockwise as drawn (mirror the whole plan for a clockwise turn).",
            fontsize=10, va="top", family="monospace",
            bbox=dict(boxstyle="round", fc="white", ec="#888"))
    ax.set_aspect("equal")
    ax.set_xlim(-2900, 2900)
    ax.set_ylim(-1050, 2750)
    ax.axis("off")
    ax.set_title("RST banked corner kit rev A: set-out plan of the 180° hairpin (mm). "
                 "T = transition modules (bank ramps 0→12°), C = constant 12°. Primed = mirror image.",
                 fontsize=12)
    fig.tight_layout()
    for ext in ("png", "pdf"):
        fig.savefig(os.path.join(outdir, f"A_setout_plan.{ext}"), dpi=150)
    plt.close(fig)


def profile(outdir):
    ang = np.linspace(-10, 190, 801)
    phig = np.minimum(np.clip(ang, 0, 180), 180 - np.clip(ang, 0, 180))
    th = P.bank_deg(phig)
    h_out = np.where(th > 0, (R_CORNER - P.R_I) * np.tan(th * D), 0.0)
    fig, ax = plt.subplots(figsize=(11.7, 5.2))
    ax.plot(ang, th, color="#b03a2e", lw=2.2, label="bank angle (deg)")
    lin = np.minimum(np.clip(ang, 0, 180), 180 - np.clip(ang, 0, 180)) / 45 * 12
    ax.plot(ang, np.minimum(lin, 12), color="#999", lw=1, ls="--", label="straight-line ramp, for comparison")
    for k in range(len(P.HAIRPIN) + 1):
        ax.axvline(k * 15, color="#ddd", lw=0.8, zorder=0)
    for k, name in enumerate(P.HAIRPIN):
        ax.text(k * 15 + 7.5, 13.1, name, ha="center", fontsize=9, weight="bold")
    ax.set_xlim(-10, 190)
    ax.set_ylim(0, 14)
    ax.set_xlabel("angle around the corner (deg), module joints every 15°")
    ax.set_ylabel("bank angle (deg)")
    ax2 = ax.twinx()
    ax2.plot(ang, h_out, color="#1f618d", lw=1.4, label="outer edge height, deck underside (mm)")
    ax2.set_ylim(0, 14 / 12 * 208.3)
    ax2.set_ylabel("outer edge height (mm)", color="#1f618d")
    h1, l1 = ax.get_legend_handles_labels()
    h2, l2 = ax2.get_legend_handles_labels()
    ax.legend(h1 + h2, l1 + l2, loc="lower center", fontsize=9, frameon=True)
    ax.set_title("Bank profile: half-cosine ramp over 45° at each end, so the deck surface has no crease anywhere", fontsize=11)
    fig.tight_layout()
    for ext in ("png", "pdf"):
        fig.savefig(os.path.join(outdir, f"B_bank_profile.{ext}"), dpi=150)
    plt.close(fig)


def main(outdir):
    os.makedirs(outdir, exist_ok=True)
    rows = table()
    with open(os.path.join(outdir, "setout_table.csv"), "w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=list(rows[0]))
        w.writeheader()
        w.writerows(rows)
    plan(outdir, rows)
    profile(outdir)
    for r in rows:
        print(r)


if __name__ == "__main__":
    main(sys.argv[1] if len(sys.argv) > 1 else "../out/drawings")
