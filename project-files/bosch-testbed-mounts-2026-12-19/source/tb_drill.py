"""Drilling drawing for the 2 new holes in the Bosch car bottom plate (A4 1:2 dimensioned + A3 1:1 template).
    python tb_drill.py PLATE_OUTLINE_PKL OUTDIR"""
import sys, pickle, numpy as np
import matplotlib; matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.backends.backend_pdf import PdfPages
o = pickle.load(open(sys.argv[1], "rb")); OUT = sys.argv[2]
outer = o["outer"]; inner = [l for l in o["inner"] if np.ptp(l[:, 0]) > 2 or np.ptp(l[:, 1]) > 2]
HOLES = [(-34.3, -62.5, "A (rear)"), (31.7, -62.5, "B (front)")]
SLOTS = [-45.3, -23.3, -1.3, 20.7, 42.7, 64.7]
YEDGE = -66.99

def draw(ax, lw=0.6, dims=True, fs=7):
    c = np.vstack([outer, outer[:1]]); ax.plot(c[:, 0], c[:, 1], "k", lw=lw)
    for l in inner:
        c = np.vstack([l, l[:1]]); ax.plot(c[:, 0], c[:, 1], color="0.35", lw=lw * 0.6)
    for i, xs in enumerate(SLOTS):
        ax.text(xs, 34, str(i + 1), ha="center", va="center", fontsize=fs, color="tab:blue")
    for x, y, n in HOLES:
        ax.add_patch(plt.Circle((x, y), 1.6, fill=False, color="r", lw=lw * 1.5))
        ax.add_patch(plt.Circle((x, y), 3.15, fill=False, color="r", lw=lw * 0.6, ls="--"))
        ax.plot([x - 6, x + 6], [y, y], "r", lw=0.3); ax.plot([x, x], [y - 6, y + 6], "r", lw=0.3)
        ax.text(x, y + 6.5, n, ha="center", fontsize=fs, color="r")
    ax.text(172, 0, "FRONT  +X  ->", fontsize=fs + 1, ha="center", va="center", rotation=-90)
    if dims:
        def dim(p, q, txt, off=(0, 0)):
            ax.annotate("", p, q, arrowprops=dict(arrowstyle="<->", lw=0.5))
            ax.text((p[0] + q[0]) / 2 + off[0], (p[1] + q[1]) / 2 + off[1], txt, fontsize=fs, ha="center", va="center",
                    bbox=dict(fc="w", ec="none", pad=0.5))
        dim((-34.3, -78), (31.7, -78), "66.0 (A to B)", (0, -3))
        dim((-45.3, -86), (-34.3, -86), "11.0", (0, -3)); dim((20.7, -86), (31.7, -86), "11.0", (0, -3))
        for xs in (-45.3, -34.3, 20.7, 31.7): ax.plot([xs, xs], [-88, -67 if xs in (-34.3, 31.7) else 12], color="0.6", lw=0.3, ls=":")
        ax.text(-40, -95, "slot 1 centre to A", fontsize=fs - 1, ha="center"); ax.text(26, -95, "slot 4 centre to B", fontsize=fs - 1, ha="center")
        ax.annotate("4.5 from right edge\n(edge y = -67.0)", (31.7, -64.8), (70, -82), fontsize=fs, arrowprops=dict(arrowstyle="->", lw=0.5))
    ax.set_aspect("equal"); ax.axis("off")

notes = [
 "RR27-TB Bosch test-bed mounts | 2 NEW HOLES in the bottom plate (main tray), right-hand edge. Nothing else is drilled.",
 "View from ABOVE, front to the right, car frame mm (origin mid-wheelbase). Blue numbers = battery-strap slots counted from the rear.",
 "Hole A x = -34.3 (midway between slot 1 and slot 2 centres), Hole B x = +31.7 (midway between slot 4 and 5). Both y = -62.5 = 4.5 mm in from the right edge.",
 "Drill 3.2 mm through (pilot 2.0 mm first). Countersink 90 deg to 6.3 mm dia from the UNDERSIDE, like the stock holes. M3x8 ISO 10642 into the leg insert.",
 "Best: use printed jig RR27-TB-J1 (tongues drop into slots 1+2 for A, 4+5 for B). Battery, battery holder and limiters out first.",
 "Check before drilling: nothing wired under the right edge at these two spots; the motor/ESC end at y = -50, so 12 mm clear.",
 "Dashed circle = countersink 6.3 mm. Spine/transmission tray: NO new holes; the deck reuses the existing spine holes.",
]
with PdfPages(f"{OUT}/RR27-TB_drilling_drawing_bottom_plate.pdf") as pdf:
    # page 1: A4 landscape, scale 1:2
    W, H = 297 / 25.4, 210 / 25.4
    fig = plt.figure(figsize=(W, H))
    ax = fig.add_axes([0, 0, 1, 1]); ax.set_xlim(0, 297); ax.set_ylim(0, 210); ax.axis("off")
    for i, t in enumerate(notes): ax.text(10, 200 - i * 5.2, t, fontsize=6.8, va="top", weight="bold" if i == 0 else "normal")
    ax.text(287, 8, "Scale 1:2 on A4 (print at 100 %)   |   19 Dec 2026   |   cad/13_bosch-testbed-mounts-2026-12-19", fontsize=6, ha="right")
    # drawing area: 1:2 -> 1 mm drawing = 0.5 mm paper
    cx, cy = 150, 85; s = 0.5
    ax2 = fig.add_axes([(cx - 165 * s) / 297, (cy - 105 * s) / 210, 340 * s / 297, 210 * s / 210])
    ax2.set_xlim(-160, 180); ax2.set_ylim(-105, 105); draw(ax2, fs=6)
    ax2.set_aspect("auto")
    pdf.savefig(fig); plt.close(fig)
    # page 2: A3 landscape 1:1 template
    W, H = 420 / 25.4, 297 / 25.4
    fig = plt.figure(figsize=(W, H))
    ax = fig.add_axes([0, 0, 1, 1]); ax.set_xlim(0, 420); ax.set_ylim(0, 297); ax.axis("off")
    ax.text(10, 287, "1:1 TEMPLATE (A3, print at 100 % / 'actual size'). Check the 100 mm bar with a ruler first. "
            "Lay it on the plate (view from above, front to the right), line up the outline and slots, centre-punch A and B.", fontsize=8, va="top")
    ax.plot([20, 120], [15, 15], "k", lw=1.5); ax.text(70, 18, "100 mm check bar", ha="center", fontsize=8)
    ax2 = fig.add_axes([0, 0, 1, 1]); ax2.set_xlim(-190, 230); ax2.set_ylim(-150, 147); draw(ax2, lw=0.5, dims=True, fs=8)
    ax2.set_aspect("auto")
    pdf.savefig(fig); plt.close(fig)
# PNG preview
fig = plt.figure(figsize=(10, 5.5)); ax = fig.add_axes([0, 0, 1, 1]); ax.set_xlim(-160, 180); ax.set_ylim(-100, 90); draw(ax, lw=0.9, fs=9)
fig.savefig(f"{OUT}/RR27-TB_drilling_drawing_preview.png", dpi=150); print("ok")
