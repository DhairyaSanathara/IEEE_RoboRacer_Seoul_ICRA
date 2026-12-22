"""
RR27-TB  -  open mount kit for the Bosch (BFMC Odysiix / Reely) test car, used as the
IEEE RoboRacer ICRA 2027 test bed until the Slash-based RR27 car arrives.

    python tb_build.py OUTDIR

Frame (same as every earlier project CAD): car frame, mm, origin on the ground at
mid-wheelbase, +X forward, +Y left, +Z up.  Fusion frame of the team model:
    X_fus = x - 59.7 ,  Y_fus = z + Y0 (ground) ,  Z_fus = 260.45 - y

Every number marked MEAS comes from the team's own Final+Assembly.stl (measured
19 Dec 2026, see tb_measure.md).  Nothing of the BFMC car is cut or changed except
two new 3.2 mm holes in the right edge of the bottom plate (TB-02 legs).
"""
import os, sys, math, json
import cadquery as cq

OUT = sys.argv[1] if len(sys.argv) > 1 else "out"
for d in ("step", "stl_print", "stl_assy"):
    os.makedirs(os.path.join(OUT, d), exist_ok=True)

# ----------------------------------------------------------------------------- chassis data (MEAS)
PLATE_TOP = 26.74          # bottom plate top face (plate 2 mm, underside 24.74)
SPINE_TOP = 58.74          # upper deck / centre brace over the transmission, top face
ARROW_TOP = 57.24          # front "arrow" part of the upper deck, top face
SPINE_REAR = [(-75.92, -11.19), (-75.92, 7.81)]   # tapped motor-bulkhead holes, BFMC tower used M3x28
SPINE_MID = [(0.58, -7.69), (0.58, 8.31)]         # spine holes over the driveshaft (IMU goes here)
SPINE_FRONT = [(35.58, -7.69), (35.58, 4.31)]     # spine holes (BFMC tower front foot)
ARROW_STANDOFF = [(94.11, -30.65), (94.11, 27.27)]  # BFMC 20 mm standoffs, top z 77.24 (kept)
ARROW_FREE = [(129.58, 8.06)]   # free hole in the arrow plate (the one at y -11.44 sits next to the right front shock top: not used)
STANDOFF_TOP = 77.24
BUMPER_TOP = 44.74         # top of the BFMC sponge (bumper) holder after the front body posts come off
BUMPER_THRU = [(143.02, -18.2), (143.02, 19.01)]   # through bumper holder + plate (BFMC screws)
BUMPER_POST = [(150.52, -36.09), (150.52, 36.91)]  # freed by removing the front body posts
TOWER_X = (-125.42, -120.42)  # rear shock tower plate
TOWER_TOP = 84.2
TOWER_POSTHOLES = [(-45.24, 80.74), (48.76, 80.75)]  # (y, z) freed by removing the rear body posts
MOTOR_TOP = 70.2
Y0C = 0.5                  # chassis centre line (plate holes sit at y = 0.51)

# ----------------------------------------------------------------------------- kit layout
DECK_Z0 = 73.0             # deck underside: 2.8 mm over the motor can
DECK_T = 5.0
DECK_TOP = DECK_Z0 + DECK_T
DECK_X = (-115.0, 58.0)
GRID_X = [-110 + 20 * i for i in range(9)]       # -110 .. 50
GRID_Y = [-50, -30, -10, 10, 30, 50]
LEGS = [(-34.3, -62.5), (31.7, -62.5)]          # TB-02, the only new holes in the car (bottom plate)
JET_C = (-58.5, 0.0)          # Jetson carrier centre; holes 86 x 58 (Orin Nano and Nano B01 alike)
JET_HOLES = [(JET_C[0] + sx * 43.0, JET_C[1] + sy * 29.0) for sx in (-1, 1) for sy in (-1, 1)]
JET_EARS = [(-90, -50), (-90, 50), (-30, -50), (-30, 50)]
JET_BOSS = 6.0
PB_X0, PB_Y0 = -5.5, -43.0   # power board (86 x 63, 3x M2) turned 90 deg: 63 along x, 86 along y
PB_HOLES_LOCAL = [(23.5, 44.0), (23.5, 21.0), (78.8, 31.2)]   # (u along 86, v along 63) MEAS
PB_HOLES = [(PB_X0 + v, PB_Y0 + u) for (u, v) in PB_HOLES_LOCAL]
PB_EARS = [(10, -50), (10, 50), (50, -50), (50, 50)]
PB_BOSS = 6.0
NUC_X0, NUC_Y0 = 62.0, -40.81    # Nucleo-64 corner, board 70 (x) x 82.5 (y), BFMC orientation
NUC_HOLES = [(NUC_X0 + a, NUC_Y0 + b) for a, b in [(10.87, 54.57), (43.89, 2.50), (59.13, 53.30)]]
NUC_BOSS = 4.0
IMU_C = (0.58, 0.31)
IMU_HOLES = [(IMU_C[0] + sx * 10.16, IMU_C[1] + sy * 8.89) for sx in (-1, 1) for sy in (-1, 1)]
FRONT_POST = (152.0, Y0C)
REAR_POST = (-125.0, Y0C)
POST = 20.0
SOCK_W = 28.4
SOCK_IN = 20.5
CAM_FRONT = dict(h=150.0, pitch=10)
CAM_REAR = dict(h=150.0, pitch=5)

M3_CLR, M3_INS, M25_INS, M2_INS = 3.4, 4.0, 3.4, 3.2
NUT_AF, NUT_T = 5.7, 2.6

# ----------------------------------------------------------------------------- helpers
def box(x0, x1, y0, y1, z0, z1):
    return cq.Workplane("XY").box(x1 - x0, y1 - y0, z1 - z0).translate(((x0 + x1) / 2, (y0 + y1) / 2, (z0 + z1) / 2))

def cyl(x, y, z0, z1, r):
    return cq.Workplane("XY").circle(r).extrude(z1 - z0).translate((x, y, z0))

def hexprism(x, y, z0, z1, af=NUT_AF):
    return cq.Workplane("XY").polygon(6, af / math.cos(math.pi / 6)).extrude(z1 - z0).translate((x, y, z0))

def cyl_axis(p, axis, length, r, centered=True):
    d = {"x": cq.Vector(1, 0, 0), "y": cq.Vector(0, 1, 0), "z": cq.Vector(0, 0, 1)}[axis]
    base = cq.Vector(*p) - (d * (length / 2) if centered else cq.Vector(0, 0, 0))
    return cq.Workplane().add(cq.Solid.makeCylinder(r, length, base, d))

def engrave_text(wp, txt, x, y, z, size=4.0, depth=0.6, rot=0.0):
    t = cq.Workplane("XY").text(txt, size, -depth, halign="center", valign="center", kind="bold").rotate((0, 0, 0), (0, 0, 1), rot).translate((x, y, z))
    return wp.cut(t)

PARTS = []
def part(pid, name, shape, mat, qty, print_rot=None, note="", infill="", walls="", supports="no", time="", hardware=""):
    PARTS.append(dict(id=pid, name=name, shape=shape, mat=mat, qty=qty, print_rot=print_rot or [], note=note,
                      infill=infill, walls=walls, supports=supports, time=time, hardware=hardware))

# ============================================================================= TB-01 main deck
def deck_outline():
    pts = [(-115, -55), (-84, -55), (-72, -66), (50, -66), (58, -58), (58, 58), (50, 66), (-72, 66), (-84, 55), (-115, 55)]
    return cq.Workplane("XY").polyline(pts).close().extrude(DECK_T).translate((0, 0, DECK_Z0))

def inside_poly(x, y, pts):
    n = len(pts); c = False
    for i in range(n):
        x1, y1 = pts[i]; x2, y2 = pts[(i + 1) % n]
        if (y1 > y) != (y2 > y) and x < (x2 - x1) * (y - y1) / (y2 - y1) + x1:
            c = not c
    return c

DECK_PTS = [(-115, -55), (-84, -55), (-72, -66), (50, -66), (58, -58), (58, 58), (50, 66), (-72, 66), (-84, 55), (-115, 55)]
SOLID_PADS = [(x, y, 8.0) for x, y in SPINE_REAR + SPINE_FRONT] + [(x, y, 9.0) for x, y in LEGS]

def build_deck():
    d = deck_outline()
    # open windows between the 20 mm grid lines (ribs 5 mm wide along every grid row/column)
    xs = [-120] + GRID_X + [70]
    ys = [-75] + GRID_Y + [75]
    rib = 5.0
    for i in range(len(xs) - 1):
        for j in range(len(ys) - 1):
            x0, x1 = xs[i] + rib / 2, xs[i + 1] - rib / 2
            y0, y1 = ys[j] + rib / 2, ys[j + 1] - rib / 2
            # clip by outline inset 5 mm (rim)
            cx, cy = (x0 + x1) / 2, (y0 + y1) / 2
            x0 = max(x0, -115 + 5); x1 = min(x1, 58 - 5)
            ymax = 55 - 5 if cx < -80 else 66 - 5
            y0 = max(y0, -ymax); y1 = min(y1, ymax)
            if x1 - x0 < 6 or y1 - y0 < 6:
                continue
            corners_ok = all(inside_poly(px, py, DECK_PTS) for px in (x0 - 3, x1 + 3) for py in (y0 - 3, y1 + 3))
            if not corners_ok:
                continue
            if any((x0 - r < px < x1 + r) and (y0 - r < py < y1 + r) for px, py, r in SOLID_PADS):
                continue
            w = cq.Workplane("XY").rect(x1 - x0, y1 - y0).extrude(DECK_T + 2).edges("|Z").fillet(2.5).translate((cx if x0 == xs[i] + rib / 2 or True else cx, cy, DECK_Z0 - 1))
            w = cq.Workplane("XY").rect(x1 - x0, y1 - y0).extrude(DECK_T + 2).edges("|Z").fillet(2.5).translate(((x0 + x1) / 2, (y0 + y1) / 2, DECK_Z0 - 1))
            d = d.cut(w)
    # grid nodes: M3 clearance + hex nut trap from below (screws from above = one-touch rule)
    nodes = [(x, y) for x in GRID_X for y in GRID_Y if inside_poly(x, y, DECK_PTS) and
             all(math.hypot(x - px, y - py) > 9 for px, py, r in SOLID_PADS)]
    for x, y in nodes:
        d = d.cut(cyl(x, y, DECK_Z0 - 1, DECK_TOP + 1, M3_CLR / 2)).cut(hexprism(x, y, DECK_Z0 - 1, DECK_Z0 + NUT_T))
    # keel posts onto the spine (M3 SHCS from the top, head counterbored into the deck)
    for (x, y) in SPINE_REAR + SPINE_FRONT:
        d = d.union(cyl(x, y, SPINE_TOP, DECK_Z0 + 0.5, 4.5))
        d = d.cut(cyl(x, y, SPINE_TOP - 1, DECK_TOP + 1, M3_CLR / 2)).cut(cyl(x, y, DECK_TOP - 3.4, DECK_TOP + 1, 3.2))
    # leg bosses (right side only, battery slides out to the left)
    for (x, y) in LEGS:
        d = d.cut(cyl(x, y, DECK_Z0 - 1, DECK_TOP + 1, M3_CLR / 2)).cut(cyl(x, y, DECK_TOP - 3.4, DECK_TOP + 1, 3.2))
    d = engrave_text(d, "RR27-TB-01  FRONT >", -20, 59.5, DECK_TOP, size=3.6)
    return d, nodes

deck, DECK_NODES = build_deck()
part("RR27-TB-01", "Main deck, open 20 mm grid (Jetson, power board, modules)", deck, "PETG", 1,
     print_rot=[("x", 180)], infill="30% gyroid", walls="4", time="~5.5 h", hardware="4x M3x30 SHCS (keel, rear 2 into the tapped bulkhead), 2x M3 nyloc (front keel, under the spine), 2x M3x12 SHCS (legs)",
     note="Print top face down (on the bed). Ribs and keel posts point up. Push an M3 nut into every hex trap you will use.")

# ============================================================================= TB-02 right leg
def build_leg(x, y):
    h0, h1 = PLATE_TOP, DECK_Z0
    col = cyl(x, y, h0, h1, 5.0)
    foot = cyl(x, y, h0, h0 + 4.0, 7.5).cut(box(x - 10, x + 10, y - 20, -67.0 + 0.0, h0 - 1, h0 + 5))  # D-foot, flat at the plate edge
    fil = cq.Workplane("XY").circle(7.5).workplane(offset=6).circle(5.0).loft().translate((x, y, h0 + 4.0)).cut(box(x - 10, x + 10, y - 20, -67.0, h0, h0 + 12))
    leg = col.union(foot).union(fil)
    leg = leg.cut(cyl(x, y, h0 - 1, h0 + 7, M3_INS / 2)).cut(cyl(x, y, h1 - 7, h1 + 1, M3_INS / 2))
    return leg

for k, (x, y) in enumerate(LEGS):
    part(f"RR27-TB-02{'ab'[k]}", f"Right leg {'rear' if x < 0 else 'front'} (plate to deck, 46.3 mm)", build_leg(x, y), "PETG", 1,
         print_rot=[], infill="100%", walls="5", time="~25 min", hardware="2x M3 heat-set insert; M3x8 countersunk (ISO 10642) from under the plate; M3x12 SHCS from the deck",
         note="Print standing on the foot. Plate hole: drill 3.2 mm with TB-J1, countersink 90 deg to 6.3 mm from below (same as the stock holes).")

# ============================================================================= TB-03 Jetson tray
def build_jetson_tray():
    z0, z1 = DECK_TOP, DECK_TOP + 3.0
    t = None
    def add(s):
        nonlocal t
        t = s if t is None else t.union(s)
    for y in (-29, 29):
        add(box(JET_HOLES[0][0], JET_HOLES[2][0], y - 5, y + 5, z0, z1))
    for x in (JET_EARS[0][0], JET_EARS[2][0]):
        add(box(x - 5, x + 5, -54, 54, z0, z1))
    add(box(JET_HOLES[0][0] - 5, JET_HOLES[0][0] + 5, -29, 29, z0, z1))
    add(box(JET_HOLES[2][0] - 5, JET_HOLES[2][0] + 5, -29, 29, z0, z1))
    for (x, y) in JET_HOLES:
        add(cyl(x, y, z0, z1 + JET_BOSS, 3.6))
    for (x, y) in JET_EARS:
        add(cyl(x, y, z0, z1, 5.0))
    pass
    for (x, y) in JET_HOLES:
        t = t.cut(cyl(x, y, z1 + JET_BOSS - 5.5, z1 + JET_BOSS + 1, M25_INS / 2))
    for (x, y) in JET_EARS:
        t = t.cut(cyl(x, y, z0 - 1, z1 + 1, M3_CLR / 2))
    t = engrave_text(t, "TB-03 FWD>", 0, 29, z1, size=3.4)
    return t

part("RR27-TB-03", "Jetson tray (Orin Nano dev kit or Nano B01, 86 x 58 holes)", build_jetson_tray(), "PETG", 1,
     print_rot=[], infill="40%", walls="4", time="~1 h", hardware="4x M2.5 heat-set insert (3.4 hole); 4x M2.5x6; 4x M3x12 SHCS + TB thumb knob (RR27-M-09) into the deck nuts",
     note="Bosses up. The 4 thumb screws sit outside the board, so the Jetson comes off without tools.")

# ============================================================================= TB-04 power board tray
def build_pb_tray():
    z0, z1 = DECK_TOP, DECK_TOP + 3.0
    t = box(PB_X0 + 2, PB_X0 + 61, -40, 40, z0, z1)
    for x0, x1, y0, y1 in [(PB_X0 + 8, PB_X0 + 28, -32, -4), (PB_X0 + 8, PB_X0 + 28, 4, 32), (PB_X0 + 34, PB_X0 + 55, -32, -4), (PB_X0 + 34, PB_X0 + 55, 4, 32)]:
        t = t.cut(box(x0, x1, y0, y1, z0 - 1, z1 + 1).edges("|Z").fillet(3))
    for (x, y) in PB_EARS:
        t = t.union(box(min(x, PB_X0 + 30) - 5, max(x, PB_X0 + 30) + 5, y - 5 if y < 0 else 35, y + 5 if y > 0 else -35, z0, z1)) if False else t
    for (x, y) in PB_EARS:
        t = t.union(box(x - 5, x + 5, (y - 5) if y < 0 else 35, -35 if y < 0 else (y + 5), z0, z1)).union(cyl(x, y, z0, z1, 5))
    for (x, y) in PB_HOLES:   # ribs + pad tie every board post to the frame (posts must never sit in a window)
        t = t.union(box(x - 3, x + 3, -40, 40, z0, z1)).union(box(PB_X0 + 2, PB_X0 + 61, y - 3, y + 3, z0, z1)).union(cyl(x, y, z0, z1, 6.5))
        t = t.union(cyl(x, y, z0, z1 + PB_BOSS, 3.5))
    for (x, y) in PB_HOLES:
        t = t.cut(cyl(x, y, z1 + PB_BOSS - 5, z1 + PB_BOSS + 1, M2_INS / 2))
    for (x, y) in PB_EARS:
        t = t.cut(cyl(x, y, z0 - 1, z1 + 1, M3_CLR / 2))
    t = engrave_text(t, "TB-04 FWD>", PB_X0 + 31, 0, z1, size=3.4)
    return t

part("RR27-TB-04", "BFMC power board tray (3x M2, board turned 90 deg, centred)", build_pb_tray(), "PETG", 1,
     infill="40%", walls="4", time="~50 min", hardware="3x M2 heat-set insert (3.2 hole); 3x M2x6; 4x M3x12 thumb screws",
     note="Bosses up. Check the 3 board holes against the real board with a caliper before printing (measured from the team CAD).")

# ============================================================================= TB-05 Nucleo tray
def build_nucleo_tray():
    z0, z1 = STANDOFF_TOP, STANDOFF_TOP + 3.0
    t = box(NUC_X0 - 2, 134.0, -42.0, 42.0, z0, z1)
    for x0, x1, y0, y1 in [(70, 88, -34, -8), (70, 88, 8, 22), (100, 124, -26, -2), (100, 124, 2, 26)]:
        t = t.cut(box(x0, x1, y0, y1, z0 - 1, z1 + 1).edges("|Z").fillet(3))
    for (x, y) in NUC_HOLES:   # ribs + pad under every board post (posts must never overhang a window)
        t = t.union(box(x - 3, x + 3, -42.0, 42.0, z0, z1)).union(box(NUC_X0 - 2, 134.0, y - 3, y + 3, z0, z1)).union(cyl(x, y, z0, z1, 6.5))
        t = t.union(cyl(x, y, z1, z1 + NUC_BOSS, 3.8))
    for (x, y) in NUC_HOLES:
        t = t.cut(cyl(x, y, z1 + NUC_BOSS - 5, z1 + NUC_BOSS + 1, M3_INS / 2))
    for (x, y) in ARROW_STANDOFF + ARROW_FREE:
        t = t.cut(cyl(x, y, ARROW_TOP - 1, z1 + 1, M3_CLR / 2)).cut(cyl(x, y, z1 - 1.6, z1 + 1, 3.2))
    t = engrave_text(t, "TB-05", 92, 0, z1, size=3.4)
    return t

part("RR27-TB-05", "STM32 Nucleo-F401RE tray over the steering (BFMC height)", build_nucleo_tray(), "PETG", 1,
     print_rot=[], infill="40%", walls="4", time="~1.1 h", hardware="3x M3 heat-set insert; 3x M3x6; 2x M3x8 into the kept BFMC 20 mm standoffs; 1x M3x30 + nyloc through TB-05s and the arrow plate",
     note="Plate on the bed, bosses up. Uses the two BFMC 20 mm standoffs already on the arrow plate; TB-05s is the third support.")
part("RR27-TB-05s", "Spacer 20 mm for the Nucleo tray (front support)", cyl(ARROW_FREE[0][0], ARROW_FREE[0][1], ARROW_TOP, STANDOFF_TOP, 4.0).cut(cyl(ARROW_FREE[0][0], ARROW_FREE[0][1], ARROW_TOP - 1, STANDOFF_TOP + 1, M3_CLR / 2)), "PETG", 1,
     infill="100%", walls="4", time="~8 min", hardware="-", note="Or use a bought M3 x 20 mm standoff like the two BFMC ones.")

# ============================================================================= TB-06 IMU spine mount
def build_imu():
    z0 = SPINE_TOP
    base = box(IMU_C[0] - 12.5, IMU_C[0] + 12.5, IMU_C[1] - 14, IMU_C[1] + 14, z0, z0 + 3.0).edges("|Z").fillet(3)
    for (x, y) in IMU_HOLES:
        base = base.union(cyl(x, y, z0 + 3, z0 + 3 + 4.0, 3.0))
    for (x, y) in IMU_HOLES:
        base = base.cut(cyl(x, y, z0 + 2.5, z0 + 7.1, M25_INS / 2))
    for (x, y) in SPINE_MID:
        base = base.cut(cyl(x, y, z0 - 1, z0 + 4, 1.7))
        base = base.cut(cq.Workplane("XY").circle(1.7).workplane(offset=1.9).circle(3.3).loft().translate((x, y, z0 + 1.1)))  # 90 deg csk for M3 FH
    arrow = cq.Workplane("XY").polyline([(-7, -1.2), (3, -1.2), (3, -3), (8, 0), (3, 3), (3, 1.2), (-7, 1.2)]).close().extrude(-0.6).translate((IMU_C[0], IMU_C[1] + 11.5, z0 + 3))
    base = base.cut(arrow)
    return base

part("RR27-TB-06", "IMU BNO085 rigid mount on the spine at the car's CoM", build_imu(), "PETG", 1,
     infill="100%", walls="6", time="~20 min", hardware="4x M2.5 heat-set insert; 4x M2.5x6; 2x M3x12 countersunk (ISO 10642) + nyloc under the spine",
     note="Board +X = engraved arrow = car forward. Rigid (team decision 13 Dec). 6-axis mode, magnetometer off (motor is 20 mm away).")

# ============================================================================= TB-07 nose module (front mast socket + URM37 cradle)
URM = dict(x_back=184.0, x_front=192.0, z0=BUMPER_TOP + 5.0, w=59.0, h=28.0, pcb_w=51.6, pcb_h=22.6)

def socket(cx, cy, z0, depth, clamp_side="y"):
    s = box(cx - SOCK_W / 2, cx + SOCK_W / 2, cy - SOCK_W / 2, cy + SOCK_W / 2, z0, z0 + depth)
    s = s.cut(box(cx - SOCK_IN / 2, cx + SOCK_IN / 2, cy - SOCK_IN / 2, cy + SOCK_IN / 2, z0, z0 + depth + 1))
    for zz in (z0 + depth * 0.3, z0 + depth * 0.75):
        for sgn in (-1, 1):
            if clamp_side == "y":
                p = (cx, cy + sgn * (SOCK_IN / 2 + 2.0), zz)
                s = s.cut(cyl_axis((cx, cy + sgn * (SOCK_W / 2), zz), "y", 10, M3_CLR / 2))
                s = s.cut(cq.Workplane("XZ").polygon(6, NUT_AF / math.cos(math.pi / 6)).extrude(NUT_T / 2, both=True).translate(p).rotate(p, (p[0], p[1] + 1, p[2]), 30))
            else:
                p = (cx + sgn * (SOCK_IN / 2 + 2.0), cy, zz)
                s = s.cut(cyl_axis((cx + sgn * (SOCK_W / 2), cy, zz), "x", 10, M3_CLR / 2))
                s = s.cut(cq.Workplane("YZ").polygon(6, NUT_AF / math.cos(math.pi / 6)).extrude(NUT_T / 2, both=True).translate(p).rotate(p, (p[0] + 1, p[1], p[2]), 30))
    return s

def build_nose():
    z0, z1 = BUMPER_TOP, BUMPER_TOP + 5.0
    fx, fy = FRONT_POST
    base = cq.Workplane("XY").polyline([(138, -43), (178, -43), (190, -31), (190, 32), (178, 44), (138, 44)]).close().extrude(5).translate((0, 0, z0))
    sock = socket(fx, fy, z1, 30.0, "y")
    gus = None
    for sgn in (-1, 1):   # gussets along +-x and +-y
        g1 = cq.Workplane("XZ").polyline([(0, 0), (12, 0), (0, 22)]).close().extrude(2.5, both=True)
        gx = g1.translate((fx + SOCK_W / 2, fy, z1)) if sgn > 0 else g1.mirror("YZ").translate((fx - SOCK_W / 2, fy, z1))
        g2 = cq.Workplane("YZ").polyline([(0, 0), (12, 0), (0, 22)]).close().extrude(2.5, both=True)
        gy = g2.translate((fx, fy + SOCK_W / 2, z1)) if sgn > 0 else g2.mirror("XZ").translate((fx, fy - SOCK_W / 2, z1))
        parts_ = [gy] + ([gx] if sgn > 0 else [])
        for g_ in parts_:
            gus = g_ if gus is None else gus.union(g_)
    nose = base.union(sock).union(gus)
    # URM37 V5.0 cradle (board slides down from the top, transducers through the front window)
    u = URM
    cr = box(u["x_back"], u["x_front"], Y0C - u["w"] / 2, Y0C + u["w"] / 2, z1, z1 + u["h"])
    cr = cr.cut(box(u["x_back"] + 2.6, u["x_back"] + 4.6, Y0C - u["pcb_w"] / 2, Y0C + u["pcb_w"] / 2, z1 + 2.0, z1 + u["h"] + 1))   # PCB slot 2.0
    cr = cr.cut(box(u["x_back"] + 4.0, u["x_front"] + 1, Y0C - 23.5, Y0C + 23.5, z1 + 3.5, z1 + 2.0 + 21.0))                   # front window
    cr = cr.cut(box(u["x_back"] - 1, u["x_back"] + 2.7, Y0C - 23.5, Y0C + 23.5, z1 + 3.5, z1 + u["h"] + 1))                    # rear opening (pins, wires)
    for sgn in (-1, 1):
        cr = cr.cut(cyl(u["x_back"] + 4.0, Y0C + sgn * 27.0, z1 + u["h"] - 6, z1 + u["h"] + 1, M3_INS / 2 - 0.3))           # inserts for TB-08
    nose = nose.union(cr)
    for (x, y) in BUMPER_THRU:
        nose = nose.cut(cyl(x, y, z0 - 1, z1 + 1, 1.7)).cut(cq.Workplane("XY").circle(1.7).workplane(offset=1.9).circle(3.4).loft().translate((x, y, z1 - 1.9)))
    for (x, y) in BUMPER_POST:
        nose = nose.cut(cyl(x, y, z0 - 1, z1 + 1, M3_CLR / 2)).cut(cyl(x, y, z1 - 0.01, z1 + 4, 3.2))
    for (x, y) in [(167.52, -34.59), (167.52, 35.41)]:
        nose = nose.cut(cyl(x, y, z0 - 1, z0 + 5.8, 4.8))      # relief for the existing screw heads (5.2 mm proud)
    nose = engrave_text(nose, "TB-07", 160, -20, z1, size=3.4)
    return nose

part("RR27-TB-07", "Nose module: front camera mast socket + URM37 cradle (on the bumper holder)", build_nose(), "PETG", 1,
     infill="40%", walls="5", time="~2.2 h", hardware="2x M3x30 countersunk + nyloc (replace the 2 BFMC screws through bumper holder and plate); 2x M3x25 SHCS + nyloc; 4x M3x12 + M3 nut (post clamp)",
     note="Base flat on the bed. Remove the two front body posts (case_holder_front) first: the nose uses their 2 holes.")

def build_urm_cap():
    u = URM; z = BUMPER_TOP + 5.0 + u["h"]
    c = box(u["x_back"], u["x_front"], Y0C - u["w"] / 2, Y0C + u["w"] / 2, z, z + 3.0)
    c = c.union(box(u["x_back"] + 2.8, u["x_back"] + 4.4, Y0C - 24, Y0C + 24, z - 1.0, z))   # presses the PCB down
    for sgn in (-1, 1):
        c = c.cut(cyl(u["x_back"] + 4.0, Y0C + sgn * 27.0, z - 1, z + 4, M3_CLR / 2))
    return c

part("RR27-TB-08", "URM37 retaining cap", build_urm_cap(), "PETG", 1, print_rot=[("x", 180)], infill="100%", walls="4", time="~10 min",
     hardware="2x M3 heat-set insert in TB-07; 2x M3x8", note="Print flat side down.")

# ============================================================================= TB-09 rear tower saddle + mast socket
def build_saddle():
    xa, xb = TOWER_X
    x0, x1 = xa - 4.0, xb + 4.0          # 4 mm cheeks either side of the 5 mm tower
    z0 = TOWER_TOP
    bar = box(x0, x1, -52 + Y0C, 54 + Y0C, z0, z0 + 7.0)
    for (y, zh) in TOWER_POSTHOLES:
        ch = box(x0, x1, y - 7, y + 7, zh - 6.5, z0)
        ch = ch.cut(box(xa - 0.15, xb + 0.15, y - 8, y + 8, zh - 8, z0 + 0.01))
        bar = bar.union(ch)
    rx, ry = REAR_POST
    sock = socket(rx, ry, z0 + 7.0, 28.0, "y")
    pad = box(rx - SOCK_W / 2, rx + SOCK_W / 2, ry - SOCK_W / 2, ry + SOCK_W / 2, z0, z0 + 7.0)
    gus = None
    for sgn in (-1, 1):
        g = cq.Workplane("YZ").polyline([(0, 0), (22, 0), (0, 20)]).close().extrude(2.0, both=True)
        g = g.translate((rx, ry + SOCK_W / 2, z0 + 7)) if sgn > 0 else g.mirror("XZ").translate((rx, ry - SOCK_W / 2, z0 + 7))
        gus = g if gus is None else gus.union(g)
    s = bar.union(pad).union(sock).union(gus)
    s = s.cut(box(xa - 0.15, xb + 0.15, -60, 60, z0 - 10, z0 + 0.01))   # never into the tower
    for (y, zh) in TOWER_POSTHOLES:
        s = s.cut(cyl_axis((x0 - 1, y, zh), "x", x1 - x0 + 2, M3_CLR / 2, centered=False))
    s = engrave_text(s, "TB-09", rx, -38, z0 + 7.0, size=3.4)
    return s

part("RR27-TB-09", "Rear mast saddle on the rear shock tower (uses the 2 rear body-post holes)", build_saddle(), "PETG", 1,
     print_rot=[("x", 90)], infill="50%", walls="5", time="~2 h", supports="no (lies on its side; the 20 mm socket bore bridges)",
     hardware="2x M3x16 SHCS + nyloc through the tower; 4x M3x12 + nut (post clamp)",
     note="Print lying on its side (as in the STL). Remove the two rear body posts (case_holder_back) first. Saddle sits on the tower top, cheeks either side of it.")

# ============================================================================= TB-10 camera posts (printed 20x20 square tube)
def build_post(L, x, y, z0):
    p = box(x - POST / 2, x + POST / 2, y - POST / 2, y + POST / 2, z0, z0 + L).edges("|Z").fillet(1.0)
    p = p.cut(box(x - POST / 2 + 2.4, x + POST / 2 - 2.4, y - POST / 2 + 2.4, y + POST / 2 - 2.4, z0 - 1, z0 + L + 1))   # 2.4 mm wall tube
    for k in range(int(L // 10) + 1):                                         # height ticks every 10 mm on the +y face
        zz = z0 + 10 * k
        if zz > z0 + L - 1: break
        w = 8 if k % 5 == 0 else 4
        p = p.cut(box(x - w / 2, x + w / 2, y + POST / 2 - 0.5, y + POST / 2 + 1, zz - 0.4, zz + 0.4))
    return p

FRONT_SOCK_FLOOR = BUMPER_TOP + 5.0
REAR_SOCK_FLOOR = TOWER_TOP + 7.0
CAR_H = 40.0
part("RR27-TB-10a", "Camera post 20x20 tube, 140 mm (front: camera centre 100-170 mm)", build_post(140, FRONT_POST[0], FRONT_POST[1], FRONT_SOCK_FLOOR), "PETG", 1,
     print_rot=[], infill="100% (it is all wall)", walls="6", time="~1 h", hardware="-",
     note="Print standing. Above 185 mm camera centre use a 20x20x1.5 aluminium tube (printed post drops below ~90 Hz, near the 62 Hz driveshaft line).")
part("RR27-TB-10b", "Camera post 20x20 tube, 100 mm (rear: camera centre 140-170 mm)", build_post(100, REAR_POST[0], REAR_POST[1], REAR_SOCK_FLOOR), "PETG", 1,
     print_rot=[], infill="100% (it is all wall)", walls="6", time="~45 min", hardware="-", note="Print standing.")
part("RR27-TB-10c", "Camera post 20x20 tube, 220 mm (tall test heights)", build_post(220, 0, 0, 0), "PETG", 0,
     print_rot=[], infill="100%", walls="6", time="~1.6 h", hardware="-", note="Optional. For heights above 185 mm prefer the aluminium tube.")

# ============================================================================= TB-11 carriage, TB-12 D435i cradle, TB-14 pitch wedges
# built with the post axis on Z and the camera facing +X, then placed front / rear
FW = 7.5                          # carriage front wall (heat-set inserts)
CF = SOCK_IN / 2 + FW             # carriage front face x
SCREWS = [(sy * 8.0, sz * 16.0) for sy in (-1, 1) for sz in (-1, 1)]
WEDGE_T0 = 2.0
D435 = dict(w=90.0, d=25.0, h=25.0)

def build_carriage():
    s = box(-SOCK_W / 2, CF, -SOCK_W / 2, SOCK_W / 2, -CAR_H / 2, CAR_H / 2)
    s = s.cut(box(-SOCK_IN / 2, SOCK_IN / 2, -SOCK_IN / 2, SOCK_IN / 2, -CAR_H, CAR_H))
    s = s.edges("|Z").fillet(1.5)
    for (y, z) in SCREWS:
        s = s.cut(cyl_axis((CF - 6.0, y, z), "x", 6.5, M3_INS / 2, centered=False))
    for zz in (-10, 10):              # clamp: 2x M3 through the back wall, nut traps
        p = (-(SOCK_IN / 2 + 2.0), 0, zz)
        s = s.cut(cyl_axis((-SOCK_W / 2, 0, zz), "x", 10, M3_CLR / 2))
        s = s.cut(cq.Workplane("YZ").polygon(6, NUT_AF / math.cos(math.pi / 6)).extrude(NUT_T / 2, both=True).translate(p).rotate(p, (p[0] + 1, p[1], p[2]), 30))
    return s

def build_wedge(deg):
    t = math.tan(math.radians(deg))
    prof = [(-CAR_H / 2, 0.0), (-CAR_H / 2, WEDGE_T0), (CAR_H / 2, WEDGE_T0 + CAR_H * t), (CAR_H / 2, 0.0)]   # (z, x)
    w = cq.Workplane("YZ").polyline([(0, 0)]).close() if False else None
    pts = [(x, z) for (z, x) in prof]
    w = cq.Workplane("XZ").polyline(pts).close().extrude(15.0, both=True)
    for (y, z) in SCREWS:
        w = w.cut(cyl_axis((-1, y, z), "x", 40, M3_CLR / 2 + 0.2, centered=False))
    w = engrave_text(w.translate((0, 0, 0)), f"{deg}", 0, 0, 0, size=1) if False else w
    lbl = cq.Workplane("YZ").text(f"{deg}", 7, 0.6, halign="center", valign="center", kind="bold").translate((-0.3, 0, 0))
    w = w.cut(lbl.translate((0.0, 0, 0)))
    return w.translate((CF, 0, 0))

def build_cradle():
    w, dd, hh = D435["w"], D435["d"], D435["h"]
    back = box(0, 4.0, -27, 27, -CAR_H / 2, CAR_H / 2).edges("|X").fillet(3)
    shelf = box(0, 4.0 + dd, -24, 24, -hh / 2 - 3.0, -hh / 2)
    c = back.union(shelf)
    for (y, z) in SCREWS:
        c = c.cut(cyl_axis((-1, y, z), "x", 6, M3_CLR / 2, centered=False)).cut(cyl_axis((4.0 - 1.8, y, z), "x", 3, 3.1, centered=False))
    camx = 4.0 + dd / 2
    c = c.cut(cyl(camx, 0, -hh / 2 - 4, -hh / 2 + 1, 3.4))            # 1/4-20 camera screw
    c = c.cut(cyl(camx, 0, -hh / 2 - 4, -hh / 2 - 3.0 + 1.0, 6.2))    # head recess
    for sgn in (-1, 1):
        c = c.cut(cyl_axis((-1, sgn * 22.5, 0), "x", 6, 2.55, centered=False))   # 5.1 for metal sleeves (as RR27-M-26e)
    return c

def place_cam(shape, post_xy, h, pitch, facing, is_cradle=False):
    s = shape
    if is_cradle:
        t = math.tan(math.radians(pitch))
        xf0 = CF + WEDGE_T0 + (CAR_H / 2) * t
        s = s.rotate((0, 0, 0), (0, 1, 0), pitch).translate((xf0, 0, 0))
    if facing < 0:
        s = s.rotate((0, 0, 0), (0, 0, 1), 180)
    return s.translate((post_xy[0], post_xy[1], h))

carriage0, cradle0 = build_carriage(), build_cradle()
part("RR27-TB-11", "Camera carriage (slides on the 20x20 post, any height)", place_cam(carriage0, FRONT_POST, CAM_FRONT["h"], 0, +1), "PETG", 2,
     print_rot=[], infill="60%", walls="5", time="~50 min", hardware="4x M3 heat-set insert (front face); 2x M3x12 + nut (post clamp)",
     note="Print standing (sleeve axis vertical). 2 needed: front and rear.")
part("RR27-TB-12", "D435i cradle (camera on a shelf, 2 back screws)", place_cam(cradle0, FRONT_POST, CAM_FRONT["h"], CAM_FRONT["pitch"], +1, True), "PETG", 2,
     print_rot=[("y", -90)], infill="60%", walls="5", time="~40 min", hardware="1x 1/4-20 x 1/4 in screw, 2x M3x8 + 2 metal sleeves 3.2x5x4 (camera back), 4x M3 (length = 12 + wedge) into the carriage",
     note="Print on its back plate. The 4 carriage screws sit above and below the camera, so the pitch can be changed with the camera on.")
for deg in (0, 5, 10, 15, 20):
    part(f"RR27-TB-14-{deg:02d}", f"Pitch wedge {deg} deg", place_cam(build_wedge(deg), FRONT_POST, CAM_FRONT["h"], 0, +1) if deg == CAM_FRONT["pitch"] else build_wedge(deg), "PETG", 2,
         print_rot=[("y", -90)], infill="100%", walls="4", time="~10 min", hardware="-",
         note="Sets camera pitch exactly (repeatable extrinsics for data sets). Number engraved on the back.")
REAR_ASSY = [("RR27-TB-11", place_cam(carriage0, REAR_POST, CAM_REAR["h"], 0, -1)),
             ("RR27-TB-12", place_cam(cradle0, REAR_POST, CAM_REAR["h"], CAM_REAR["pitch"], -1, True)),
             ("RR27-TB-14-%02d" % CAM_REAR["pitch"], place_cam(build_wedge(CAM_REAR["pitch"]), REAR_POST, CAM_REAR["h"], 0, -1))]
CR_BACK_X = CF + WEDGE_T0
PIV_X = CF

# ============================================================================= TB-13 small-module plate
def build_module_plate(y_side):
    z0, z1 = DECK_TOP, DECK_TOP + 3.0
    yc = 52.0 * y_side
    p = box(-81, -39, yc - 11, yc + 11, z0, z1).edges("|Z").fillet(3)
    for x in (-70, -50):
        p = p.cut(cyl(x, 50 * y_side, z0 - 1, z1 + 1, M3_CLR / 2))
    for x in (-61.5, -58.5):
        p = p.cut(box(x - 1.0, x + 1.0, yc - 8, yc + 8, z0 - 1, z1 + 1))     # zip-tie / velcro slots
    return p

part("RR27-TB-13", "Small-module plate (RC receiver, kill relay, voltage sensor)", build_module_plate(1), "PETG", 2,
     infill="30%", walls="3", time="~20 min", hardware="2x M3x12 thumb screws each; velcro or zip ties",
     note="Sits on the deck strip beside the Jetson, left side (grid nodes x -70 and -50, y +50). Print 2: the second fits the right strip at the same nodes if the Jetson ports face left.")

# ============================================================================= TB-J1 drill jig (2 new holes, right edge of the bottom plate)
def build_jig(xc):
    # registers in two battery-strap slots (22 mm pitch) of the bottom plate; drill tube at (xc, -62.5)
    zt = 80.0
    sl = [xc - 11.0, xc + 11.0]
    top = box(xc - 16, xc + 16, -67, 50, zt, zt + 5)
    j = top
    for sx in sl:
        j = j.union(box(sx - 4.75, sx + 4.75, 30, 46, PLATE_TOP - 1.8, zt))       # tongues 9.5 x 16, 1.8 into the 10 mm slot
    tube = cyl(xc, -62.5, PLATE_TOP, zt, 5.0)
    j = j.union(tube).cut(cyl(xc, -62.5, PLATE_TOP - 1, zt + 6, 1.65))
    j = engrave_text(j, "TB-J1 DRILL 3.2", xc, 10, zt + 5, size=3.5, rot=90)
    return j

part("RR27-TB-J1", "Drill jig for the 2 leg holes (use it at slots 1-2, then 4-5)", build_jig(LEGS[0][0]), "PETG", 1,
     print_rot=[("x", 180)], infill="40%", walls="4", time="~1.5 h", hardware="3.2 mm drill, 6.3 mm 90 deg countersink",
     note="Print top plate on the bed. Battery, battery holder and limiters out. Tongues drop into battery-strap slots 1+2 (rear hole) or 4+5 (front hole).")

# ============================================================================= export
def to_mesh_rot(shape, rots):
    s = shape
    for ax, deg in rots:
        v = {"x": (1, 0, 0), "y": (0, 1, 0), "z": (0, 0, 1)}[ax]
        s = s.rotate((0, 0, 0), v, deg)
    bb = s.val().BoundingBox()
    return s.translate((-(bb.xmin + bb.xmax) / 2, -(bb.ymin + bb.ymax) / 2, -bb.zmin))

meta = []
assy = cq.Assembly(name="RR27-TB_kit")
seen_print = set()
for p in PARTS:
    shp = p["shape"]
    sol = shp.val()
    vol = sol.Volume() / 1000.0
    bb = sol.BoundingBox()
    fn = p["id"]
    cq.exporters.export(shp, os.path.join(OUT, "step", fn + ".step"))
    cq.exporters.export(shp, os.path.join(OUT, "stl_assy", fn + ".stl"), tolerance=0.05, angularTolerance=0.2)
    if p["qty"] > 0 or p["id"].endswith("10c"):
        safe = "".join(c if c.isalnum() or c in "-_" else "-" for c in p["name"].split("(")[0].strip()).strip("-")
        safe = "-".join(w for w in safe.split("-") if w)[:48]
        pfn = f"{fn}_{safe}_{p['mat']}_x{max(p['qty'],1)}"
        if pfn:
            cq.exporters.export(to_mesh_rot(shp, p["print_rot"]), os.path.join(OUT, "stl_print", pfn + ".stl"), tolerance=0.03, angularTolerance=0.15)
    else:
        pfn = None
    c = sol.Center()
    meta.append(dict(id=p["id"], name=p["name"], mat=p["mat"], qty=p["qty"], volume_cm3=round(vol, 2),
                     bbox=[round(v, 2) for v in (bb.xmin, bb.ymin, bb.zmin, bb.xmax, bb.ymax, bb.zmax)],
                     centroid=[round(c.x, 2), round(c.y, 2), round(c.z, 2)], print_file=(pfn + ".stl") if pfn else None,
                     infill=p["infill"], walls=p["walls"], supports=p["supports"], time=p["time"], hardware=p["hardware"], note=p["note"]))
    if not p["id"].endswith("10c") and p["id"] != "RR27-TB-J1" and not (p["id"].startswith("RR27-TB-14") and p["id"] != "RR27-TB-14-%02d" % CAM_FRONT["pitch"]):
        assy.add(shp, name=p["id"])
for pid, shp in REAR_ASSY:
    cq.exporters.export(shp, os.path.join(OUT, "step", pid + "_rear.step"))
    cq.exporters.export(shp, os.path.join(OUT, "stl_assy", pid + "_rear.stl"), tolerance=0.05, angularTolerance=0.2)
    assy.add(shp, name=pid + "_rear")
    s = shp.val(); c = s.Center()
    meta.append(dict(id=pid + "_rear", name="(rear copy)", mat="PETG", qty=0, volume_cm3=round(s.Volume() / 1000, 2),
                     bbox=[round(v, 2) for v in (s.BoundingBox().xmin, s.BoundingBox().ymin, s.BoundingBox().zmin, s.BoundingBox().xmax, s.BoundingBox().ymax, s.BoundingBox().zmax)],
                     centroid=[round(c.x, 2), round(c.y, 2), round(c.z, 2)], print_file=None))
assy.save(os.path.join(OUT, "RR27-TB_kit_ASSEMBLY_car_frame.step"))
json.dump(dict(meta=meta, layout=dict(DECK_Z0=DECK_Z0, DECK_TOP=DECK_TOP, JET_HOLES=JET_HOLES, PB_HOLES=PB_HOLES, NUC_HOLES=NUC_HOLES,
               IMU_C=IMU_C, LEGS=LEGS, FRONT_POST=FRONT_POST, REAR_POST=REAR_POST, CAM_FRONT=CAM_FRONT, CAM_REAR=CAM_REAR,
               FRONT_SOCK_FLOOR=FRONT_SOCK_FLOOR, REAR_SOCK_FLOOR=REAR_SOCK_FLOOR, DECK_NODES=DECK_NODES, JET_BOSS=JET_BOSS, PB_BOSS=PB_BOSS,
               NUC_X0=NUC_X0, NUC_Y0=NUC_Y0, PB_X0=PB_X0, PB_Y0=PB_Y0, JET_C=JET_C, CR_BACK_X=CR_BACK_X, PIV_X=PIV_X)),
          open(os.path.join(OUT, "parts.json"), "w"), indent=1)
for m in meta:
    print(f"{m['id']:16s} {m['volume_cm3']:7.2f} cm3  bbox {m['bbox']}")
