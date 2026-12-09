"""
RoboRacer ICRA 2027 car = the real BFMC 2026 Odysiix car (Final Assembly, unchanged, every
part from the team's own CAD) + only the parts RoboRacer needs, modelled to real sizes.

    python build_rr_from_bfmc.py  BFMC_STL  ZED_PARTS_PKL  OUTDIR

Frames
  Fusion frame : the team's Final Assembly (mm, Y up). Files named *_FUSION_* use it, so they
                 drop into the team's Fusion design at the right place with Insert > Insert Mesh / STEP.
  car frame    : origin on the ground at mid-wheelbase, +X forward, +Y left, +Z up (ROS base_link style).
                 car = (X - X0, -(Z - Z0), Y - Y0)  with X0 = -59.7, Z0 = 260.45, Y0 = ground.

What is added (all new geometry is in car frame here):
  N01 ZED X Mini stereo camera     organisers' own sensor model (autoware_off-road_sim, Apache-2.0)
  N02 ZED bracket                  printed, sits on the BFMC camera holder top (x 33-64, z 141.7)
  N03 front soft bumper            EVA foam 50 mm, follows the BFMC bumper arc
  N04 rear bumper mount + N05 foam printed mount under the chassis tub rear end + 35 mm foam
  N06 e-stop plate on the two rear body posts, N07 22 mm mushroom e-stop, N08 wireless e-stop receiver
  N09 fasteners (ISO 10642 M3 like the BFMC design, ISO 7380 M3, 1/4-20 camera screw)
"""
import os, sys, math, pickle, json
import numpy as np, trimesh, cadquery as cq

STL, ZEDPKL, OUT = sys.argv[1], sys.argv[2], sys.argv[3]
os.makedirs(OUT, exist_ok=True)
X0, Z0 = -59.7, 260.45

# ---------------- BFMC car, untouched ----------------
bf = trimesh.load(STL, process=False)
Y0 = float(bf.vertices[:, 1].min())
def fus_to_car(v): return np.c_[v[:, 0] - X0, -(v[:, 2] - Z0), v[:, 1] - Y0]
def car_to_fus(v): return np.c_[v[:, 0] + X0, v[:, 2] + Y0, Z0 - v[:, 1]]
BV = fus_to_car(bf.vertices); BF = bf.faces

# reference geometry measured from the BFMC mesh (car frame)
CAM_HOLDER_TOP = dict(x0=33.2, x1=64.2, y0=-35.2, y1=34.8, z=141.7)
TUB = dict(x0=-136.9, x1=163.0, zb=24.74)
FRONT_BUMPER_COMP_ZRANGE = (26.74, 44.74)
REAR_POSTS = [(-130.7, -45.2), (-130.7, 48.8)]   # body posts, top z 134.7, ~8 x 10.6 section

new = []  # name, type, cq shape or mesh, color, note
def add(name, typ, shape, color, note):
    new.append(dict(name=name, type=typ, shape=shape, color=color, note=note))

def bs(x0, x1, y0, y1, z0, z1):
    return cq.Workplane("XY").box(x1 - x0, y1 - y0, z1 - z0).translate(((x0 + x1) / 2, (y0 + y1) / 2, (z0 + z1) / 2))

def iso10642_m3(L):   # countersunk head, axis -Z, head top at z=0
    head = cq.Workplane("XY").circle(3.0).workplane(offset=-1.86).circle(1.5).loft().translate((0, 0, 0))
    head = cq.Solid.makeCone(3.0, 1.5, 1.86, cq.Vector(0, 0, 0), cq.Vector(0, 0, -1))
    shank = cq.Solid.makeCylinder(1.5, L - 1.86, cq.Vector(0, 0, -1.86), cq.Vector(0, 0, -1))
    hexs = cq.Workplane("XY").polygon(6, 2.0 / math.cos(math.pi / 6)).extrude(-1.3).val()
    return cq.Workplane().add(head.fuse(shank).cut(hexs))

def iso7380_m3(L):    # button head, sits on z=0, shank -Z
    head = cq.Workplane("XY").circle(2.85).extrude(1.65).edges(">Z").fillet(1.3)
    shank = cq.Workplane("XY").circle(1.5).extrude(-L)
    return head.union(shank).cut(cq.Workplane("XY").polygon(6, 2.0 / math.cos(math.pi / 6)).extrude(1.65).translate((0, 0, 0.6)))

# ---------------- N01 + N02: ZED X Mini on a printed bracket ----------------
H = CAM_HOLDER_TOP
TILT = 8.0                         # deg nose-down, sees the ground 1-2 m ahead on ramps
bx0, bx1 = H["x0"] + 0.5, H["x1"] - 0.5
base = (cq.Workplane("XY").rect(bx1 - bx0, 66).extrude(4).edges("|Z").fillet(4)
        .translate(((bx0 + bx1) / 2, 0, H["z"])))
holes = [(bx0 + 6, -26), (bx0 + 6, 26), (bx1 - 6, -26), (bx1 - 6, 26)]
base = base.cut(cq.Workplane("XY").pushPoints(holes).circle(1.7).extrude(10).translate((0, 0, H["z"] - 1)))
base = base.cut(cq.Workplane("XY").pushPoints(holes).circle(3.1).extrude(2).translate((0, 0, H["z"] + 2.2)))  # cbore
ped_x = (bx0 + bx1) / 2
ped = (cq.Workplane("XZ").polyline([(ped_x - 14, 0), (ped_x + 14, 0), (ped_x + 14, 9 + 28 * math.tan(math.radians(TILT)) / 2),
                                    (ped_x - 14, 9 - 28 * math.tan(math.radians(TILT)) / 2)]).close()
       .extrude(20, both=True).translate((0, 0, H["z"] + 4)))
ped = ped.edges("|Y").fillet(1.0)
gus = None
for y in (-30, 30):
    g = cq.Workplane("XZ").polyline([(ped_x - 14, 0), (ped_x - 14, 8), (ped_x - 4, 0)]).close().extrude(2, both=True).translate((0, y, H["z"] + 4))
    gus = g if gus is None else gus.union(g)
bracket = base.union(ped).union(gus)
bracket = bracket.cut(cq.Workplane("XY").circle(3.4).extrude(40).translate((ped_x, 0, H["z"] - 1)))   # 1/4-20 clearance
add("zed_bracket", "N02_ZED_X_Mini_bracket_PETG", bracket, (0.95, 0.8, 0.1), "NEW printed bracket, 4x M3 into BFMC camera holder")
zed_parts = pickle.load(open(ZEDPKL, "rb"))
allv = np.vstack([v for _, v, _ in zed_parts]); zlo, zhi = allv.min(0), allv.max(0)
zc = np.array([(zlo[0] + zhi[0]) / 2 + 6.0, (zlo[1] + zhi[1]) / 2, zlo[2]])   # mount point under body centre
R = trimesh.transformations.rotation_matrix(math.radians(TILT), [0, 1, 0])
pad_top = H["z"] + 4 + 9
zed_meshes = []
for n, v, f in zed_parts:
    m = trimesh.Trimesh(v - zc, f, process=False); m.apply_transform(R); m.apply_translation([ped_x, 0, pad_top])
    zed_meshes.append(m)
zed = trimesh.util.concatenate(zed_meshes)
add("zed_x_mini", "N01_ZED_X_Mini_stereo_camera", zed, (0.12, 0.12, 0.13),
    "NEW: organisers' 1/10 off-road RoboRacer sensor (3D visual SLAM)")
add("zed_screw", "N09_screw_1-4-20x10", cq.Workplane("XY").circle(5.5).extrude(-3).union(cq.Workplane("XY").circle(3.1).extrude(10))
    .translate((ped_x, 0, H["z"] + 4 + 9 - 10)), (0.7, 0.7, 0.72), "1/4-20 x 10 camera screw")
for i, (x, y) in enumerate(holes):
    add(f"zed_bracket_screw_{i+1}", "N09_ISO7380_M3x8", iso7380_m3(8).translate((x, y, H["z"] + 2.2)), (0.7, 0.7, 0.72), "")

# ---------------- N03: front foam bumper following the BFMC bumper arc ----------------
fb = BV[(BV[:, 0] > 150) & (BV[:, 2] > FRONT_BUMPER_COMP_ZRANGE[0]) & (BV[:, 2] < FRONT_BUMPER_COMP_ZRANGE[1])]
ys = np.linspace(-62, 60, 25)
front = []
for y in ys:
    s = fb[np.abs(fb[:, 1] - y) < 2.5]
    if len(s):
        front.append((float(s[:, 0].max()) + 0.3, float(y)))
front = np.array(front)
k = np.polyfit(front[:, 1], front[:, 0], 2)          # smooth arc x(y)
yy = np.linspace(-64, 62, 40)
inner = [(np.polyval(k, y), y) for y in yy]
outer = [(np.polyval(k, y) + 50.0, y) for y in yy[::-1]]
FOAM_Z0, FOAM_Z1 = 24.0, 56.0
foam = (cq.Workplane("XY").polyline(inner + outer).close().extrude(FOAM_Z1 - FOAM_Z0).translate((0, 0, FOAM_Z0)))
try:
    foam = foam.edges("|Z").fillet(6)
except Exception:
    pass
add("front_foam_bumper", "N03_front_bumper_EVA_foam_50mm", foam, (0.98, 0.55, 0.1),
    "RULE: soft front bumper >= 5 cm. Contact-glued to BFMC sponge holder face + 2 cable ties")
for i, y in enumerate((-35, 35)):
    x_in = np.polyval(k, y)
    tie = (cq.Workplane("YZ").rect(4.8, FOAM_Z1 - FOAM_Z0 + 2.4).rect(3.6, FOAM_Z1 - FOAM_Z0).extrude(64)
           .translate((x_in - 12, y, (FOAM_Z0 + FOAM_Z1) / 2)))
    add(f"front_bumper_tie_{i+1}", "N09_cable_tie_4.8mm", tie, (0.1, 0.1, 0.1), "")

# ---------------- N04/N05: rear bumper ----------------
zt = TUB["zb"]
mount = (bs(-152, -118, -26, 26, zt - 4, zt)
         .union(bs(-155, -151, -46, 46, zt - 4, 56))
         .union(cq.Workplane("XZ").polyline([(-151, zt - 4), (-151, 40), (-135, zt - 4)]).close().extrude(3, both=True).translate((0, -20, 0)))
         .union(cq.Workplane("XZ").polyline([(-151, zt - 4), (-151, 40), (-135, zt - 4)]).close().extrude(3, both=True).translate((0, 20, 0))))
mh = [(-128, -14), (-128, 14)]
mount = mount.cut(cq.Workplane("XY").pushPoints(mh).circle(1.7).extrude(10).translate((0, 0, zt - 6)))
mount = mount.cut(cq.Workplane("XY").pushPoints(mh).circle(3.2).extrude(2).translate((0, 0, zt - 5.01)))
mount = mount.cut(cq.Workplane("YZ").pushPoints([(-30, 40), (30, 40)]).circle(1.7).extrude(10).translate((-158, 0, 0)))
add("rear_bumper_mount", "N04_rear_bumper_mount_PETG", mount, (0.95, 0.8, 0.1),
    "NEW: 2x M3 countersunk into the tub rear (drill 2 x 3.2 mm)")
rfoam = (cq.Workplane("XY").rect(32, 100).extrude(32).edges("|Z").fillet(8).translate((-155 - 16, 0, zt - 2)))
add("rear_foam_bumper", "N05_rear_bumper_EVA_foam_32mm", rfoam, (0.98, 0.55, 0.1),
    "RULE (ICRA 2025): rear bumper at least as high as the front")
for i, (x, y) in enumerate(mh):
    add(f"rear_mount_screw_{i+1}", "N09_ISO10642_M3x10", iso10642_m3(10).rotate((0, 0, 0), (1, 0, 0), 180).translate((x, y, zt - 4)),
        (0.7, 0.7, 0.72), "")

# ---------------- N06-N08: e-stop plate on the rear body posts ----------------
PZ = 124.0
plate = (cq.Workplane("XY").rect(40, 124).extrude(4).edges("|Z").fillet(5).translate((-131, 1.8, PZ)))
plate = plate.cut(cq.Workplane("XY").pushPoints([(x, y) for x, y in REAR_POSTS]).rect(9.0, 11.6).extrude(10).translate((0, 0, PZ - 1)))
plate = plate.cut(cq.Workplane("XY").circle(11.15).extrude(10).translate((-131, 5, PZ - 1)))          # 22.3 mm e-stop hole
plate = plate.union(cq.Workplane("XY").rect(40, 4).extrude(10).translate((-131, 1.8 - 60, PZ - 10)))
plate = plate.union(cq.Workplane("XY").rect(40, 4).extrude(10).translate((-131, 1.8 + 60, PZ - 10)))
add("estop_plate", "N06_estop_plate_PETG", plate, (0.95, 0.8, 0.1), "NEW: slides over the 2 rear body posts, held by body clips")
head = (cq.Workplane("XY").circle(20).extrude(10).edges(">Z").fillet(6).translate((-131, 5, PZ + 4 + 12)))
collar = cq.Workplane("XY").circle(14).extrude(12).translate((-131, 5, PZ + 4))
ring = cq.Workplane("XY").circle(22.5).circle(11.2).extrude(1).translate((-131, 5, PZ + 4))
block = bs(-131 - 15, -131 + 15, 5 - 15, 5 + 15, PZ - 28, PZ).union(cq.Workplane("XY").circle(11).extrude(6).translate((-131, 5, PZ - 6)))
add("estop_head", "N07_estop_22mm_mushroom_head", head.union(collar), (0.85, 0.08, 0.08), "NEW: on-board latching e-stop (cuts motor power)")
add("estop_legend", "N07_estop_legend_ring", ring, (1.0, 0.85, 0.0), "")
add("estop_contact_block", "N07_estop_contact_block", block, (0.15, 0.15, 0.15), "")
rx = bs(-148, -114, -50, -26, PZ + 4, PZ + 18).edges("|Z").fillet(2)
ant = cq.Workplane("XY").circle(1.2).extrude(60).translate((-118, -30, PZ + 18))
add("wireless_estop_rx", "N08_wireless_estop_receiver", rx.union(ant), (0.2, 0.22, 0.25),
    "NEW: independent wireless kill receiver (rule: remote e-stop)")

# ---------------- collision check against the BFMC mesh ----------------
bfm_car = trimesh.Trimesh(BV, BF, process=False)
def as_mesh(s):
    if isinstance(s, trimesh.Trimesh): return s
    sh = s.val() if len(s.vals()) == 1 else cq.Compound.makeCompound(s.vals())
    v, t = sh.tessellate(0.1, 0.2)
    return trimesh.Trimesh(np.array([(p.x, p.y, p.z) for p in v]), np.array(t), process=False)
report = {}
tree = bfm_car.vertices
from scipy.spatial import cKDTree
kd = cKDTree(BV)
for n in new:
    m = as_mesh(n["shape"]); n["mesh"] = m
    lo, hi = m.bounds
    idx = kd.query_ball_point((lo + hi) / 2, r=float(np.linalg.norm(hi - lo) / 2 + 1))
    inside = 0
    if idx and m.is_watertight and not n["type"].startswith("N09"):
        pts = BV[idx]
        sel = np.all((pts > lo + 0.3) & (pts < hi - 0.3), axis=1)
        if sel.any():
            inside = int(m.contains(pts[sel]).sum())
    report[n["name"]] = inside
json.dump(report, open(os.path.join(OUT, "collision_check.json"), "w"), indent=1)
print("collision (BFMC vertices inside new part):", {k: v for k, v in report.items() if v})

# ---------------- exports ----------------
os.makedirs(os.path.join(OUT, "new_parts_step"), exist_ok=True)
os.makedirs(os.path.join(OUT, "new_parts_stl"), exist_ok=True)
asm = cq.Assembly(name="roboracer_additions_car_frame")
asm_f = cq.Assembly(name="roboracer_additions_FUSION_frame")
# car->fusion rigid transform as cq Location: X = x + X0 ; Y = z + Y0 ; Z = Z0 - y   (rotation +90 deg about X, then translate)
loc_f = cq.Location(cq.Vector(X0, Y0, Z0), cq.Vector(1, 0, 0), -90)
seen = set()
for n in new:
    if isinstance(n["shape"], trimesh.Trimesh):
        continue
    sh = n["shape"].val() if len(n["shape"].vals()) == 1 else cq.Compound.makeCompound(n["shape"].vals())
    asm.add(sh, name=n["name"], color=cq.Color(*n["color"]))
    asm_f.add(sh, name=n["name"], color=cq.Color(*n["color"]), loc=loc_f)
    if n["type"] not in seen:
        seen.add(n["type"])
        cq.exporters.export(cq.Workplane().add(sh), os.path.join(OUT, "new_parts_step", n["type"] + ".step"))
        if not n["type"].startswith(("N07", "N08", "N09")):
            cq.exporters.export(cq.Workplane().add(sh), os.path.join(OUT, "new_parts_stl", n["type"] + ".stl"), tolerance=0.03, angularTolerance=0.15)
asm.save(os.path.join(OUT, "RR_additions_car_frame.step"))
asm_f.save(os.path.join(OUT, "RR_additions_FUSION_frame.step"))
zed_f = zed.copy(); zed_f.vertices = car_to_fus(zed.vertices); zed_f.export(os.path.join(OUT, "N01_ZED_X_Mini_FUSION_frame.stl"))
zed.export(os.path.join(OUT, "new_parts_stl", "N01_ZED_X_Mini_stereo_camera.stl"))
# full assembly mesh in Fusion frame: original BFMC triangles untouched + additions
add_mesh_car = trimesh.util.concatenate([n["mesh"] for n in new])
add_f = trimesh.Trimesh(car_to_fus(add_mesh_car.vertices), add_mesh_car.faces, process=False)
full = trimesh.util.concatenate([bf, add_f])
full.export(os.path.join(OUT, "RoboRacer_ICRA2027_FULL_ASSEMBLY_FUSION_frame.stl"))
# keep a compact pickle for render / drawing
pickle.dump(dict(BV=BV, BF=BF, new=[dict(name=n["name"], type=n["type"], color=n["color"], note=n["note"],
                                       V=n["mesh"].vertices, F=n["mesh"].faces) for n in new]),
            open(os.path.join(OUT, "_scene.pkl"), "wb"))
allv = np.vstack([BV] + [n["mesh"].vertices for n in new])
lo, hi = allv.min(0), allv.max(0)
print("envelope car frame L %.1f W %.1f H %.1f" % tuple(hi - lo), lo, hi)
json.dump(dict(envelope_lo=lo.tolist(), envelope_hi=hi.tolist(), X0=X0, Y0=Y0, Z0=Z0,
               parts=[dict(name=n["name"], type=n["type"], note=n["note"], lo=n["mesh"].bounds[0].tolist(), hi=n["mesh"].bounds[1].tolist()) for n in new]),
          open(os.path.join(OUT, "additions.json"), "w"), indent=1)
