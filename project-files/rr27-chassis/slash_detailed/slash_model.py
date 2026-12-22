"""Traxxas Slash 4x4 VXL (68386-4) detailed model + RR27 race additions.
Car frame (mm): origin on the ground at mid-wheelbase, x forward, y left, z up.
Shapes follow the Traxxas exploded views; sizes are from the published specs (568 x 296 mm, WB 324) and standard
part sizes (bearings, screws). Every dimension without a published source is marked VERIFY in the BOM notes:
measure the real car with calipers and edit the constants below."""
import math
from shapely.geometry import Polygon
from dsl import (Part, C, rrect, slot, hexagon, poly_round, gear, arcpts, mirror_part, I3, rx, ry, rz, mm, z_to, apply)
from hw import HW

# ------------------------------------------------------------------ key dimensions (VERIFY unless noted)
AX = 162.0          # half wheelbase (spec WB 324)
WY = 126.5          # tyre centre y (spec width 296 - tyre width ~43)
ZA = 55.0           # axle height (tyre radius)
TYRE_R = 55.5
FLOOR_Z = 22.0      # chassis underside
PIN_Y, PIN_Z = 35.0, 30.0       # inner hinge pin
OPIN_Y, OPIN_Z = 88.0, 30.0     # outer hinge pin
KP_Y = 104.0        # kingpin / carrier centre line
DECK_Z = 75.0; DECK_T = 3.0
SPUR_X = -108.0; SHAFT_Z = 48.0
MOT_Y = -28.8       # 54T + 15T, 0.8 module: centre distance 27.6 + clearance

BLK = (0.08, 0.08, 0.09); DGRY = (0.22, 0.22, 0.24); GRY = (0.45, 0.46, 0.48); STEEL = (0.78, 0.79, 0.81)
ALU_B = (0.12, 0.38, 0.85); RUB = (0.05, 0.05, 0.05); SHK = (0.58, 0.59, 0.62); SPR_W = (0.93, 0.93, 0.93)
CLEAR = (0.80, 0.86, 0.92); PCB_G = (0.05, 0.40, 0.18); PRINT = (0.10, 0.45, 0.85); CF = (0.12, 0.12, 0.13)
FOAM = (0.98, 0.50, 0.08); YEL = (1.0, 0.82, 0.0); RED = (0.85, 0.06, 0.06); GOLD = (0.83, 0.68, 0.21)

PARTS = {}          # key -> Part
INST = []           # (key, R, t, group)
def P(p):
    PARTS[p.key] = p; return p
def put(key, R=None, t=(0, 0, 0), grp=None):
    INST.append((key, R or I3(), tuple(t), grp or PARTS[key].group))
def offset(pts, d):
    g = Polygon(pts).buffer(d, join_style=2)
    return [tuple(c) for c in g.exterior.coords][:-1]

# fastener placement: screw seat point + shank direction; nut seat + outward direction
def screw(pn_key, seat, shank_dir, grp='Hardware'):
    put(pn_key, z_to([-c for c in shank_dir]), seat, grp)
def nut(key, seat, out_dir, grp='Hardware'):
    put(key, z_to(out_dir), seat, grp)
def brg(key, centre, axis, grp='Hardware'):
    put(key, z_to(axis), centre, grp)
for k, h in HW.items(): P(h)

# ================================================================== CHASSIS 6822
CH_OUT = poly_round([(130, 45), (112, 70), (62, 82), (-60, 82), (-118, 72), (-148, 46), (-148, -46), (-118, -72), (-60, -82), (62, -82), (112, -70), (130, -45)], 10)
STANDOFFS = [(-60, 68), (-60, -68), (100, 62), (100, -62)]
def chassis():
    p = Part('CH6822', 'Chassis, Slash 4X4 (molded composite tub)', '6822', BLK, 'Slash chassis')
    inner = offset(CH_OUT, -3.0)
    holes = [slot(-30, 20, -22, 9), slot(-30, 20, 22, 9), slot(60, 95, 0, 8)] + [C(x, y, 2.0) for x, y in ((122, 32), (122, -32), (108, 40), (108, -40), (-140, 32), (-140, -32), (-126, 40), (-126, -40))]
    p.ext('XY', FLOOR_Z, 3, [(CH_OUT, holes)])
    p.ext('XY', FLOOR_Z + 3, 22, [(CH_OUT, [inner])])                              # side walls (nerf rails)
    for x in (-120, -85, -40, 0, 40, 75, 105):                                      # floor ribs
        w = 3.0; p.ext('XY', FLOOR_Z + 3, 4, [(rrect(x - w / 2, -76, x + w / 2, 76), [])])
    p.ext('XY', FLOOR_Z + 3, 4, [(rrect(-140, -1.5, 125, 1.5), [])])                # spine rib
    bay = rrect(-98, 6, 47, 57, 3); p.ext('XY', FLOOR_Z + 3, 16, [(bay, [offset(bay, -2.2)])])   # battery bay
    p.ext('XY', FLOOR_Z + 3, 6, [(rrect(-40, -78, 14, -32, 3), [rrect(-37, -75, 11, -35, 2)])])  # ESC pad frame
    for x, y in STANDOFFS: p.cyl((x, y, FLOOR_Z), (x, y, 30), 4.5)                  # deck standoff bosses
    for x, y in ((-103, 31), (52, 31)): p.cyl((x, y, FLOOR_Z), (x, y, 60), 3.5)   # battery hold-down posts
    for x0 in (42, 92): p.ext('XY', FLOOR_Z + 3, 25, [(rrect(x0, 24, x0 + 6, 46, 1), [])])  # servo posts
    for x, y in STANDOFFS + [(45, 29), (45, 41), (95, 29), (95, 41)]: p.cyl((x, y, FLOOR_Z - 1), (x, y, 51), 1.3, op='cut')
    for x, y in ((122, 32), (122, -32), (108, 40), (108, -40), (-140, 32), (-140, -32), (-126, 40), (-126, -40)):
        p.cyl((x, y, FLOOR_Z + 3), (x, y, FLOOR_Z + 9), 4.5); p.cyl((x, y, FLOOR_Z - 1), (x, y, FLOOR_Z + 10), 2.1, op='cut')
    return P(p)
chassis(); put('CH6822')

# ================================================================== FRONT / REAR CLIPS (diff housing + bulkhead + skid)
def diff_housing(key, pn, name, sx):
    """sx=+1 front (pinion nose points -x), -1 rear (nose points +x). Built at the axle line."""
    ax = sx * AX
    p = Part(key, name, pn, BLK, 'Slash front' if sx > 0 else 'Slash rear')
    body = poly_round([(-34, 24), (34, 24), (36, 60), (28, 84), (-28, 84), (-36, 60)], 6)
    p.ext('YZ', ax - 24 if sx > 0 else ax - 16, 40, [(body, [])])
    for sy in (1, -1):                                                               # output bosses
        p.cyl((ax - 4, sy * 30, ZA), (ax - 4, sy * 40, ZA), 11)
        p.cyl((ax - 4, sy * 20, ZA), (ax - 4, sy * 41, ZA), 7.5, op='cut')
    nose = ax - sx * 24
    p.cyl((nose, 0, SHAFT_Z + 2), (ax - sx * 46, 0, SHAFT_Z), 12, 10)               # pinion nose
    p.cyl((ax - sx * 50, 0, SHAFT_Z), (ax, 0, SHAFT_Z + 2), 4.2, op='cut')
    p.ext('YZ', ax - 18 if sx > 0 else ax - 10, 28, [(rrect(-26, 32, 26, 78, 8), [])], 'cut')               # ring-gear cavity
    for sy in (1, -1):                                                               # hinge-pin lugs
        for x0, x1 in ((ax - 26, ax - 16), (ax + 12, ax + 22)):
            p.cyl((x0, sy * PIN_Y, PIN_Z), (x1, sy * PIN_Y, PIN_Z), 5)
            p.box(((x0 + x1) / 2, sy * (PIN_Y - 6), (PIN_Z + 26) / 2), (x1 - x0, 12, 26 - PIN_Z + 8))
        p.cyl((ax - 27, sy * PIN_Y, PIN_Z), (ax + 23, sy * PIN_Y, PIN_Z), 1.55, op='cut')
    for sy in (1, -1):                                                               # lid screw bosses
        for x in (ax - sx * 16, ax + sx * 10): p.cyl((x, sy * 22, 82), (x, sy * 22, 86), 3.5)
    return P(p)
def skid(key, pn, name, sx):
    p = Part(key, name, pn, BLK, 'Slash front' if sx > 0 else 'Slash rear')
    prof = [(100, 18), (205, 18), (246, 42), (256, 44), (256, 50), (244, 48), (203, 23), (100, 23)]
    prof = [(sx * u, v) for u, v in prof]
    if sx < 0: prof = prof[::-1]
    p.ext('XZ', -42, 84, [(prof, [])])
    p.ext('XY', 0, 60, [(rrect(sx * 100 - 1 if sx > 0 else -260, -45, 260 if sx > 0 else -sx * -100 + 1, -26), []), (rrect(sx * 100 - 1 if sx > 0 else -260, 26, 260 if sx > 0 else -100 + 1, 45), [])], 'cut') if False else None
    for sy in (1, -1):                                                               # side relief chamfers
        tri = [(sx * 190, sy * 42), (sx * 260, sy * 42), (sx * 260, sy * 22)]
        if (sx * sy) < 0: tri = tri[::-1]
        p.ext('XY', 0, 60, [(tri, [])], 'cut')
    for x, y in ((122, 32), (122, -32), (108, 40), (108, -40)):
        p.cyl((sx * x, y, 23), (sx * x, y, 26), 4.5)
    for y in (-30, 0, 30): p.ext('XY', 23, 3, [(rrect(min(sx * 140, sx * 200), y - 1.5, max(sx * 140, sx * 200), y + 1.5), [])])
    return P(p)
def tower(key, pn, name, sx, top, half_w, holes_y):
    x0 = sx * (AX + 20) if sx > 0 else -(AX + 25)
    p = Part(key, name, pn, BLK, 'Slash front' if sx > 0 else 'Slash rear')
    out = poly_round([(-38, 52), (38, 52), (half_w, top - 14), (half_w, top), (-half_w, top), (-half_w, top - 14)], 6)
    cut = [poly_round([(-22, 62), (22, 62), (half_w - 22, top - 22), (-(half_w - 22), top - 22)], 5)]
    hl = [C(sy * y, top - 7, 1.6) for y in holes_y for sy in (1, -1)]
    p.ext('YZ', x0, 5, [(out, cut + hl)])
    p.ext('YZ', x0, 5, [(rrect(-6, 62, 6, top - 18), [])])                           # centre web
    xs = x0 - 4 if sx > 0 else x0 + 5
    p.ext('YZ', xs, 4, [(rrect(-30, 52, 30, 84, 4), [C(-18, 70, 1.6), C(18, 70, 1.6)])])  # spacer to housing
    return P(p)
def tie_bar(key, pn, name, sx):
    p = Part(key, name, pn, ALU_B, 'Slash front' if sx > 0 else 'Slash rear')
    ax = sx * AX; xa, xb = sorted((ax - sx * 22, ax + sx * 22))
    p.ext('XY', 86, 4, [(poly_round([(xa, -30), (xb, -34), (xb, 34), (xa, 30)], 5), [C(ax - sx * 16, sy * 22, 1.6) for sy in (1, -1)] + [C(ax, sy * 26, 1.6) for sy in (1, -1)] + [slot(ax - 8, ax + 8, 0, 8)])])
    return P(p)

diff_housing('DH6881', '6881', 'Housing, differential, front (with bulkhead)', 1); put('DH6881')
diff_housing('DH6880', '6880', 'Housing, differential, rear (with bulkhead)', -1); put('DH6880')
skid('SK6830', '6830X', 'Bulkhead / skid plate, front (stock bumper mount)', 1); put('SK6830')
skid('SK6829', '6829', 'Bulkhead / skid plate, rear', -1); put('SK6829')
tower('TW9038', '9038', 'Shock tower, front, extreme heavy duty', 1, 152, 82, (58, 66, 74)); put('TW9038')
tower('TW9039', '9039', 'Shock tower, rear, extreme heavy duty', -1, 165, 86, (60, 68, 76)); put('TW9039')
tie_bar('TB6823F', '6823', 'Bulkhead tie bar, front (aluminium)', 1); put('TB6823F')
tie_bar('TB6823R', '6823', 'Bulkhead tie bar, rear (aluminium)', -1); put('TB6823R')
# housing lid screws, tie-bar screws, tower screws, clip-to-chassis screws
for sx, g in ((1, 'Slash front'), (-1, 'Slash rear')):
    ax = sx * AX
    for sy in (1, -1):
        screw('S2579', (ax - sx * 16, sy * 22, 90), (0, 0, -1))                    # tie bar to housing
        screw('S3965', (ax - 4 - sx * 0, sy * 41.5, ZA + 8), (0, -sy, 0))           # output seal cap screws
        tx = sx * (AX + 25) if sx > 0 else -(AX + 25)
        screw('S2577', (sx * (AX + 25) if sx > 0 else -(AX + 25), sy * 18, 70), (-sx, 0, 0))   # tower to housing
    for x, y in ((122, 32), (122, -32), (108, 40), (108, -40)):
        screw('S3937', (sx * x, y, FLOOR_Z + 9), (0, 0, -1))                       # clip to chassis (from top)
    for sy in (1, -1):
        screw('S2552', (ax - sx * 30, sy * 20, 18), (0, 0, 1))                     # skid to housing (countersunk)

# ================================================================== SUSPENSION ARMS 3655 (same part at all 4 corners)
def arm():
    p = Part('AR3655', 'Suspension arm, extreme heavy duty (front/rear, left/right)', '3655', BLK, 'Slash suspension')
    out = poly_round([(-26, PIN_Y + 2), (26, PIN_Y + 2), (26, 70), (17, OPIN_Y + 6), (-17, OPIN_Y + 6), (-26, 70)], 4)
    holes = [poly_round([(-15, 46), (15, 46), (15, 62), (8, 74), (-8, 74), (-15, 62)], 3)]
    p.ext('XY', 26, 5, [(out, holes)])
    p.ext('XY', 31, 4, [(out, [offset(out, -3)])])                                   # perimeter rib
    p.ext('XY', 31, 4, [(rrect(-1.5, PIN_Y + 2, 1.5, OPIN_Y), [])])                  # centre rib
    p.cyl((-15, PIN_Y, PIN_Z), (11, PIN_Y, PIN_Z), 5)                                # inner pivot tube
    for a, b in ((-17, -9.5), (9.5, 17)): p.cyl((a, OPIN_Y, OPIN_Z), (b, OPIN_Y, OPIN_Z), 4.8)
    p.ext('XY', 25, 12, [(rrect(-9.5, OPIN_Y - 7, 9.5, OPIN_Y + 8), [])], 'cut')     # notch for c-hub/carrier lug
    for s in (1, -1):                                                                # shock lugs both sides
        a, b = sorted((s * 20, s * 25)); p.box(((a + b) / 2, 78, 36), (b - a, 10, 20))
        p.cyl((a - 0.5, 78, 41), (b + 0.5, 78, 41), 1.4, op='cut')
    p.cyl((-16, PIN_Y, PIN_Z), (12, PIN_Y, PIN_Z), 1.55, op='cut')
    p.cyl((-18, OPIN_Y, OPIN_Z), (18, OPIN_Y, OPIN_Z), 1.55, op='cut')
    return P(p)
arm()
for sx in (1, -1):
    for sy in (1, -1):
        R = I3() if sy > 0 else rz(180)
        put('AR3655', R, (sx * AX, 0, 0))
        # hinge pins
        put('P9042L', z_to((1, 0, 0)), (sx * AX - 2, sy * PIN_Y, PIN_Z))
        put('P9042S' if sx > 0 else 'P9050', z_to((1, 0, 0)), (sx * AX, sy * OPIN_Y, OPIN_Z))

# ================================================================== FRONT: caster blocks, steering blocks / REAR: carriers
def c_hub():
    p = Part('CB9032L', 'Caster block (C-hub), extreme heavy duty, left', '9032', BLK, 'Slash front')
    c = poly_round([(84, 24), (93, 24), (93, 32), (110, 32), (110, 38), (91, 38), (91, 72), (110, 72), (110, 78), (91, 80), (84, 80)], 2)
    p.ext('YZ', AX - 9, 18, [(c, [])])
    p.cyl((AX - 9.4, OPIN_Y, OPIN_Z), (AX + 9.4, OPIN_Y, OPIN_Z), 5.2)
    p.cyl((AX - 10, OPIN_Y, OPIN_Z), (AX + 10, OPIN_Y, OPIN_Z), 1.55, op='cut')
    p.cyl((AX, KP_Y, 31), (AX, KP_Y, 39), 5); p.cyl((AX, KP_Y, 71), (AX, KP_Y, 79), 5)  # kingpin bosses
    p.cyl((AX, KP_Y, 20), (AX, KP_Y, 90), 1.55, op='cut')
    p.cyl((AX, 97, 78), (AX, 97, 82), 4)                                               # camber-link boss
    return P(p)
def steer_block():
    p = Part('SB9037L', 'Steering block, extreme heavy duty, left', '9037', BLK, 'Slash front')
    p.ext('YZ', AX - 10, 20, [(poly_round([(93, 39), (115, 39), (115, 71), (93, 71)], 5), [])])
    p.cyl((AX, KP_Y, 38.5), (AX, KP_Y, 71.5), 5.5)
    p.ext('XY', 58, 6, [(poly_round([(AX - 6, 95), (AX - 6, 110), (AX - 26, 103), (AX - 26, 93)], 2), [])])   # steering arm
    p.cyl((AX - 22, 98, 58), (AX - 22, 98, 64), 4.5)
    p.cyl((AX - 22, 98, 55), (AX - 22, 98, 65), 1.3, op='cut')
    p.cyl((AX, 92, ZA), (AX, 116, ZA), 3.1, op='cut')
    p.cyl((AX, 92, ZA), (AX, 97, ZA), 6.0, op='cut')        # 6x12x4 seat
    p.cyl((AX, 111, ZA), (AX, 116, ZA), 9.0, op='cut')      # 12x18x4 seat
    p.cyl((AX, KP_Y, 30), (AX, KP_Y, 80), 1.55, op='cut')
    return P(p)
def carrier():
    p = Part('RC9050L', 'Carrier, stub axle, rear, extreme heavy duty, left', '9050', BLK, 'Slash rear')
    c = poly_round([(84, 24), (93, 24), (93, 34), (114, 38), (114, 72), (93, 76), (93, 84), (84, 84)], 3)
    p.ext('YZ', -AX - 9, 18, [(c, [C(103, 44, 3.5), C(103, 66, 3.5)])])
    p.cyl((-AX - 9.4, OPIN_Y, OPIN_Z), (-AX + 9.4, OPIN_Y, OPIN_Z), 5.2)
    p.cyl((-AX - 10, OPIN_Y, OPIN_Z), (-AX + 10, OPIN_Y, OPIN_Z), 1.55, op='cut')
    p.cyl((-AX, 94, ZA), (-AX, 114, ZA), 11)
    p.cyl((-AX, 90, ZA), (-AX, 116, ZA), 3.1, op='cut')
    p.cyl((-AX, 90, ZA), (-AX, 97, ZA), 6.0, op='cut'); p.cyl((-AX, 110, ZA), (-AX, 116, ZA), 9.0, op='cut')
    p.cyl((-AX, 97, 72), (-AX, 97, 86), 4)
    return P(p)
mirror_part(c_hub(), 'CB9032R', 'Caster block (C-hub), extreme heavy duty, right'); P(mirror_part(PARTS['CB9032L'], 'CB9032R', 'Caster block (C-hub), extreme heavy duty, right'))
P(mirror_part(steer_block(), 'SB9037R', 'Steering block, extreme heavy duty, right'))
P(mirror_part(carrier(), 'RC9050R', 'Carrier, stub axle, rear, extreme heavy duty, right'))
for k in ('CB9032L', 'CB9032R', 'SB9037L', 'SB9037R', 'RC9050L', 'RC9050R'): put(k)
P(Part('KP9043', 'Screw pin 3x16mm, extreme heavy duty (kingpin)', '9043', STEEL, 'HW')
                    .rev([(0, -16), (1.4, -16), (1.5, -15.7), (1.5, 0), (2.6, 0), (2.6, 1.8), (0, 1.8)])
                    .ext('XY', 0.6, 1.3, [(hexagon(0, 0, 1.5), [])], 'cut'))
for sy in (1, -1):
    for z in (31, 79):    # kingpin screw pins 9043 (top from above, bottom from below)
        screw_dir = (0, 0, -1) if z > 50 else (0, 0, 1)
        put('KP9043', z_to([-c for c in screw_dir]), (AX, sy * KP_Y, z + (1 if z > 50 else -1)))


# ================================================================== STUB AXLES, HUBS, BEARINGS, WHEEL NUTS
def stub_axle(key, pn, name):
    p = Part(key, name, pn, STEEL, 'Slash driveline')   # local z = outward along axle, z=0 at CV cup mouth
    p.rev([(0, -10), (7.8, -10), (8.6, -6), (8.6, 0), (4.0, 2), (3.0, 3), (3.0, 37), (2.0, 37.5), (2.0, 46), (0, 46)])
    p.cyl((0, 0, -10.5), (0, 0, -3), 5.2, op='cut')
    return P(p)
stub_axle('SA9056', '9056', 'Stub axle assembly, front, outer, extreme heavy duty (6 mm CV)')
stub_axle('SA9055', '9055', 'Stub axle assembly, rear, outer, extreme heavy duty (6 mm CV)')
P(Part('HB9069', 'Wheel hub, 12 mm hex (steel), extreme heavy duty', '9069', STEEL, 'Slash driveline')
  .ext('XY', 0, 7, [(hexagon(0, 0, 12), [C(0, 0, 3.05)])]).cyl((0, 0, -1.2), (0, 0, 0), 5.0).cyl((0, 0, -1.3), (0, 0, 0.1), 3.05, op='cut')
  .box((0, 0, 3.5), (13, 2.1, 2.2), op='cut'))
for sx in (1, -1):
    for sy in (1, -1):
        out = (0, sy, 0); X = sx * AX
        put('SA9056' if sx > 0 else 'SA9055', z_to(out), (X, sy * 86, ZA))
        brg('B5117A', (X, sy * 95, ZA), out); brg('B5120A', (X, sy * 113, ZA), out)
        put('W3981', z_to(out), (X, sy * 115.2, ZA))
        put('HB9069', z_to(out), (X, sy * 116, ZA))
        put('P2754', z_to((0, 0, 1)), (X, sy * 119.5, ZA))
        nut('N3647', (X, sy * 123, ZA), out)

# ================================================================== DRIVESHAFTS 9051 / 9052 + output yokes 9057
def driveshaft(key, pn, name, L):
    p = Part(key, name, pn, STEEL, 'Slash driveline')   # local z from inboard yoke (0) to CV ball (L)
    p.rev([(0, 0), (6.5, 0), (6.5, 7), (4.5, 9), (4.5, 26), (3.0, 27), (3.0, L - 7), (5.5, L - 5), (5.5, L), (0, L)])
    p.box((0, 0, 3.5), (14, 3, 7), op='cut')
    p.cyl((0, -7, 3.5), (0, 7, 3.5), 1.2)               # u-joint cross pin
    for k in range(6): a = math.radians(30 + 60 * k); p.box((4.6 * math.cos(a), 4.6 * math.sin(a), 18), (1.2, 1.2, 14), op='cut')
    return P(p)
driveshaft('DS9051', '9051', 'Driveshaft assembly, front, extreme heavy duty (6 mm axle)', 44)
driveshaft('DS9052', '9052', 'Driveshaft assembly, rear, extreme heavy duty (6 mm axle)', 44)
P(Part('OY9057', 'Differential output yoke, extreme heavy duty', '9057', STEEL, 'Slash driveline')
  .rev([(0, -9), (4.9, -9), (4.9, -1), (6.5, -1), (6.5, 5), (0, 5)]).box((0, 0, 3), (14, 3.4, 4.4), op='cut'))
for sx in (1, -1):
    for sy in (1, -1):
        out = (0, sy, 0); X = sx * AX - 4 * (sx > 0) + 0
        put('OY9057', z_to(out), (sx * AX, sy * 38, ZA))
        put('DS9051' if sx > 0 else 'DS9052', z_to(out), (sx * AX, sy * 42, ZA))
        brg('B5119', (sx * AX - 4, sy * 36, ZA), out)

# ================================================================== DIFFS (inside the housings)
def diff_unit(key, pn, name):
    p = Part(key, name, pn, GRY, 'Slash driveline')     # local z = output axis
    p.rev([(0, -18), (5, -18), (5, -14), (14, -12), (15, -6), (15, 10), (11, 13), (5, 14), (5, 18), (0, 18)])
    p.ext('XY', -10, 5, [(gear(37, 1.05), [C(0, 0, 9)])])                              # ring gear 37T
    return P(p)
diff_unit('DF6788', '6788', 'Differential, front, complete (13/37, with pinion)')
diff_unit('DF6789', '6789', 'Differential, rear, complete (13/37, with pinion)')
P(Part('PN5379', 'Pinion gear, differential, 13T (input)', '5379X', STEEL, 'Slash driveline')
  .ext('XY', 0, 7, [(gear(13, 1.05), [])]).cyl((0, 0, -16), (0, 0, 0), 2.5))
for sx in (1, -1):
    put('DF6788' if sx > 0 else 'DF6789', z_to((0, 1, 0)), (sx * AX - 4, 0, ZA))
    put('PN5379', z_to((sx, 0, 0)), (sx * AX - sx * 30, 0, SHAFT_Z + 1))
    for d in (34, 42): brg('B5118', (sx * AX - sx * d, 0, SHAFT_Z + 1), (sx, 0, 0))

# ================================================================== CENTER DRIVELINE / TRANSMISSION
P(Part('SS6893', 'Input shaft (slipper shaft) with bearing adapter and pin', '6893', STEEL, 'Slash transmission')
  .cyl((0, 0, 0), (0, 0, 40), 2.5).cyl((0, 0, 14), (0, 0, 20), 5.0).cyl((0, 0, 40), (0, 0, 48), 2.0))
put('SS6893', z_to((1, 0, 0)), (-AX + 44, 0, SHAFT_Z))
def spur():
    p = Part('SG3956', 'Spur gear, 54-tooth, 32-pitch (0.8 module)', '3956', BLK, 'Slash transmission')
    holes = [C(0, 0, 2.6)] + [C(13 * math.cos(math.radians(a)), 13 * math.sin(math.radians(a)), 5) for a in range(0, 360, 60)]
    p.ext('XY', -1.5, 3, [(gear(54, 0.8), holes)])
    p.ext('XY', -3, 6, [(C(0, 0, 18.4), [C(0, 0, 16.6), C(0, 0, 2.6)])])
    p.ext('XY', -3, 6, [(C(0, 0, 7), [C(0, 0, 2.6)])])
    return P(p)
spur(); put('SG3956', z_to((1, 0, 0)), (SPUR_X, 0, SHAFT_Z))
P(Part('SC6878', 'Slipper clutch: pressure plate & hub, friction pads, spring', '6878', (0.70, 0.71, 0.74), 'Slash transmission')
  .cyl((0, 0, 0), (0, 0, 2), 15).cyl((0, 0, 2), (0, 0, 10), 5.5, 6.5).pipe([(4.5 * math.cos(t / 6.0), 4.5 * math.sin(t / 6.0), 2.5 + t * 0.06) for t in range(0, 100, 3)], 0.6))
put('SC6878', z_to((-1, 0, 0)), (SPUR_X - 3.2, 0, SHAFT_Z))
put('SC6878', z_to((1, 0, 0)), (SPUR_X + 3.2, 0, SHAFT_Z))
nut('N5552A', (SPUR_X - 14, 0, SHAFT_Z), (-1, 0, 0))
P(Part('PG3943', 'Pinion gear, 32-pitch, 15T (VERIFY stock tooth count)', '3943', STEEL, 'Slash transmission')
  .ext('XY', 0, 8, [(gear(15, 0.8), [C(0, 0, 2.55)])]).cyl((0, 0, 8), (0, 0, 11), 4.5).cyl((0, 0, 7), (0, 0, 12), 2.55, op='cut'))
put('PG3943', z_to((1, 0, 0)), (SPUR_X - 4, MOT_Y, SHAFT_Z))
screw('S2743', (SPUR_X + 5.5, MOT_Y, SHAFT_Z + 4.5), (0, 0, -1))
def motor():
    p = Part('MO3351R', 'Motor, Velineon 3500 brushless (540 can)', '3351R', (0.18, 0.18, 0.2), 'Slash transmission')
    p.rev([(0, 0), (2.5, 0), (2.5, -14), (6.5, -14), (6.5, -12.5), (17.5, -12.5), (18, -11.5), (18, 36), (17.5, 37), (0, 37)])
    for z in (-6, 0, 6, 12, 18, 24, 30): p.cyl((0, 0, z), (0, 0, z + 1.2), 18.4)
    for a in (0, 180): p.cyl((8.5 * math.cos(math.radians(a)), 8.5 * math.sin(math.radians(a)), -13), (8.5 * math.cos(math.radians(a)), 8.5 * math.sin(math.radians(a)), -8), 1.4, op='cut')
    return P(p)
motor(); put('MO3351R', z_to((1, 0, 0)), (SPUR_X - 12 + 14, MOT_Y, SHAFT_Z))  # shaft tip toward the spur side
P(Part('EB3354R', 'Motor cover / endbell heat-sink cap, Velineon 3500', '3354R', DGRY, 'Slash transmission')
  .cyl((0, 0, 0), (0, 0, 8), 18.6).ext('XY', 2, 6.5, [(C(0, 0, 18.7), [C(0, 0, 16.5)])], 'cut')
  .ext('XY', 4, 4.5, [(rrect(-19, -1, 19, 1), []), (rrect(-1, -19, 1, 19), [])], 'join'))
put('EB3354R', z_to((1, 0, 0)), (SPUR_X - 12 + 14 + 37, MOT_Y, SHAFT_Z))
def motor_mount():
    p = Part('MM6860', 'Motor mount + motor plate (6860A / 6890)', '6860A', (0.65, 0.66, 0.70), 'Slash transmission')
    out = poly_round([(-50, 18), (14, 18), (14, 70), (-50, 70)], 6)
    p.ext('YZ', SPUR_X + 6, 4, [(out, [C(MOT_Y, SHAFT_Z, 6.5), C(MOT_Y + 9.5 * 0 - 0, SHAFT_Z + 12.5, 1.6), C(MOT_Y, SHAFT_Z - 12.5, 1.6), C(0, SHAFT_Z, 7.5)])])
    p.ext('YZ', SPUR_X + 6, 26, [(rrect(-50, 18, 14, 23, 2), [])])     # foot on the chassis
    return P(p)
motor_mount(); put('MM6860')
for dz in (12.5, -12.5): screw('S2550', (SPUR_X + 6, MOT_Y, SHAFT_Z + dz), (1, 0, 0))
for y in (-40, 6): screw('S2577', (SPUR_X + 20, y, 23), (0, 0, -1))
brg('B5119', (SPUR_X + 8, 0, SHAFT_Z), (1, 0, 0))
def gear_cover():
    p = Part('GC6877', 'Gear cover (with motor wire hold-down clip)', '6877', BLK, 'Slash transmission')
    o = poly_round([(-58, 18), (26, 18), (26, 76), (-58, 76)], 18)
    p.ext('YZ', SPUR_X - 14, 14, [(o, [offset(o, -2.0)])])
    p.ext('YZ', SPUR_X - 16, 2, [(o, [])])
    return P(p)
gear_cover(); put('GC6877')
screw('S2575', (SPUR_X - 16, -16, 74), (1, 0, 0))
P(Part('CD6855', 'Driveshaft, center (aluminium) with front drive hub 6888X', '6855', ALU_B, 'Slash transmission')
  .cyl((0, 0, 0), (0, 0, 196), 4.0).cyl((0, 0, -6), (0, 0, 4), 6.0, 5.5).cyl((0, 0, 192), (0, 0, 202), 5.5, 6.0))
put('CD6855', z_to((1, 0, 0)), (SPUR_X + 16, 0, SHAFT_Z))
P(Part('DH6888', 'Drive hub, center, rear (on slipper shaft) + 4x3 set screw', '6888', STEEL, 'Slash transmission').cyl((0, 0, 0), (0, 0, 10), 6.0).cyl((0, 0, -1), (0, 0, 11), 2.55, op='cut'))
put('DH6888', z_to((-1, 0, 0)), (-AX + 54, 0, SHAFT_Z))
screw('S6888GS', (-AX + 50, 0, SHAFT_Z + 6), (0, 0, -1))
P(Part('CV6841', 'Cover, center driveshaft (clear)', '6841', CLEAR, 'Slash chassis')
  .ext('XY', 58, 1.5, [(poly_round([(-92, -9), (112, -9), (118, -5), (118, 5), (112, 9), (-92, 9)], 3), [C(-86, 0, 1.6), C(112, 0, 1.6)])])
  .ext('XZ', -9, 1.5, [(rrect(-92, 26, 118, 59.5), [])]).ext('XZ', 7.5, 1.5, [(rrect(-92, 26, 118, 59.5), [])]))
put('CV6841')
for x in (-86, 112): screw('S2575', (x, 0, 59.5), (0, 0, -1))

# ================================================================== STEERING: bellcranks, drag link, servo, links
def bellcrank(key, name, sy):
    p = Part(key, name, '6845X', BLK, 'Slash steering')
    x0 = AX - 38; y0 = sy * 18
    pts = [(x0 - 7, y0 - 5), (x0 + 18, sy * 26), (x0 + 19, sy * 34), (x0 + 13, sy * 36), (x0 - 13, y0 + 4), (x0 - 16, y0 - 2)]
    if sy < 0: pts = [(x, y) for x, y in pts][::-1]
    p.ext('XY', 64, 5, [(poly_round(pts, 3), [])])
    p.cyl((x0, y0, 62), (x0, y0, 71), 5.5)
    p.cyl((x0 + 16, sy * 30, 64), (x0 + 16, sy * 30, 69), 4)
    p.cyl((x0 - 12, y0, 64), (x0 - 12, y0, 69), 4)
    p.cyl((x0, y0, 60), (x0, y0, 72), 4.0, op='cut')
    return P(p)
bellcrank('BC6845L', 'Steering bellcrank, left (with servo saver)', 1); bellcrank('BC6845R', 'Steering bellcrank, right', -1)
put('BC6845L'); put('BC6845R')
P(Part('BP6845', 'Bellcrank post support (on front housing)', '6881', BLK, 'Slash steering')
  .ext('XY', 57, 5, [(poly_round([(AX - 46, -26), (AX - 24, -26), (AX - 24, 26), (AX - 46, 26)], 5), [])])
  .cyl((AX - 38, 18, 30), (AX - 38, 18, 62), 4).cyl((AX - 38, -18, 30), (AX - 38, -18, 62), 4))
put('BP6845')
for sy in (1, -1):
    brg('B5114', (AX - 38, sy * 18, 63.5), (0, 0, 1)); brg('B5114', (AX - 38, sy * 18, 69.5), (0, 0, 1))
    screw('S3967', (AX - 38, sy * 18, 72), (0, 0, -1))
def link(key, pn, name, L, col=GRY, tb_col=ALU_B):
    """turnbuckle with two rod ends; local z from ball 1 (0) to ball 2 (L)."""
    p = Part(key, name, pn, BLK, 'Slash links')
    for z0, s in ((0, 1), (L, -1)):
        p.cyl((-3.2, 0, z0), (3.2, 0, z0), 5.0)                          # rod-end cup (axis local x)
        p.cyl((0, 0, z0 + s * 3), (0, 0, z0 + s * 11), 3.2)
        p.cyl((-4, 0, z0), (4, 0, z0), 2.6, op='cut')
    p.cyl((0, 0, 10), (0, 0, L - 10), 1.9)                                    # turnbuckle
    p.ext('XY', L / 2 - 4, 8, [(hexagon(0, 0, 4.5), [])])
    return P(p)
P(Part('HB5525', 'Hollow ball (rod-end ball)', '5525', STEEL, 'HW').rev([(1.6, -2.4), (2.6, -2.4)] + [(2.95 * math.cos(math.radians(a)), 2.95 * math.sin(math.radians(a))) for a in range(-50, 55, 15)] + [(2.6, 2.4), (1.6, 2.4)]))
link('TL5539', '5539', 'Toe link (steering), 58 mm turnbuckle, assembled with rod ends & hollow balls', 68.0)
link('CL5539', '5539', 'Camber link, front, 58 mm turnbuckle, assembled', 74.1)
link('CL3644', '3644', 'Camber link, rear, 39 mm turnbuckle (69 c-c), assembled', 74.1)
link('DL6846', '6846', 'Steering linkage (servo link, 3x20 turnbuckle) + rod ends', 52.3)
def place_link(key, a, b, ball_axis=(0, 0, 1), grp='Slash links'):
    d = [b[i] - a[i] for i in range(3)]; L = math.sqrt(sum(x * x for x in d))
    # orient so the rod-end cup axis (local x) is close to the ball-stud axis
    R = z_to(d)
    lx = [R[0][0], R[1][0], R[2][0]]
    best = None
    for spin in range(0, 360, 15):
        Rs = z_to(d, spin); lx = [Rs[0][0], Rs[1][0], Rs[2][0]]
        s = abs(sum(lx[i] * ball_axis[i] for i in range(3)))
        if best is None or s > best[0]: best = (s, Rs)
    put(key, best[1], a, grp)
    for q in (a, b):
        put('HB5525', z_to(ball_axis), q)
for sy in (1, -1):
    a = (AX - 22, sy * 30, 69.5); b = (AX - 22, sy * 98, 65.5)
    place_link('TL5539', a, b)
    screw('S2579', (b[0], b[1], b[2] + 2.5), (0, 0, -1)); screw('S2577', (a[0], a[1], a[2] + 2.5), (0, 0, -1))
    for sx, key, top in ((1, 'CL5539', 82.0), (-1, 'CL3644', 86.0)):
        a = (sx * AX, sy * 26, 93.0); b = (sx * AX, sy * 97, top + 3)
        place_link(key, a, b)
        screw('S2579', (a[0], a[1], a[2] + 2.5), (0, 0, -1)); screw('S2579', (b[0], b[1], b[2] + 2.5), (0, 0, -1))
SERVO_X = 70.0
def servo():
    p = Part('SV2075', 'Servo, digital high-torque, waterproof (2075)', '2075', BLK, 'Slash steering')
    p.ext('XY', 26, 37, [(rrect(SERVO_X - 20.2, 25, SERVO_X + 20.2, 45, 1.5), [])])
    p.ext('XY', 49, 2.5, [(rrect(SERVO_X - 27, 25, SERVO_X + 27, 45, 2), [slot(SERVO_X - 25, SERVO_X - 22, 30, 2.6), slot(SERVO_X - 25, SERVO_X - 22, 40, 2.6), slot(SERVO_X + 22, SERVO_X + 25, 30, 2.6), slot(SERVO_X + 22, SERVO_X + 25, 40, 2.6)])])
    p.cyl((SERVO_X - 10, 35, 63), (SERVO_X - 10, 35, 66), 6)
    p.cyl((SERVO_X - 10, 35, 66), (SERVO_X - 10, 35, 69), 3)
    return P(p)
servo(); put('SV2075')
for dx in (-23.5, 23.5):
    for y in (30, 40): screw('S2575', (SERVO_X + dx, y, 51.5), (0, 0, -1))
P(Part('SH6846', 'Servo horn', '6845X', BLK, 'Slash steering')
  .ext('XY', 0, 3.5, [(poly_round([(-5, -5), (5, -5), (3, 20), (-3, 20)], 2.5), [C(0, 0, 1.6), C(0, 17, 1.4)])]))
put('SH6846', rz(180), (SERVO_X - 10, 35, 69))
screw('S2575', (SERVO_X - 10, 35, 72.5), (0, 0, -1))
place_link('DL6846', (SERVO_X - 10, 18, 74.5), (AX - 50, 10, 71.5)) if False else place_link('DL6846', (SERVO_X - 10, 18, 74.5), (AX - 50, 18, 71.0))

# ================================================================== SHOCKS 3760A (front, long) / 3762A (rear, xx-long)
def shock(key, pn, name, L, body, spring_col):
    p = Part(key, name, pn, SHK, 'Slash shocks')     # local z: lower eye (0) to upper eye (L); eyes along local x
    for z0 in (0, L):
        p.cyl((-3, 0, z0), (3, 0, z0), 4.2); p.cyl((-4, 0, z0), (4, 0, z0), 1.6, op='cut')
    p.cyl((0, 0, 3.5), (0, 0, 10), 3.5)                                   # lower rod end shank
    p.cyl((0, 0, 10), (0, 0, L - body - 4), 1.75)                         # chrome shaft
    p.cyl((0, 0, 16), (0, 0, 18.5), 10.5); p.cyl((0, 0, 16), (0, 0, 19), 4, op='join')   # lower spring retainer
    zb0 = L - body - 4; zb1 = L - 7
    p.rev([(0, zb0), (6.5, zb0), (7.8, zb0 + 1.5), (7.8, zb1 - 6), (9.2, zb1 - 6), (9.2, zb1), (4.5, zb1 + 2), (4.0, L - 3.5), (0, L - 3.5)])
    p.cyl((0, 0, zb1 - 14), (0, 0, zb1 - 10), 10.8)                       # upper retainer / preload collar
    z0s, z1s = 18.5, zb1 - 14; n = 10
    pts = [(9.4 * math.cos(2 * math.pi * n * t / 120.0), 9.4 * math.sin(2 * math.pi * n * t / 120.0), z0s + 0.6 + (z1s - z0s - 1.2) * t / 120.0) for t in range(121)]
    p.pipe(pts, 0.9)
    return P(p)
F_LO = (AX + 16.5, 78.0, 41.0); F_HI = (AX + 16.5, 66.0, 145.0)
R_LO = (-AX - 16.5, 78.0, 41.0); R_HI = (-AX - 16.5, 68.0, 158.0)
shock('SH3760A', '3760A', 'Ultra Shock, long, grey, complete with spring (front)', math.dist(F_LO, F_HI), 62, SPR_W)
shock('SH3762A', '3762A', 'Ultra Shock, xx-long, grey, complete with spring (rear)', math.dist(R_LO, R_HI), 72, SPR_W)
for sy in (1, -1):
    for key, lo, hi, sx in (('SH3760A', F_LO, F_HI, 1), ('SH3762A', R_LO, R_HI, -1)):
        a = (lo[0], sy * lo[1], lo[2]); b = (hi[0], sy * hi[1], hi[2])
        d = [b[i] - a[i] for i in range(3)]
        # choose spin so local x stays along global x
        best = max(((abs(z_to(d, s)[0][0]), s) for s in range(0, 360, 5)))
        put(key, z_to(d, best[1]), a)
        screw('S2579', (a[0] - sx * 5, a[1], a[2]), (sx, 0, 0)); screw('S2579', (b[0] - sx * 5, b[1], b[2]), (sx, 0, 0))

# ================================================================== BODY MOUNTS, BUMPERS, BATTERY, ELECTRONICS
P(Part('BM6976', 'Body mount, front (clipless latch)', '6976', BLK, 'Slash body mounts')
  .ext('YZ', AX + 21, 4, [(poly_round([(-12, 150), (12, 150), (8, 186), (-8, 186)], 3), [C(0, 176, 3)])]))
put('BM6976'); screw('S2593', (AX + 20, 0, 158), (1, 0, 0))
P(Part('BM10125', 'Body mount, rear (clipless) with inserts', '10125', BLK, 'Slash body mounts')
  .ext('XY', 165, 5, [(poly_round([(-AX - 28, -40), (-AX - 6, -46), (-AX - 6, 46), (-AX - 28, 40)], 5), [C(-AX - 17, sy * 30, 3) for sy in (1, -1)])])
  .cyl((-AX - 17, 0, 165), (-AX - 17, 0, 178), 5))
put('BM10125')
for sy in (1, -1): screw('S2578', (-AX - 17, sy * 12, 170), (0, 0, -1))
def rear_bumper():
    p = Part('RB6836', 'Bumper, rear, with bumper mount', '6836', BLK, 'Slash body mounts')
    o = poly_round([(-AX - 26, -44), (-AX - 26, 44), (-268, 82), (-284, 76), (-284, -76), (-268, -82)], 10)
    p.ext('XY', 44, 10, [(o, [offset(o, -9)])])
    p.ext('XY', 40, 4, [(rrect(-AX - 52, -40, -AX - 24, 40, 4), [C(-AX - 40, sy * 26, 2) for sy in (1, -1)])])
    for sy in (1, -1):
        p.cyl((-AX - 40, sy * 26, 36), (-AX - 40, sy * 26, 44), 4)
    return P(p)
rear_bumper(); put('RB6836')
for sy in (1, -1): screw('S3937', (-AX - 40, sy * 26, 44), (0, 0, -1))
P(Part('BA_LIPO', 'LiPo 3S 5000 mAh (Traxxas iD or similar), 139x47x26', 'BATT', (0.12, 0.22, 0.55), 'Slash electronics')
  .ext('XY', FLOOR_Z + 7, 26, [(rrect(-95, 9, 44, 54, 4), [])]).cyl((-97, 20, 38), (-95, 20, 38), 3, op='join'))
put('BA_LIPO')
def hold_down():
    p = Part('HD5827', 'Battery hold-down / retainer / posts (+ body clips)', '5827', BLK, 'Slash chassis')
    p.ext('XY', 55, 3, [(poly_round([(-108, 26), (57, 26), (57, 36), (-108, 36)], 5), [C(-103, 31, 3.7), C(52, 31, 3.7), slot(-80, -10, 31, 4), slot(0, 40, 31, 4)])])
    return P(p)
hold_down(); put('HD5827')
P(Part('ESC3355R', 'VXL-3s ESC, waterproof (stock: REMOVE for race build, VESC drives)', '3355R', (0.12, 0.12, 0.14), 'Slash stock electronics (removed for race)')
  .ext('XY', FLOOR_Z + 9, 22, [(rrect(-36, -74, 10, -36, 3), [])])
  .ext('XY', FLOOR_Z + 31, 6, [(rrect(-36 + 2 + 5 * i, -74, -36 + 4.5 + 5 * i, -36), []) for i in range(9)]))
put('ESC3355R')
for x in (-32, 6): screw('S2575', (x, -55, FLOOR_Z + 31), (0, 0, -1))
def rx_box():
    p = Part('RX3924', 'Receiver box, sealed (stock: REMOVE for race build)', '3924', BLK, 'Slash stock electronics (removed for race)')
    p.ext('XY', FLOOR_Z + 3, 30, [(rrect(92, -72, 122, -38, 4), [])]) if False else p.ext('XY', FLOOR_Z + 3, 30, [(rrect(74, -72, 104, -40, 4), [])])
    p.ext('XY', FLOOR_Z + 33, 4, [(rrect(72, -74, 106, -38, 5), [])])
    return P(p)
rx_box(); put('RX3924')
for x in (76, 102): screw('S2577', (x, -56, FLOOR_Z + 37), (0, 0, -1))

# ================================================================== WHEELS + TYRES
def tyre():
    p = Part('TY_SCT', 'Tyre, SCT 4.3x1.7-2.2/3.0 with foam insert (glued)', '6870', RUB, 'Slash wheels')
    p.rev([(28, -22.5), (47, -22.5), (51.5, -20), (51.5, 20), (47, 22.5), (38, 22.5), (38, 20.5), (36, 20.5), (36, 18), (30, 0), (28, -18)])
    for z0, z1, off, n, w in ((-21.5, -9.5, 0.0, 30, 3.6), (-7.5, 7.5, 6.0, 30, 2.6), (9.5, 21.5, 0.0, 30, 3.6)):
        rg = []
        for i in range(n):
            a = i * 360.0 / n + off
            pts = [(r * math.cos(math.radians(a + da)), r * math.sin(math.radians(a + da))) for r, da in ((51, -w), (55.5, -w + 0.4), (55.5, w - 0.4), (51, w))]
            rg.append((pts, []))
        p.ext('XY', z0, z1 - z0, rg)
    return P(p)
tyre()
def wheel():
    p = Part('WH_SCT', 'Wheel, SCT 2.2/3.0, 12 mm hex (satin black)', '6870', (0.30, 0.30, 0.32), 'Slash wheels')
    p.rev([(26.5, -22.5), (29.6, -22.5), (29.6, -20.5), (28.2, -20), (28.2, -1), (37.2, 6), (37.2, 20.5), (39.6, 20.5), (39.6, 22.5), (35.6, 22.5), (35.6, 7), (26.5, 0)])
    spokes = []
    for k in range(6):
        a = math.radians(60 * k)
        ca, sa = math.cos(a), math.sin(a)
        pts = [(9 * ca - 3.5 * sa, 9 * sa + 3.5 * ca), (27 * ca - 6 * sa, 27 * sa + 6 * ca), (27 * ca + 6 * sa, 27 * sa - 6 * ca), (9 * ca + 3.5 * sa, 9 * sa - 3.5 * ca)]
        spokes.append((pts, []))
    p.ext('XY', -11.5, 7.5, spokes)
    p.ext('XY', -11.5, 8, [(C(0, 0, 11), [hexagon(0, 0, 12.1)])])
    p.ext('XY', -4.5, 1.0, [(C(0, 0, 11), [C(0, 0, 2.2)])])
    return P(p)
wheel()
for sx in (1, -1):
    for sy in (1, -1):
        R = z_to((0, sy, 0))
        put('WH_SCT', R, (sx * AX, sy * WY, ZA)); put('TY_SCT', R, (sx * AX, sy * WY, ZA))

# ================================================================== RR27 RACE ADDITIONS (team-made / bought)
DECK_OUT = poly_round([(170, 66), (150, 80), (-150, 80), (-170, 66), (-170, -66), (-150, -80), (150, -80), (170, -66)], 10)
def deck():
    p = Part('RR_P01', 'RR27 deck, 3 mm carbon / G10 (laser cut)', 'RR-P01', CF, 'RR27 additions')
    h = [C(x, y, 1.65) for x, y in STANDOFFS] + [slot(-40, -10, 0, 30)] + [slot(85, 105, 0, 20)]
    h += [C(x, y, 1.65) for x in (21, 79) for y in (-43, 43)] + [C(x, y, 1.65) for x in (122, 158) for y in (-22, 22)]
    h += [C(x, y, 1.65) for x in (-156.5, -51.5) for y in (-52.5, 52.5)] + [C(x, sy * 72, 1.65) for x in (-12, 12) for sy in (1, -1)]
    h += [slot(-130, -110, sy * 30, 8) for sy in (1, -1)]
    p.ext('XY', DECK_Z, DECK_T, [(DECK_OUT, h)])
    return P(p)
deck(); put('RR_P01')
DT = DECK_Z + DECK_T
P(Part('RR_B01', 'Hex standoff M3 x 45 F-F, aluminium', 'RR-B01', (0.75, 0.75, 0.78), 'RR27 additions')
  .ext('XY', 0, 45, [(hexagon(0, 0, 5.5), [C(0, 0, 1.25)])]))
for x, y in STANDOFFS:
    put('RR_B01', None, (x, y, 30)); screw('S2575', (x, y, DT), (0, 0, -1)); screw('S2577', (x, y, FLOOR_Z), (0, 0, 1))
def mast():
    p = Part('RR_P02', 'Camera mast, printed PETG (10 deg down-tilt ZED seat)', 'RR-P02', PRINT, 'RR27 additions')
    p.ext('XY', DT, 6, [(rrect(116, -30, 164, 30, 5), [C(x, y, 1.7) for x in (122, 158) for y in (-22, 22)])])
    p.ext('XZ', -16, 32, [(poly_round([(116, DT + 6), (130, DT + 6), (130, 172), (176, 176), (176, 180), (116, 180)], 3), [])])
    p.ext('XZ', -16, 32, [(rrect(118, DT + 20, 126, 165, 3), [])], 'cut')
    p.ext('XY', 176, 4, [(rrect(132, -50, 176, 50, 4), [])])
    return P(p)
mast(); put('RR_P02')
for x in (122, 158):
    for y in (-22, 22): screw('S2577', (x, y, DT + 6), (0, 0, -1))
def zed():
    p = Part('RR_B02', 'Stereolabs ZED X Mini stereo camera', 'RR-B02', (0.16, 0.16, 0.18), 'RR27 additions')
    p.ext('YZ', 0, 0, []) if False else None
    p.ext('XY', 180, 37, [(rrect(140, -47, 172, 47, 6), [])])
    for y in (-25, 25):
        p.cyl((172, y, 198.5), (175, y, 198.5), 8); p.cyl((173.5, y, 198.5), (175.2, y, 198.5), 5, op='cut')
    return P(p)
zed(); put('RR_B02')
def bridge():
    p = Part('RR_P03', 'Compute bridge (legs + top plate), printed PETG', 'RR-P03', PRINT, 'RR27 additions')
    for sy in (1, -1):
        a, b = sorted((sy * 48, sy * 54)); p.ext('XY', DT, 45, [(rrect(0, a, 100, b, 1.5), [])])
        p.ext('XZ', a, b - a, [(rrect(15, DT + 10, 85, DT + 36, 6), [])], 'cut')
    p.ext('XY', DT + 45, 4, [(rrect(0, -54, 100, 54, 4), [slot(30, 70, 0, 12)])])
    return P(p)
bridge(); put('RR_P03')
def jetson():
    p = Part('RR_B03', 'NVIDIA Jetson Orin NX on carrier board, with heat sink + fan', 'RR-B03', PCB_G, 'RR27 additions')
    p.ext('XY', DT + 8, 1.6, [(rrect(4, -46, 96, 46, 3), [C(x, y, 1.65) for x in (21, 79) for y in (-43 + 0, 43)])])
    p.ext('XY', DT + 9.6, 6, [(rrect(25, -30, 75, 30, 2), [])])
    for i in range(10): p.ext('XY', DT + 15.6, 14, [(rrect(26 + i * 5, -29, 28 + i * 5, 29), [])])
    for y in (-40, 40): p.ext('XY', DT + 9.6, 7, [(rrect(6, y - 4, 16, y + 4), [])])
    return P(p)
jetson(); put('RR_B03')
for x in (21, 79):
    for y in (-43, 43): put('RR_SP8', None, (x, y, DT)) if 'RR_SP8' in PARTS else None
P(Part('RR_SP8', 'Nylon spacer M3 x 8', 'RR-B12', (0.95, 0.95, 0.92), 'RR27 additions').ext('XY', 0, 8, [(C(0, 0, 2.6), [C(0, 0, 1.6)])]))
for x in (21, 79):
    for y in (-43, 43): put('RR_SP8', None, (x, y, DT)); screw('S2577', (x, y, DT + 9.6), (0, 0, -1))
def stm_tray():
    p = Part('RR_P05', 'STM32 + buck tray, printed PETG', 'RR-P05', PRINT, 'RR27 additions')
    p.ext('XY', DT, 3, [(rrect(-44, 4, -2, 58, 3), [])])
    return P(p)
stm_tray(); put('RR_P05')
P(Part('RR_B05', 'STM32 Nucleo board', 'RR-B05', (0.95, 0.95, 0.95), 'RR27 additions')
  .ext('XY', DT + 6, 1.6, [(rrect(-40, 8, -6, 54, 1), [])]).ext('XY', DT + 7.6, 2, [(rrect(-30, 22, -16, 36), [])])
  .ext('XY', DT + 7.6, 8, [(rrect(-38, 44, -26, 52), [])]))
put('RR_B05')
P(Part('RR_B06', 'Buck converter 12 V', 'RR-B06', PCB_G, 'RR27 additions')
  .ext('XY', DT, 1.6, [(rrect(-40, -57, -5, -17, 1), [])]).cyl((-30, -37, DT + 1.6), (-30, -37, DT + 12), 5).ext('XY', DT + 1.6, 7, [(rrect(-18, -50, -8, -40), [])]))
put('RR_B06')
SB = dict(x0=-164.5, x1=-43.5, y=60.5, z0=83.0, z1=305.0)
def sig_box():
    p = Part('RR_P06', 'Signature box 12x12 cm (printed rings + posts, Coroplast panels)', 'RR-P06', YEL, 'RR27 additions')
    o = rrect(SB['x0'], -SB['y'], SB['x1'], SB['y'], 4); i = offset(o, -4)
    for z in (SB['z0'], SB['z1'] - 6, (SB['z0'] + SB['z1']) / 2 - 3): p.ext('XY', z, 6, [(o, [i])])
    for x in (SB['x0'] + 4, SB['x1'] - 4):
        for y in (-SB['y'] + 4, SB['y'] - 4): p.ext('XY', SB['z0'], SB['z1'] - SB['z0'], [(rrect(x - 4, y - 4, x + 4, y + 4, 1), [])])
    p.ext('XY', SB['z1'] - 3, 3, [(o, [C(-104, 0, 11)])])
    return P(p)
sig_box(); put('RR_P06')
P(Part('RR_P06p', 'Signature box panels, 2 mm Coroplast (4 sides)', 'RR-P06', (1.0, 0.9, 0.3), 'RR27 additions')
  .ext('XZ', SB['y'], 2, [(rrect(SB['x0'] + 6, SB['z0'] + 6, SB['x1'] - 6, SB['z1'] - 6), [])])
  .ext('XZ', -SB['y'] - 2, 2, [(rrect(SB['x0'] + 6, SB['z0'] + 6, SB['x1'] - 6, SB['z1'] - 6), [])])
  .ext('YZ', SB['x1'], 2, [(rrect(-SB['y'] + 6, SB['z0'] + 6, SB['y'] - 6, SB['z1'] - 6), [])])
  .ext('YZ', SB['x0'] - 2, 2, [(rrect(-SB['y'] + 6, SB['z0'] + 6, SB['y'] - 6, SB['z1'] - 6), [C(-30, 120, 8), C(-30 + 26, 120, 8), C(30 - 26, 120, 8), C(30, 120, 8)])]))
put('RR_P06p')
P(Part('RR_P07', 'VESC tray, printed PETG', 'RR-P07', PRINT, 'RR27 additions').ext('XY', DT, 3, [(rrect(-145, -25, -65, 25, 3), [])]))
put('RR_P07')
def vesc():
    p = Part('RR_B07', 'VESC (Flipsky/Trampa class, inside the signature box)', 'RR-B07', (0.15, 0.15, 0.6), 'RR27 additions')
    p.ext('XY', DT + 3, 10, [(rrect(-140, -21, -70, 21, 2), [])])
    for i in range(8): p.ext('XY', DT + 13, 6, [(rrect(-138 + i * 8.5, -20, -135 + i * 8.5, 20), [])])
    return P(p)
vesc(); put('RR_B07')
P(Part('RR_B08', 'E-stop, 22 mm mushroom, latching', 'RR-B08', RED, 'RR27 additions')
  .rev([(0, 0), (11, 0), (11, 8), (8, 8), (8, 12), (14, 14), (15, 19), (12, 24), (0, 25)]))
put('RR_B08', None, (-104, 0, SB['z1']))
def sonar(key):
    p = Part(key, 'HC-SR04 ultrasonic sensor', 'RR-B09', (0.10, 0.35, 0.80), 'RR27 additions')   # local: board in XZ, faces +y
    p.ext('XZ', -1.6, 1.6, [(rrect(-22.5, -10, 22.5, 10, 1), [C(x, z, 1) for x in (-20.5, 20.5) for z in (-8, 8)])])
    for x in (-13, 13):
        p.cyl((x, 0, 0), (x, 12, 0), 8, op='join'); p.cyl((x, 11, 0), (x, 12.2, 0), 6.2, op='cut')
    p.box((0, 1.5, 6), (6, 3, 3))
    return P(p)
sonar('RR_B09')
def sonar_bracket():
    p = Part('RR_P08', 'Side sonar bracket, printed PETG', 'RR-P08', PRINT, 'RR27 additions')
    p.ext('XY', 0, 3, [(rrect(-20, -10, 20, 6, 2), [C(-12, 0, 1.7), C(12, 0, 1.7)])])
    p.ext('XZ', 6, 3, [(rrect(-25, 0, 25, 24, 2), [C(-13, 12, 8.5), C(13, 12, 8.5)])])
    return P(p)
sonar_bracket()
for sy in (1, -1):
    R = rz(0) if sy > 0 else rz(180)
    put('RR_P08', R, (0, sy * 72, DT))
    put('RR_B09', R, (0, sy * 80.5, DT + 12))
    for x in (-12, 12): screw('S2575', (x * (1 if sy > 0 else -1) * (1 if sy > 0 else -1), sy * 72, DT + 3), (0, 0, -1))
for sy in (1, -1):
    put('RR_B09', rz(90), (SB['x0'] - 3.6, sy * 30 - sy * 0 + (-13 if sy > 0 else 13) * 0, 120 + 0) if False else (SB['x0'] - 3.6, sy * 17, 203))
def front_bumper():
    p = Part('RR_P09', 'Front foam-bumper carrier + plate, printed PETG (on stock bumper mount)', 'RR-P09', PRINT, 'RR27 additions')
    p.ext('XY', 50, 6, [(rrect(236, -40, 252, 40, 3), [C(244, sy * 26, 1.7) for sy in (1, -1)])])
    p.ext('YZ', 252, 8, [(rrect(-100, 50, 100, 122, 6), [C(sy * 60, 86, 3) for sy in (1, -1)])])
    return P(p)
front_bumper(); put('RR_P09')
for sy in (1, -1): screw('S2579', (244, sy * 26, 56), (0, 0, -1))
P(Part('RR_B11', 'EVA foam block 55 mm (soft front bumper, rule >= 5 cm)', 'RR-B11', FOAM, 'RR27 additions')
  .ext('YZ', 260, 55, [(rrect(-100, 52, 100, 120, 8), [])]))
put('RR_B11')

GROUP_ORDER = ['Slash chassis', 'Slash front', 'Slash rear', 'Slash suspension', 'Slash steering', 'Slash links', 'Slash shocks', 'Slash driveline',
               'Slash transmission', 'Slash wheels', 'Slash body mounts', 'Slash electronics', 'Slash stock electronics (removed for race)', 'Hardware', 'RR27 additions']
