# RoboRacer ICRA 2027 additions, built natively in Autodesk Fusion on top of the BFMC 2026 "Final Assembly".
# Run inside Fusion (Text Commands, Py mode, or Scripts and Add-Ins) with the main assembly design active.
# Geometry is written in the car frame (mm: origin ground/mid-wheelbase, x fwd, y left, z up) and mapped
# to the team's Fusion frame: X = x - 59.7, Y = z - 17.43, Z = 260.45 - y.  Fusion API units are cm.
import adsk.core, adsk.fusion, math, traceback
app = adsk.core.Application.get(); ui = app.userInterface
des = adsk.fusion.Design.cast(app.activeProduct); root = des.rootComponent
tb = adsk.fusion.TemporaryBRepManager.get()
V = adsk.core.Vector3D.create; P = adsk.core.Point3D.create; VI = adsk.core.ValueInput.createByReal
UNI = adsk.fusion.BooleanTypes.UnionBooleanType; DIF = adsk.fusion.BooleanTypes.DifferenceBooleanType
def I(): return adsk.core.Matrix3D.create()
def p(x, y, z): return P(x / 10.0, y / 10.0, z / 10.0)
def fus(x, y, z): return P((x - 59.7) / 10.0, (z - 17.432829) / 10.0, (260.45 - y) / 10.0)
M = I(); M.setWithArray([1, 0, 0, -5.97, 0, 0, 1, -1.7432829, 0, -1, 0, 26.045, 0, 0, 0, 1])
def box(x0, x1, y0, y1, z0, z1):
    o = adsk.core.OrientedBoundingBox3D.create(p((x0 + x1) / 2, (y0 + y1) / 2, (z0 + z1) / 2), V(1, 0, 0), V(0, 1, 0),
                                               (x1 - x0) / 10.0, (y1 - y0) / 10.0, (z1 - z0) / 10.0)
    return tb.createBox(o)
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

lib = None
for i in range(app.materialLibraries.count):
    L = app.materialLibraries.item(i)
    if 'Appearance' in L.name: lib = L; break
def appear(name, rgb):
    a = des.appearances.itemByName('RR ' + name)
    if a: return a
    base = None
    for n in ('Plastic - Matte (Yellow)', 'Plastic - Glossy (White)', 'ABS (White)', 'Paint - Enamel Glossy (White)'):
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

PETG = (0.95, 0.78, 0.1); FOAM = (0.98, 0.5, 0.08); BLACK = (0.08, 0.08, 0.09); STEEL = (0.72, 0.72, 0.75)
ALU = (0.55, 0.56, 0.6); RED = (0.85, 0.06, 0.06); YEL = (1.0, 0.85, 0.0)
for i in range(root.occurrences.count - 1, -1, -1):
    if root.occurrences.item(i).component.name.startswith('RoboRacer ICRA 2027 additions'): root.occurrences.item(i).deleteMe()
top = root.occurrences.addNewComponent(I()); topc = top.component; topc.name = 'RoboRacer ICRA 2027 additions'
log = []
def part(name, bodies, rgb, parent=None):
    pc = parent if parent is not None else topc
    o = pc.occurrences.addNewComponent(I()); c = o.component; c.name = name
    bf = c.features.baseFeatures.add(); bf.startEdit()
    for b in bodies:
        tb.transform(b, M); c.bRepBodies.add(b, bf)
    bf.finishEdit()
    try: o.appearance = appear(name.split(' ')[0], rgb)
    except: pass
    log.append(name); return o
def group(name):
    o = topc.occurrences.addNewComponent(I()); o.component.name = name; return o.component

# ---------- N01 ZED X Mini + N02 bracket ----------
g = group('N01-N02 ZED X Mini camera + bracket')
HZ = 141.7; bx0, bx1 = 33.7, 63.7; PX = (bx0 + bx1) / 2; TILT = 8.0; PAD = HZ + 4 + 9
holes = [(bx0 + 6, -26), (bx0 + 6, 26), (bx1 - 6, -26), (bx1 - 6, 26)]
br = rbox(bx0, bx1, -33, 33, HZ, HZ + 4, 4)
U(br, box(PX - 14, PX + 14, -20, 20, HZ + 4, HZ + 16))
cut = rot(box(PX - 40, PX + 40, -40, 40, PAD, PAD + 40), TILT, (0, 1, 0), (PX, 0, PAD)); D(br, cut)
for y in (-30, 30):
    gu = box(PX - 14, PX - 4, y - 2, y + 2, HZ + 4, HZ + 12)
    D(gu, rot(box(PX - 14, PX + 30, y - 5, y + 5, HZ + 12, HZ + 40), 38.66, (0, 1, 0), (PX - 14, 0, HZ + 12))); U(br, gu)
for x, y in holes:
    D(br, cyl((x, y, HZ - 1), (x, y, HZ + 10), 1.7), cyl((x, y, HZ + 2.2), (x, y, HZ + 10), 3.1))
D(br, cyl((PX, 0, HZ - 1), (PX, 0, PAD + 5), 3.4), cyl((PX, 0, HZ - 1), (PX, 0, HZ + 7), 6.0))
part('N02 ZED X Mini bracket (PETG)', [br], PETG, g)
scr = []
for x, y in holes:
    scr.append(U(cyl((x, y, HZ + 2.2), (x, y, HZ + 3.85), 2.85), cyl((x, y, HZ + 2.2), (x, y, HZ - 5.8), 1.5)))
part('N09 ISO 7380 M3x8 (x4)', scr, STEEL, g)
part('N09 1-4-20 x 10 camera screw', [U(cyl((PX, 0, HZ + 4), (PX, 0, HZ + 7), 5.5), cyl((PX, 0, HZ + 7), (PX, 0, PAD + 4), 3.1))], STEEL, g)
# ZED X Mini (Stereolabs): 94 x 32 x 35 mm aluminium body, glass front, 2 lenses 50 mm baseline, GMSL2 Fakra at the back
def zpose(b): mv(b, -6, 0, 0); rot(b, TILT, (0, 1, 0), (0, 0, 0)); mv(b, PX, 0, PAD); return b
hous = rbox(-8.8, 22.2, -46.7, 46.7, 0, 31.8, 12)
U(hous, rbox(-13, -8.8, -45.9, 45.9, 0.9, 31, 2))
D(hous, cyl((6, 0, -1), (6, 0, 8), 3.2))
for y in (-25, 25): D(hous, cyl((26, y, 15.9), (19, y, 15.9), 10.5))
glass = box(22.2, 23.3, -43.6, 43.6, 3.1, 28.7)
lenses = []
for y in (-25, 25):
    l = cyl((17, y, 15.9), (22.4, y, 15.9), 10.4); D(l, cyl((20, y, 15.9), (23, y, 15.9), 5.0))
    U(l, cyl((18, y, 15.9), (21.5, y, 15.9), 5.0)); lenses.append(l)
fakra = U(box(-23.7, -13, -9.8, 9.8, 5.6, 18), box(-16, -13, -12, 12, 3, 21))
part('N01 ZED X Mini housing', [zpose(hous)], ALU, g)
part('N01 ZED X Mini glass + lenses', [zpose(glass)] + [zpose(l) for l in lenses], BLACK, g)
part('N01 ZED X Mini GMSL2 connector', [zpose(fakra)], (0.1, 0.3, 0.75), g)

# ---------- N03 front soft bumper (sketch + extrude, editable) ----------
g = group('N03 Front soft bumper')
o = g.occurrences.addNewComponent(I()); c = o.component; c.name = 'N03 Front bumper EVA foam 50 mm'
sk = c.sketches.add(c.xZConstructionPlane); sk.name = 'foam outline at z=24'
K = (-0.0025531107859023154, 0.021967003759833025, 198.0237875806255)
fx = lambda y: K[0] * y * y + K[1] * y + K[2]
ys = [-64 + 126.0 * i / 39 for i in range(40)]
def sp(x, y):
    s = sk.modelToSketchSpace(fus(x, y, 24.0)); return P(s.x, s.y, 0)
ci = adsk.core.ObjectCollection.create(); co = adsk.core.ObjectCollection.create()
for y in ys: ci.add(sp(fx(y), y)); co.add(sp(fx(y) + 50, y))
s1 = sk.sketchCurves.sketchFittedSplines.add(ci); s2 = sk.sketchCurves.sketchFittedSplines.add(co)
sk.sketchCurves.sketchLines.addByTwoPoints(s1.startSketchPoint, s2.startSketchPoint)
sk.sketchCurves.sketchLines.addByTwoPoints(s1.endSketchPoint, s2.endSketchPoint)
prof = sk.profiles.item(0); ex = c.features.extrudeFeatures; want = (24 - 17.432829) / 10.0
for sg in (1, -1):
    ei = ex.createInput(prof, adsk.fusion.FeatureOperations.NewBodyFeatureOperation)
    ei.setOneSideExtent(adsk.fusion.DistanceExtentDefinition.create(VI(sg * 3.2)), adsk.fusion.ExtentDirections.PositiveExtentDirection)
    ei.startExtent = adsk.fusion.OffsetStartDefinition.create(VI(sg * want))
    e = ex.add(ei); bb = e.bodies.item(0).boundingBox
    if abs(bb.minPoint.y - want) < 0.05: break
    e.deleteMe()
try: o.appearance = appear('N03', FOAM)
except: pass
ties = []
for y in (-35, 35):
    xi = fx(y); t = box(xi - 12, xi + 52, y - 2.4, y + 2.4, 22.8, 57.2); D(t, box(xi - 13, xi + 53, y - 1.8, y + 1.8, 24, 56)); ties.append(t)
part('N09 Cable tie 4.8 mm (x2)', ties, BLACK, g)

# ---------- N04 rear bumper mount + N05 rear foam ----------
g = group('N04-N05 Rear soft bumper')
ZT = 24.74
m = U(box(-152, -118, -26, 26, ZT - 4, ZT), box(-155, -151, -46, 46, ZT - 4, 56))
for y in (-20, 20):
    gu = box(-151, -135, y - 3, y + 3, ZT - 4, 40)
    D(gu, rot(box(-151, -91, y - 6, y + 6, 40, 100), 50.3, (0, 1, 0), (-151, 0, 40))); U(m, gu)
for x, y in ((-128, -14), (-128, 14)):
    D(m, cyl((x, y, ZT - 6), (x, y, ZT + 1), 1.7), cyl((x, y, ZT - 4.05), (x, y, ZT - 2.1), 3.1, 1.6))
for y in (-30, 30): D(m, cyl((-158, y, 40), (-148, y, 40), 1.7))
part('N04 Rear bumper mount (PETG)', [m], PETG, g)
part('N05 Rear bumper EVA foam 32 mm', [rbox(-187, -155, -50, 50, ZT - 2, ZT + 30, 8)], FOAM, g)
part('N09 ISO 10642 M3x10 (x2)', [U(cyl((x, y, ZT - 4), (x, y, ZT - 2.14), 3.0, 1.5), cyl((x, y, ZT - 2.14), (x, y, ZT + 6), 1.5))
                                   for x, y in ((-128, -14), (-128, 14))], STEEL, g)

# ---------- N06 e-stop plate, N07 22 mm mushroom e-stop, N08 wireless receiver ----------
g = group('N06-N08 Emergency stop')
PZ = 124.0
pl = rbox(-151, -111, 1.8 - 62, 1.8 + 62, PZ, PZ + 4, 5)
U(pl, box(-151, -111, -60.2, -56.2, PZ - 10, PZ), box(-151, -111, 59.8, 63.8, PZ - 10, PZ))
for x, y in ((-130.7, -45.2), (-130.7, 48.8)): D(pl, box(x - 4.5, x + 4.5, y - 5.8, y + 5.8, PZ - 1, PZ + 10))
D(pl, cyl((-131, 5, PZ - 1), (-131, 5, PZ + 10), 11.15))
part('N06 E-stop plate (PETG)', [pl], PETG, g)
hd = U(cyl((-131, 5, PZ + 4), (-131, 5, PZ + 16), 14), cyl((-131, 5, PZ + 16), (-131, 5, PZ + 22), 20), cyl((-131, 5, PZ + 22), (-131, 5, PZ + 26), 20, 15))
part('N07 E-stop 22 mm mushroom head', [hd], RED, g)
part('N07 E-stop legend ring', [D(cyl((-131, 5, PZ + 4), (-131, 5, PZ + 5), 22.5), cyl((-131, 5, PZ + 3), (-131, 5, PZ + 6), 11.2))], YEL, g)
part('N07 E-stop contact block', [U(box(-146, -116, -10, 20, PZ - 28, PZ - 6), cyl((-131, 5, PZ - 6), (-131, 5, PZ), 11))], BLACK, g)
rx = U(rbox(-148, -114, -50, -26, PZ + 4, PZ + 18, 2), cyl((-118, -30, PZ + 18), (-118, -30, PZ + 78), 1.2))
part('N08 Wireless e-stop receiver', [rx], (0.2, 0.22, 0.25), g)

ui.messageBox('RoboRacer additions built: %d parts\n' % len(log) + '\n'.join(log))
