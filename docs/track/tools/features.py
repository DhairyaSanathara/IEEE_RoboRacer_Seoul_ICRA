import os, numpy as np, matplotlib; matplotlib.use("Agg"); import matplotlib.pyplot as plt
OUT = os.environ.get("OUT", "/home/user/track/out")
fig, axs = plt.subplots(4, 2, figsize=(15, 21)); axs = axs.ravel()
def prof(ax, x, y, title, notes, xl=None, yl=0.45):
    ax.fill_between(x, 0, y, color="#c8a165", ec="k", lw=1)
    ax.axhline(0, color="k", lw=2); ax.set_title(title, fontsize=11, loc="left", weight="bold")
    ax.set_ylim(-0.08, yl); ax.set_xlim(xl or (x.min()-0.2, x.max()+0.2)); ax.grid(True, lw=0.3)
    ax.set_xlabel("m   (vertical scale exaggerated)", fontsize=8); ax.set_ylabel("m")
    ax.text(0.0, -0.32, notes, transform=ax.transAxes, va="top", fontsize=8.5, family="monospace")
def topflat(h, slope, top):
    run = h*slope; x = np.array([0, run, run+top, 2*run+top]); y = np.array([0, h, h, 0]); return x, y, run
for i, (h, top, t) in enumerate([(0.10, 0.6, "R1  Top-flat ramp 0.10 m (Option A/B), slopes 1:8 = 7.1 deg"),
                                 (0.17, 0.6, "R2  Top-flat ramp 0.17 m (mini ramp height of the organisers' sim), 1:8")]):
    x, y, run = topflat(h, 8, top)
    prof(axs[i], x, y, t, f"height {h*1000:.0f} mm, ramp run {run:.2f} m each side, top {top} m\n"
        f"total length {x[-1]:.2f} m, width = track width or half\n12 mm ply deck on 2x1\" battens, ribs every 0.3 m\n"
        "chamfer the entry lip to 2 mm (sand/glue a feather strip)", yl=0.4)
    for xx, yy in zip(x, y): axs[i].plot(xx, yy, "ko", ms=3)
x, y, run = topflat(0.25, 1/np.tan(np.deg2rad(7.2)), 1.2)
prof(axs[2], x, y, "R3  Bridge 0.25 m, 7.2 deg (ICRA 2026 bridge angle; theirs was 0.5 m high, 2.5 m top)",
     f"height 250 mm, run {run:.2f} m each side, top 1.2 m, total {x[-1]:.2f} m\nside barriers 150 mm on both edges of the top\n18 mm ply top (it carries people), 12 mm ramps\nbuild in 3 bolt-together modules (up / top / down)", yl=0.45)
xx = np.linspace(0, 2.4, 400); A = 0.04
prof(axs[3], xx, A/2*(1-np.cos(2*np.pi*xx/0.8)), "W1  Wave panel: 3 humps, 40 mm high, 0.8 m pitch",
     "y = h/2 (1 - cos(2 pi x / 0.8)),  h = 40 mm (60 mm option)\nmax slope 9 deg; ribs cut on CNC/jigsaw from 18 mm ply\nskin: 4-6 mm flexible ply or 3 mm MDF screwed to ribs\nlength 2.4 m, width = track width", yl=0.2)
xk = np.array([0, 0.40, 0.60, 0.68]); yk = np.array([0, 0.08, 0.08, 0.0])
prof(axs[4], xk, yk, "K1  Kicker / jump 0.08 m (half width), 1:5 face",
     "face 1:5 (11 deg) 0.40 m, top 0.20 m, back 45 deg chamfer\nfirst try at walking speed; car lands on flat floor\nleave the other half of the lane flat (choice for the planner)\n0.10 m version for Option C: face 0.50 m", yl=0.2)
xc = np.linspace(0, 0.2, 50); yc = 0.04*np.sin(np.pi*xc/0.2)
prof(axs[5], xc, yc, "C1  Curb 40 mm x 200 mm, red/white 200 mm blocks",
     "half-round or triangle profile; pine strip or\nhalf of a 110 mm PVC pipe cut lengthwise + foam fill\nscrew/tape to floor; paint red/white (camera cue)", yl=0.12)
# wall cross-section
ax = axs[6]; ax.set_title("WALL options (cross-section, all >= 300 mm high)", fontsize=11, loc="left", weight="bold")
ax.axhline(0, color="k", lw=2)
for k in range(3): ax.add_patch(plt.Circle((0.2, 0.055+0.11*k), 0.055, fc="#ffb300", ec="k"))
ax.text(0.2, 0.36, "3 x 110 mm PVC\n(330 mm)", ha="center", fontsize=8)
for k in range(2): ax.add_patch(plt.Circle((0.6, 0.075+0.15*k), 0.075, fc="#cfd8dc", ec="k", hatch="---"))
ax.text(0.6, 0.36, "2 x 150 mm (6\")\nalu duct (300 mm)", ha="center", fontsize=8)
ax.add_patch(plt.Rectangle((1.0, 0), 0.006, 0.30, fc="#fdd835", ec="k")); ax.add_patch(plt.Polygon([(1.006,0),(1.12,0),(1.006,0.12)], fc="#c8a165", ec="k"))
ax.add_patch(plt.Rectangle((1.06, 0), 0.06, 0.05, fc="#9e9e9e", ec="k"))
ax.text(1.05, 0.36, "4 mm sunpack strip\n300 mm + ply L-foot\n+ half brick", ha="center", fontsize=8)
ax.add_patch(plt.Rectangle((1.35, 0), 0.4, 0.40, fc="#d7b48a", ec="k")); ax.text(1.55, 0.43, "cardboard box\n(ICRA 2026 used these)", ha="center", fontsize=8)
ax.set_xlim(0, 1.9); ax.set_ylim(-0.05, 0.55); ax.set_aspect("equal"); ax.set_xlabel("m"); ax.grid(True, lw=0.3)
# clearance
ax = axs[7]; ax.set_title("CLEARANCE check: what angle change can your car take?", fontsize=11, loc="left", weight="bold")
h = np.linspace(0.01, 0.05, 50)
for L, c in [(0.26, "#e53935"), (0.30, "#fb8c00"), (0.335, "#1e88e5")]:
    ax.plot(h*1000, np.degrees(2*np.arctan(2*h/L)), color=c, label=f"break-over, wheelbase {L} m")
for ov, c in [(0.08, "#6d4c41"), (0.12, "#8e24aa")]:
    ax.plot(h*1000, np.degrees(np.arctan(h/ov)), ls="--", color=c, label=f"approach, bumper {ov*1000:.0f} mm ahead of tyre")
ax.axhline(7.1, color="k", lw=0.8, ls=":"); ax.text(11, 7.4, "1:8 ramp (7.1 deg)", fontsize=8)
ax.axhline(11.3, color="k", lw=0.8, ls=":"); ax.text(11, 11.6, "1:5 kicker (11.3 deg)", fontsize=8)
ax.set_xlabel("ground clearance (or bumper height) mm"); ax.set_ylabel("max angle change, deg"); ax.legend(fontsize=7.5); ax.grid(True, lw=0.3)
ax.text(0.99, 0.02, "measure your car; if a line is under the ramp angle,\nadd a transition strip or raise the car", transform=ax.transAxes, ha="right", fontsize=8)
fig.suptitle("Lab track: feature build drawings (side profiles, not to the same scale)", fontsize=14)
fig.subplots_adjust(hspace=0.75, wspace=0.18, top=0.95, bottom=0.04, left=0.06, right=0.98); fig.savefig(f"{OUT}/features.png", dpi=130); fig.savefig(f"{OUT}/features.pdf")
