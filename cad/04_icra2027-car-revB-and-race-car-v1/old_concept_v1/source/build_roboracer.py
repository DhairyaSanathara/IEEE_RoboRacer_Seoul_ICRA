"""
RoboRacer ICRA 2027 car (team Odysiix): the BFMC 2026 car adapted to IEEE RoboRacer rules
for the 3D off-road race in Seoul.

    python build_roboracer.py     -> STEP assembly, per-part STEP, STL of made parts, parts_list.csv, rule_check.csv

The BFMC car (wheelbase 231, track 150, 64 mm tyres, 349 mm long) is below every RoboRacer
size band, so the chassis changes to a 1/10 4WD off-road chassis (Traxxas Slash 4x4 class).
The BFMC idea of a two-level electronics stack, low battery, and front camera is kept.

Car frame: origin on the ground at mid-wheelbase, +X forward, +Y left, +Z up, mm.
Values marked # VERIFY come from datasheets or rules that are not final for 2027.
"""
import csv, math, os
import cadquery as cq

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.environ.get("OUT", os.path.dirname(HERE))
for d in ("step", "stl"):
    os.makedirs(os.path.join(OUT, d), exist_ok=True)

# ---------------- chassis (1/10 off-road, rule-reference size) ----------------
WB = 325.0            # VERIFY  Slash 4x4 ~324; organiser 'roboracer_offroad' sim car 325
TRACK = 255.0         # VERIFY  centre-to-centre (organiser sim car 255)
WHEEL_D = 110.0       # VERIFY  organiser sim car wheel radius 55
WHEEL_W = 45.0
AXLE_Z = WHEEL_D / 2
XF, XR, YW = WB / 2, -WB / 2, TRACK / 2
PLATE_Z = 38.0        # underside of chassis tub (ground clearance on ramps; BFMC had ~24)
DECK1_Z = 100.0       # top of main electronics deck
DECK_T = 4.0
DECK2_Z = 165.0       # top of upper deck (camera + transmitter spot)
CAGE_TOP = 300.0      # roll-hoop top
# ---------------- bought parts ----------------
LIDAR = dict(name="Livox Mid-360 3D LiDAR", d=65.0, h=65.0)            # VERIFY
CAM = dict(name="Stereo camera (ZED X Mini class)", l=33.0, w=95.0, h=37.0)  # VERIFY
JETSON = dict(l=100.0, w=80.0, h=35.0)   # BFMC compute board carried over (100 x 80 measured on BFMC STL)
VESC = dict(l=70.0, w=42.0, h=16.0)      # VERIFY Trampa VESC 6 MkVI
BATT = dict(l=155.0, w=47.0, h=40.0)     # VERIFY 4S 5000 mAh hard case
SIG = dict(x=120.0, y=120.0, z0=100.0, z1=300.0)   # LiDAR signature box, 2D-race rule
TX = dict(l=120.0, w=80.0)               # timing transmitter spot, 2D-race rule

parts = []
def add(name, ptype, shape, color, kind, alpha=1.0, note=""):
    parts.append(dict(name=name, ptype=ptype, shape=shape, color=color, kind=kind, alpha=alpha, note=note))

def box(lx, ly, lz, c): return cq.Workplane("XY").box(lx, ly, lz).translate(c)
def bs(x0, x1, y0, y1, z0, z1): return box(x1 - x0, y1 - y0, z1 - z0, ((x0 + x1) / 2, (y0 + y1) / 2, (z0 + z1) / 2))
def cyl_z(r, z0, z1, x, y): return cq.Workplane("XY").circle(r).extrude(z1 - z0).translate((x, y, z0))
def cyl_y(r, y0, y1, x, z): return cq.Workplane("XZ").circle(r).extrude(-(y1 - y0)).translate((x, y0, z))
def along(s, p0, p1):
    dx, dy, dz = (p1[i] - p0[i] for i in range(3)); L = math.dist(p0, p1)
    ang = math.degrees(math.acos(max(-1, min(1, dz / L))))
    if ang > 1e-6 and abs(dx) + abs(dy) > 1e-9: s = s.rotate((0, 0, 0), (-dy, dx, 0), ang)
    return s.translate(p0)
def rod(p0, p1, r): return along(cq.Workplane("XY").circle(r).extrude(math.dist(p0, p1)), p0, p1)
def tube(p0, p1, r, t=1.5):
    L = math.dist(p0, p1)
    return along(cq.Workplane("XY").circle(r).circle(r - t).extrude(L), p0, p1)

BLACK, DGREY, ALU, CF = (0.1, 0.1, 0.1), (0.25, 0.25, 0.26), (0.75, 0.76, 0.78), (0.16, 0.16, 0.17)
ORANGE, PRINT, FOAM, RED = (0.93, 0.42, 0.13), (0.15, 0.45, 0.85), (0.95, 0.78, 0.2), (0.85, 0.1, 0.1)

# ---------------- wheels ----------------
def tyre():
    R = WHEEL_D / 2
    t = cq.Workplane("XZ").circle(R - 5).extrude(WHEEL_W / 2, both=True).edges().fillet(10)
    t = t.cut(cq.Workplane("XZ").circle(36).extrude(WHEEL_W, both=True))
    lugs = None
    for row, yo in ((0, WHEEL_W / 4), (1, -WHEEL_W / 4)):
        for i in range(18):
            l = (cq.Workplane("XY").box(12, WHEEL_W / 2 - 3, 8).translate((0, yo, R - 5))
                 .rotate((0, 0, 0), (0, 1, 0), 20.0 * (i + 0.5 * row)))
            lugs = l if lugs is None else lugs.union(l)
    return t.union(lugs)
def rim():
    r = cq.Workplane("XZ").circle(36).extrude((WHEEL_W - 8) / 2, both=True)
    r = r.cut(cq.Workplane("XZ").circle(30).extrude(8).translate((0, (WHEEL_W - 8) / 2 + 0.01, 0)))
    for i in range(6):
        r = r.union(cq.Workplane("XY").box(7, 8, 26).translate((0, (WHEEL_W - 8) / 2 - 4, 17)).rotate((0, 0, 0), (0, 1, 0), i * 60))
    return r.union(cyl_y(10, (WHEEL_W - 8) / 2 - 8, (WHEEL_W - 8) / 2 + 2, 0, 0))
T, RL = tyre(), rim()
RR = RL.mirror("XZ")
for tag, x, y in (("FL", XF, YW), ("FR", XF, -YW), ("RL", XR, YW), ("RR", XR, -YW)):
    add(f"tyre_{tag}", "W01_tyre_110", T.translate((x, y, AXLE_Z)), BLACK, "bought")
    add(f"rim_{tag}", "W02_rim", (RL if y > 0 else RR).translate((x, y, AXLE_Z)), DGREY, "bought")

# ---------------- chassis kit ----------------
tub = cq.Workplane("XY").rect(430, 110).extrude(4).edges("|Z").fillet(25).translate((0, 0, PLATE_Z))
tub = tub.union(bs(-150, 150, 51, 55, PLATE_Z, PLATE_Z + 30)).union(bs(-150, 150, -55, -51, PLATE_Z, PLATE_Z + 30))
add("chassis_tub", "C01_chassis_tub", tub, DGREY, "chassis")
add("skid_plate", "C02_skid_plate_printed", bs(-200, 200, -48, 48, PLATE_Z - 4, PLATE_Z), PRINT, "fab",
    note="NEW: 4 mm skid plate, protects tub on ramps and kerbs")
for tag, x in (("front", XF), ("rear", XR)):
    sx = 1 if x > 0 else -1
    add(f"diff_{tag}", "C03_diff", box(46, 80, 48, (x, 0, AXLE_Z)).edges("|Y").fillet(8), (0.18, 0.18, 0.19), "chassis")
    for s in (1, -1):
        n = "L" if s > 0 else "R"
        add(f"axle_{tag}_{n}", "C04_cv_axle", rod((x, s * 40, AXLE_Z), (x, s * (YW - 16), AXLE_Z), 4.5), ALU, "chassis")
        add(f"hub_{tag}_{n}", "C05_hub_carrier", box(20, 16, 48, (x, s * (YW - 20), AXLE_Z)).edges("|Y").fillet(4), (0.2, 0.2, 0.21), "chassis")
        pts = [(x - 30, s * 40), (x + 30, s * 40), (x + 10, s * (YW - 24)), (x - 10, s * (YW - 24))]
        add(f"arm_{tag}_{n}", "C06_lower_arm", cq.Workplane("XY").polyline(pts).close().extrude(8).translate((0, 0, 36)),
            (0.17, 0.17, 0.18), "chassis")
        p0, p1 = (x - sx * 6, s * (YW - 36), 44), (x - sx * 26, s * 55, 150)
        L = math.dist(p0, p1)
        sh = (cq.Workplane("XY").circle(8).extrude(L * 0.55).translate((0, 0, L * 0.45))
              .union(cq.Workplane("XY").circle(2.5).extrude(L * 0.5))
              .union(cq.Workplane("XY").circle(11).extrude(3).translate((0, 0, L * 0.45))))
        add(f"shock_{tag}_{n}", "C07_long_travel_shock", along(sh, p0, p1), (0.85, 0.3, 0.15), "chassis",
            note="CHANGED: long-travel oil shocks for ramps (BFMC: short on-road shocks)")
    tw = (cq.Workplane("YZ").polyline([(-70, 0), (70, 0), (60, 70), (-60, 70)]).close().extrude(5)
          .translate((x - sx * 26 - 2.5, 0, 82)))
    add(f"shock_tower_{tag}", "C08_shock_tower", tw, CF, "chassis")
add("motor", "C09_motor_brushless", cyl_y(18, -30, 30, 30, 62), ALU, "bought", note="Velineon 3500 class, 4S")
add("spur_cover", "C10_spur_cover", cyl_y(30, 30, 38, 18, 58), BLACK, "chassis")
add("servo", "C11_steering_servo_hv", box(22, 42, 40, (XF - 70, 0, 70)), (0.16, 0.24, 0.6), "bought",
    note="CHANGED: high-torque metal-gear servo (off-road loads)")
add("centre_shaft", "C12_centre_driveshaft", rod((XR + 25, 0, 52), (XF - 25, 0, 52), 5), ALU, "chassis")

# ---------------- bumpers (rule: soft, >= 5 cm, must not fall off) ----------------
fb = (cq.Workplane("XY").rect(60, 240).extrude(50).edges("|Z").fillet(18)
      .translate((XF + 85 + 30, 0, 40)))
add("front_bumper_foam", "F01_front_bumper_foam_60mm", fb, FOAM, "fab",
    note="CHANGED: 60 mm EVA foam bumper (rule: soft >= 5 cm). BFMC had a hard printed bumper")
add("front_bumper_mount", "F02_front_bumper_mount", bs(XF + 58, XF + 85, -60, 60, 45, 85).cut(
    bs(XF + 63, XF + 86, -45, 45, 50, 80)), PRINT, "fab")
rb = cq.Workplane("XY").rect(30, 220).extrude(50).edges("|Z").fillet(10).translate((XR - 80 - 15, 0, 40))
add("rear_bumper_foam", "F03_rear_bumper_foam", rb, FOAM, "fab", note="NEW: rear bumper as high as front")
add("rear_bumper_mount", "F04_rear_bumper_mount", bs(XR - 80, XR - 58, -55, 55, 50, 80), PRINT, "fab")

# ---------------- battery, decks, electronics ----------------
add("battery_4S", "E01_lipo_4S_hardcase", bs(-80, 75, -23.5, 23.5, PLATE_Z + 4, PLATE_Z + 4 + BATT["h"]),
    (0.15, 0.15, 0.55), "bought", note="CHANGED: 4S hard-case LiPo low in the tub (rule: max 4S for drive)")
add("battery_strap", "E02_battery_strap", bs(-20, 0, -30, 30, PLATE_Z + 44, PLATE_Z + 46), BLACK, "bought")
d1 = cq.Workplane("XY").rect(250, 200).extrude(DECK_T).edges("|Z").fillet(15).translate((0, 0, DECK1_Z - DECK_T))
d1 = d1.cut(cq.Workplane("XY").pushPoints([(x, y) for x in (-75, 0, 75) for y in (-75, 75)]).slot2D(40, 10)
            .extrude(10).translate((0, 0, DECK1_Z - 8)))
add("main_deck", "B01_main_deck_cf3_or_printed", d1, CF, "fab", note="CHANGED: 250 x 200 deck between the shock towers (BFMC ~250 x 135)")
for i, (x, y) in enumerate([(110, 45), (110, -45), (-110, 45), (-110, -45), (30, 50), (30, -50)]):
    add(f"deck_standoff_{i+1}", "H01_standoff_M3_deck1", cq.Workplane("XY").polygon(6, 6.35).extrude(DECK1_Z - DECK_T - PLATE_Z - 4)
        .translate((x, y, PLATE_Z + 4)), ALU, "fastener")
# compute (carried over from BFMC) under the cage, centred
JX = -20.0
add("jetson_carrier", "E03_compute_board_from_BFMC", bs(JX - 50, JX + 50, -40, 40, DECK1_Z + 6, DECK1_Z + 8), (0.1, 0.35, 0.15), "bought",
    note="KEPT: BFMC compute board (100 x 80)")
sink = bs(JX - 30, JX + 30, -30, 30, DECK1_Z + 8, DECK1_Z + 13)
for k in range(12):
    sink = sink.union(bs(JX - 30, JX + 30, -29 + k * 5, -27.6 + k * 5, DECK1_Z + 13, DECK1_Z + 33))
add("jetson_heatsink", "E04_heatsink_fan", sink, ALU, "bought")
add("vesc", "E05_vesc", bs(45, 45 + VESC["l"], -21, 21, DECK1_Z, DECK1_Z + VESC["h"]), ORANGE, "bought",
    note="CHANGED: VESC with IMU replaces the BFMC motor driver (RoboRacer standard, ERPM odometry)")
add("power_board", "E06_power_board_12V_5V", bs(-120, -80, -45, -5, DECK1_Z, DECK1_Z + 18), ORANGE, "bought")
add("imu", "E07_imu_at_cog", bs(80, 100, 45, 65, DECK1_Z, DECK1_Z + 8), (0.2, 0.5, 0.2), "bought",
    note="NEW: separate IMU near CoG for 3D pose on ramps")
add("wifi_estop_rx", "E08_wireless_estop_receiver", bs(-120, -90, 15, 45, DECK1_Z, DECK1_Z + 15), (0.3, 0.3, 0.3), "bought",
    note="NEW: independent wireless e-stop receiver (rule: remote kill switch)")
# electronics splash cover (turf, dust)
cov = bs(-125, 42, -95, 95, DECK1_Z, DECK1_Z + 50).cut(bs(-121, 38, -91, 91, DECK1_Z - 1, DECK1_Z + 46))
cov = cov.cut(cq.Workplane("XZ").pushPoints([(x, DECK1_Z + 25) for x in (-100, -70, -40, -10, 20)])
              .slot2D(20, 6, 90).extrude(-200).translate((0, 100, 0)))
add("splash_cover", "B02_electronics_splash_cover", cov, PRINT, "fab", alpha=0.45,
    note="NEW: vented printed cover keeps turf and dust off the electronics")

# upper front deck: transmitter spot (nothing on top) + stereo camera at its front
d2 = cq.Workplane("XY").rect(150, 160).extrude(DECK_T).edges("|Z").fillet(10).translate((125, 0, DECK2_Z - DECK_T))
add("upper_front_deck", "B03_upper_front_deck", d2, CF, "fab")
add("transmitter_spot", "B04_transmitter_spot_80x120_keep_clear", bs(65, 185, -40, 40, DECK2_Z, DECK2_Z + 0.5), (0.95, 0.95, 0.95), "fab",
    note="RULE (2D races): 8 x 12 cm free spot, front half, nothing above it")
for i, (x, y) in enumerate([(60, 70), (60, -70), (115, 70), (115, -70)]):
    add(f"upper_standoff_{i+1}", "H02_standoff_M3_deck2", cq.Workplane("XY").polygon(6, 6.35).extrude(DECK2_Z - DECK_T - DECK1_Z)
        .translate((x, y, DECK1_Z)), ALU, "fastener")
cam_mount = bs(195, 205, -55, 55, DECK2_Z, DECK2_Z + 30).union(bs(185, 205, -55, 55, DECK2_Z, DECK2_Z + 4))
add("camera_mount", "B05_stereo_camera_mount", cam_mount, PRINT, "fab")
cam = cq.Workplane("XY").box(CAM["l"], CAM["w"], CAM["h"]).edges("|X").fillet(8)
cam = cam.rotate((0, 0, 0), (0, 1, 0), 12).translate((222, 0, DECK2_Z + 24))
add("stereo_camera", "E09_stereo_camera", cam, (0.15, 0.15, 0.17), "bought",
    note="CHANGED: stereo depth camera, pitched 12 deg down, for 3D visual SLAM (BFMC: mono camera)")

# roll hoop (team's wooden frame idea, now 10 mm alu/CF tube), carries the 3D LiDAR
HX0, HX1 = -120.0, 40.0
for s in (1, -1):
    y = s * 85
    add(f"hoop_rear_leg_{'L' if s > 0 else 'R'}", "B06_hoop_tube_10mm", tube((HX0, y, DECK1_Z), (HX0 + 20, y, CAGE_TOP), 5), ALU, "fab")
    add(f"hoop_front_leg_{'L' if s > 0 else 'R'}", "B06_hoop_tube_10mm", tube((HX1, y, DECK1_Z), (HX1 - 20, y, CAGE_TOP), 5), ALU, "fab")
    add(f"hoop_top_{'L' if s > 0 else 'R'}", "B06_hoop_tube_10mm", tube((HX0 + 20, y, CAGE_TOP), (HX1 - 20, y, CAGE_TOP), 5), ALU, "fab")
for x in (HX0 + 20, HX1 - 20):
    add(f"hoop_cross_{int(x)}", "B06_hoop_tube_10mm", tube((x, -85, CAGE_TOP), (x, 85, CAGE_TOP), 5), ALU, "fab")
for i, (x, y) in enumerate([(HX0, 85), (HX0, -85), (HX1, 85), (HX1, -85)]):
    add(f"hoop_foot_{i+1}", "B07_hoop_foot_clamp", bs(x - 10, x + 10, y - 10, y + 10, DECK1_Z, DECK1_Z + 14), PRINT, "fab")
lp = cq.Workplane("XY").rect(110, 190).extrude(4).edges("|Z").fillet(10).translate((-40, 0, CAGE_TOP + 5))
lp = lp.cut(cq.Workplane("XY").pushPoints([(-75, 0), (-5, 0)]).rect(30, 120).extrude(10).translate((0, 0, CAGE_TOP)))
add("lidar_plate", "B08_lidar_top_plate", lp, CF, "fab")
add("lidar_3d", "E10_3D_lidar", cyl_z(LIDAR["d"] / 2, CAGE_TOP + 9, CAGE_TOP + 9 + LIDAR["h"], -20, 0), (0.2, 0.2, 0.22), "bought",
    note="NEW: 3D LiDAR on the hoop, 360 deg view above the cage (ICRA 2027: 3D race)")
add("status_led_bar", "E11_status_led_bar", bs(-90, -60, -60, 60, CAGE_TOP + 9, CAGE_TOP + 15), (0.3, 0.9, 0.95), "bought", alpha=0.8)

# LiDAR signature box at the rear (2D-race rule; keep until 2027 rules say otherwise)
sig = bs(-SIG["x"] / 2, SIG["x"] / 2, -SIG["y"] / 2, SIG["y"] / 2, SIG["z0"], SIG["z1"]).translate((-225, 0, 0))
sig = sig.cut(bs(-SIG["x"] / 2 + 2.4, SIG["x"] / 2 - 2.4, -SIG["y"] / 2 + 2.4, SIG["y"] / 2 - 2.4, SIG["z0"] - 1, SIG["z1"] - 2.4)
              .translate((-225, 0, 0)))
add("lidar_signature_box", "B09_lidar_signature_box_120x120x200", sig, (0.3, 0.3, 0.32), "fab",
    note="RULE (2D races): >= 12 x 12 cm at every plane 10-30 cm above ground")
add("signature_box_bracket", "B10_signature_box_bracket", bs(-205, -160, -40, 40, 90, 100).union(bs(-170, -160, -40, 40, PLATE_Z + 30, 100)), PRINT, "fab")
add("estop_button", "E12_onboard_estop_button", cyl_z(12, 300, 312, -225, 0).union(cyl_z(16, 296, 300, -225, 0)), RED, "bought",
    note="NEW: red mushroom e-stop on top of the signature box")
add("antenna", "E13_antenna", cyl_z(2.5, DECK2_Z, DECK2_Z + 120, 70, -72), BLACK, "bought")

# ---------------- export ----------------
def solid_of(wp):
    v = [x for x in wp.vals() if isinstance(x, cq.Shape)]
    return v[0] if len(v) == 1 else cq.Compound.makeCompound(v)

def envelope():
    lo, hi = [1e9] * 3, [-1e9] * 3
    for p in parts:
        bb = solid_of(p["shape"]).BoundingBox()
        lo = [min(lo[0], bb.xmin), min(lo[1], bb.ymin), min(lo[2], bb.zmin)]
        hi = [max(hi[0], bb.xmax), max(hi[1], bb.ymax), max(hi[2], bb.zmax)]
    return lo, hi

if __name__ == "__main__":
    asm = cq.Assembly(name="roboracer_icra2027_odysiix")
    for p in parts:
        asm.add(solid_of(p["shape"]), name=p["name"], color=cq.Color(*p["color"], p["alpha"]))
    asm.export(os.path.join(OUT, "ASSEMBLY_roboracer_icra2027.step"))
    done = set()
    for p in parts:
        if p["ptype"] in done: continue
        done.add(p["ptype"])
        sh = solid_of(p["shape"]); bb = sh.BoundingBox()
        loc = sh.translate(cq.Vector(-bb.center.x, -bb.center.y, -bb.zmin))
        cq.exporters.export(cq.Workplane().add(loc), os.path.join(OUT, "step", p["ptype"] + ".step"))
        if p["kind"] == "fab":
            cq.exporters.export(cq.Workplane().add(loc), os.path.join(OUT, "stl", p["ptype"] + ".stl"), tolerance=0.05, angularTolerance=0.2)
    with open(os.path.join(OUT, "parts_list.csv"), "w", newline="") as f:
        w = csv.writer(f); w.writerow(["part_type", "instance", "kind", "size_x", "size_y", "size_z", "centre_x", "centre_y", "centre_z", "note"])
        for p in parts:
            bb = solid_of(p["shape"]).BoundingBox()
            w.writerow([p["ptype"], p["name"], p["kind"], round(bb.xlen, 1), round(bb.ylen, 1), round(bb.zlen, 1),
                        round(bb.center.x, 1), round(bb.center.y, 1), round(bb.center.z, 1), p["note"]])
    lo, hi = envelope()
    L, W, H = hi[0] - lo[0], hi[1] - lo[1], hi[2] - lo[2]
    print(f"{len(parts)} instances, {len(done)} types, envelope L {L:.0f} W {W:.0f} H {H:.0f}")
