import os, json, numpy as np, matplotlib; matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Polygon as MPoly, FancyArrowPatch
from matplotlib.backends.backend_pdf import PdfPages
from shapely.geometry import Polygon, LineString
import ezdxf
from options import OPTIONS
from geom import build, pose_at

OUT = os.environ.get("OUT", "/home/user/track/out"); os.makedirs(OUT, exist_ok=True)
COL = dict(surface="#8d6e63", turf="#43a047", ramp_mini="#1e88e5", bridge="#3949ab", kicker="#e53935",
           wave="#00acc1", curb="#d81b60", open="#ffffff")

def feature_poly(res, w, f):
    kind, frac, ln, label, span = f
    p, d = pose_at(res, frac); n = np.array([-d[1], d[0]])
    lo, hi = span
    a = -w/2 + lo*w; b = -w/2 + hi*w     # lateral offsets, left positive
    c = [p + d*(-ln/2) + n*a, p + d*(ln/2) + n*a, p + d*(ln/2) + n*b, p + d*(-ln/2) + n*b]
    return np.array(c), p, d, n

def draw(key, o, ax, res, big=True):
    W, H = o["room"]; w = o["width"]; drive = res["drive"]
    ax.add_patch(MPoly([(0,0),(W,0),(W,H),(0,H)], closed=True, fc="#f4f4f4", ec="#424242", lw=2.5))
    ax.add_patch(MPoly(np.array(drive.exterior.coords), closed=True, fc="#cfd8dc", ec="none"))
    for r in drive.interiors: ax.add_patch(MPoly(np.array(r.coords), closed=True, fc="#f4f4f4", ec="none"))
    # walls: 3 stacked 110 mm pipes, drawn as thick orange line outside driveable edge
    wall = drive.buffer(0.055, resolution=24)
    rings = [wall.exterior] + list(drive.interiors)
    for r in [wall.exterior]: ax.plot(*r.xy, color="#ff9800", lw=4 if big else 2.5, solid_capstyle="round")
    for r in drive.interiors:
        ir = Polygon(r).buffer(-0.055)
        if not ir.is_empty:
            for g in getattr(ir, "geoms", [ir]): ax.plot(*g.exterior.xy, color="#fbc02d", lw=4 if big else 2.5)
    xy = res["xy"]; ax.plot(*np.vstack([xy, xy[:1]]).T, ls=(0,(6,4)), color="#455a64", lw=1)
    if res["bypass"] is not None: ax.plot(*res["bypass"].T, ls=(0,(6,4)), color="#455a64", lw=1)
    # features
    for i, f in enumerate(o["features"]):
        kind = f[0]
        if kind == "open":
            c, p, d, n = feature_poly(res, w, (kind, f[1], f[2], f[3], (1,1)))
            q1, q2 = p + d*(-f[2]/2) + n*(w/2+0.055), p + d*(f[2]/2) + n*(w/2+0.055)
            ax.plot(*np.array([q1,q2]).T, color="#cfd8dc", lw=7); ax.plot(*np.array([q1,q2]).T, color="#1565c0", lw=1.5, ls="--")
            lp = p + n*(w/2+0.6)
        else:
            c, p, d, n = feature_poly(res, w, f)
            cp = Polygon(c).intersection(drive)
            cp = max(getattr(cp, "geoms", [cp]), key=lambda g: g.area)
            ax.add_patch(MPoly(np.array(cp.exterior.coords), closed=True, fc=COL[kind], ec="k", lw=0.6, alpha=0.85,
                               hatch="////" if kind in ("curb",) else None))
            lp = p
        ax.annotate(f"F{i+1}", lp, ha="center", va="center", fontsize=9 if big else 7, weight="bold",
                    color="k", bbox=dict(boxstyle="circle,pad=0.15", fc="white", ec="k", lw=0.5))
    # start/finish + direction
    p, d = pose_at(res, 0.0); n = np.array([-d[1], d[0]])
    for j in range(8):
        a = -w/2 + j*w/8; b = a + w/8
        q = [p+n*a, p+n*b, p+n*b+d*0.12, p+n*a+d*0.12]
        ax.add_patch(MPoly(q, closed=True, fc="k" if j%2==0 else "white", ec="k", lw=0.3))
    p2, d2 = pose_at(res, 0.02)
    ax.add_patch(FancyArrowPatch(p2 - d2*0.0, p2 + d2*0.9, arrowstyle="-|>", mutation_scale=18, color="#c62828", lw=2))
    ax.text(*(p + n*(w/2+0.35) + d*0.1), "START / FINISH", fontsize=8 if big else 6, ha="center", color="#c62828", weight="bold")
    # pit box / operator area
    ax.set_xlim(-0.6, W+0.6); ax.set_ylim(-0.9, H+0.5); ax.set_aspect("equal")
    ax.set_xticks(np.arange(0, W+0.01, 1)); ax.set_yticks(np.arange(0, H+0.01, 1))
    ax.grid(True, color="#bdbdbd", lw=0.4); ax.tick_params(labelsize=7)
    # dimensions
    ax.annotate("", (0,-0.55), (W,-0.55), arrowprops=dict(arrowstyle="<->", lw=1))
    ax.text(W/2, -0.5, f"room {W:.0f} m", ha="center", va="bottom", fontsize=9, bbox=dict(fc="white", ec="none", pad=1))
    ax.annotate("", (-0.35,0), (-0.35,H), arrowprops=dict(arrowstyle="<->", lw=1))
    ax.text(-0.3, H/2, f"room {H:.0f} m", ha="left", va="center", rotation=90, fontsize=9, bbox=dict(fc="white", ec="none", pad=1))

def stats_text(o, res):
    return (f"Room {o['room'][0]:.0f} x {o['room'][1]:.0f} m | track width {o['width']:.1f} m | centerline lap {res['L']:.1f} m | "
            f"tightest centerline radius {res['Rmin']:.2f} m | wall length {res['wall_len']:.0f} m (outer {res['outer_len']:.0f}, inner {res['inner_len']:.0f})")

summary = {}
for key, o in OPTIONS.items():
    res = build(o)
    fig, ax = plt.subplots(figsize=(14, 9.2) if o["room"][0] > 10 else (12, 9.4))
    draw(key, o, ax, res)
    ax.set_title(f"{o['name']}\n" + stats_text(o, res), fontsize=11, loc="left")
    leg = "\n".join(f"F{i+1}  {f[3]}" for i, f in enumerate(o["features"]))
    leg += "\nOrange line = outer wall, yellow = inner wall (3 stacked 110 mm pipes or ducts, >= 30 cm).\nDashed = centerline. Grid = 1 m. Keep >= 0.3 m walkway between wall and room wall."
    fig.text(0.01, 0.005, leg, fontsize=8.5, va="bottom", family="monospace")
    fig.subplots_adjust(bottom=0.22 if len(o["features"])>5 else 0.19, top=0.9)
    fig.savefig(f"{OUT}/layout_{key}.png", dpi=150); fig.savefig(f"{OUT}/layout_{key}.pdf"); plt.close(fig)
    # centerline csv (f1tenth racetracks format: x_m,y_m,w_tr_right_m,w_tr_left_m)
    with open(f"{OUT}/layout_{key}_centerline.csv", "w") as fh:
        fh.write("# x_m, y_m, w_tr_right_m, w_tr_left_m\n")
        for x, y in res["xy"][::4]: fh.write(f"{x:.3f}, {y:.3f}, {o['width']/2:.3f}, {o['width']/2:.3f}\n")
    # occupancy map 0.05 m/px for sims (f1tenth_gym / slam)
    resm = 0.05; W, H = o["room"]; nx, ny = int(W/resm), int(H/resm)
    from matplotlib.path import Path
    gx, gy = np.meshgrid((np.arange(nx)+0.5)*resm, (np.arange(ny)+0.5)*resm)
    pts = np.c_[gx.ravel(), gy.ravel()]
    free = Path(np.array(res["drive"].exterior.coords)).contains_points(pts)
    for r in res["drive"].interiors: free &= ~Path(np.array(r.coords)).contains_points(pts)
    img = np.where(free.reshape(ny, nx), 254, 0).astype(np.uint8)[::-1]
    plt.imsave(f"{OUT}/layout_{key}_map.png", img, cmap="gray", vmin=0, vmax=255)
    open(f"{OUT}/layout_{key}_map.yaml","w").write(f"image: layout_{key}_map.png\nresolution: {resm}\norigin: [0.0, 0.0, 0.0]\nnegate: 0\noccupied_thresh: 0.65\nfree_thresh: 0.196\n")
    # DXF for floor marking (metres -> mm)
    doc = ezdxf.new("R2010"); doc.units = ezdxf.units.MM; msp = doc.modelspace()
    for nm, c in [("ROOM",8),("WALL_OUTER",30),("WALL_INNER",2),("CENTERLINE",5),("FEATURES",1),("TEXT",7)]: doc.layers.add(nm, color=c)
    mm = lambda a: [(float(x)*1000, float(y)*1000) for x, y in a]
    msp.add_lwpolyline(mm([(0,0),(W,0),(W,H),(0,H)]), close=True, dxfattribs={"layer":"ROOM"})
    msp.add_lwpolyline(mm(res["drive"].exterior.coords), close=True, dxfattribs={"layer":"WALL_OUTER"})
    for r in res["drive"].interiors: msp.add_lwpolyline(mm(r.coords), close=True, dxfattribs={"layer":"WALL_INNER"})
    msp.add_lwpolyline(mm(res["xy"]), close=True, dxfattribs={"layer":"CENTERLINE"})
    if res["bypass"] is not None: msp.add_lwpolyline(mm(res["bypass"]), dxfattribs={"layer":"CENTERLINE"})
    for i, f in enumerate(o["features"]):
        if f[0] == "open": continue
        c, p, d, n = feature_poly(res, o["width"], f)
        msp.add_lwpolyline(mm(c), close=True, dxfattribs={"layer":"FEATURES"})
        msp.add_text(f"F{i+1} {f[3]}", height=80, dxfattribs={"layer":"TEXT"}).set_placement((p[0]*1000, p[1]*1000))
    doc.saveas(f"{OUT}/layout_{key}.dxf")
    summary[key] = dict(name=o["name"], room=o["room"], width=o["width"], lap_m=round(res["L"],1), rmin=round(res["Rmin"],2),
                        wall_m=round(res["wall_len"],1), outer_m=round(res["outer_len"],1), inner_m=round(res["inner_len"],1),
                        drive_area_m2=round(res["area"],1), features=[f[3] for f in o["features"]])
json.dump(summary, open(f"{OUT}/summary.json","w"), indent=1)

# overview sheet: all three on one page at the same scale
fig, axs = plt.subplots(1, 3, figsize=(20, 6.2), gridspec_kw=dict(width_ratios=[8.6, 12.6, 20.6]))
for ax, (key, o) in zip(axs, OPTIONS.items()):
    res = build(o); draw(key, o, ax, res, big=False)
    ax.set_title(f"{key}: room {o['room'][0]:.0f}x{o['room'][1]:.0f} m, width {o['width']} m, lap {res['L']:.0f} m", fontsize=10)
fig.suptitle("Lab test track options (same scale, 1 m grid)", fontsize=13)
fig.tight_layout(); fig.savefig(f"{OUT}/layouts_overview.png", dpi=140); plt.close(fig)
print(json.dumps(summary, indent=1))
