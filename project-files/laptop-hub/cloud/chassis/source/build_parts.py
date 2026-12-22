"""
RoboRacer 2027 car: parametric 3D-printed parts for a Traxxas Slash 4x4 chassis.

Run:  python build_parts.py            (writes STEP, STL, DXF, layout CSV, fastener CSV)

Every dimension that comes from a bought part and that we have NOT measured on the
real hardware is marked  # VERIFY . Measure it with calipers when the part arrives,
change the number here, and re-run. Every mounting hole in the deck is generated
from the part placements below, so the deck always matches the parts.

Frames
  deck frame : origin at deck centre, top surface. +X forward, +Y left, +Z up.
  car frame  : origin on the ground under the rear axle centre (base_link style).
"""
import csv, json, math, os
from collections import Counter
import cadquery as cq

OUT = os.environ.get("OUT", os.path.join(os.path.dirname(__file__), "out"))
os.makedirs(f"{OUT}/stl", exist_ok=True)
os.makedirs(f"{OUT}/step", exist_ok=True)
os.makedirs(f"{OUT}/dxf", exist_ok=True)

# --------------------------------------------------------------------------------------
# Global print / hardware parameters
# --------------------------------------------------------------------------------------
M3_CLR = 3.4          # M3 clearance hole
M3_INSERT = 4.0       # hole for M3 x 5.7 brass heat-set insert (Ruthex / CNC Kitchen style)
M3_INSERT_DEPTH = 6.5
M3_NUT_AF = 5.5       # across flats; trap printed at +0.4
M25_CLR = 2.9
QUARTER20_CLR = 6.8   # 1/4-20 UNC clearance (camera tripod thread)

# --------------------------------------------------------------------------------------
# Chassis (Traxxas Slash 4x4, TRA68086-4 / 6804R)
# --------------------------------------------------------------------------------------
WHEELBASE = 324.0              # VERIFY  Traxxas spec sheet value
DECK_CENTER_FROM_REAR_AXLE = WHEELBASE / 2   # deck centred on the wheelbase
CHASSIS_STANDOFF_SEAT_Z = 30.0 # VERIFY  height of the nerf-bar screw boss top above ground
CHASSIS_STANDOFF_LEN = 45.0    # official build: 45 mm M3 F-F standoffs
DECK_T = 5.0                   # printed deck thickness (laser-cut: 5 mm acrylic or 3 mm CF/G10)
DECK_L, DECK_W = 340.0, 160.0
DECK_BOTTOM_Z = CHASSIS_STANDOFF_SEAT_Z + CHASSIS_STANDOFF_LEN
DECK_TOP_Z = DECK_BOTTOM_Z + DECK_T

# Four chassis standoffs go in four of the eight stock nerf-bar screw holes.
# Their exact positions differ slightly between Slash 4x4 versions, so the deck uses
# 20 mm long slots at each one. Measure your four hole centres (deck frame) and set them.
CHASSIS_STANDOFFS = [(-90, 40), (-90, -40), (100, 40), (100, -40)]   # VERIFY
STANDOFF_SLOT_LEN = 20.0

# --------------------------------------------------------------------------------------
# Bought components (dimensions from datasheets / common values)
# --------------------------------------------------------------------------------------
LIDAR = dict(name="Hokuyo UST-10LX", w=50.0, d=50.0, h=70.0,
             # bottom mounting: 2x M3 tapped holes, spacing along the lidar's Y axis
             holes=[(0, 20.0), (0, -20.0)],           # VERIFY against Hokuyo drawing
             scan_plane_above_base=47.0)              # VERIFY  optical centre height
JETSON = dict(name="Jetson Orin Nano/NX dev-kit carrier", w=100.0, d=79.0, h=33.0,  # VERIFY h incl. fan
              hole_dx=58.0, hole_dy=86.0)            # VERIFY 4-hole pattern (Nano-family)
VESC = dict(name="Trampa VESC 6 MkVI", l=70.0, w=42.0, h=16.0)  # VERIFY
BUCK = dict(name="12 V buck-boost DC-DC (5 A)", l=62.0, w=40.0) # VERIFY  depends on module bought
CAMERA = dict(name="Intel RealSense D435i", w=90.0, d=25.0, h=25.0)  # 1/4-20 tripod hole centred

# --------------------------------------------------------------------------------------
# Layout in deck frame (centre x, centre y)
# --------------------------------------------------------------------------------------
LAYOUT = dict(
    sensor_mast=(140.0, 0.0),    # lidar centre
    compute_bridge=(50.0, 0.0),  # Jetson centre; transmitter plate on top
    sig_box=(-104.0, 0.0),       # 12x12 cm LiDAR signature box (rear)
    vesc_tray=(-104.0, 0.0),     # inside the signature box (open top + bottom = chimney)
    buck_tray=(-18.0, 40.0),   # rotated 90 deg (long side along Y)
    switch_panel=(-24.0, -62.0),
)

fasteners = Counter()  # (item) -> qty, filled by each part
deck_holes = []        # (x, y, dia, label) through holes in deck
deck_slots = []        # (x, y, len, width, angle)
placements = []        # rows for layout CSV

def add_fast(item, n): fasteners[item] += n

def export(part, name):
    cq.exporters.export(part, f"{OUT}/stl/{name}.stl", tolerance=0.05, angularTolerance=0.1)
    cq.exporters.export(part, f"{OUT}/step/{name}.step")

def to_car(x, y, z_deck):
    """deck-frame point (z measured from deck top) -> car frame (m)."""
    return ((x + DECK_CENTER_FROM_REAR_AXLE) / 1000, y / 1000, (z_deck + DECK_TOP_Z) / 1000)

parts = {}

# ======================================================================================
# P03  Sensor mast: LiDAR seat + rear upright + camera arm, printed on its side
# ======================================================================================
def sensor_mast():
    cx, cy = LAYOUT["sensor_mast"]
    base_t, wall = 6.0, 8.0
    W = 56.0                                  # extrusion width (Y)
    seat_len = LIDAR["d"] + 4                 # lidar footprint + lip
    up_x0 = -seat_len / 2 - 14                # upright behind lidar (in its 90 deg blind zone)
    arm_z0 = base_t + LIDAR["h"] + 4          # 4 mm air gap above the lidar
    arm_t = 7.0
    # side profile in XZ, extruded along Y
    prof = (cq.Workplane("XZ")
            .moveTo(up_x0, 0).lineTo(seat_len / 2, 0).lineTo(seat_len / 2, base_t)
            .lineTo(up_x0 + 14, base_t).lineTo(up_x0 + 14, arm_z0)
            .lineTo(seat_len / 2 + 6, arm_z0).lineTo(seat_len / 2 + 6, arm_z0 + arm_t)
            .lineTo(up_x0, arm_z0 + arm_t).close()
            .extrude(W / 2, both=True))
    # narrow the upright to 30 mm so it stays inside the lidar rear blind sector
    cut = (cq.Workplane("XY").box(14, (W - 30) / 2, arm_z0 - base_t, centered=(False, False, False))
           .translate((up_x0, 15, base_t)))
    prof = prof.cut(cut).cut(cut.mirror("XZ"))
    # lidar locating lip: shallow 1.5 mm pocket the lidar sits in
    pocket = cq.Workplane("XY").box(LIDAR["d"] + 0.6, LIDAR["w"] + 0.6, 1.5).translate((0, 0, base_t - 0.75))
    prof = prof.cut(pocket)
    # lidar screws (from below, counterbored)
    for hx, hy in LIDAR["holes"]:
        prof = prof.cut(cq.Workplane("XY").circle(M3_CLR / 2).extrude(base_t).translate((hx, hy, 0)))
        prof = prof.cut(cq.Workplane("XY").circle(3.2).extrude(3.0).translate((hx, hy, 0)))
    add_fast("M3 x 8 socket head cap screw (lidar to mast)", len(LIDAR["holes"]))
    # cable relief slot at rear of seat (lidar cable exits the back)
    prof = prof.cut(cq.Workplane("XY").box(10, 18, base_t).translate((-seat_len / 2 - 2, 0, base_t / 2)))
    # camera: 1/4-20 through hole + 2 alignment slots on the arm
    cam_x = seat_len / 2 - 10
    prof = prof.cut(cq.Workplane("XY").circle(QUARTER20_CLR / 2).extrude(arm_t).translate((cam_x, 0, arm_z0)))
    add_fast("1/4-20 UNC x 3/8 in (10 mm) button screw (camera to arm)", 1)
    # heat-set inserts in the base (screws come up through the deck)
    ins = [(seat_len / 2 - 6, 22), (seat_len / 2 - 6, -22), (up_x0 + 7, 9), (up_x0 + 7, -9)]
    for ix, iy in ins:
        prof = prof.cut(cq.Workplane("XY").circle(M3_INSERT / 2).extrude(M3_INSERT_DEPTH).translate((ix, iy, 0)))
        deck_holes.append((cx + ix, cy + iy, M3_CLR, "sensor_mast"))
    add_fast("M3 heat-set insert, M3 x 5.7 mm", len(ins))
    add_fast("M3 x 10 socket head cap screw (deck up into insert)", len(ins))
    placements.append(("LiDAR (scan plane / laser origin)", *to_car(cx, cy, base_t + LIDAR["scan_plane_above_base"]), "VERIFY scan-plane height"))
    placements.append(("Camera (optical centre, approx)", *to_car(cx + cam_x + 0, cy, arm_z0 + arm_t + CAMERA["h"] / 2), "D435i: depth origin is ~ left imager, see Intel datasheet"))
    return prof.translate((cx, cy, 0))

# ======================================================================================
# P04/P05  Compute bridge: 2 side legs + top plate (= 8x12 cm transmitter spot)
# ======================================================================================
BRIDGE_CLEAR = 10 + JETSON["h"] + 12     # standoff + board + 12 mm air over fan
def bridge_leg(side):
    cx, cy = LAYOUT["compute_bridge"]
    L, T, H = 90.0, 8.0, BRIDGE_CLEAR
    y = side * (JETSON["w"] / 2 + 6 + T / 2)
    leg = cq.Workplane("XY").box(L, T, H).translate((0, 0, H / 2))
    # flanged foot for stiffness
    leg = leg.union(cq.Workplane("XY").box(L, T + 8, 4).translate((0, side * 4, 2)))
    # vent window
    leg = leg.cut(cq.Workplane("XZ").rect(L - 28, H - 20).extrude(T, both=True).translate((0, 0, H / 2 + 2)))
    pts = [(-L / 2 + 7, 0), (L / 2 - 7, 0)]
    for px, py in pts:
        leg = leg.cut(cq.Workplane("XY").circle(M3_INSERT / 2).extrude(M3_INSERT_DEPTH).translate((px, py, 0)))
        leg = leg.cut(cq.Workplane("XY").circle(M3_INSERT / 2).extrude(-M3_INSERT_DEPTH).translate((px, py, H)))
        deck_holes.append((cx + px, cy + y + py, M3_CLR, "compute_bridge"))
    add_fast("M3 heat-set insert, M3 x 5.7 mm", 4)
    add_fast("M3 x 10 socket head cap screw (deck up into insert)", 2)
    add_fast("M3 x 10 button head screw (top plate down into insert)", 2)
    return leg.translate((cx, cy + y, 0))

def bridge_top():
    cx, cy = LAYOUT["compute_bridge"]
    L, W, T = 90.0, 132.0, 4.0     # >= 80 x 120 transmitter spot
    p = cq.Workplane("XY").box(L, W, T).edges("|Z").fillet(4).translate((0, 0, T / 2))
    # recessed outline 80x120 so the transmitter spot is obvious to the stewards
    p = p.cut(cq.Workplane("XY").rect(80, 120).rect(78, 118).extrude(0.6).translate((0, 0, T - 0.6)))
    # vent slots for the Jetson fan
    for i in range(-3, 4):
        p = p.cut(cq.Workplane("XY").slot2D(40, 5, 90).extrude(T).translate((i * 9, 0, 0)))
    yl = JETSON["w"] / 2 + 6 + 4
    for sx in (-L / 2 + 7, L / 2 - 7):
        for sy in (yl, -yl):
            p = p.cut(cq.Workplane("XY").circle(M3_CLR / 2).extrude(T).translate((sx, sy, 0)))
    placements.append(("Transmitter spot (top of bridge, 80x120 mm)", *to_car(cx, cy, BRIDGE_CLEAR + T), "rule 2.1.11: front half, nothing on top"))
    return p.translate((cx, cy, BRIDGE_CLEAR))

def jetson_holes():
    cx, cy = LAYOUT["compute_bridge"]
    for sx in (-1, 1):
        for sy in (-1, 1):
            deck_holes.append((cx + sx * JETSON["hole_dx"] / 2, cy + sy * JETSON["hole_dy"] / 2, M3_CLR, "jetson"))
    add_fast("M3 x 10 mm F-F hex standoff, aluminium (Jetson)", 4)
    add_fast("M3 x 8 socket head cap screw (standoff bottom)", 4)
    add_fast("M3 x 6 button head screw (Jetson to standoff)", 4)
    placements.append(("Jetson carrier board (centre, top of standoffs)", *to_car(cx, cy, 10), "ports face rear (-X)"))

# ======================================================================================
# P06  VESC tray (inside signature box)
# ======================================================================================
def vesc_tray():
    cx, cy = LAYOUT["vesc_tray"]
    il, iw, fl, wall, wh = VESC["l"] + 1, VESC["w"] + 1, 3.0, 2.4, 7.0
    t = cq.Workplane("XY").box(il + 2 * wall, iw + 2 * wall, fl + wh).translate((0, 0, (fl + wh) / 2))
    t = t.cut(cq.Workplane("XY").box(il, iw, wh).translate((0, 0, fl + wh / 2)))
    # open ends for phase wires (front) and battery leads (rear)
    t = t.cut(cq.Workplane("XY").box(il + 10, iw - 12, wh).translate((0, 0, fl + wh / 2)))
    # two 20 mm strap slots
    for sx in (-18, 18):
        t = t.cut(cq.Workplane("XY").box(4, iw + 2 * wall, fl).translate((sx, 0, fl / 2)).cut(
            cq.Workplane("XY").box(4, iw - 4, fl).translate((sx, 0, fl / 2))))
        t = t.cut(cq.Workplane("XY").box(4, 22, fl).translate((sx, iw / 2 - 2, fl / 2)))
        t = t.cut(cq.Workplane("XY").box(4, 22, fl).translate((sx, -iw / 2 + 2, fl / 2)))
    pts = [(-il / 2 + 5, 0), (il / 2 - 5, 0), (0, iw / 2 - 5), (0, -iw / 2 + 5)]
    for px, py in pts:
        t = t.cut(cq.Workplane("XY").circle(M3_CLR / 2).extrude(fl).translate((px, py, 0)))
        t = t.cut(cq.Workplane("XY").circle(3.1).extrude(1.6).translate((px, py, fl - 1.6)))
        deck_holes.append((cx + px, cy + py, M3_CLR, "vesc_tray"))
    add_fast("M3 x 12 button head screw (tray/clip to deck, lock nut below)", 4)
    add_fast("M3 nylon-insert lock nut", 4)
    add_fast("Hook-and-loop strap 20 mm x 200 mm", 2)
    add_fast("Thermal pad 1 mm, 40x70 mm (VESC to tray, optional)", 1)
    placements.append(("VESC 6 (centre, IMU inside)", *to_car(cx, cy, 3 + VESC["h"] / 2), "measure IMU offset from VESC drawing"))
    return t.translate((cx, cy, 0))

# ======================================================================================
# P07  Buck converter tray
# ======================================================================================
def buck_tray():
    cx, cy = LAYOUT["buck_tray"]
    il, iw, fl = BUCK["l"] + 1, BUCK["w"] + 1, 3.0
    t = cq.Workplane("XY").box(il + 5, iw + 5, fl + 5).translate((0, 0, (fl + 5) / 2))
    t = t.cut(cq.Workplane("XY").box(il, iw, 5).translate((0, 0, fl + 2.5)))
    t = t.cut(cq.Workplane("XY").box(il + 10, iw - 14, 5).translate((0, 0, fl + 2.5)))
    for sx in (-il / 4, il / 4):
        for sy in (iw / 2 - 3, -iw / 2 + 3):
            t = t.cut(cq.Workplane("XY").box(3, 5, fl).translate((sx, sy, fl / 2)))
    for px in (-il / 2 + 6, il / 2 - 6):
        t = t.cut(cq.Workplane("XY").circle(M3_CLR / 2).extrude(fl).translate((px, 0, 0)))
        deck_holes.append((cx, cy + px, M3_CLR, "buck_tray"))
    add_fast("M3 x 12 button head screw (tray/clip to deck, lock nut below)", 2)
    add_fast("M3 nylon-insert lock nut", 2)
    add_fast("Cable tie 2.5 x 100 mm", 4)
    return t.rotate((0, 0, 0), (0, 0, 1), 90).translate((cx, cy, 0))

# ======================================================================================
# P08  Power switch / status panel (16 mm latching switch + 12 mm LED/E-stop button)
# ======================================================================================
def switch_panel():
    cx, cy = LAYOUT["switch_panel"]
    W, H, T = 36.0, 40.0, 4.0
    plate = cq.Workplane("XZ").rect(W, H).extrude(T / 2, both=True).translate((0, 0, H / 2))
    foot = cq.Workplane("XY").box(W, 18, 4).translate((0, 9 - T / 2, 2))
    p = plate.union(foot)
    p = p.union(cq.Workplane("XY").box(4, 16, H - 6).translate((-W / 2 + 2, 6, (H - 6) / 2)))
    p = p.union(cq.Workplane("XY").box(4, 16, H - 6).translate((W / 2 - 2, 6, (H - 6) / 2)))
    p = p.cut(cq.Workplane("XZ").circle(8.1).extrude(10, both=True).translate((-7, 0, H / 2 + 6)))
    p = p.cut(cq.Workplane("XZ").circle(6.1).extrude(10, both=True).translate((9, 0, H / 2 - 6)))
    for px in (-10, 10):
        p = p.cut(cq.Workplane("XY").circle(M3_CLR / 2).extrude(4).translate((px, 11, 0)))
        deck_holes.append((cx + px, cy + 11, M3_CLR, "switch_panel"))
    add_fast("M3 x 12 button head screw (tray/clip to deck, lock nut below)", 2)
    add_fast("M3 nylon-insert lock nut", 2)
    # panel faces outward (-Y) on the right side of the deck
    return p.translate((cx, cy - 9, 0))

# ======================================================================================
# P09/P10/P11  LiDAR signature box frame (rule: >=12x12 cm at every plane 10..30 cm)
# ======================================================================================
BOX_OUT = 124.0                    # outer size, > 120
BOX_TOP_Z_GROUND = 305.0           # > 300 mm above ground
POST = 14.0
PANEL_T = 4.4                      # slot for 4 mm corrugated plastic (or 3 mm card)
POST_H = BOX_TOP_Z_GROUND - DECK_TOP_Z - 6 - 6   # minus base ring and top ring

def box_ring(top=False):
    cx, cy = LAYOUT["sig_box"]
    H = 6.0
    r = cq.Workplane("XY").rect(BOX_OUT, BOX_OUT).extrude(H)
    r = r.cut(cq.Workplane("XY").rect(BOX_OUT - 30, BOX_OUT - 30).extrude(H))
    # panel groove, aligned with the post slots (panel outer face at BOX_OUT/2 - 1.5)
    go = BOX_OUT - 2 * 1.5
    g = cq.Workplane("XY").rect(go, go).rect(go - 2 * PANEL_T, go - 2 * PANEL_T).extrude(3.0)
    r = r.cut(g.translate((0, 0, H - 3.0)) if not top else g)
    c = BOX_OUT / 2 - POST / 2
    for sx in (-1, 1):
        for sy in (-1, 1):
            hc = c - 3.0   # insert sits in the inner corner of the post, clear of both slots
            r = r.cut(cq.Workplane("XY").circle(M3_CLR / 2).extrude(H).translate((sx * hc, sy * hc, 0)))
            if not top:
                deck_holes.append((cx + sx * hc, cy + sy * hc, M3_CLR, "sig_box"))
    z0 = 0 if not top else 6 + POST_H
    if top:
        add_fast("M3 x 12 button head screw (top ring into post insert)", 4)
        placements.append(("Signature box top (must be >= 0.300 m)", *to_car(cx, cy, z0 + H), "rule 2.1 extra 4"))
    else:
        add_fast("M3 x 20 socket head cap screw (deck + ring into post insert)", 4)
    return r.translate((cx, cy, z0))

def box_post(sx, sy):
    cx, cy = LAYOUT["sig_box"]
    c = BOX_OUT / 2 - POST / 2
    p = cq.Workplane("XY").box(POST, POST, POST_H).translate((0, 0, POST_H / 2))
    # two panel slots on the two outward faces' inner side
    inset = 1.5
    p = p.cut(cq.Workplane("XY").box(PANEL_T, POST, POST_H).translate((-sx * 0 + sx * (POST / 2 - inset - PANEL_T / 2), -sy * 7 + 0, POST_H / 2)).translate((0, -sy * 3.5, 0)))
    p = p.cut(cq.Workplane("XY").box(POST, PANEL_T, POST_H).translate((-sx * 3.5, sy * (POST / 2 - inset - PANEL_T / 2), POST_H / 2)))
    for z, d in ((0, M3_INSERT_DEPTH), (POST_H, -M3_INSERT_DEPTH)):
        p = p.cut(cq.Workplane("XY").circle(M3_INSERT / 2).extrude(d).translate((-sx * 3.0, -sy * 3.0, z)))
    add_fast("M3 heat-set insert, M3 x 5.7 mm", 2)
    return p.translate((cx + sx * c, cy + sy * c, 6))

# ======================================================================================
# P12  Battery hold-down bar (replaces the stock "fork" removed in the build)
# ======================================================================================
BATT_POST_SPACING = 120.0   # VERIFY  distance between the two stock battery-hold-down posts
def battery_bar():
    L, W, T = BATT_POST_SPACING + 24, 18.0, 6.0
    b = cq.Workplane("XY").box(L, W, T).edges("|Z").fillet(4)
    b = b.cut(cq.Workplane("XY").box(L - 40, W - 8, 3).translate((0, 0, -1.5)))   # weight relief underside
    for sx in (-1, 1):
        b = b.cut(cq.Workplane("XY").slot2D(10, 6.4, 0).extrude(T, both=True).translate((sx * BATT_POST_SPACING / 2, 0, 0)))
    add_fast("Body clip, Traxxas TRA1834 (reuse stock)", 2)
    add_fast("Foam pad 3 mm self-adhesive (under bar)", 1)
    return b

# ======================================================================================
# P13  Cable clip (keep wires away from the centre driveshaft)
# ======================================================================================
def cable_clip():
    """Screws to the underside of the deck; holds an 8 mm bundle running fore-aft,
    clear of the centre driveshaft. Print with the flat tab on the bed."""
    tab = cq.Workplane("XY").box(10, 22, 3).translate((0, 0, 1.5))
    ring = cq.Workplane("YZ").circle(6.5).circle(4.3).extrude(5, both=True).translate((0, 0, 3 + 4.3))
    ring = ring.cut(cq.Workplane("XY").box(10, 4, 4).translate((0, 4, 3 + 4.3 + 4.5)))   # snap-in gap
    c = tab.union(ring.translate((0, 4, 0)))
    c = c.cut(cq.Workplane("XY").circle(M3_CLR / 2).extrude(3).translate((0, -7, 0)))
    return c
CLIP_POS = [(-60, 72), (-60, -72), (110, 72), (110, -72), (150, 72), (150, -72)]

# ======================================================================================
# P01/P02  Deck (DXF for laser cutting + 2 printable halves + splice plate)
# ======================================================================================
LIGHTEN = [(-30, 0, 26, 18), (120, 56, 30, 12), (120, -56, 30, 12), (-140, 38, 30, 10), (-140, -38, 30, 10), (50, 0, 40, 14)]
SPLICE = dict(l=40.0, w=120.0, t=4.0)
SPLICE_HOLES = [(sx, sy) for sx in (-12, 12) for sy in (-40, 0, 40)]

def deck_2d_ops():
    for (x, y) in CHASSIS_STANDOFFS:
        deck_slots.append((x, y, STANDOFF_SLOT_LEN, M3_CLR, 0, "chassis_standoff"))
    add_fast("M3 x 45 mm F-F hex standoff, aluminium (chassis to deck)", len(CHASSIS_STANDOFFS))
    add_fast("M3 x 10 button head screw (standoff to chassis, reuse nerf-bar screws)", len(CHASSIS_STANDOFFS))
    add_fast("M3 x 10 button head screw + M3 washer (deck to standoff)", len(CHASSIS_STANDOFFS))
    add_fast("M3 flat washer", len(CHASSIS_STANDOFFS))
    for (x, y) in CLIP_POS:
        deck_holes.append((x, y, M3_CLR, "cable_clip"))
    add_fast("M3 x 12 button head screw (tray/clip to deck, lock nut below)", len(CLIP_POS))
    add_fast("M3 nylon-insert lock nut", len(CLIP_POS))

def deck_solid(printed=True):
    d = cq.Workplane("XY").box(DECK_L, DECK_W, DECK_T).edges("|Z").fillet(12).translate((0, 0, -DECK_T / 2))
    # cable pass-throughs and lightening slots (kept clear of every hole)
    for (x, y, l, w) in LIGHTEN:
        d = d.cut(cq.Workplane("XY").slot2D(l, w, 0).extrude(-DECK_T).translate((x, y, 0)))
    for (x, y, dia, _) in deck_holes:
        d = d.cut(cq.Workplane("XY").circle(dia / 2).extrude(-DECK_T).translate((x, y, 0)))
    for (x, y, l, w, a, _) in deck_slots:
        d = d.cut(cq.Workplane("XY").slot2D(l, w, a).extrude(-DECK_T).translate((x, y, 0)))
    if printed:
        for (x, y) in SPLICE_HOLES:
            d = d.cut(cq.Workplane("XY").circle(M3_CLR / 2).extrude(-DECK_T).translate((x, y, 0)))
    return d

def splice_plate():
    p = cq.Workplane("XY").box(SPLICE["l"], SPLICE["w"], SPLICE["t"]).edges("|Z").fillet(3)
    p = p.translate((0, 0, -DECK_T - SPLICE["t"] / 2))
    for (x, y) in SPLICE_HOLES:
        p = p.cut(cq.Workplane("XY").circle(M3_CLR / 2).extrude(-20).translate((x, y, 0)))
    add_fast("M3 x 12 button head screw (deck splice)", len(SPLICE_HOLES))
    add_fast("M3 nylon-insert lock nut", len(SPLICE_HOLES))
    return p

# ======================================================================================
# Build everything
# ======================================================================================
def main():
    parts["P03_sensor_mast"] = sensor_mast()
    parts["P04_bridge_leg_L"] = bridge_leg(+1)
    parts["P04_bridge_leg_R"] = bridge_leg(-1)
    parts["P05_bridge_top_transmitter_plate"] = bridge_top()
    jetson_holes()
    parts["P06_vesc_tray"] = vesc_tray()
    parts["P07_buck_tray"] = buck_tray()
    parts["P08_switch_panel"] = switch_panel()
    parts["P09_sigbox_base_ring"] = box_ring(False)
    for i, (sx, sy) in enumerate([(1, 1), (1, -1), (-1, 1), (-1, -1)]):
        parts[f"P10_sigbox_post_{i+1}"] = box_post(sx, sy)
    parts["P11_sigbox_top_ring"] = box_ring(True)
    deck_2d_ops()
    add_fast("Cable tie 2.5 x 100 mm", 10)

    # hole sanity: no two deck features closer than 7 mm centre-to-centre
    feats = [(x, y, l) for x, y, _, l in deck_holes] + [(x, y, l) for x, y, *_, l in deck_slots] + [(x, y, "splice") for x, y in SPLICE_HOLES]
    for (x, y, l, w) in LIGHTEN:
        for t in (-0.5, -0.25, 0, 0.25, 0.5):
            feats.append((x + t * (l - w), y, f"slot{x},{y}"))
    bad = [(a, b) for i, a in enumerate(feats) for b in feats[i + 1:] if math.dist(a[:2], b[:2]) < (7 if not (str(a[2]).startswith('slot') or str(b[2]).startswith('slot')) else 11) and a[2] != b[2]]
    for x, y, l in feats:
        if abs(x) > DECK_L / 2 - 6 or abs(y) > DECK_W / 2 - 6:
            bad.append(((x, y, l), "edge"))
    print("hole conflicts:", bad or "none")

    deck_full = deck_solid(printed=False)
    deck_print = deck_solid(printed=True)
    front = deck_print.intersect(cq.Workplane("XY").box(DECK_L / 2, DECK_W + 2, 20).translate((DECK_L / 4, 0, 0)))
    rear = deck_print.intersect(cq.Workplane("XY").box(DECK_L / 2, DECK_W + 2, 20).translate((-DECK_L / 4, 0, 0)))
    parts["P01a_deck_front_half"] = front
    parts["P01b_deck_rear_half"] = rear
    parts["P02_deck_splice_plate"] = splice_plate()
    parts["P12_battery_hold_down_bar"] = battery_bar()
    parts["P13_cable_clip_x6"] = cable_clip()

    # exports: each part laid flat for printing is left to the slicer; files are in assembly position
    for name, p in parts.items():
        export(p, name)
    cq.exporters.export(deck_full, f"{OUT}/step/P01_deck_one_piece_lasercut.step")
    cq.exporters.export(deck_full.faces(">Z").workplane().section() if False else deck_full.section(-DECK_T / 2),
                        f"{OUT}/dxf/P01_deck_one_piece_lasercut.dxf")

    # assembly (printed parts + stand-in boxes for bought parts)
    asm = cq.Assembly(name="roboracer_upper_deck")
    asm.add(deck_full, name="deck", color=cq.Color(0.15, 0.15, 0.15))
    for name, p in parts.items():
        if name.startswith("P01") or name.startswith("P12") or name.startswith("P13"):
            continue
        asm.add(p, name=name, color=cq.Color(0.95, 0.45, 0.1))
    lx, ly = LAYOUT["sensor_mast"]
    asm.add(cq.Workplane("XY").box(LIDAR["d"], LIDAR["w"], LIDAR["h"]).translate((lx, ly, 6 + LIDAR["h"] / 2)), name="lidar_UST10LX", color=cq.Color(0.2, 0.2, 0.25))
    jx, jy = LAYOUT["compute_bridge"]
    asm.add(cq.Workplane("XY").box(JETSON["d"], JETSON["w"], JETSON["h"]).translate((jx, jy, 10 + JETSON["h"] / 2)), name="jetson", color=cq.Color(0.1, 0.5, 0.2))
    vx, vy = LAYOUT["vesc_tray"]
    asm.add(cq.Workplane("XY").box(VESC["l"], VESC["w"], VESC["h"]).translate((vx, vy, 3 + VESC["h"] / 2)), name="vesc", color=cq.Color(0.1, 0.3, 0.8))
    bx, by = LAYOUT["buck_tray"]
    asm.add(cq.Workplane("XY").box(BUCK["l"], BUCK["w"], 20).translate((bx, by, 3 + 10)), name="buck", color=cq.Color(0.6, 0.1, 0.1))
    cam_z = 6 + LIDAR["h"] + 4 + 7
    asm.add(cq.Workplane("XY").box(CAMERA["d"], CAMERA["w"], CAMERA["h"]).translate((lx + (LIDAR["d"] + 4) / 2 - 10, ly, cam_z + CAMERA["h"] / 2)), name="camera_D435i", color=cq.Color(0.6, 0.6, 0.6))
    for (x, y) in CHASSIS_STANDOFFS:
        asm.add(cq.Workplane("XY").polygon(6, 5.5 / math.cos(math.pi / 6)).extrude(-CHASSIS_STANDOFF_LEN).translate((x, y, -DECK_T)), name=f"standoff_{x}_{y}", color=cq.Color(0.8, 0.8, 0.8))
    asm.save(f"{OUT}/step/ASSEMBLY_upper_deck.step")

    # fastener tally
    with open(f"{OUT}/fasteners_from_cad.csv", "w", newline="") as f:
        w = csv.writer(f); w.writerow(["item", "qty_required"])
        for k, v in sorted(fasteners.items()):
            w.writerow([k, v])
    # layout / sensor positions
    with open(f"{OUT}/mount_positions_car_frame.csv", "w", newline="") as f:
        w = csv.writer(f); w.writerow(["item", "x_m", "y_m", "z_m", "note"])
        w.writerow(["Deck top surface centre", *[round(v, 4) for v in to_car(0, 0, 0)], "car frame = ground under rear axle centre, +X forward"])
        for row in placements:
            w.writerow([row[0], *[round(v, 4) for v in row[1:4]], row[4]])
    with open(f"{OUT}/deck_holes.csv", "w", newline="") as f:
        w = csv.writer(f); w.writerow(["feature", "x_mm_deck", "y_mm_deck", "diameter_or_slot", "for"])
        for x, y, d, l in deck_holes:
            w.writerow(["hole", round(x, 2), round(y, 2), d, l])
        for x, y, L, wd, a, l in deck_slots:
            w.writerow(["slot", x, y, f"{L}x{wd}", l])
        for x, y in SPLICE_HOLES:
            w.writerow(["hole (printed deck only)", x, y, M3_CLR, "splice"])
    # bounding boxes for print check
    with open(f"{OUT}/part_sizes.json", "w") as f:
        json.dump({n: [round(v, 1) for v in (p.val().BoundingBox().xlen, p.val().BoundingBox().ylen, p.val().BoundingBox().zlen)] for n, p in parts.items()}, f, indent=1)
    print(json.dumps(dict(fasteners), indent=1))

if __name__ == "__main__":
    main()
