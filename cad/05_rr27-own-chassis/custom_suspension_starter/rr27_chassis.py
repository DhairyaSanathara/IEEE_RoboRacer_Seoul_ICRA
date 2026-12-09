# RR27 race chassis starter: our own chassis, bulkheads, arms, knuckles and steering for IEEE RoboRacer (ICRA 2027).
# One file, two uses:
#   * In Autodesk Fusion: Utilities > Scripts and Add-ins > (+) add this file, Run. Or paste the one-liner into Text Commands (Py).
#     It creates a NEW design "RR27 chassis starter" each run, so your hand edits in older designs are never touched.
#   * In plain Python (no Fusion): `import rr27_chassis` gives the same numbers (HP, PARTS) for analysis, drawings and DXF.
# Car frame (mm): origin on the ground at mid-wheelbase, x forward, y left, z up. Fusion: same axes if your design is Z-up;
# if Y-up: X = x, Y = z, Z = -y (detected automatically).
# Edit the numbers in SECTION 1, re-run, and the whole layout follows. Values marked VERIFY must be measured on the bought part.
import math

# ============================ SECTION 1: MAIN PARAMETERS (mm) ============================
P = dict(
    wb=325.0,          # wheelbase (organisers' 1/10 off-road car 325; Slash 4x4 324)
    track=252.0,       # wheel-centre track -> overall width = track + tyre_w = 297 (rule 266-326)
    tyre_d=110.0,      # 1/10 short-course tyre on 2.2/3.0 wheel, 12 mm hex (VERIFY on bought tyres)
    tyre_w=45.0,
    plate_z=40.0,      # chassis plate underside above ground at static ride height
    plate_t=4.0,       # 4 mm 6061-T6 / 7075 (CNC or waterjet) or 3 mm carbon
    deck_z=110.0,      # electronics deck underside
    deck_t=2.0,        # 2 mm carbon or G10
    tower_t=4.0,       # shock towers, 4 mm carbon
    arm_t=10.0,        # lower arm thickness (printed PA-CF / machined Delrin)
    caster=10.0,       # front caster, deg (in caster block / knuckle; drawn vertical in the starter)
    rear_toe_in=2.5,   # deg (rear hub carrier)
    lock=28.0,         # steering lock, deg
)
AX = P['wb'] / 2.0                 # axle |x|
WY = P['track'] / 2.0              # wheel centre |y|
R = P['tyre_d'] / 2.0              # wheel centre z at static

# Suspension hardpoints, LEFT side, in the front view plane (y, z). Front and rear may differ.
# Lower arm: inner hinge pin (along x) and outer hinge pin to the knuckle. Upper: turnbuckle camber link (ball ends).
HP = {
    # tuned 2026-12-09 (analyse.py): front RC 21 mm, camber gain -0.60 deg/10 mm; rear RC 30 mm, -0.71 deg/10 mm
    'front': dict(lo_in=(34.0, 37.0), lo_out=(99.0, 28.0), up_in=(42.0, 92.0), up_out=(96.0, 88.0),
                  shock_lo=(72.0, 38.0), shock_hi=(60.0, 150.0), shock_dx=+16.0, tower_dx=+26.0,
                  diff_out=(24.0, R), steer_z=74.0),
    'rear':  dict(lo_in=(34.0, 40.0), lo_out=(99.0, 26.0), up_in=(38.0, 96.0), up_out=(96.0, 88.0),
                  shock_lo=(72.0, 38.0), shock_hi=(60.0, 150.0), shock_dx=-16.0, tower_dx=-26.0,
                  diff_out=(24.0, R), steer_z=None),
}
TRAVEL = dict(bump=38.0, droop=25.0)   # wheel travel targets (mm) for jumps/landings

# ============================ SECTION 2: LAYOUT (derived) ============================
def rounded(pts, r):
    """Closed polygon with every corner rounded by r (r may be a list). Returns segments
    [('L', p, q)] and [('A', p, mid, q, centre, radius)] in order, car-frame xy."""
    n = len(pts); rs = r if isinstance(r, (list, tuple)) else [r] * n
    corners = []
    for i in range(n):
        a, b, c = pts[i - 1], pts[i], pts[(i + 1) % n]
        u = (a[0] - b[0], a[1] - b[1]); v = (c[0] - b[0], c[1] - b[1])
        lu, lv = math.hypot(*u), math.hypot(*v); u = (u[0] / lu, u[1] / lu); v = (v[0] / lv, v[1] / lv)
        ang = math.acos(max(-1.0, min(1.0, u[0] * v[0] + u[1] * v[1])))
        ri = min(rs[i], 0.49 * min(lu, lv) * math.tan(ang / 2))
        d = ri / math.tan(ang / 2)
        p1 = (b[0] + u[0] * d, b[1] + u[1] * d); p2 = (b[0] + v[0] * d, b[1] + v[1] * d)
        bis = (u[0] + v[0], u[1] + v[1]); lb = math.hypot(*bis); bis = (bis[0] / lb, bis[1] / lb)
        h = ri / math.sin(ang / 2); cen = (b[0] + bis[0] * h, b[1] + bis[1] * h)
        mid = (cen[0] - bis[0] * ri, cen[1] - bis[1] * ri)
        corners.append((p1, mid, p2, cen, ri))
    segs = []
    for i in range(n):
        p1, mid, p2, cen, ri = corners[i]
        if ri > 0.05: segs.append(('A', p1, mid, p2, cen, ri))
        q1 = corners[(i + 1) % n][0]
        if math.hypot(q1[0] - p2[0], q1[1] - p2[1]) > 0.05: segs.append(('L', p2, q1))
    return segs

def stadium(x0, x1, y0, y1):
    r = min(x1 - x0, y1 - y0) / 2.0 - 0.01
    return rounded([(x0, y0), (x1, y0), (x1, y1), (x0, y1)], r)

def mirror_y(pts): return [(x, -y) for x, y in reversed(pts)]

# --- chassis plate (P01): outline + holes (car xy) ---
PLATE_OUT = [(128, 40), (128, -40), (60, -75), (40, -80), (-100, -80), (-128, -55),
             (-128, 55), (-100, 80), (40, 80), (60, 75)]
PLATE_OUT = [(x, y) for x, y in PLATE_OUT]
PLATE_HOLES = ([('C', (sx * x, sy * y), 1.6) for sx in (1, -1) for x in (113, 123) for sy in (1, -1) for y in (12, 24)]   # bulkhead flanges
               + [('C', (x, sy * 52), 1.6) for x in (100, -118) for sy in (1, -1)]                                          # deck standoffs
               + [('C', (x, y), 1.6) for x in (-75, -5) for y in (18, 77)]                                                  # battery hold-down posts
               + [('C', (x, y), 1.6) for x in (-50, -95) for y in (-30, -62)]                                               # VESC tray
               + [('C', (x, y), 1.6) for x in (22, 70) for y in (-56, 2)]                                                    # motor/centre bulkhead
               + [('C', (x, y), 1.6) for x in (58, 92) for y in (24, 52)]                                                    # servo mount
               + [('C', (x, sy * y), 1.6) for x in (117,) for sy in (1, -1) for y in (15,)])                                 # camera mast
PLATE_SLOTS = [stadium(5, 21, -25, 25),        # spur gear slot
               stadium(-95, -30, -14, 14), stadium(30, 95, -8, 8)]  # lightening (under centre shaft)

# --- electronics deck (P02) ---
DECK_OUT = [(110, 62), (-125, 62), (-125, -62), (110, -62)]
DECK_HOLES = ([('C', (x, sy * 52), 1.6) for x in (100, -118) for sy in (1, -1)]
              + [('C', (x, y), 1.4) for x in (-53, 33) for y in (-36.5, 36.5)]       # Jetson carrier (VERIFY pattern)
              + [('C', (x, y), 1.6) for x in (-15, 15) for y in (60, -60)])          # side sonar brackets
DECK_SLOTS = [stadium(-100, -75, -30, 30), stadium(55, 95, 25, 45)]                # cable pass-throughs

# --- shock towers (P03F/P03R), outline in (y, z) ---
TOWER_OUT = [(-40, 84), (40, 84), (72, 160), (66, 168), (-66, 168), (-72, 160)]
TOWER_HOLES = ([('C', (sy * 60, 150), 1.6) for sy in (1, -1)] + [('C', (sy * 50, 150), 1.6) for sy in (1, -1)]
               + [('C', (sy * y, 90), 1.6) for sy in (1, -1) for y in (20, 34)] + [('C', (sy * 44, 158), 1.6) for sy in (1, -1)])
TOWER_SLOTS = [stadium(-28, 28, 108, 136)]

# --- lower arm (P05), plan outline for the LEFT FRONT arm relative to axle x ---
def arm_outline(end):
    s = 1 if end == 'front' else -1
    ax = s * AX
    pts = [(ax - 28, 31), (ax + 28, 31), (ax + 22, 78), (ax + 10, 104), (ax - 10, 104), (ax - 20, 76)] if s > 0 else \
          [(ax + 28, 31), (ax - 28, 31), (ax - 22, 78), (ax - 10, 104), (ax + 10, 104), (ax + 20, 76)]
    if s < 0: pts = list(reversed(pts))
    return pts

# Part list. kind: box (x0,x1,y0,y1,z0,z1) | cyl (p, q, r) | plate (plan sketch, team-cut) | tower | arm | tyre
# src: MAKE = team-made (we own the source), BUY = bought, REF = placeholder for clearance only.
PARTS = []
def add(pid, name, kind, src, color, **kw):
    PARTS.append(dict(pid=pid, name=name, kind=kind, src=src, color=color, **kw))

C_ALU = (0.62, 0.64, 0.68); C_CF = (0.12, 0.12, 0.13); C_PRINT = (0.10, 0.45, 0.85); C_BUY = (0.80, 0.80, 0.82)
C_TYRE = (0.10, 0.10, 0.11); C_FOAM = (0.98, 0.50, 0.08); C_ELEC = (0.10, 0.55, 0.25); C_RED = (0.85, 0.06, 0.06); C_BOX = (1.0, 0.85, 0.0)

add('P01', 'Chassis plate', 'plate', 'MAKE', C_ALU, out=PLATE_OUT, r=8, holes=PLATE_HOLES, slots=PLATE_SLOTS,
    z0=P['plate_z'], t=P['plate_t'], param_z='plate_z', param_t='plate_t', note='4 mm 6061-T6 CNC/waterjet, or 3 mm carbon')
add('P02', 'Electronics deck', 'plate', 'MAKE', C_CF, out=DECK_OUT, r=10, holes=DECK_HOLES, slots=DECK_SLOTS,
    z0=P['deck_z'], t=P['deck_t'], param_z='deck_z', param_t='deck_t', note='2 mm carbon or G10')

pz = P['plate_z'] + P['plate_t']
for end, s in (('front', 1), ('rear', -1)):
    h = HP[end]; ax = s * AX; E = 'F' if s > 0 else 'R'
    # bulkhead / diff housing (printed PA-CF or CNC), split along the axle in the real part
    add('P04' + E, 'Diff housing / bulkhead ' + end, 'box', 'MAKE', C_PRINT, b=(min(ax - s * 24.5, ax + s * 27.5), max(ax - s * 24.5, ax + s * 27.5), -30, 30, 29, 84))
    add('P04' + E + 'f', 'Housing flange ' + end, 'box', 'MAKE', C_PRINT, b=(min(s * 108, s * 138), max(s * 108, s * 138), -30, 30, pz, pz + 6))
    add('P06' + E, 'Camber link mount ' + end, 'box', 'MAKE', C_PRINT, b=(ax - 6, ax + 6, -h['up_in'][0] - 6, h['up_in'][0] + 6, 84, h['up_in'][1] + 6))
    add('P03' + E, 'Shock tower ' + end, 'tower', 'MAKE', C_CF, x=ax + h['tower_dx'], out=TOWER_OUT, r=4, holes=TOWER_HOLES, slots=TOWER_SLOTS, t=P['tower_t'])
    add('B01' + E, 'Diff (bought, VERIFY size)', 'cyl', 'BUY', C_BUY, p=(ax, -26, R), q=(ax, 26, R), r=23)
    for sy, SY in ((1, 'L'), (-1, 'R')):
        def Y(v): return sy * v
        lo_in, lo_out, up_in, up_out = h['lo_in'], h['lo_out'], h['up_in'], h['up_out']
        arm = arm_outline(end)
        if sy < 0: arm = mirror_y(arm)
        add('P05' + E + SY, 'Lower arm ' + end + ' ' + SY + ' (drawn flat; real arm slopes inner->outer)', 'arm', 'MAKE', C_PRINT, out=arm, r=5, z0=(lo_in[1] + lo_out[1]) / 2 - 5, t=P['arm_t'])
        # knuckle (front, steers) / hub carrier (rear)
        add('P07' + E + SY, ('Steering knuckle ' if s > 0 else 'Rear hub carrier ') + SY, 'box', 'MAKE', C_PRINT,
            b=(ax - 12, ax + 12, min(Y(90), Y(102)), max(Y(90), Y(102)), 22, 92))
        add('B02' + E + SY, 'Stub axle + bearings (bought, with CVD)', 'cyl', 'BUY', C_BUY, p=(ax, Y(90), R), q=(ax, Y(WY - 6), R), r=6)
        add('B03' + E + SY, 'CVD driveshaft (bought, VERIFY length)', 'cyl', 'BUY', C_BUY, p=(ax, Y(h['diff_out'][0]), h['diff_out'][1]), q=(ax, Y(90), R), r=5)
        add('B04' + E + SY, 'Camber link turnbuckle (bought)', 'cyl', 'BUY', C_BUY, p=(ax, Y(up_in[0]), up_in[1]), q=(ax, Y(up_out[0]), up_out[1]), r=3)
        add('B05' + E + SY, 'Shock (bought, VERIFY length/stroke)', 'cyl', 'BUY', (0.75, 0.1, 0.1),
            p=(ax + h['shock_dx'], Y(h['shock_lo'][0]), h['shock_lo'][1]), q=(ax + h['shock_dx'], Y(h['shock_hi'][0]), h['shock_hi'][1]), r=8)
        add('B06' + E + SY, 'Wheel + tyre 110x45 (bought)', 'tyre', 'BUY', C_TYRE, c=(ax, Y(WY), R), d=P['tyre_d'], w=P['tyre_w'])
        add('B07' + E + SY, 'Lower hinge pin 4 mm (bought)', 'cyl', 'BUY', C_BUY, p=(ax - 30, Y(lo_in[0]), lo_in[1]), q=(ax + 30, Y(lo_in[0]), lo_in[1]), r=2)
        if s > 0:
            # steering: knuckle arm ball behind the axle on the Ackermann line, tie rod to rack end
            kp = (lo_out[0] + up_out[0]) / 2.0
            dx, dy = -2 * AX, -kp; L = math.hypot(dx, dy); xb = 134.0; t = (ax - xb) / (-dx / L)
            yb = kp + dy / L * t
            add('P08' + SY, 'Steering arm (on knuckle) ' + SY, 'box', 'MAKE', C_PRINT, b=(xb - 4, ax - 10, min(Y(yb - 4), Y(yb + 8)), max(Y(yb - 4), Y(yb + 8)), h['steer_z'] - 4, h['steer_z'] + 4))
            yi = lo_in[0] + (up_in[0] - lo_in[0]) * (h['steer_z'] - lo_in[1]) / (up_in[1] - lo_in[1])   # on the inner-pivot line (bump steer)
            add('B08' + SY, 'Steering tie rod (bought)', 'cyl', 'BUY', C_BUY, p=(xb, Y(yi), h['steer_z']), q=(xb, Y(yb), h['steer_z']), r=2.5)

# steering rack + servo
add('P09', 'Steering rack slider + rails', 'box', 'MAKE', C_PRINT, b=(129, 137, -40, 40, 70, 80))
add('P09p', 'Rack posts', 'box', 'MAKE', C_PRINT, b=(129, 137, -40, -30, pz, 70))
add('P09q', 'Rack posts', 'box', 'MAKE', C_PRINT, b=(129, 137, 30, 40, pz, 70))
add('B09', 'Steering servo (bought, standard size)', 'box', 'BUY', (0.2, 0.2, 0.25), b=(55, 95, 28, 48, pz, pz + 38))
# drivetrain
add('B10', 'Motor 540 sensored BLDC (VERIFY torque <= 0.26 N.m)', 'cyl', 'BUY', (0.3, 0.3, 0.35), p=(21, -27.2, 63), q=(76, -27.2, 63), r=18)
add('B11', 'Spur 54T M0.8 + slipper (bought)', 'cyl', 'BUY', (0.9, 0.9, 0.9), p=(9, 0, 63), q=(16, 0, 63), r=22.5)
add('P10', 'Centre bulkhead / motor mount', 'box', 'MAKE', C_ALU, b=(17, 21, -50, 10, pz, 92))
add('B12', 'Centre shaft front (bought dogbone)', 'cyl', 'BUY', C_BUY, p=(21, 0, 63), q=(AX - 24.5, 0, 55), r=4)
add('B13', 'Centre shaft rear (bought dogbone)', 'cyl', 'BUY', C_BUY, p=(9, 0, 63), q=(-AX + 24.5, 0, 55), r=4)
# power + electronics
add('B14', 'LiPo 3S 5000 hardcase 138x47x37', 'box', 'BUY', (0.15, 0.25, 0.6), b=(-105, 33, 24, 71, pz, pz + 37))
add('P11', 'Battery hold-down bar x2', 'box', 'MAKE', C_PRINT, b=(-80, -70, 14, 81, pz + 37, pz + 41))
add('P11b', 'Battery hold-down bar x2', 'box', 'MAKE', C_PRINT, b=(-10, 0, 14, 81, pz + 37, pz + 41))
add('B15', 'VESC (Flipsky/Trampa, VERIFY size)', 'box', 'BUY', C_ELEC, b=(-105, -35, -66, -26, pz, pz + 20))
for x in (100, -118):
    for sy in (1, -1):
        add('B16', 'Deck standoff M3 (bought)', 'cyl', 'BUY', C_ALU, p=(x, sy * 52, pz), q=(x, sy * 52, P['deck_z']), r=3)
dz = P['deck_z'] + P['deck_t']
add('B17', 'Jetson Orin NX/Nano + carrier + fan', 'box', 'BUY', C_ELEC, b=(-60, 40, -43.5, 43.5, dz, dz + 35))
add('B18', 'STM32 board', 'box', 'BUY', (0.1, 0.3, 0.6), b=(50, 105, -40, 15, dz, dz + 15))
add('B19', 'Buck converter 12 V', 'box', 'BUY', C_ELEC, b=(-120, -75, 10, 35, dz, dz + 15))
for sy, SY in ((1, 'L'), (-1, 'R')):
    add('P12' + SY, 'Side sonar bracket ' + SY, 'box', 'MAKE', C_PRINT, b=(-25, 25, min(sy * 56, sy * 79), max(sy * 56, sy * 79), dz, dz + 3))
    add('B20' + SY, 'HC-SR04 side ' + SY, 'box', 'BUY', (0.1, 0.4, 0.8), b=(-22, 23, min(sy * 62, sy * 77), max(sy * 62, sy * 77), dz + 3, dz + 23))
    add('B21' + SY, 'HC-SR04 rear ' + SY, 'box', 'BUY', (0.1, 0.4, 0.8), b=(-250, -235, min(sy * 5, sy * 50), max(sy * 5, sy * 50), 62, 82))
add('P13', 'Rear sonar bracket', 'box', 'MAKE', C_PRINT, b=(-240, -AX - 30, -52, 52, 54, 62))
# camera mast + ZED
add('P14', 'Camera mast (on housing flange)', 'box', 'MAKE', C_PRINT, b=(112, 122, -25, 25, pz + 6, 186))
add('P14s', 'Camera shelf (10 deg down-tilt in real part)', 'box', 'MAKE', C_PRINT, b=(112, 170, -50, 50, 186, 190))
add('B22', 'ZED X Mini (94x32x37)', 'box', 'BUY', (0.2, 0.2, 0.22), b=(136, 168, -47, 47, 190, 227))
# front bumper
add('P15', 'Bumper beam', 'box', 'MAKE', C_PRINT, b=(AX + 28, 232, -30, 30, 62, 82))
add('P15p', 'Bumper plate', 'box', 'MAKE', C_PRINT, b=(232, 240, -100, 100, 75, 130))
add('B23', 'EVA foam bumper 55 mm (rule >= 50 mm)', 'box', 'BUY', C_FOAM, b=(240, 295, -100, 100, 75, 130))
# signature box (rule: 12x12 cm at every height 10-30 cm), bolted to the rear tower
SB = dict(x0=-AX - 28 - 2 - 120, x1=-AX - 28 - 2, y=60.0, z0=98.0, z1=300.0, wall=2.0)
add('P16', 'Signature box shell (12x12 cm, 98-300 mm)', 'shell', 'MAKE', C_BOX, b=(SB['x0'], SB['x1'], -SB['y'], SB['y'], SB['z0'], SB['z1']), wall=SB['wall'])
add('P16l', 'Signature box lid', 'box', 'MAKE', C_BOX, b=(SB['x0'], SB['x1'], -SB['y'], SB['y'], SB['z1'], SB['z1'] + 2))
add('B24', 'E-stop mushroom 22 mm', 'cyl', 'BUY', C_RED, p=(-250, 0, SB['z1'] + 2), q=(-250, 0, SB['z1'] + 30), r=14)

# ============================ SECTION 3: FUSION BUILDER ============================
def build():
    import adsk.core, adsk.fusion
    app = adsk.core.Application.get(); ui = app.userInterface
    doc = app.documents.add(adsk.core.DocumentTypes.FusionDesignDocumentType)
    des = adsk.fusion.Design.cast(app.activeProduct)
    des.designType = adsk.fusion.DesignTypes.ParametricDesignType
    root = des.rootComponent
    VI = adsk.core.ValueInput
    for k, v in P.items():
        unit = 'deg' if k in ('caster', 'rear_toe_in', 'lock') else 'mm'
        des.userParameters.add(k, VI.createByString('%g %s' % (v, unit)), unit, 'RR27 main parameter')
    # follow the user's modelling orientation (Preferences > General > Default modeling orientation)
    try: ZUP = app.preferences.generalPreferences.defaultModelingOrientation == adsk.core.DefaultModelingOrientations.ZUpModelingOrientation
    except Exception: ZUP = True
    if ZUP:
        def F(x, y, z): return adsk.core.Point3D.create(x / 10.0, y / 10.0, z / 10.0)
    else:
        def F(x, y, z): return adsk.core.Point3D.create(x / 10.0, z / 10.0, -y / 10.0)
    tb = adsk.fusion.TemporaryBRepManager.get()
    NEW = adsk.fusion.FeatureOperations.NewBodyFeatureOperation

    lib = None
    for i in range(app.materialLibraries.count):
        L = app.materialLibraries.item(i)
        if 'Appearance' in L.name: lib = L; break
    cache = {}
    def appear(rgb):
        key = 'RR27 %02x%02x%02x' % tuple(int(c * 255) for c in rgb)
        if key in cache: return cache[key]
        a = des.appearances.itemByName(key)
        if not a and lib:
            base = None
            for n in ('Plastic - Matte (Yellow)', 'Plastic - Glossy (White)', 'ABS (White)'):
                base = lib.appearances.itemByName(n)
                if base: break
            if base is None: base = lib.appearances.item(0)
            a = des.appearances.addByCopy(base, key)
            for i in range(a.appearanceProperties.count):
                pr = a.appearanceProperties.item(i)
                if pr.objectType == adsk.core.ColorProperty.classType():
                    try: pr.value = adsk.core.Color.create(int(rgb[0] * 255), int(rgb[1] * 255), int(rgb[2] * 255), 255)
                    except: pass
        cache[key] = a; return a

    groups = {}
    def group(name):
        if name not in groups:
            o = root.occurrences.addNewComponent(adsk.core.Matrix3D.create()); o.component.name = name; groups[name] = o.component
        return groups[name]
    def comp_for(part):
        g = group({'MAKE': 'MAKE - team-made parts', 'BUY': 'BUY - bought parts', 'REF': 'REF'}[part['src']])
        o = g.occurrences.addNewComponent(adsk.core.Matrix3D.create()); c = o.component
        c.name = '%s %s' % (part['pid'], part['name']); return c

    def hplane(c, z_expr):
        pi = c.constructionPlanes.createInput(); pi.setByOffset(c.xYConstructionPlane if ZUP else c.xZConstructionPlane, VI.createByString(z_expr))
        return c.constructionPlanes.add(pi)
    def xplane(c, x):
        pi = c.constructionPlanes.createInput(); pi.setByOffset(c.yZConstructionPlane, VI.createByString('%g mm' % x))
        return c.constructionPlanes.add(pi)
    def draw(sk, segs, to3d):
        L = sk.sketchCurves.sketchLines; A = sk.sketchCurves.sketchArcs
        S = lambda q: sk.modelToSketchSpace(to3d(q))
        for s in segs:
            if s[0] == 'L': L.addByTwoPoints(S(s[1]), S(s[2]))
            else: A.addByThreePoints(S(s[1]), S(s[2]), S(s[3]))
    def holes(sk, hl, to3d):
        for h in hl:
            sk.sketchCurves.sketchCircles.addByCenterRadius(sk.modelToSketchSpace(to3d(h[1])), h[2] / 10.0)
    def outer_profile(sk):
        best, ba = None, -1
        for i in range(sk.profiles.count):
            pr = sk.profiles.item(i); bb = pr.boundingBox
            a = (bb.maxPoint.x - bb.minPoint.x) * (bb.maxPoint.y - bb.minPoint.y)
            if a > ba: best, ba = pr, a
        return best
    def up_dir(sk):
        n = sk.xDirection.crossProduct(sk.yDirection)
        return adsk.fusion.ExtentDirections.PositiveExtentDirection if (n.z if ZUP else n.y) > 0 else adsk.fusion.ExtentDirections.NegativeExtentDirection
    def extrude_up(c, sk, prof, dist_expr):
        ei = c.features.extrudeFeatures.createInput(prof, NEW)
        ei.setOneSideExtent(adsk.fusion.DistanceExtentDefinition.create(VI.createByString(dist_expr)), up_dir(sk))
        return c.features.extrudeFeatures.add(ei)
    def extrude_sym(c, prof, full_expr):
        ei = c.features.extrudeFeatures.createInput(prof, NEW)
        ei.setSymmetricExtent(VI.createByString(full_expr), True)
        return c.features.extrudeFeatures.add(ei)
    def paint(c, rgb):
        a = appear(rgb)
        if a:
            for i in range(c.bRepBodies.count): c.bRepBodies.item(i).appearance = a

    def plan_body(c, segs_list, hole_list, z_expr, t_expr):
        pl = hplane(c, z_expr); sk = c.sketches.add(pl)
        z0 = (pl.geometry.origin.z if ZUP else pl.geometry.origin.y) * 10.0
        to3d = lambda q, z0=z0: F(q[0], q[1], z0)
        for segs in segs_list: draw(sk, segs, to3d)
        holes(sk, hole_list, to3d)
        return extrude_up(c, sk, outer_profile(sk), t_expr)
    def rect(x0, x1, y0, y1): return [('L', (x0, y0), (x1, y0)), ('L', (x1, y0), (x1, y1)), ('L', (x1, y1), (x0, y1)), ('L', (x0, y1), (x0, y0))]
    def cyl_body(c, p, q, r):
        body = tb.createCylinderOrCone(F(*p), r / 10.0, F(*q), r / 10.0)
        bf = c.features.baseFeatures.add(); bf.startEdit(); c.bRepBodies.add(body, bf); bf.finishEdit()

    errs = []
    for part in PARTS:
        try:
            c = comp_for(part); k = part['kind']
            if k == 'plate':
                plan_body(c, [rounded(part['out'], part['r'])] + part['slots'], part['holes'], part['param_z'], part['param_t'])
            elif k == 'arm':
                plan_body(c, [rounded(part['out'], part['r'])], [], '%g mm' % part['z0'], 'arm_t')
            elif k == 'box':
                x0, x1, y0, y1, z0, z1 = part['b']
                plan_body(c, [rect(x0, x1, y0, y1)], [], '%g mm' % z0, '%g mm' % (z1 - z0))
            elif k == 'shell':
                x0, x1, y0, y1, z0, z1 = part['b']; w = part['wall']
                plan_body(c, [rect(x0, x1, y0, y1), rect(x0 + w, x1 - w, y0 + w, y1 - w)], [], '%g mm' % z0, '%g mm' % (z1 - z0))
            elif k == 'tower':
                pl = xplane(c, part['x']); sk = c.sketches.add(pl); x = part['x']
                to3d = lambda q, x=x: F(x, q[0], q[1])
                draw(sk, rounded(part['out'], part['r']), to3d)
                for s in part['slots']: draw(sk, s, to3d)
                holes(sk, part['holes'], to3d)
                extrude_sym(c, outer_profile(sk), 'tower_t')
            elif k == 'cyl':
                cyl_body(c, part['p'], part['q'], part['r'])
            elif k == 'tyre':
                cx, cy, cz = part['c']; w = part['w']
                outer = tb.createCylinderOrCone(F(cx, cy - w / 2, cz), part['d'] / 20.0, F(cx, cy + w / 2, cz), part['d'] / 20.0)
                inner = tb.createCylinderOrCone(F(cx, cy - w / 2, cz), 2.6, F(cx, cy + w / 2, cz), 2.6)
                tb.booleanOperation(outer, inner, adsk.fusion.BooleanTypes.DifferenceBooleanType)
                bf = c.features.baseFeatures.add(); bf.startEdit(); c.bRepBodies.add(outer, bf); bf.finishEdit()
                cyl_body(c, (cx, cy - w / 2 + 3, cz), (cx, cy + w / 2 - 3, cz), 26)
            paint(c, part['color'])
        except Exception as e:
            errs.append('%s: %s' % (part['pid'], e))
    # rule check on the built model
    bb = root.boundingBox
    msg = ''
    if bb:
        Lx = (bb.maxPoint.x - bb.minPoint.x) * 10
        Wy = ((bb.maxPoint.y - bb.minPoint.y) if ZUP else (bb.maxPoint.z - bb.minPoint.z)) * 10
        Hz = (bb.maxPoint.z if ZUP else bb.maxPoint.y) * 10
        ok = lambda v, a, b: 'OK' if a <= v <= b else 'FAIL'
        msg = ('Envelope: L %.0f mm (511-625 %s), W %.0f mm (266-326 %s), H %.0f mm (<=400 %s)'
               % (Lx, ok(Lx, 511, 625), Wy, ok(Wy, 266, 326), Hz, ok(Hz, 0, 400)))
    app.activeViewport.fit()
    ui.messageBox('RR27 chassis starter built: %d parts.\n%s\n%s' % (len(PARTS) - len(errs), msg,
                  ('Errors:\n' + '\n'.join(errs[:15])) if errs else 'No errors.'), 'RR27')

def run(context):
    import traceback
    try: build()
    except Exception:
        import adsk.core; adsk.core.Application.get().userInterface.messageBox(traceback.format_exc())

if globals().get('RR27_RUN'):
    run(None)
