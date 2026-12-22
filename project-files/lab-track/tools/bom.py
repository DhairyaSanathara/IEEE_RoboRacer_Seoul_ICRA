import os, json, math, numpy as np
from options import OPTIONS; from geom import build
OUT = os.environ.get("OUT", "/home/user/track/out")
SQFT = 10.764
# unit prices INR, Dec 2026 web listings (IndiaMART, Moglix, industrybuying, dealer blogs); +-30%, GST mostly incl.
P = dict(sunpack=150, foot=40, tape_black=120, tape_floor=130, pvc110=750, duct6=850, ply12=2300, ply18=3000, ply6flex=1500,
         batten_m=45, turf_sqft=45, carpet_sqft=35, vinyl_sqft=30, eva_tile=120, hardware=1500, paint=600, sandbag=40)
rows_all = {}
for key, o in OPTIONS.items():
    r = build(o); w = o["width"]; wall = r["wall_len"]*1.08
    feats = o["features"]; rows = []
    def add(item, qty, unit, price, note=""):
        rows.append((item, qty, unit, price, qty*price, note))
    add("Yellow PP sunpack sheet 4 mm, 8x4 ft (cut 4 strips of 300 mm)", math.ceil(wall/9.76), "sheet", P["sunpack"], f"{wall:.0f} m of wall incl. 8% overlap")
    add("Wall feet: 12 mm ply offcut L-brackets or 3D-printed clips, 1 per 0.6 m", math.ceil(wall/0.6), "pc", P["foot"]/2, "ballast with half bricks / sandbags (free in most labs)")
    add("Black PVC tape 48 mm (diagonal stripes, like the competition pipes)", math.ceil(wall/15), "roll", P["tape_black"], "1 roll per ~15 m of wall")
    add("Floor marking tape 48 mm (centerline, start line, open-wall gaps)", math.ceil(r["L"]/20)+1, "roll", P["tape_floor"], "")
    add("Binder clips 51 mm + zip ties (join strips)", 1, "lot", 600, "")
    add("EVA foam tiles 2x2 ft 12 mm (crash pads on hairpin outer walls)", 8 if key=="A" else 12 if key=="B" else 20, "tile", P["eva_tile"], "")
    ply12 = ply18 = flex = batt = 0; turf = carpet = 0; curbs = 0
    for f in feats:
        kind, frac, ln, label, span = f
        ww = w*(span[1]-span[0]) if kind!="open" else 0
        if kind == "ramp_mini": ply12 += ln*ww/2.97*1.25; batt += (ln/0.3+2)*ww + 4*ln
        if kind == "bridge": ply12 += 2*1.98*ww/2.97*1.2; ply18 += 1.2*ww/2.97*1.2; batt += (5.2/0.3+2)*ww + 4*5.2
        if kind == "kicker": ply12 += ln*ww/2.97*1.3; batt += 4*ww + 2*ln
        if kind == "wave": flex += ln*ww/2.97*1.15; ply18 += 0.5; batt += 2*ln
        if kind == "turf": turf += ln*w*SQFT
        if kind == "surface": carpet += ln*w*SQFT
        if kind == "curb": curbs += ln
    if ply12: add("Plywood 12 mm MR/BWR 8x4 (ramp decks, kicker)", math.ceil(ply12), "sheet", P["ply12"], "")
    if ply18: add("Plywood 18 mm 8x4 (bridge top, wave ribs)", math.ceil(ply18), "sheet", P["ply18"], "")
    if flex: add("Flexible ply / 3 mm MDF 8x4 (wave skin)", math.ceil(flex), "sheet", P["ply6flex"], "")
    if batt: add("Pine/sal battens 2x1 inch", math.ceil(batt), "m", P["batten_m"], "")
    if turf: add("Artificial grass 25-35 mm pile", math.ceil(turf), "sq ft", P["turf_sqft"], "")
    if carpet: add("Low-pile carpet / runner (surface change)", math.ceil(carpet), "sq ft", P["carpet_sqft"], "")
    if curbs: add("Curbs: pine half-round 40 mm or split 110 mm PVC + red/white paint", math.ceil(curbs*2)/2, "m", 250, "")
    if ply12 or ply18: add("Screws, wood glue, hinges, anti-slip rubber strip under ramps, sandpaper", 1, "lot", P["hardware"] + (1000 if key=="C" else 0), "")
    add("Obstacle boxes (registration video: avoid obstacles), 2 cardboard boxes 40 cm", 2, "pc", 80, "")
    tot = sum(x[4] for x in rows)
    rows_all[key] = dict(rows=rows, total=tot, wall=wall)
    # upgrade: competition-look pipes on one straight
    up_len = 6.0
    rows_all[key]["upgrade"] = [("110 mm PVC pipe 6 m (SWR/2.5 kgf), 3 stacked, one 6 m straight both sides", 6, "pipe", P["pvc110"], 6*P["pvc110"]),
                                ("6 inch aluminium flexible duct 7.5 m, 2 stacked, on the two tightest hairpins", 4, "piece", P["duct6"], 4*P["duct6"])]
json.dump(rows_all, open(f"{OUT}/bom.json","w"), indent=1)
def md():
    s = ""
    for key, d in rows_all.items():
        o = OPTIONS[key]
        s += f"\n#### {o['name']}: about Rs {round(d['total'],-2):,.0f}\n\n| Item | Qty | Unit | Rs/unit | Rs | Note |\n|---|---:|---|---:|---:|---|\n"
        for it, q, u, p, t, n in d["rows"]:
            s += f"| {it} | {q:g} | {u} | {p:,.0f} | {t:,.0f} | {n} |\n"
        s += f"| **Total** | | | | **{d['total']:,.0f}** | |\n"
    return s
open(f"{OUT}/bom.md","w").write(md())
import csv
with open(f"{OUT}/bom.csv","w",newline="") as fh:
    wr = csv.writer(fh); wr.writerow(["option","item","qty","unit","rs_per_unit","rs_total","note"])
    for key, d in rows_all.items():
        for row in d["rows"]: wr.writerow([key, *row[:4], round(row[4]), row[5]])
        for row in d["upgrade"]: wr.writerow([key+" (optional upgrade)", *row[:4], round(row[4]), ""])
for k, d in rows_all.items(): print(k, round(d["total"]), round(d["wall"],1))
# set-out tables: every 0.5 m along centerline, with wall points
from shapely.geometry import Point
for key, o in OPTIONS.items():
    r = build(o); xy, s = r["xy"], r["s"][:-1]; w = o["width"]
    with open(f"{OUT}/layout_{key}_setout.csv","w") as fh:
        fh.write("point,s_m,center_x_m,center_y_m,left_wall_x_m,left_wall_y_m,right_wall_x_m,right_wall_y_m\n")
        for n, t in enumerate(np.arange(0, s[-1], 0.5)):
            i = np.searchsorted(s, t); i = min(i, len(xy)-1); j = (i+1) % len(xy)
            d = xy[j]-xy[i]; d /= np.linalg.norm(d); nn = np.array([-d[1], d[0]]); p = xy[i]
            L = p + nn*w/2; R = p - nn*w/2
            fh.write(f"{n},{t:.1f},{p[0]:.2f},{p[1]:.2f},{L[0]:.2f},{L[1]:.2f},{R[0]:.2f},{R[1]:.2f}\n")
