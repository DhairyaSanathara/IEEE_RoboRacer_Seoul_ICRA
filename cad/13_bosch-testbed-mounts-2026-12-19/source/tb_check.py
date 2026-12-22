"""Clash check, mass / CoG / rollover / mast-frequency numbers and renders for the RR27-TB kit.
    python tb_check.py BFMC_PKL KEEP_PKL OUTDIR
BFMC_PKL = the split BFMC mesh (tb_split.py), KEEP_PKL = ids of BFMC parts that stay on the car.
"""
import sys, os, json, math, pickle
import numpy as np, trimesh
import matplotlib; matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.collections import PolyCollection

BP, KP, OUT = sys.argv[1], sys.argv[2], sys.argv[3]
d = pickle.load(open(BP, "rb")); V, F, C = d["V"], d["F"], d["comps"]
keep = pickle.load(open(KP, "rb"))
meta = json.load(open(os.path.join(OUT, "parts.json")))
L = meta["layout"]

def box_mesh(x0, x1, y0, y1, z0, z1):
    m = trimesh.creation.box(extents=[x1 - x0, y1 - y0, z1 - z0]); m.apply_translation([(x0 + x1) / 2, (y0 + y1) / 2, (z0 + z1) / 2]); return m

# --------------------------------------------------------------------------- electronics envelopes (new positions)
jx, jy = L["JET_C"]; jz = L["DECK_TOP"] + 3 + L["JET_BOSS"]
pbx, pby = L["PB_X0"], L["PB_Y0"]; pbz = L["DECK_TOP"] + 3 + L["PB_BOSS"]
nz = 77.24 + 3 + 4
fp, rp = L["FRONT_POST"], L["REAR_POST"]
def cam_box(post, h, pitch, facing):
    m = box_mesh(4.0, 29.0, -45, 45, -12.5, 12.5)
    m.apply_transform(trimesh.transformations.rotation_matrix(math.radians(pitch), [0, 1, 0]))
    m.apply_translation([L["PIV_X"] + 2.0 + 25 * math.tan(math.radians(pitch)), 0, 0])
    if facing < 0: m.apply_transform(trimesh.transformations.rotation_matrix(math.pi, [0, 0, 1]))
    m.apply_translation([post[0], post[1], h]); return m
ELEC = {
    "Jetson Orin Nano dev kit (100x79x30)": (box_mesh(jx - 50, jx + 50, jy - 39.5, jy + 39.5, jz, jz + 30.2), 0.0),
    "BFMC power board (63x86x12)": (box_mesh(pbx, pbx + 63, pby, pby + 86, pbz, pbz + 12), 0.0),
    "Nucleo-F401RE (70x82.5x12)": (box_mesh(L["NUC_X0"], L["NUC_X0"] + 70, L["NUC_Y0"], L["NUC_Y0"] + 82.5, nz, nz + 12), 0.0),
    "D435i front": (cam_box(fp, L["CAM_FRONT"]["h"], L["CAM_FRONT"]["pitch"], 1), 0.0),
    "D435i rear": (cam_box(rp, L["CAM_REAR"]["h"], L["CAM_REAR"]["pitch"], -1), 0.0),
    "URM37 (51x22, transducers)": (box_mesh(186.6, 200, -25, 26, 51.7, 73.7), 0.0),
    "BNO085 board": (box_mesh(L["IMU_C"][0] - 12.7, L["IMU_C"][0] + 12.7, L["IMU_C"][1] - 11.43, L["IMU_C"][1] + 11.43, 65.74, 68.5), 0.0),
}

# --------------------------------------------------------------------------- clash check (BFMC kept parts vs new parts + electronics)
newm = {}
for m in meta["meta"]:
    f = os.path.join(OUT, "stl_assy", m["id"] + ".stl")
    if os.path.exists(f) and not m["id"].endswith(("10c", "J1")) and not (m["id"].startswith("RR27-TB-14") and m["id"] not in ("RR27-TB-14-%02d" % L["CAM_FRONT"]["pitch"], "RR27-TB-14-%02d_rear" % L["CAM_REAR"]["pitch"])):
        newm[m["id"]] = trimesh.load(f)
for k, (mm, _) in ELEC.items():
    newm[k] = mm
def sample_comp(i, n=4000):
    fs = C[i][0]; tri = V[F[fs]]
    a = np.linalg.norm(np.cross(tri[:, 1] - tri[:, 0], tri[:, 2] - tri[:, 0]), axis=1) / 2
    k = min(n, max(200, int(a.sum() / 2)))
    idx = np.random.default_rng(0).choice(len(fs), k, p=a / a.sum())
    r = np.random.default_rng(1).random((k, 2)); m = r.sum(1) > 1; r[m] = 1 - r[m]
    t = tri[idx]; pts = t[:, 0] + r[:, :1] * (t[:, 1] - t[:, 0]) + r[:, 1:] * (t[:, 2] - t[:, 0])
    return np.vstack([pts, V[np.unique(F[fs])]])
clash = []
names = list(newm)
for nm in names:
    m = newm[nm]; lo, hi = m.bounds
    for i in keep:
        clo, chi = C[i][1], C[i][2]
        if np.any(chi < lo - 0.2) or np.any(clo > hi + 0.2): continue
        pts = sample_comp(i)
        sel = np.all((pts > lo - 0.2) & (pts < hi + 0.2), axis=1)
        if not sel.any(): continue
        inside = m.contains(pts[sel]) if m.is_watertight else np.zeros(sel.sum(), bool)
        if inside.sum() > 0:
            # penetration depth estimate
            q = pts[sel][inside]
            _, dist, _ = trimesh.proximity.closest_point(m, q)
            clash.append(dict(new=nm, bfmc_comp=int(i), points=int(inside.sum()), max_depth_mm=round(float(dist.max()), 2),
                              bfmc_bbox=[round(float(v), 1) for v in list(clo) + list(chi)]))
# new vs new (electronics against mounts)
for a in range(len(names)):
    for b in range(a + 1, len(names)):
        ma, mb = newm[names[a]], newm[names[b]]
        if np.any(ma.bounds[1] < mb.bounds[0]) or np.any(mb.bounds[1] < ma.bounds[0]): continue
        pts = mb.sample(3000); pts = pts[np.all((pts > ma.bounds[0]) & (pts < ma.bounds[1]), axis=1)]
        if len(pts) and ma.is_watertight:
            ins = ma.contains(pts)
            if ins.sum() > 3:
                _, dist, _ = trimesh.proximity.closest_point(ma, pts[ins])
                clash.append(dict(new=names[a], other=names[b], points=int(ins.sum()), max_depth_mm=round(float(dist.max()), 2)))
json.dump(clash, open(os.path.join(OUT, "clash_check.json"), "w"), indent=1)
print("clashes:", len(clash)); [print(" ", c) for c in clash]

# --------------------------------------------------------------------------- mass model (ESTIMATES unless marked; weigh to confirm)
PETG = 1.27
def printed_mass(pid):
    m = next(x for x in meta["meta"] if x["id"] == pid)
    fill = {"TB-01": 0.62, "TB-10": 0.92}.get(pid[5:10], 0.75)
    return m["volume_cm3"] * PETG * fill, m["centroid"]
def cc(i):  # centroid of a BFMC component (bbox centre)
    return list((C[i][1] + C[i][2]) / 2)
WHEELS = [cc(i) for i in (0, 1, 2429, 2430)]
common = [  # rolling chassis, kept as is (estimates)
    ("Bottom plate 2 mm Al (300x135, cut-outs)", 150, [10, 0.5, 25.7]),
    ("Upper deck / spine 2 mm", 35, [20, 0, 57.7]),
    ("4 wheels + tyres (64 mm)", 4 * 42, None),
    ("Suspension, uprights, shocks, towers (4 corners)", 4 * 55, None),
    ("Front + rear diff / gearboxes", 2 * 70, None),
    ("Centre driveshaft", 20, [3, 0.3, 42.2]),
    ("QuicRun Fusion SE 1800 kV (motor + ESC)", 205, cc(113)),
    ("Servo DL3017", 60, cc(2285)),
    ("Battery 2S 5200 hard case (Pro-Range)", 300, cc(125)),
    ("Battery holder + limiters (BFMC printed)", 30, cc(292)),
    ("Bumper holder + sponge", 45, cc(2778)),
    ("Wiring, connectors, screws", 90, [0, 0, 60]),
]
def expand(rows):
    out = []
    for n, m, p in rows:
        if p is None and "wheels" in n:
            out += [(n, m / 4, w) for w in WHEELS]
        elif p is None and "Suspension" in n:
            out += [(n, m / 4, [w[0] * 0.92, w[1] * 0.75, 40]) for w in WHEELS]
        elif p is None and "diff" in n:
            out += [(n, m / 2, [115.6, 0.5, 38]), (n, m / 2, [-115.6, 0.5, 38])]
        else:
            out.append((n, m, p))
    return out
old_rows = common + [  # the BFMC layout as in the team CAD
    ("Jetson Orin Nano dev kit", 200, [-21, -2, 127]),
    ("Waveshare UPS + 3x18650 (BFMC stack)", 185, [-21, -8, 90]),
    ("BFMC Final Mount tower (printed PETG)", 95, cc(119)),
    ("BFMC power board (outboard, right side)", 50, cc(1641)),
    ("Nucleo-F401RE", 35, cc(2345)),
    ("IMU + BFMC IMU tray", 8, cc(2286)),
    ("D435i front (single camera)", 72, cc(2300)),
    ("Front + rear body posts (printed)", 30, [10, 0, 100]),
]
cam_f = ELEC["D435i front"][0].centroid.tolist(); cam_r = ELEC["D435i rear"][0].centroid.tolist()
new_rows = common + [
    ("Jetson Orin Nano dev kit", 200, ELEC["Jetson Orin Nano dev kit (100x79x30)"][0].centroid.tolist()),
    ("BFMC power board (centred, front half of deck)", 50, ELEC["BFMC power board (63x86x12)"][0].centroid.tolist()),
    ("Nucleo-F401RE", 35, ELEC["Nucleo-F401RE (70x82.5x12)"][0].centroid.tolist()),
    ("IMU BNO085", 3, ELEC["BNO085 board"][0].centroid.tolist()),
    ("D435i front", 72, cam_f),
    ("D435i rear", 72, cam_r),
    ("URM37 ultrasonic", 25, ELEC["URM37 (51x22, transducers)"][0].centroid.tolist()),
    ("RC receiver + kill relay", 25, [0, 52, 85]),
    ("USB cables (2x camera)", 30, [20, -20, 95]),
]
for m in meta["meta"]:
    if m["qty"] > 0 and not m["id"].endswith(("10c", "J1")) and not m["id"].startswith("RR27-TB-14"):
        pm, cen = printed_mass(m["id"])
        new_rows.append((m["id"] + " " + m["name"][:40], pm, cen))
new_rows.append(("RR27-TB-14 wedge front", printed_mass("RR27-TB-14-%02d" % L["CAM_FRONT"]["pitch"])[0], ELEC["D435i front"][0].centroid.tolist()))
for m in meta["meta"]:
    if m["id"].endswith("_rear"):
        pm, cen = printed_mass(m["id"].replace("_rear", "")); cen = m["centroid"]
        new_rows.append((m["id"], pm, cen))
def summary(rows):
    rows = expand(rows); M = sum(r[1] for r in rows)
    c = np.sum([np.array(r[2]) * r[1] for r in rows], axis=0) / M
    return M, c, rows
Mo, co, ro = summary(old_rows); Mn, cn, rn = summary(new_rows)
wb = 231.3; track = 150.5 + 0.0
def stats(M, c):
    front = (c[0] + wb / 2) / wb
    roll = (track / 2) / c[2]
    return dict(mass_g=round(M), cog=[round(v, 1) for v in c], front_pct=round(100 * front, 1),
                left_pct=round(100 * (0.5 + c[1] / track), 1), rollover_g=round(roll, 2))
so, sn = stats(Mo, co), stats(Mn, cn)
same_rows = [r for r in new_rows if not any(k in r[0] for k in ("D435i rear", "_rear", "TB-09", "TB-10b"))]
same_rows = [(n, m, ([p[0], p[1], p[2] - (L["CAM_FRONT"]["h"] - 124.2)] if any(k in n for k in ("D435i front", "TB-11", "TB-12", "TB-14")) else p)) for n, m, p in same_rows]
Ms, cs, rs = summary(same_rows); ss = stats(Ms, cs)
no_cam_old = [r for r in old_rows if "D435i" not in r[0]]; no_cam_new = [r for r in new_rows if not any(k in r[0] for k in ("D435i", "TB-07", "TB-08", "TB-09", "TB-10", "TB-11", "TB-12", "TB-14"))]
Mx, cx_, _ = summary(no_cam_old); My, cy_, _ = summary(no_cam_new)
# yaw inertia about the CoG (point masses; comparison only)
def iz(rows, c):
    return sum(m * ((p[0] - c[0]) ** 2 + (p[1] - c[1]) ** 2) for _, m, p in rows) / 1e9  # kg m^2
so["Izz_kgm2"] = round(iz(ro, co), 4); sn["Izz_kgm2"] = round(iz(rn, cn), 4)
# electronics-only CoG height (what the mounts control)
def sub(rows, keys):
    rr = [r for r in rows if any(k in r[0] for k in keys)]; M = sum(r[1] for r in rr)
    return round(M), round(sum(r[1] * r[2][2] for r in rr) / M, 1)
mast_cases = []
E_petg, I_petg = 1800.0, (20 ** 4 - 15.2 ** 4) / 12 * 0.9   # MPa, mm^4 (8 mm core, 85 % for printed layers)
E_al, I_al = 69000.0, (20 ** 4 - 17 ** 4) / 12
for side, floor, top in (("front", L["FRONT_SOCK_FLOOR"], L["FRONT_SOCK_FLOOR"] + 30), ("rear", L["REAR_SOCK_FLOOR"], L["REAR_SOCK_FLOOR"] + 28)):
    for h in (110, 130, 150, 165, 185, 200, 230, 250):
        Lc = h - top
        if Lc <= 5: continue
        mtip = 0.072 + 0.045
        out = {}
        for mat, EI, lin in (("printed PETG 20x20 tube", E_petg * I_petg, (400 - 231) * 1.27e-3), ("Al tube 20x20x1.5", E_al * I_al, 111 * 2.7e-3)):
            k = 3 * EI / Lc ** 3 * 1000  # N/m
            m_eff = mtip + 0.24 * lin * Lc / 1000
            out[mat] = round(math.sqrt(k / m_eff) / (2 * math.pi))
        mast_cases.append(dict(side=side, camera_centre_h=h, free_length_mm=round(Lc), **out))
ss["Izz_kgm2"] = round(iz(rs, cs), 4)
res = dict(old_bfmc_layout=so, new_tb_layout=sn, new_layout_same_single_camera_as_bfmc=ss,
           without_cameras=dict(old=stats(Mx, cx_), new=stats(My, cy_)), mass_rows_new=[(r[0], round(r[1], 1), [round(v, 1) for v in r[2]]) for r in rn],
           mass_rows_old=[(r[0], round(r[1], 1), [round(v, 1) for v in r[2]]) for r in ro], mast_frequency=mast_cases,
           compute_stack_old=sub(ro, ["Jetson", "UPS", "Final Mount", "power board", "Nucleo"]),
           compute_stack_new=sub(rn, ["Jetson", "power board", "Nucleo", "TB-01", "TB-03", "TB-04", "TB-05"]),
           note="Masses of bought parts are estimates (weigh on the bench). CoG z from the ground. Rollover = (track/2)/CoG height, quasi-static, tyre centre track 150.5 mm.")
json.dump(res, open(os.path.join(OUT, "mass_cog.json"), "w"), indent=1)
print(json.dumps(dict(old=so, new=sn, same_cam=ss, nocam=res["without_cameras"], stack_old=res["compute_stack_old"], stack_new=res["compute_stack_new"]), indent=1))
for c in mast_cases: print(c)

# --------------------------------------------------------------------------- renders (painter's algorithm, 3 views + iso)
def tris_of_comp(i): return V[F[C[i][0]]]
scene = []
rng = np.random.default_rng(0)
for i in keep:
    T = tris_of_comp(i)
    scene.append((T, (0.62, 0.63, 0.66)))
COL = {"TB-01": (0.10, 0.45, 0.85), "TB-02": (0.10, 0.45, 0.85), "TB-03": (0.95, 0.55, 0.10), "TB-04": (0.95, 0.55, 0.10),
       "TB-05": (0.95, 0.55, 0.10), "TB-06": (0.85, 0.15, 0.15), "TB-07": (0.10, 0.65, 0.35), "TB-08": (0.10, 0.65, 0.35),
       "TB-09": (0.10, 0.65, 0.35), "TB-10": (0.15, 0.15, 0.18), "TB-11": (0.55, 0.25, 0.75), "TB-12": (0.55, 0.25, 0.75), "TB-13": (0.95, 0.55, 0.10)}
for nm, m in newm.items():
    col = next((v for k, v in COL.items() if k in nm), (0.25, 0.25, 0.28))
    if nm in ELEC: col = (0.2, 0.75, 0.2) if "Jetson" in nm else ((0.1, 0.1, 0.1) if "D435" in nm else (0.15, 0.5, 0.15))
    scene.append((m.vertices[m.faces], col))
def render(fn, view, title, xlim=None, ylim=None, size=(16, 9)):
    allT = np.concatenate([s[0] for s in scene]); cols = np.concatenate([np.tile(s[1], (len(s[0]), 1)) for s in scene])
    if view == "side":   P = allT[:, :, [0, 2]]; depth = -allT[:, :, 1].mean(1); n_ax = 1
    elif view == "top":  P = allT[:, :, [0, 1]]; depth = allT[:, :, 2].mean(1); n_ax = 2
    elif view == "front": P = allT[:, :, [1, 2]] * [-1, 1]; depth = allT[:, :, 0].mean(1); n_ax = 0
    elif view == "rear": P = allT[:, :, [1, 2]]; depth = -allT[:, :, 0].mean(1); n_ax = 0
    else:
        az, el = math.radians(-40), math.radians(28)
        R1 = np.array([[math.cos(az), -math.sin(az), 0], [math.sin(az), math.cos(az), 0], [0, 0, 1]])
        R2 = np.array([[1, 0, 0], [0, math.cos(el), -math.sin(el)], [0, math.sin(el), math.cos(el)]])
        Q = allT @ R1.T @ R2.T
        P = Q[:, :, [0, 2]]; depth = Q[:, :, 1].mean(1) * -1
    nrm = np.cross(allT[:, 1] - allT[:, 0], allT[:, 2] - allT[:, 0]); nrm /= (np.linalg.norm(nrm, axis=1)[:, None] + 1e-9)
    light = np.array([0.35, 0.45, 0.82]); shade = 0.45 + 0.55 * np.abs(nrm @ light)
    fc = np.clip(cols * shade[:, None], 0, 1)
    o = np.argsort(depth)
    fig, ax = plt.subplots(figsize=size)
    ax.add_collection(PolyCollection(P[o], facecolors=fc[o], edgecolors="none", antialiased=False))
    ax.autoscale(); ax.set_aspect("equal")
    if xlim: ax.set_xlim(*xlim)
    if ylim: ax.set_ylim(*ylim)
    ax.set_title(title, fontsize=13); ax.grid(True, lw=0.3, alpha=0.5)
    plt.tight_layout(); plt.savefig(os.path.join(OUT, "renders", fn), dpi=110); plt.close(fig)
os.makedirs(os.path.join(OUT, "renders"), exist_ok=True)
render("01_iso.png", "iso", "RR27-TB open mount kit on the Bosch test car (blue = frame, orange = trays, green = nose/saddle, purple = camera rigs)")
render("02_side.png", "side", "Side view (x forward, z up, mm). Grey = Bosch car parts that stay; colours = new kit + electronics")
render("03_top.png", "top", "Top view (x forward, y left, mm)")
render("04_front.png", "front", "Front view (mm)")
render("05_rear.png", "rear", "Rear view (mm)")
print("renders done")
