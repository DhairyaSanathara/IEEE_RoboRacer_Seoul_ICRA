# RoboRacer ICRA 2027 race car v1, built in Autodesk Fusion on a copy of the BFMC 2026 assembly.
# Run with "RoboRacer ICRA 2027 - Race Car v1" active (Text Commands, Py). Re-running rebuilds the kit.
# Car frame (mm): origin ground/mid-wheelbase of the ORIGINAL car, x fwd, y left, z up.
# Fusion frame: X = x - 59.7, Y = z - 17.43, Z = 260.45 - y.  API units: cm.
import adsk.core, adsk.fusion, math, traceback, ctypes as C
app = adsk.core.Application.get(); ui = app.userInterface
des = adsk.fusion.Design.cast(app.activeProduct); root = des.rootComponent
tb = adsk.fusion.TemporaryBRepManager.get()
V = adsk.core.Vector3D.create; P = adsk.core.Point3D.create
UNI = adsk.fusion.BooleanTypes.UnionBooleanType; DIF = adsk.fusion.BooleanTypes.DifferenceBooleanType
def I(): return adsk.core.Matrix3D.create()
def p(x, y, z): return P(x / 10.0, y / 10.0, z / 10.0)
M = I(); M.setWithArray([1, 0, 0, -5.97, 0, 0, 1, -1.7432829, 0, -1, 0, 26.045, 0, 0, 0, 1])
Minv = M.copy(); Minv.invert()
def box(x0, x1, y0, y1, z0, z1):
    return tb.createBox(adsk.core.OrientedBoundingBox3D.create(p((x0 + x1) / 2, (y0 + y1) / 2, (z0 + z1) / 2), V(1, 0, 0), V(0, 1, 0),
                                                               (x1 - x0) / 10.0, (y1 - y0) / 10.0, (z1 - z0) / 10.0))
def obox(cx, cy, ang, L, W, z0, z1):
    a = math.radians(ang)
    return tb.createBox(adsk.core.OrientedBoundingBox3D.create(p(cx, cy, (z0 + z1) / 2), V(math.cos(a), math.sin(a), 0), V(-math.sin(a), math.cos(a), 0),
                                                               L / 10.0, W / 10.0, (z1 - z0) / 10.0))
def cyl(a, b, r1, r2=None): return tb.createCylinderOrCone(p(*a), r1 / 10.0, p(*b), (r1 if r2 is None else r2) / 10.0)
def U(a, *bs):
    for b in bs: tb.booleanOperation(a, b, UNI)
    return a
def D(a, *bs):
    for b in bs: tb.booleanOperation(a, b, DIF)
    return a
def rbox(x0, x1, y0, y1, z0, z1, r):
    r = min(r, (x1 - x0) / 2.01, (y1 - y0) / 2.01)
    b = U(box(x0 + r, x1 - r, y0, y1, z0, z1), box(x0, x1, y0 + r, y1 - r, z0, z1))
    for x in (x0 + r, x1 - r):
        for y in (y0 + r, y1 - r): U(b, cyl((x, y, z0), (x, y, z1), r))
    return b
def rot(b, ang, axis, orig):
    m = I(); m.setToRotation(math.radians(ang), V(*axis), p(*orig)); tb.transform(b, m); return b
def mv(b, dx, dy, dz):
    m = I(); m.translation = V(dx / 10.0, dy / 10.0, dz / 10.0); tb.transform(b, m); return b
def band(pts, w, z0, z1):   # 2D polyline swept by a w-wide rectangle (union of boxes + round joints)
    b = None
    for (x0, y0), (x1, y1) in zip(pts[:-1], pts[1:]):
        s = obox((x0 + x1) / 2, (y0 + y1) / 2, math.degrees(math.atan2(y1 - y0, x1 - x0)), math.hypot(x1 - x0, y1 - y0), w, z0, z1)
        b = s if b is None else U(b, s)
    for x, y in pts: U(b, cyl((x, y, z0), (x, y, z1), w / 2.0))
    return b

lib = None
for i in range(app.materialLibraries.count):
    L = app.materialLibraries.item(i)
    if 'Appearance' in L.name: lib = L; break
def appear(name, rgb):
    a = des.appearances.itemByName('RR ' + name)
    if a: return a
    base = None
    for n in ('Plastic - Matte (Yellow)', 'Plastic - Glossy (White)', 'ABS (White)'):
        base = lib.appearances.itemByName(n)
        if base: break
    if base is None: base = lib.appearances.item(0)
    a = des.appearances.addByCopy(base, 'RR ' + name)
    for i in range(a.appearanceProperties.count):
        pr = a.appearanceProperties.item(i)
        if pr.objectType == adsk.core.ColorProperty.classType():
            try: pr.value = adsk.core.Color.create(int(rgb[0] * 255), int(rgb[1] * 255), int(rgb[2] * 255), 255)
            except: pass
    return a

PRINT = (0.1, 0.45, 0.85); FOAM = (0.98, 0.5, 0.08); BLACK = (0.08, 0.08, 0.09); STEEL = (0.72, 0.72, 0.75)
ALU = (0.55, 0.56, 0.6); RED = (0.85, 0.06, 0.06); YEL = (1.0, 0.85, 0.0); RUBBER = (0.12, 0.12, 0.13); RIMC = (0.15, 0.15, 0.16)

# ---------- clean old kits ----------
for i in range(root.occurrences.count - 1, -1, -1):
    n = root.occurrences.item(i).component.name
    if n.startswith('RoboRacer ICRA 2027 additions') or n.startswith('RoboRacer race kit'):
        root.occurrences.item(i).deleteMe()
kit = root.occurrences.addNewComponent(I()).component; kit.name = 'RoboRacer race kit v1'
log = []
def group(name):
    o = kit.occurrences.addNewComponent(I()); o.component.name = name; return o.component
def part(name, bodies, rgb, parent, world=False):
    o = parent.occurrences.addNewComponent(I()); c = o.component; c.name = name
    bf = c.features.baseFeatures.add(); bf.startEdit()
    for b in bodies:
        if not world: tb.transform(b, M)
        c.bRepBodies.add(b, bf)
    bf.finishEdit()
    try: o.appearance = appear(name.split(' ')[0], rgb)
    except: pass
    log.append(name); return o

# ---------- hide parts that the race kit replaces ----------
hidden = []
pdb_bodies = []
for o in root.allOccurrences:
    n = o.component.name
    if n.startswith('MV28055') or n in ('Power Distribution Board Component', 'Power Distribution Board Support', 'battery_limiter'):
        if not n.startswith('MV28055'):
            for i in range(o.bRepBodies.count): pdb_bodies.append((n, tb.copy(o.bRepBodies.item(i))))
        o.isLightBulbOn = False; hidden.append(o.fullPathName)

# ---------- WHEELS: 85 x 35 mm off-road tyres on printed rims that fit the stock Atom hex hubs (same track) ----------
WD, WW, OFF = 85.0, 35.0, 0.0
R = WD / 2; RB = 27.0
AX = 33.0; XF, XR, Y0 = 115.7, -115.7, 75.2
AXS = {1: 32.0, -1: 33.9}   # measured axle heights: the CAD car sits with a slight roll (left axles 32.0, right 33.9)
gw = group('W Wheels 85 mm off-road on stock Atom hubs')
def tyre(xc, s):
    AX = AXS[s]
    yc = s * (Y0 + OFF); yi, yo = yc - s * WW / 2, yc + s * WW / 2
    t = cyl((xc, yi + s * 3, AX), (xc, yo - s * 3, AX), R - 2.5)
    U(t, cyl((xc, yi, AX), (xc, yi + s * 3, AX), R - 6, R - 2.5), cyl((xc, yo - s * 3, AX), (xc, yo, AX), R - 2.5, R - 6))
    n = 20
    for k in range(n):
        for row, (ya, yb) in enumerate(((yi + s * 3, yc - s * 1.5), (yc + s * 1.5, yo - s * 3))):
            a = 360.0 * (k + 0.5 * row) / n
            kb = box(xc - 3.5, xc + 3.5, min(ya, yb), max(ya, yb), AX + R - 3.0, AX + R)
            U(t, rot(kb, a, (0, 1, 0), (xc, 0, AX)))
    D(t, cyl((xc, yi - s, AX), (xc, yo + s, AX), RB))
    return t
def rim(xc, s):
    AX = AXS[s]
    # fits the stock MV28 hub: hex drive boss at |y| 72..79, M3 locknut on the outer face (as the original MV28055 rim)
    yc = s * (Y0 + OFF); yi, yo = yc - s * (WW / 2 - 2), yc + s * (WW / 2 - 2)
    rr = D(cyl((xc, yi, AX), (xc, yo, AX), RB), cyl((xc, yi - s, AX), (xc, yo + s, AX), RB - 3))
    face = cyl((xc, s * 75.0, AX), (xc, s * 79.0, AX), RB - 2.5)
    for k in range(6):
        a = math.radians(60 * k + 30); cx, cz = xc + 16 * math.cos(a), AX + 16 * math.sin(a)
        D(face, cyl((cx, s * 74.0, cz), (cx, s * 80.0, cz), 5.0))
    U(face, cyl((xc, s * 72.0, AX), (xc, s * 79.0, AX), 10.0))
    hexp = cyl((xc, s * 71.0, AX), (xc, s * 77.0, AX), 7.2)   # 12.1 mm across-flats hex pocket
    for k in range(6):
        sl = box(xc + 6.05, xc + 9.0, min(s * 70.0, s * 78.0), max(s * 70.0, s * 78.0), AX - 6.0, AX + 6.0)
        D(hexp, rot(sl, 60 * k, (0, 1, 0), (xc, 0, AX)))
    D(face, hexp)
    D(face, cyl((xc, s * 70.0, AX), (xc, s * 80.0, AX), 2.6))   # axle end clearance
    return U(rr, face)
for xc in (XF, XR):
    for s in (1, -1):
        nm = ('F' if xc > 0 else 'R') + ('L' if s > 0 else 'R')
        part('W%s tyre 85x35 off-road' % nm, [tyre(xc, s)], RUBBER, gw)
        part('W%s rim (prints, stock hex hub)' % nm, [rim(xc, s)], RIMC, gw)

# ---------- ULTRASONIC SENSORS (HC-SR04, 45 x 20 mm PCB, 2x 16 mm transducers 26 mm apart) ----------
# Local frame: sensor faces +y, PCB front face at y = 0, transducer tips at y = 12, sensor centred on x = z = 0.
def place(b, ang, x0, y0, z0):   # rotate about z, then move: local +y faces direction ang (deg) from +y
    if ang: rot(b, ang, (0, 0, 1), (0, 0, 0))
    return mv(b, x0, y0, z0)
def us_frame(ang, x0, y0, z0):   # printed pocket that the sensor slides into from behind (one body with its host)
    f = U(box(-26, 26, 9, 12, -13.5, 13.5),                      # front face with the 2 transducer holes
          box(-26, 26, -6, 12, 10.5, 13.5),                       # top wall
          box(-26, -23, -6, 12, -13.5, 13.5), box(23, 26, -6, 12, -13.5, 13.5),   # end walls
          box(-23, -11, -6, 12, -13.5, -10.5), box(11, 23, -6, 12, -13.5, -10.5)) # bottom ledges (gap for the pins)
    for x in (-13, 13): D(f, cyl((x, 8, 0), (x, 13, 0), 8.2))
    return place(f, ang, x0, y0, z0)
def us_sensor(ang, x0, y0, z0):
    b = box(-22.5, 22.5, -1.6, 0, -10, 10)                        # PCB
    for x in (-13, 13): U(b, cyl((x, 0, 0), (x, 12, 0), 8))      # transducers
    U(b, box(-8, 8, -4, -1.6, -2, 2), box(-5, 5, -2.5, 0, -18, -10))  # crystal/IC, 4-pin header
    return place(b, ang, x0, y0, z0)
# side sensors on the M1 guards (face +-y), rear sensors under the M4 e-stop plate (face -x)
US_SIDE = [(0, 48.7, 60.0, 172.0), (180, 48.7, -60.0, 172.0)]   # frame back sinks 0.5 mm into the guard
US_REAR = [(90, -154.0, y, 111.0) for y in (28.0, -28.0)]   # frame top sinks 0.5 mm into the plate

# ---------- PRINTED MOUNTS (each one solid body, PETG / PA-CF) ----------
gm = group('M Printed mounts (single-part, 3D print)')
# M1 ZED X Mini mount with roll guards
HZ = 141.7; bx0, bx1 = 33.7, 63.7; PX = (bx0 + bx1) / 2; TILT = 8.0; PAD = HZ + 4 + 9
holes = [(bx0 + 6, -26), (bx0 + 6, 26), (bx1 - 6, -26), (bx1 - 6, 26)]
m1 = rbox(bx0, bx1, -56, 56, HZ, HZ + 4, 4)
U(m1, box(PX - 14, PX + 14, -20, 20, HZ + 4, HZ + 16))
D(m1, rot(box(PX - 40, PX + 40, -40, 40, PAD, PAD + 40), TILT, (0, 1, 0), (PX, 0, PAD)))
for s in (1, -1):
    U(m1, box(bx0, bx1, s * 52 - 2.5, s * 52 + 2.5, HZ + 4, 197))            # side guard
    U(m1, box(bx0 - 2, bx0 + 6, s * 52 - 2.5, s * 52 + 2.5, HZ, 197))      # stiffening rib
U(m1, box(bx0 - 2, bx0 + 8, -54.5, 54.5, 191, 197))                         # rear top bar (behind the glass)
for x, y in holes:
    D(m1, cyl((x, y, HZ - 1), (x, y, HZ + 10), 1.7), cyl((x, y, HZ + 2.2), (x, y, HZ + 10), 3.1))
D(m1, cyl((PX, 0, HZ - 1), (PX, 0, PAD + 5), 3.4), cyl((PX, 0, HZ - 1), (PX, 0, HZ + 7), 6.0))
for a, x, y, z in US_SIDE: U(m1, us_frame(a, x, y, z))                     # side ultrasonic pockets
part('M1 ZED mount + roll guards + side ultrasonic pockets', [m1], PRINT, gm)
# M2 front foam carrier (arc plate + 2 tabs over the sponge holder)
K = (-0.0025531107859023154, 0.021967003759833025, 198.0237875806255)
fx = lambda y: K[0] * y * y + K[1] * y + K[2]
ys = [-62 + 124.0 * i / 16 for i in range(17)]
m2 = band([(fx(y) + 5.5, y) for y in ys], 4, 26, 54)
for s in (1, -1):
    U(m2, box(150, fx(s * 27) + 5.5, s * 27 - 7, s * 27 + 7, 50, 54))
    D(m2, cyl((160, s * 27, 49), (160, s * 27, 55), 1.7), cyl((160, s * 27, 52.2), (160, s * 27, 55), 3.1))
m2c = tb.copy(m2)                                                          # kept in the car frame to trim the foam
part('M2 Front foam carrier', [m2], PRINT, gm)
# M3 rear bumper mount
ZT = 24.74
m3 = U(box(-152, -118, -26, 26, ZT - 4, ZT), box(-155, -151, -46, 46, ZT - 4, 56))
for y in (-20, 20):
    gu = box(-151, -135, y - 3, y + 3, ZT - 4, 40)
    D(gu, rot(box(-151, -91, y - 6, y + 6, 40, 100), 50.3, (0, 1, 0), (-151, 0, 40))); U(m3, gu)
for x, y in ((-128, -14), (-128, 14)):
    D(m3, cyl((x, y, ZT - 6), (x, y, ZT + 1), 1.7), cyl((x, y, ZT - 4.05), (x, y, ZT - 2.1), 3.1, 1.6))
for y in (-30, 30): D(m3, cyl((-158, y, 40), (-148, y, 40), 1.7))
part('M3 Rear bumper mount', [m3], PRINT, gm)
# M4 rear roll hoop + e-stop + wireless receiver mount (slides over the 2 rear body posts)
PZ = 124.0
m4 = rbox(-151, -111, 1.8 - 62, 1.8 + 62, PZ, PZ + 4, 5)
U(m4, box(-151, -111, -60.2, -56.2, PZ - 10, PZ), box(-151, -111, 59.8, 63.8, PZ - 10, PZ))
for s in (-1, 1):
    yy = 1.8 + s * 58.5
    U(m4, box(-143, -119, yy - 3.5, yy + 3.5, PZ, 212))                      # hoop upright (clear of the posts)
    U(m4, rot(box(-151, -146, yy - 3.5, yy + 3.5, PZ, 180), 10, (0, 1, 0), (-151, 0, PZ)))  # rear brace
U(m4, box(-143, -119, 1.8 - 62, 1.8 + 62, 204, 212))                       # hoop top bar
U(m4, box(-145, -117, -47, -11, 212, 214))                                  # receiver pad on the top bar
for y0, y1 in ((-47, -45), (-13, -11)):
    U(m4, box(-145, -117, y0, y1, 212, 220))                                # receiver side rails (zip-tie slots)
for x, y in ((-130.7, -45.2), (-130.7, 48.8)): D(m4, box(x - 4.5, x + 4.5, y - 5.8, y + 5.8, PZ - 1, PZ + 10))
D(m4, cyl((-131, 5, PZ - 1), (-131, 5, PZ + 10), 11.15))
U(m4, box(-166, -149, -56, 56, PZ, PZ + 4))                                 # plate extended back for the rear sensors
for a, x, y, z in US_REAR: U(m4, us_frame(a, x, y, z))                     # rear ultrasonic pockets
part('M4 Rear roll hoop + e-stop + rear ultrasonic mount', [m4], PRINT, gm)
# M5 PDB tray + lid: the team's own parts with a relief for the 85 mm front-right wheel (incl. steering sweep)
def wsweep(sg, mg=3.0):   # front wheel + mg mm, swept through +-30 deg steering about the kingpin
    sw = None; ax = AXS[sg]
    for a in (-30, -20, -10, 0, 10, 20, 30):
        c = cyl((XF, sg * (Y0 + OFF - WW / 2 - mg), ax), (XF, sg * (Y0 + OFF + WW / 2 + mg), ax), R + mg)
        rot(c, a, (0, 0, 1), (XF, sg * 62.0, ax)); sw = c if sw is None else U(sw, c)
    tb.transform(sw, M); return sw
sweepR, sweepL = wsweep(-1), wsweep(1, 2.0)   # 2 mm on the left keeps the battery limiter in one piece
lip = box(50, 70, 53, 62, 20, 70); tb.transform(lip, M)                     # thin outer lip of the battery limiter that the wheel cuts off
NAMES = {'Power Distribution Board Component': 'M5 PDB tray (wheel relief)', 'Power Distribution Board Support': 'M5b PDB lid (wheel relief)',
         'battery_limiter': 'M6 Battery limiter (wheel relief)'}
for n, b in pdb_bodies:
    tb.booleanOperation(b, tb.copy(sweepR), DIF); tb.booleanOperation(b, tb.copy(sweepL), DIF)
    if n == 'battery_limiter': tb.booleanOperation(b, tb.copy(lip), DIF)
    part(NAMES[n], [b], (0.92, 0.92, 0.9), gm, world=True)

# ---------- SOFT BUMPERS (EVA foam, cut) ----------
gf = group('F Soft bumpers (EVA foam)')
part('F1 Front foam 50 mm', [D(band([(fx(y) + 7.5 + 25, y) for y in ys], 50, 24, 56), m2c)], FOAM, gf)
part('F2 Rear foam 32 mm', [rbox(-187, -155, -50, 50, ZT - 2, ZT + 30, 8)], FOAM, gf)

# ---------- SENSORS + SAFETY ELECTRONICS (bought) ----------
ge = group('E Sensors + e-stop (bought)')
def zpose(b): mv(b, -6, 0, 0); rot(b, TILT, (0, 1, 0), (0, 0, 0)); mv(b, PX, 0, PAD); return b
hous = rbox(-8.8, 22.2, -46.7, 46.7, 0, 31.8, 12); U(hous, rbox(-13, -8.8, -45.9, 45.9, 0.9, 31, 2))
D(hous, cyl((6, 0, -1), (6, 0, 8), 3.2))
for y in (-25, 25): D(hous, cyl((26, y, 15.9), (19, y, 15.9), 10.5))
glass = box(22.2, 23.3, -43.6, 43.6, 3.1, 28.7); lenses = []
for y in (-25, 25):
    l = cyl((17, y, 15.9), (22.4, y, 15.9), 10.4); D(l, cyl((20, y, 15.9), (23, y, 15.9), 5.0)); U(l, cyl((18, y, 15.9), (21.5, y, 15.9), 5.0)); lenses.append(l)
part('E1 ZED X Mini stereo camera', [zpose(hous)], ALU, ge)
part('E1 ZED X Mini glass + lenses', [zpose(glass)] + [zpose(l) for l in lenses], BLACK, ge)
part('E1 ZED X Mini GMSL2 connector', [zpose(U(box(-23.7, -13, -9.8, 9.8, 5.6, 18), box(-16, -13, -12, 12, 3, 21)))], (0.1, 0.3, 0.75), ge)
hd = U(cyl((-131, 5, PZ + 4), (-131, 5, PZ + 16), 14), cyl((-131, 5, PZ + 16), (-131, 5, PZ + 22), 20), cyl((-131, 5, PZ + 22), (-131, 5, PZ + 26), 20, 15))
part('E2 E-stop 22 mm mushroom head', [hd], RED, ge)
part('E2 E-stop legend ring', [D(cyl((-131, 5, PZ + 4), (-131, 5, PZ + 5), 22.5), cyl((-131, 5, PZ + 3), (-131, 5, PZ + 6), 11.2))], YEL, ge)
part('E2 E-stop contact block', [U(box(-146, -116, -10, 20, PZ - 28, PZ - 6), cyl((-131, 5, PZ - 6), (-131, 5, PZ), 11))], BLACK, ge)
part('E3 Wireless e-stop receiver', [U(rbox(-143, -119, -45, -13, 214, 228, 2), cyl((-122, -17, 228), (-122, -17, 290), 1.2))], (0.2, 0.22, 0.25), ge)

for i, (a, x, y, z) in enumerate(US_SIDE + US_REAR):
    nm = ('left side', 'right side', 'rear left', 'rear right')[i]
    part('E4 HC-SR04 ultrasonic (%s)' % nm, [us_sensor(a, x, y, z)], (0.1, 0.35, 0.65), ge)

# ---------- FASTENERS ----------
gs = group('S Screws (bought)')
part('S1 ISO 7380 M3x8 (x4, M1)', [U(cyl((x, y, HZ + 2.2), (x, y, HZ + 3.85), 2.85), cyl((x, y, HZ + 2.2), (x, y, HZ - 5.8), 1.5)) for x, y in holes], STEEL, gs)
part('S2 1-4-20 x 10 camera screw', [U(cyl((PX, 0, HZ + 4), (PX, 0, HZ + 7), 5.5), cyl((PX, 0, HZ + 7), (PX, 0, PAD + 4), 3.1))], STEEL, gs)
part('S3 ISO 7380 M3x12 (x2, M2)', [U(cyl((160, s * 27, 54), (160, s * 27, 55.65), 2.85), cyl((160, s * 27, 54), (160, s * 27, 42), 1.5)) for s in (1, -1)], STEEL, gs)
part('S4 ISO 10642 M3x10 (x2, M3)', [U(cyl((x, y, ZT - 4), (x, y, ZT - 2.14), 3.0, 1.5), cyl((x, y, ZT - 2.14), (x, y, ZT + 6), 1.5)) for x, y in ((-128, -14), (-128, 14))], STEEL, gs)

# ---------- report to clipboard ----------
def clip(txt):
    u = C.windll.user32; k = C.windll.kernel32
    k.GlobalAlloc.restype = C.c_void_p; k.GlobalAlloc.argtypes = [C.c_uint, C.c_size_t]
    k.GlobalLock.restype = C.c_void_p; k.GlobalLock.argtypes = [C.c_void_p]; k.GlobalUnlock.argtypes = [C.c_void_p]
    u.SetClipboardData.argtypes = [C.c_uint, C.c_void_p]; u.SetClipboardData.restype = C.c_void_p
    d = txt.encode('utf-16-le') + b'\x00\x00'; h = k.GlobalAlloc(0x0042, len(d)); q = k.GlobalLock(h); C.memmove(q, d, len(d)); k.GlobalUnlock(h)
    u.OpenClipboard(0); u.EmptyClipboard(); u.SetClipboardData(13, h); u.CloseClipboard()
clip('BUILT\n' + '\n'.join(log) + '\nHIDDEN\n' + '\n'.join(hidden) + '\nPDB bodies %d' % len(pdb_bodies))
print('race kit built:', len(log), 'parts; hidden', len(hidden))
