"""
Team RoboRacer car: full CAD recreation from ONE screenshot of the team's Fusion 360 model.

    python build_car.py            -> writes step/, stl/, assembly STEP, parts.csv into ../ (or $OUT)

IMPORTANT: there were no drawings, only one perspective picture. Every dimension below is
an ESTIMATE scaled from that picture (tyre diameter used as the ruler). Values tagged
# MEASURE matter for fit; measure them on the real car, change the number, and re-run.
Everything is placed from these parameters, so the assembly follows the numbers.

Car frame: origin on the ground at the middle of the wheelbase, centred left/right.
           +X forward, +Y left, +Z up. Units: mm.
"""
import csv, math, os
import cadquery as cq

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.environ.get("OUT", os.path.dirname(HERE))
for d in ("step", "stl"):
    os.makedirs(os.path.join(OUT, d), exist_ok=True)

# ----------------------------------------------------------------------------------
# Main parameters (all estimated from the photo)
# ----------------------------------------------------------------------------------
WHEEL_D = 105.0        # MEASURE  tyre outer diameter (1/10 monster-truck style tyre)
WHEEL_W = 44.0         # MEASURE  tyre width
RIM_D = 66.0           # MEASURE
WB = 330.0             # MEASURE  wheelbase (axle to axle)
TRACK = 240.0          # MEASURE  wheel centre to wheel centre
AXLE_Z = WHEEL_D / 2
XF, XR = WB / 2, -WB / 2
YW = TRACK / 2

CHASSIS_Z = 24.0       # MEASURE  underside of RC chassis plate above ground
DECK_T = 4.0           # team decks: 4 mm plate (laser-cut / printed)
MID_DECK_TOP = 112.0   # MEASURE  top of the middle (electronics) deck
UP_DECK_BOT = 162.0    # MEASURE  underside of the upper (Jetson) deck and rear wooden plate
UP_DECK_T = 5.0
DECK_HALF_W = 75.0     # MEASURE  decks are 150 mm wide

BOX_X0, BOX_X1 = -105.0, 20.0      # MEASURE  dark-grey lower box, rear and front ends
POST_X = -200.0                   # MEASURE  rear frame posts
POST_Y = 68.0
POST = 14.0                       # square wooden section of the frame
FRAME_TOP_REAR = 315.0            # MEASURE  top of rear posts
MAST_X = -15.0                    # MEASURE  camera mast / front of the roll frame
FRAME_TOP_FRONT = 395.0
CAM_X = 40.0                      # camera pan joint position
CAM_JOINT_Z = 425.0
CAM_TILT = 18.0                   # head leans back (deg)

parts = []   # dicts: name, ptype, shape, color, kind ('fab' team-made, 'bought', 'chassis', 'fastener')


def add(name, ptype, shape, color, kind, alpha=1.0):
    parts.append(dict(name=name, ptype=ptype, shape=shape, color=color, kind=kind, alpha=alpha))


# ----------------------------------------------------------------------------------
# helpers
# ----------------------------------------------------------------------------------
def box(lx, ly, lz, c):
    return cq.Workplane("XY").box(lx, ly, lz).translate(c)


def box_span(x0, x1, y0, y1, z0, z1):
    return box(x1 - x0, y1 - y0, z1 - z0, ((x0 + x1) / 2, (y0 + y1) / 2, (z0 + z1) / 2))


def cyl_z(r, z0, z1, x, y):
    return cq.Workplane("XY").circle(r).extrude(z1 - z0).translate((x, y, z0))


def cyl_y(r, y0, y1, x, z):
    return cq.Workplane("XZ").circle(r).extrude(-(y1 - y0)).translate((x, y0, z))


def along(shape_z, p0, p1):
    """shape built along +Z from 0..L, moved so it runs from p0 to p1."""
    dx, dy, dz = (p1[i] - p0[i] for i in range(3))
    L = math.sqrt(dx * dx + dy * dy + dz * dz)
    ax = (-dy, dx, 0.0)
    ang = math.degrees(math.acos(max(-1, min(1, dz / L))))
    s = shape_z
    if abs(ang) > 1e-6 and (abs(ax[0]) + abs(ax[1])) > 1e-9:
        s = s.rotate((0, 0, 0), ax, ang)
    return s.translate(p0)


def bar(p0, p1, w, h=None):
    h = h or w
    L = math.dist(p0, p1)
    return along(cq.Workplane("XY").rect(w, h).extrude(L), p0, p1)


def rod(p0, p1, r):
    L = math.dist(p0, p1)
    return along(cq.Workplane("XY").circle(r).extrude(L), p0, p1)


# ----------------------------------------------------------------------------------
# Wheels
# ----------------------------------------------------------------------------------
def tyre():
    R = WHEEL_D / 2
    core = cq.Workplane("XZ").circle(R - 4).extrude(WHEEL_W / 2, both=True).edges().fillet(9)
    core = core.cut(cq.Workplane("XZ").circle(RIM_D / 2 - 0.5).extrude(WHEEL_W, both=True))
    n = 20
    lugs = None
    for row, yoff in ((0, WHEEL_W / 4), (1, -WHEEL_W / 4)):
        for i in range(n):
            a = 360.0 / n * (i + 0.5 * row)
            lug = (cq.Workplane("XY").box(11, WHEEL_W / 2 - 3, 7).edges("|Y").fillet(2)
                   .translate((0, yoff, R - 4.5)).rotate((0, 0, 0), (0, 1, 0), a))
            lugs = lug if lugs is None else lugs.union(lug)
    return core.union(lugs)


def rim(outboard_sign):
    """five-spoke rim, face pointing to +Y*outboard_sign"""
    r = RIM_D / 2
    w = WHEEL_W - 10
    body = cq.Workplane("XZ").circle(r).extrude(w / 2, both=True)
    # outer dish
    dish = cq.Workplane("XZ").circle(r - 5).extrude(9).translate((0, w / 2 + 0.01, 0))
    body = body.cut(dish)
    spokes = None
    for i in range(5):
        s = (cq.Workplane("XY").box(7, 9, r - 6).translate((0, w / 2 - 4.5, (r - 6) / 2))
             .rotate((0, 0, 0), (0, 1, 0), i * 72))
        spokes = s if spokes is None else spokes.union(s)
    hub = cyl_y(10, w / 2 - 9, w / 2 + 1, 0, 0)
    nut = cq.Workplane("XZ").polygon(6, 13).extrude(-5).translate((0, w / 2 + 6, 0))
    body = body.union(spokes).union(hub).union(nut)
    if outboard_sign < 0:
        body = body.mirror("XZ")
    return body


TYRE = tyre()
RIM_L, RIM_R = rim(+1), rim(-1)
for tag, x, y in (("FL", XF, YW), ("FR", XF, -YW), ("RL", XR, YW), ("RR", XR, -YW)):
    add(f"tyre_{tag}", "W01_tyre", TYRE.translate((x, y, AXLE_Z)), (0.11, 0.11, 0.11), "bought")
    add(f"rim_{tag}", "W02_rim_left" if y > 0 else "W02_rim_right",
        (RIM_L if y > 0 else RIM_R).translate((x, y, AXLE_Z)), (0.22, 0.22, 0.23), "bought")

# ----------------------------------------------------------------------------------
# RC chassis (bought kit): plate, gearboxes, arms, hubs, shocks, towers, motor, servo
# ----------------------------------------------------------------------------------
cz = CHASSIS_Z
plate = (cq.Workplane("XY").rect(360, 104).extrude(4).edges("|Z").fillet(20).translate((0, 0, cz)))
plate = plate.cut(cq.Workplane("XY").pushPoints([(x, 0) for x in (-60, -20, 20, 60)])
                  .slot2D(28, 10).extrude(4).translate((0, 30, cz)))
plate = plate.cut(cq.Workplane("XY").pushPoints([(x, 0) for x in (-60, -20, 20, 60)])
                  .slot2D(28, 10).extrude(4).translate((0, -30, cz)))
add("chassis_plate", "C01_chassis_plate", plate, (0.25, 0.25, 0.26), "chassis")

for tag, x in (("front", XF), ("rear", XR)):
    gb = box(44, 78, 46, (x, 0, AXLE_Z)).edges("|Y").fillet(8)
    add(f"gearbox_{tag}", "C02_diff_gearbox", gb, (0.18, 0.18, 0.19), "chassis")
    for s in (1, -1):
        add(f"driveshaft_{tag}_{'L' if s > 0 else 'R'}", "C03_driveshaft",
            cyl_y(4, 38, YW - 14, x, AXLE_Z).mirror("XZ") if s < 0 else cyl_y(4, 38, YW - 14, x, AXLE_Z),
            (0.55, 0.55, 0.58), "chassis")
        hub = box(18, 14, 44, (x, s * (YW - 18), AXLE_Z)).edges("|Y").fillet(4)
        add(f"hub_carrier_{tag}_{'L' if s > 0 else 'R'}", "C04_hub_carrier", hub, (0.2, 0.2, 0.21), "chassis")
        # lower A-arm
        sx = 1 if x > 0 else -1
        pts = [(x - 26, s * 36), (x + 26, s * 36), (x + 9, s * (YW - 22)), (x - 9, s * (YW - 22))]
        arm = cq.Workplane("XY").polyline(pts).close().extrude(7).translate((0, 0, 34))
        arm = arm.cut(cq.Workplane("XY").polyline(
            [(x - 14, s * 46), (x + 14, s * 46), (x + 4, s * (YW - 34)), (x - 4, s * (YW - 34))]).close()
            .extrude(7).translate((0, 0, 34)))
        add(f"lower_arm_{tag}_{'L' if s > 0 else 'R'}", "C05_lower_arm", arm, (0.17, 0.17, 0.18), "chassis")
        add(f"upper_link_{tag}_{'L' if s > 0 else 'R'}", "C06_camber_link",
            rod((x, s * 30, 84), (x, s * (YW - 20), 76), 3), (0.6, 0.6, 0.62), "chassis")
        # shock: from lower arm outer to tower top
        p0 = (x - sx * 6, s * (YW - 34), 42)
        p1 = (x - sx * 22, s * 48, 102)
        L = math.dist(p0, p1)
        body = (cq.Workplane("XY").circle(7.5).extrude(L * 0.55).translate((0, 0, L * 0.45))
                .union(cq.Workplane("XY").circle(2.5).extrude(L * 0.5))
                .union(cq.Workplane("XY").circle(5).extrude(4))
                .union(cq.Workplane("XY").circle(9.5).extrude(3).translate((0, 0, L * 0.45))))
        add(f"shock_body_{tag}_{'L' if s > 0 else 'R'}", "C07_shock", along(body, p0, p1), (0.75, 0.75, 0.78), "chassis")
        helix = cq.Wire.makeHelix(pitch=5.5, height=L * 0.42, radius=10.0)
        spring = (cq.Workplane("XZ", origin=(10.0, 0, 0)).circle(1.1)
                  .sweep(cq.Workplane("XY").add(helix), isFrenet=True).translate((0, 0, 3)))
        add(f"shock_spring_{tag}_{'L' if s > 0 else 'R'}", "C08_shock_spring", along(spring, p0, p1),
            (0.82, 0.82, 0.85), "chassis")
    # shock tower
    sx = 1 if x > 0 else -1
    tw = (cq.Workplane("YZ").polyline([(-62, 0), (62, 0), (56, 44), (-56, 44)]).close().extrude(5)
          .translate((x - sx * 22 - 2.5, 0, 62)))
    tw = tw.cut(cq.Workplane("YZ").pushPoints([(-30, 25), (0, 25), (30, 25)]).circle(8).extrude(5)
                .translate((x - sx * 22 - 2.5, 0, 62)))
    add(f"shock_tower_{tag}", "C09_shock_tower", tw, (0.2, 0.2, 0.21), "chassis")

# motor + spur gear (motor end is visible below the middle deck in the photo)
MOTOR_X, MOTOR_Z = 28.0, 58.0       # MEASURE
add("motor", "C10_motor_540",
    cyl_y(18, -40, 15, MOTOR_X, MOTOR_Z).cut(
        cq.Workplane("XZ").pushPoints([(MOTOR_X + 9, MOTOR_Z), (MOTOR_X - 9, MOTOR_Z)]).rect(5, 9)
        .extrude(2).translate((0, -38, 0))), (0.78, 0.78, 0.8), "chassis")
add("motor_endbell", "C11_motor_endbell", cyl_y(16, -43, -40, MOTOR_X, MOTOR_Z).union(
    cyl_y(6, -46, -43, MOTOR_X, MOTOR_Z)), (0.35, 0.35, 0.37), "chassis")
spur = cq.Workplane("XZ").polygon(60, 58).extrude(-5).translate((MOTOR_X - 12, 18, MOTOR_Z - 6))
add("spur_gear", "C12_spur_gear", spur, (0.15, 0.15, 0.15), "chassis")
add("spur_cover", "C13_gear_cover", cyl_y(32, 24, 30, MOTOR_X - 12, MOTOR_Z - 6), (0.2, 0.2, 0.2), "chassis", alpha=0.6)

# steering servo (blue, behind the front bumper)
add("steering_servo", "C14_steering_servo", box(20, 40, 38, (XF + 41, 0, 52)).edges("|X").fillet(2),
    (0.16, 0.24, 0.6), "bought")
add("servo_horn_link", "C15_steering_link", rod((XF + 41, 0, 74), (XF + 6, -YW + 22, 70), 2.0), (0.6, 0.6, 0.62), "chassis")

# front bumper (dark grey, wide curved bar with pockets) + mount
R_out, R_in = 260.0, 236.0
def arc_ring(r_out, r_in, half_ang, cx, z0, h):
    a = math.radians(half_ang)
    wp = (cq.Workplane("XY")
          .moveTo(cx + r_out * math.cos(a), -r_out * math.sin(a))
          .threePointArc((cx + r_out, 0), (cx + r_out * math.cos(a), r_out * math.sin(a)))
          .lineTo(cx + r_in * math.cos(a), r_in * math.sin(a))
          .threePointArc((cx + r_in, 0), (cx + r_in * math.cos(a), -r_in * math.sin(a)))
          .close().extrude(h).translate((0, 0, z0)))
    return wp
bumper = arc_ring(R_out, R_in, 28, XF - 167, 24, 30).edges("|Z").fillet(4)
for ang in (-18, -6, 6, 18):
    a = math.radians(ang)
    p = (XF - 167 + R_out * math.cos(a), R_out * math.sin(a), 39)
    bumper = bumper.cut(cq.Workplane("XY").box(14, 22, 16).rotate((0, 0, 0), (0, 0, 1), ang).translate(p))
add("front_bumper", "F01_front_bumper", bumper, (0.3, 0.3, 0.31), "fab")
add("front_bumper_mount", "F02_bumper_mount", box(30, 50, 14, (XF + 68, 0, 40)), (0.12, 0.12, 0.12), "fab")
add("rear_bumper", "C16_rear_bumper", box(14, 120, 16, (XR - 52, 0, 42)).edges("|Z").fillet(5),
    (0.15, 0.15, 0.15), "chassis")

# ----------------------------------------------------------------------------------
# Team-built body
# ----------------------------------------------------------------------------------
GREY = (0.36, 0.34, 0.32)
WOOD = (0.55, 0.42, 0.28)
WOOD_LIGHT = (0.62, 0.48, 0.32)
BEIGE = (0.91, 0.86, 0.75)

# lower box: base, two sides (tall, up to the upper deck), rear wall
add("lower_box_base", "B01_lower_box_base", box_span(BOX_X0, BOX_X1, -79, 79, cz + 4, cz + 8), GREY, "fab")
side_h0, side_h1 = cz + 8, UP_DECK_BOT
for s, nm in ((1, "L"), (-1, "R")):
    y0, y1 = (75, 79) if s > 0 else (-79, -75)
    p = box_span(BOX_X0, BOX_X1, y0, y1, side_h0, side_h1)
    # lightening window above the middle deck
    p = p.cut(box_span(BOX_X0 + 18, BOX_X1 - 18, y0 - 1, y1 + 1, MID_DECK_TOP + 12, UP_DECK_BOT - 14))
    if s < 0:   # right side: two rocker switch cut-outs (seen in photo) + grommet hole
        for sxp in (-62, -40):
            p = p.cut(box_span(sxp - 7, sxp + 7, y0 - 1, y1 + 1, 66, 76))
        p = p.cut(cq.Workplane("XZ").circle(5).extrude(-10).translate((-15, -80, 52)))
    add(f"lower_box_side_{nm}", f"B02_lower_box_side_{nm}", p, GREY, "fab")
add("lower_box_rear_wall", "B03_lower_box_rear_wall", box_span(BOX_X0, BOX_X0 + 4, -75, 75, side_h0, MID_DECK_TOP - DECK_T),
    GREY, "fab")
add("lower_box_front_wall", "B03b_lower_box_front_wall", box_span(BOX_X1 - 4, BOX_X1, -75, 75, side_h0, MID_DECK_TOP - DECK_T),
    GREY, "fab")
for i, sxp in enumerate((-62, -40)):
    add(f"rocker_switch_{i+1}", "E01_rocker_switch", box_span(sxp - 6.5, sxp + 6.5, -82, -75, 66.5, 75.5),
        (0.08, 0.08, 0.08), "bought")
add("grommet", "E02_grommet", cyl_y(6, -81, -79, -15, 52), (0.7, 0.7, 0.7), "bought")

# middle deck (finger-joint edge: black/white tape along the right edge front half)
mid = box_span(POST_X - 10, XF + 5, -DECK_HALF_W, DECK_HALF_W, MID_DECK_TOP - DECK_T, MID_DECK_TOP).edges("|Z").fillet(6)
post_cut = None
for y in (POST_Y, -POST_Y):
    c = box(POST + 0.6, POST + 0.6, 40, (POST_X, y, MID_DECK_TOP))
    post_cut = c if post_cut is None else post_cut.union(c)
mid = mid.cut(post_cut)
# cut-outs for the shock towers
for x in (XF - 24, XR + 24):
    mid = mid.cut(box(12, 130, 20, (x, 0, MID_DECK_TOP)))
add("middle_deck", "B04_middle_deck", mid, (0.28, 0.27, 0.26), "fab")
blk, wht = None, None
for i, x in enumerate(range(16, 150, 8)):
    t = box_span(x, x + 8, -DECK_HALF_W - 1.2, -DECK_HALF_W + 0.01, MID_DECK_TOP - DECK_T, MID_DECK_TOP)
    if i % 2 == 0:
        blk = t if blk is None else blk.union(t)
    else:
        wht = t if wht is None else wht.union(t)
add("edge_tape_black", "E03_edge_tape_black", blk, (0.05, 0.05, 0.05), "bought")
add("edge_tape_white", "E03_edge_tape_white", wht, (0.95, 0.95, 0.95), "bought")

# electronics on the middle deck (orange) + under-deck green board + hidden LiPo
ORANGE = (0.93, 0.42, 0.13)
vesc = box_span(25, 95, -70, -28, MID_DECK_TOP, MID_DECK_TOP + 22).edges("|Z").fillet(3)
vesc = vesc.union(box_span(30, 90, -66, -32, MID_DECK_TOP + 22, MID_DECK_TOP + 25))
add("vesc_motor_controller", "E04_vesc", vesc, ORANGE, "bought")
add("power_board_orange", "E05_power_board", box_span(100, 140, -70, -36, MID_DECK_TOP, MID_DECK_TOP + 18), ORANGE, "bought")
add("power_board_2_orange", "E05b_power_board", box_span(25, 70, 20, 60, MID_DECK_TOP, MID_DECK_TOP + 16), ORANGE, "bought")
add("green_receiver_board", "E06_green_board", box_span(62, 104, -66, -36, cz + 8, cz + 40), (0.35, 0.75, 0.3), "bought")
add("green_board_mount", "B05_green_board_mount", box_span(58, 108, -70, -30, cz + 4, cz + 8), GREY, "fab")
add("lipo_battery_hidden", "E07_lipo_3s", box_span(-84, 6, -24, 24, cz + 8, cz + 38), (0.15, 0.15, 0.55), "bought")

# standoffs: middle deck -> upper deck (front), chassis -> middle deck
HEX = 5.5 / math.cos(math.radians(30))
def standoff(x, y, z0, z1):
    return cq.Workplane("XY").polygon(6, HEX).extrude(z1 - z0).translate((x, y, z0))
for i, (x, y) in enumerate([(140, 62), (140, -62), (70, 62), (70, -62)]):
    add(f"standoff_upper_{i+1}", "H01_standoff_M3_upper_deck", standoff(x, y, MID_DECK_TOP, UP_DECK_BOT), (0.8, 0.8, 0.82), "fastener")
for i, (x, y) in enumerate([(125, 40), (125, -40), (-125, 40), (-125, -40)]):
    add(f"standoff_lower_{i+1}", "H02_standoff_M3_middle_deck", standoff(x, y, cz + 4, MID_DECK_TOP - DECK_T), (0.8, 0.8, 0.82), "fastener")

# upper deck (beige, Jetson + driver board) and rear wooden plate, same height
UZ0, UZ1 = UP_DECK_BOT, UP_DECK_BOT + UP_DECK_T
up = box_span(-8, 152, -DECK_HALF_W, DECK_HALF_W, UZ0, UZ1).edges("|Z").fillet(5)
up = up.cut(cq.Workplane("XY").pushPoints([(118, 40), (118, -40)]).slot2D(30, 8).extrude(10).translate((0, 0, UZ0 - 1)))
add("upper_deck", "B06_upper_deck", up, BEIGE, "fab")
rp = box_span(POST_X - 13, -8, -DECK_HALF_W, DECK_HALF_W, UZ0, UZ1)
rp = rp.cut(post_cut.translate((0, 0, UZ0 - MID_DECK_TOP + 2)))
rp = rp.cut(box(POST + 0.6, POST + 0.6, 40, (MAST_X, 0, UZ0)))
add("rear_plate", "B07_rear_plate", rp, WOOD, "fab")

# rear tray (wooden box with finger-joint crenellations) and green panel inside
TX0, TX1, TY, TZ0, TZ1 = POST_X + 10, -24, 66, UZ1, UZ1 + 46
def crenel(p, length, axis, z_top, fixed_c, x0):
    n = int(length // 16)
    for k in range(n):
        if k % 2 == 1:
            c0 = x0 + k * (length / n)
            if axis == "x":
                p = p.cut(box_span(c0, c0 + length / n, fixed_c - 5, fixed_c + 5, z_top - 6, z_top + 1))
            else:
                p = p.cut(box_span(fixed_c - 5, fixed_c + 5, c0, c0 + length / n, z_top - 6, z_top + 1))
    return p
walls = []
for s in (1, -1):
    w = box_span(TX0, TX1, s * TY - (4 if s > 0 else 0), s * TY + (0 if s > 0 else 4), TZ0, TZ1)
    walls.append(crenel(w, TX1 - TX0, "x", TZ1, s * TY + (-2 if s > 0 else 2), TX0))
for x in (TX0, TX1 - 4):
    w = box_span(x, x + 4, -TY, TY, TZ0, TZ1)
    walls.append(crenel(w, 2 * TY, "y", TZ1, x + 2, -TY))
tray = walls[0]
for w in walls[1:]:
    tray = tray.union(w)
tray = tray.union(box_span(TX0, TX1, -TY, TY, TZ0, TZ0 + 3))
add("rear_tray", "B08_rear_tray", tray, WOOD_LIGHT, "fab")
gp = (cq.Workplane("XY").rect(150, 118).extrude(6).edges("|Z").fillet(10)
      .rotate((0, 0, 0), (0, 1, 0), 12).translate(((TX0 + TX1) / 2 + 2, 0, TZ0 + 22)))
gp = gp.cut(cq.Workplane("XY").pushPoints([(x, y) for x in range(-55, 60, 18) for y in range(-45, 50, 18)])
            .circle(2.2).extrude(30).rotate((0, 0, 0), (0, 1, 0), 12).translate(((TX0 + TX1) / 2 + 2, 0, TZ0 + 8)))
add("green_panel", "E08_green_panel", gp, (0.52, 0.9, 0.38), "bought")

# roll frame: two rear posts, two top beams, two crossbars, camera mast, arm
for s, nm in ((1, "L"), (-1, "R")):
    add(f"frame_post_rear_{nm}", "B09_frame_post_rear",
        box_span(POST_X - POST / 2, POST_X + POST / 2, s * POST_Y - POST / 2, s * POST_Y + POST / 2,
                 MID_DECK_TOP - DECK_T, FRAME_TOP_REAR), WOOD, "fab")
    add(f"frame_beam_{nm}", "B10_frame_beam",
        bar((POST_X, s * POST_Y, FRAME_TOP_REAR - POST / 2), (MAST_X, s * POST_Y, FRAME_TOP_FRONT - POST / 2), POST, 10),
        WOOD, "fab")
    add(f"frame_post_front_{nm}", "B11_frame_post_front",
        box_span(MAST_X - 5, MAST_X + 5, s * POST_Y - 5, s * POST_Y + 5, UZ1, FRAME_TOP_FRONT - POST), WOOD, "fab")
add("frame_crossbar_rear", "B12_crossbar_rear",
    box_span(POST_X - POST / 2, POST_X + POST / 2, -POST_Y - POST / 2, POST_Y + POST / 2,
             FRAME_TOP_REAR - POST - 30, FRAME_TOP_REAR - 30), WOOD, "fab")
add("frame_crossbar_front", "B13_crossbar_front",
    box_span(MAST_X - POST / 2, MAST_X + POST / 2, -POST_Y - POST / 2, POST_Y + POST / 2,
             FRAME_TOP_FRONT - POST, FRAME_TOP_FRONT), WOOD, "fab")
add("camera_mast", "B14_camera_mast",
    box_span(MAST_X - 6, MAST_X + 6, -6, 6, MID_DECK_TOP, FRAME_TOP_FRONT - POST), (0.25, 0.22, 0.18), "fab")
arm = (box_span(MAST_X - 5, CAM_X + 6, -6, 6, FRAME_TOP_FRONT - 10, FRAME_TOP_FRONT)
       .union(box_span(CAM_X - 6, CAM_X + 6, -6, 6, FRAME_TOP_FRONT - 10, CAM_JOINT_Z - 4))
       .union(box_span(MAST_X - 5, MAST_X + 20, -6, 6, FRAME_TOP_FRONT - 34, FRAME_TOP_FRONT - 24)))
add("camera_arm", "B15_camera_arm", arm, WOOD, "fab")
add("camera_arm_plate", "B16_arm_top_plate", cyl_z(16, CAM_JOINT_Z - 4, CAM_JOINT_Z, CAM_X, 0), WOOD, "fab")

# camera head: glowing ring, ribbed pan joint, white housing with black visor
add("status_ring", "E09_status_ring", cyl_z(17, CAM_JOINT_Z, CAM_JOINT_Z + 5, CAM_X, 0).cut(
    cyl_z(11, CAM_JOINT_Z - 1, CAM_JOINT_Z + 6, CAM_X, 0)), (0.5, 0.95, 0.95), "bought", alpha=0.55)
pan = cyl_z(14, CAM_JOINT_Z + 5, CAM_JOINT_Z + 30, CAM_X, 0)
for k in range(5):
    pan = pan.union(cyl_z(16, CAM_JOINT_Z + 8 + k * 4.5, CAM_JOINT_Z + 10 + k * 4.5, CAM_X, 0))
add("pan_joint", "E10_pan_joint", pan, (0.55, 0.55, 0.57), "bought")
HZ0 = CAM_JOINT_Z + 30
head = cq.Workplane("XY").box(46, 44, 100).edges("|Y").fillet(14).edges().fillet(3).translate((0, 0, 50))
head = head.union(cq.Workplane("XZ").circle(12).extrude(26, both=True).translate((0, 0, 4)))
visor = cq.Workplane("XY").box(8, 34, 42).edges("|X").fillet(4).translate((22, 0, 72))
head_c = head.rotate((0, 0, 0), (0, 1, 0), -CAM_TILT).translate((CAM_X, 0, HZ0))
visor_c = visor.rotate((0, 0, 0), (0, 1, 0), -CAM_TILT).translate((CAM_X, 0, HZ0))
add("camera_head", "E11_camera_head", head_c.cut(visor_c), (0.94, 0.94, 0.93), "bought")
add("camera_visor", "E12_camera_visor", visor_c, (0.06, 0.06, 0.07), "bought")

# Jetson (carrier + module + heatsink + fan) on the upper deck
JX, JY = 100.0, 8.0
add("jetson_carrier", "E13_jetson_carrier", box_span(JX - 50, JX + 50, JY - 40, JY + 40, UZ1 + 6, UZ1 + 8), (0.1, 0.1, 0.1), "bought")
sink = box_span(JX - 30, JX + 34, JY - 30, JY + 30, UZ1 + 8, UZ1 + 13)
for k in range(13):
    yk = JY - 29 + k * 4.75
    sink = sink.union(box_span(JX - 30, JX + 34, yk, yk + 1.4, UZ1 + 13, UZ1 + 33))
sink = sink.cut(cyl_z(22, UZ1 + 22, UZ1 + 40, JX + 2, JY))
add("jetson_heatsink", "E14_jetson_heatsink", sink, (0.72, 0.72, 0.74), "bought")
fan = cyl_z(20, UZ1 + 22, UZ1 + 32, JX + 2, JY).cut(cyl_z(18, UZ1 + 25, UZ1 + 33, JX + 2, JY))
fan = fan.union(cyl_z(8, UZ1 + 22, UZ1 + 32, JX + 2, JY))
for k in range(7):
    blade = box(16, 3, 1.5, (JX + 2 + 12, JY, UZ1 + 29)).rotate((JX + 2, JY, 0), (JX + 2, JY, 1), k * 360 / 7 + 10)
    fan = fan.union(blade)
add("jetson_fan", "E15_jetson_fan", fan, (0.2, 0.2, 0.22), "bought")
ports = (box_span(JX - 50, JX - 35, JY - 30, JY - 14, UZ1 + 8, UZ1 + 22)
         .union(box_span(JX - 50, JX - 35, JY - 8, JY + 10, UZ1 + 8, UZ1 + 24))
         .union(box_span(JX - 50, JX - 38, JY + 16, JY + 32, UZ1 + 8, UZ1 + 20)))
add("jetson_ports", "E16_jetson_ports", ports, (0.6, 0.6, 0.62), "bought")
for i, (dx, dy) in enumerate([(-44, -34), (44, -34), (-44, 34), (44, 34)]):
    add(f"jetson_standoff_{i+1}", "H03_standoff_M3_6", standoff(JX + dx, JY + dy, UZ1, UZ1 + 6), (0.8, 0.8, 0.82), "fastener")

# driver / IO board (black PCB with red terminal blocks and relays) behind the Jetson
DX, DY = 22.0, 0.0
add("driver_pcb", "E17_driver_pcb", box_span(DX - 26, DX + 26, DY - 62, DY + 62, UZ1 + 5, UZ1 + 7), (0.12, 0.13, 0.12), "bought")
add("driver_terminals_red", "E18_terminal_blocks",
    box_span(DX - 22, DX - 10, DY - 58, DY - 30, UZ1 + 7, UZ1 + 19).union(
        box_span(DX + 6, DX + 18, DY - 58, DY - 42, UZ1 + 7, UZ1 + 19)), (0.8, 0.12, 0.1), "bought")
add("driver_relays", "E19_relays",
    box_span(DX - 22, DX - 4, DY - 20, DY + 0, UZ1 + 7, UZ1 + 23).union(
        box_span(DX - 22, DX - 4, DY + 6, DY + 26, UZ1 + 7, UZ1 + 23)).union(
        box_span(DX + 2, DX + 22, DY - 30, DY + 30, UZ1 + 7, UZ1 + 12)), (0.08, 0.08, 0.09), "bought")
add("driver_headers", "E20_pin_headers", box_span(DX + 18, DX + 24, DY - 50, DY + 50, UZ1 + 7, UZ1 + 15),
    (0.95, 0.95, 0.92), "bought")
for i, (dx, dy) in enumerate([(-22, -58), (22, -58), (-22, 58), (22, 58)]):
    add(f"driver_standoff_{i+1}", "H04_standoff_M3_5", standoff(DX + dx, DY + dy, UZ1, UZ1 + 5), (0.8, 0.8, 0.82), "fastener")

# front antenna with loop (black)
AX, AY = 136.0, -58.0
add("antenna", "E21_antenna", cyl_z(6, MID_DECK_TOP, MID_DECK_TOP + 10, AX, AY).union(
    cyl_z(2.5, MID_DECK_TOP + 10, MID_DECK_TOP + 118, AX, AY)).union(
    cq.Workplane("XZ").circle(8).circle(5.5).extrude(1.5, both=True).translate((AX, AY, MID_DECK_TOP + 125))),
    (0.07, 0.07, 0.07), "bought")

# fasteners: M3 button-head screws (ISO 7380) on top of every deck standoff and frame joint
def bhcs(x, y, z, up=True):
    h = cyl_z(2.85, z, z + 1.65, x, y).edges(">Z").fillet(1.2)
    return h if up else h.mirror("XY", (0, 0, z))
screw_pts = ([(x, y, UZ1) for x, y in [(140, 62), (140, -62), (70, 62), (70, -62)]] +
             [(x, y, MID_DECK_TOP) for x, y in [(125, 40), (125, -40), (-125, 40), (-125, -40)]] +
             [(x, y, UZ1) for x, y in [(POST_X - 6, 50), (POST_X - 6, -50), (-14, 72), (-14, -72)]] +
             [(x, y, UZ1 + 7) for x, y in [(JX - 44, JY - 34), (JX + 44, JY - 34), (JX - 44, JY + 34), (JX + 44, JY + 34)]] +
             [(x, y, UZ1 + 7) for x, y in [(DX - 22, -58), (DX + 22, -58), (DX - 22, 58), (DX + 22, 58)]])
scr = None
for p in screw_pts:
    s_ = bhcs(*p)
    scr = s_ if scr is None else scr.union(s_)
add("screws_M3_button_head", "H05_M3_button_head", scr, (0.65, 0.65, 0.68), "fastener")
side_scr = None
for x in (BOX_X0 + 8, BOX_X1 - 8):
    for z in (cz + 20, MID_DECK_TOP - 8, UP_DECK_BOT - 8):
        for y in (-79, 79):
            s_ = cq.Workplane("XZ").circle(2.85).extrude(1.65 if y > 0 else -1.65).translate((x, y if y < 0 else y + 1.65, z))
            s_ = cq.Workplane("XZ").circle(2.85).extrude(1.65).translate((x, y + (1.65 if y > 0 else 0), z))
            side_scr = s_ if side_scr is None else side_scr.union(s_)
add("screws_M3_side_panels", "H05_M3_button_head_side", side_scr, (0.65, 0.65, 0.68), "fastener")

# ----------------------------------------------------------------------------------
# Export
# ----------------------------------------------------------------------------------
def solid_of(wp):
    vals = [v for v in wp.vals() if isinstance(v, cq.Shape)]
    return vals[0] if len(vals) == 1 else cq.Compound.makeCompound(vals)


if __name__ == "__main__":
    asm = cq.Assembly(name="team_roboracer_car")
    for p in parts:
        asm.add(solid_of(p["shape"]), name=p["name"], color=cq.Color(*p["color"], p["alpha"]))
    asm.export(os.path.join(OUT, "ASSEMBLY_team_car.step"))
    done = set()
    rows = []
    for p in parts:
        rows.append(p)
        if p["ptype"] in done:
            continue
        done.add(p["ptype"])
        sh = solid_of(p["shape"])
        bb = sh.BoundingBox()
        local = sh.translate(cq.Vector(-(bb.xmin + bb.xmax) / 2, -(bb.ymin + bb.ymax) / 2, -bb.zmin))
        cq.exporters.export(cq.Workplane().add(local), os.path.join(OUT, "step", p["ptype"] + ".step"))
        if p["kind"] == "fab":
            cq.exporters.export(cq.Workplane().add(local), os.path.join(OUT, "stl", p["ptype"] + ".stl"),
                                tolerance=0.05, angularTolerance=0.2)
    with open(os.path.join(OUT, "parts_list.csv"), "w", newline="") as f:
        w = csv.writer(f)
        w.writerow(["part_type", "instance", "kind", "size_x_mm", "size_y_mm", "size_z_mm", "centre_x", "centre_y", "centre_z"])
        for p in rows:
            bb = solid_of(p["shape"]).BoundingBox()
            w.writerow([p["ptype"], p["name"], p["kind"], round(bb.xlen, 1), round(bb.ylen, 1), round(bb.zlen, 1),
                        round(bb.center.x, 1), round(bb.center.y, 1), round(bb.center.z, 1)])
    print(len(parts), "instances,", len(done), "part types")
