# Realistic-look Traxxas Slash 4x4 VXL 68386-4 (stock, body on) + race car rev F on the same realistic chassis.
# Reference: Traxxas spec photos 68386-4 side (WB 324, L 568) and front (W 296, H 193). Car frame cm: X fwd, Y left, Z up.
import adsk.core, adsk.fusion, math, traceback
app = adsk.core.Application.get()
OUT = r'C:/Users/Dhairya_Sd/Downloads/RR27_FullCar_revD/'
log = []
def L(*a): log.append(' '.join(str(x) for x in a))
P3 = adsk.core.Point3D.create
V3 = adsk.core.Vector3D.create
for _d in [app.documents.item(i) for i in range(app.documents.count)]:
    if _d.name.startswith('Untitled'):
        try: _d.close(False)
        except: pass
try: TB = adsk.fusion.TemporaryBRepManager.get()
except: TB = adsk.fusion.TemporaryBRepManager.get()
UNION = adsk.fusion.BooleanTypes.UnionBooleanType
CUT = adsk.fusion.BooleanTypes.DifferenceBooleanType

def cyl(p1, p2, r1, r2=None):
    return TB.createCylinderOrCone(p1, r1, p2, r1 if r2 is None else r2)
def box(cx, cy, cz, lx, ly, lz, ax=None):
    ob = adsk.core.OrientedBoundingBox3D.create(P3(cx, cy, cz), ax or V3(1, 0, 0), V3(0, 1, 0) if ax is None else V3(0, 0, 1).crossProduct(ax) if False else V3(0, 1, 0), lx, ly, lz)
    return TB.createBox(ob)
def rotX(b, ang):  # rotate temp body about the Y axis through origin (tyre axis = Y)
    m = adsk.core.Matrix3D.create(); m.setToRotation(ang, V3(0, 1, 0), P3(0, 0, 0)); TB.transform(b, m); return b

# ---------- tyre + wheel at origin, axis along Y (cm) ----------
R_T, W_T, R_RIM = 5.6, 4.3, 3.4
def make_tyre():
    t = cyl(P3(0, -W_T / 2, 0), P3(0, W_T / 2, 0), R_T - 0.45)
    TB.booleanOperation(t, cyl(P3(0, -W_T / 2 - 1, 0), P3(0, W_T / 2 + 1, 0), R_RIM), CUT)
    # shoulder rounding: two cones
    for s in (-1, 1):
        TB.booleanOperation(t, cyl(P3(0, s * (W_T / 2 - 0.5), 0), P3(0, s * W_T / 2, 0), R_T - 0.45, R_T - 0.8), UNION)
    n = 32
    for row, (yc, ph) in enumerate(((-1.05, 0.0), (1.05, math.pi / n))):
        for k in range(n):
            lug = TB.createBox(adsk.core.OrientedBoundingBox3D.create(P3(R_T - 0.25, yc, 0), V3(1, 0, 0), V3(0, 1, 0), 0.5, 1.6, 0.7))
            rotX(lug, 2 * math.pi * k / n + ph); TB.booleanOperation(t, lug, UNION)
        for k in range(n):  # side shoulder lugs
            lug = TB.createBox(adsk.core.OrientedBoundingBox3D.create(P3(R_T - 0.55, (W_T / 2 - 0.15) * (1 if row else -1), 0), V3(1, 0, 0), V3(0, 1, 0), 0.9, 0.35, 0.6))
            rotX(lug, 2 * math.pi * k / n + ph + math.pi / (2 * n)); TB.booleanOperation(t, lug, UNION)
    return t
def make_wheel(side):
    w = cyl(P3(0, -2.0, 0), P3(0, 2.0, 0), R_RIM)
    TB.booleanOperation(w, cyl(P3(0, -2.2, 0), P3(0, 2.2, 0), R_RIM - 0.25), CUT)
    yf = 1.6 * side  # outer face side
    hub = cyl(P3(0, yf - 0.4 * side, 0), P3(0, yf + 0.05 * side, 0), 0.9); TB.booleanOperation(w, hub, UNION)
    for k in range(6):  # split spokes
        for off in (-0.28, 0.28):
            sp = TB.createBox(adsk.core.OrientedBoundingBox3D.create(P3(1.95, yf - 0.15 * side, off), V3(1, 0, 0), V3(0, 1, 0), 2.6, 0.35, 0.3))
            rotX(sp, 2 * math.pi * k / 6); TB.booleanOperation(w, sp, UNION)
    ring = cyl(P3(0, yf, 0), P3(0, yf + 0.35 * side, 0), R_RIM + 0.15); TB.booleanOperation(ring, cyl(P3(0, yf - 1, 0), P3(0, yf + 1, 0), R_RIM - 0.35), CUT)
    for k in range(12):
        bolt = cyl(P3(R_RIM - 0.1, yf + 0.3 * side, 0), P3(R_RIM - 0.1, yf + 0.5 * side, 0), 0.09); rotX(bolt, 2 * math.pi * k / 12); TB.booleanOperation(ring, bolt, UNION)
    nut = cyl(P3(0, yf, 0), P3(0, yf + 0.6 * side, 0), 0.45); TB.booleanOperation(w, nut, UNION)
    return w, ring

# ---------- body shell from the Traxxas side + front spec photos ----------
def body_temp():
    sx, sz, x0, g = 0.070, 0.0605, 755, 497   # px -> cm (side photo)
    side = [(428,385),(418,340),(425,305),(445,285),(500,265),(570,255),(640,245),(655,238),(700,190),(720,182),(835,178),(850,184),(860,190),(912,190),(1000,205),(1090,232),(1110,240),(1150,295),(1155,330),(1152,370),(1120,392),(1084,398)]
    pts = [(-(x - x0) * sx, (g - y) * sz) for x, y in side]
    def arch(cxp, x_from, x_to):
        cx, cz, r = -(cxp - x0) * sx, (g - 430) * sz, 100 * sx
        a0 = math.atan2(((g - 398) * sz) - cz, (-(x_from - x0) * sx) - cx); a1 = math.atan2(((g - 398) * sz) - cz, (-(x_to - x0) * sx) - cx)
        if a1 < a0: a1 += 2 * math.pi
        return [(cx + r * math.cos(a0 + (a1 - a0) * i / 12), cz + r * math.sin(a0 + (a1 - a0) * i / 12)) for i in range(13)]
    pts += arch(989, 1084, 894)[1:] + [(-(880 - x0) * sx, (g - 420) * sz), (-(640 - x0) * sx, (g - 420) * sz)] + arch(521, 616, 426)[1:]
    fx, fz, fg = 0.0673, 0.0609, 497
    half = [(100,180),(112,195),(120,250),(150,262),(195,275),(205,300),(200,345),(185,395),(165,430),(140,450)]
    fr = [(h * fx, (fg - y) * fz) for h, y in half]
    front = fr + [(-a, b) for a, b in reversed(fr)]
    return pts, front

def poly_sketch(comp, plane, pts):
    sk = comp.sketches.add(plane); Ls = sk.sketchCurves.sketchLines
    for i in range(len(pts)):
        a = pts[i]; b = pts[(i + 1) % len(pts)]
        Ls.addByTwoPoints(sk.modelToSketchSpace(P3(*a)), sk.modelToSketchSpace(P3(*b)))
    return sk

def set_color(body, rgb, name):
    des = adsk.fusion.Design.cast(app.activeProduct)
    ap = des.appearances.itemByName(name)
    if not ap:
        lib = app.materialLibraries.itemByName('Fusion Appearance Library')
        base = None
        for nm in ('Plastic - Glossy (Black)', 'Plastic - Matte (Black)', 'Paint - Enamel Glossy (Black)'):
            try:
                base = lib.appearances.itemByName(nm)
                if base: break
            except: pass
        ap = des.appearances.addByCopy(base, name)
        for i in range(ap.appearanceProperties.count):
            pr = ap.appearanceProperties.item(i)
            if isinstance(pr, adsk.core.ColorProperty) and pr.value is not None:
                try: pr.value = adsk.core.Color.create(rgb[0], rgb[1], rgb[2], 255)
                except: pass
    body.appearance = ap

def add_temp(comp, tb, name, rgb, apname):
    b = comp.bRepBodies.add(tb, BF[0]); b.name = name; set_color(b, rgb, apname); return b

BF = [None]
def walk(o, f):
    f(o)
    for i in range(o.childOccurrences.count): walk(o.childOccurrences.item(i), f)

def realistic_parts(root, with_body):
    M = adsk.core.Matrix3D.create()
    comp = root.occurrences.addNewComponent(M).component; comp.name = 'Slash 68386-4 realistic wheels, tyres, bumper' + (' and body' if with_body else '')
    XF, YT, ZC = 16.19, 12.75, 5.55
    bf = comp.features.baseFeatures.add(); bf.startEdit(); BF[0] = bf
    tyre = make_tyre(); wl, rg = make_wheel(1); wr, rg2 = make_wheel(-1)
    for nm, x, y in (('FL', XF, YT), ('FR', XF, -YT), ('RL', -XF, YT), ('RR', -XF, -YT)):
        m = adsk.core.Matrix3D.create(); m.translation = V3(x, y, ZC)
        for src, label, rgb, apn in ((tyre, 'tyre', (25, 25, 25), 'RR27 tyre rubber'), (wl if y > 0 else wr, 'wheel', (40, 40, 45), 'RR27 wheel black'), (rg if y > 0 else rg2, 'beadlock ring', (150, 150, 155), 'RR27 satin chrome')):
            t = TB.copy(src); TB.transform(t, m); add_temp(comp, t, nm + ' ' + label, rgb, apn)
    # front bumper tube + skid plate (from front/side spec photos)
    pts = [(26.2, 9.5, 7.6), (26.2, -9.5, 7.6)]
    tubes = [((26.2, 9.5, 7.6), (26.2, -9.5, 7.6)), ((26.2, 9.5, 7.6), (24.0, 10.5, 6.2)), ((26.2, -9.5, 7.6), (24.0, -10.5, 6.2)),
             ((26.2, 9.5, 7.6), (25.8, 8.0, 5.2)), ((26.2, -9.5, 7.6), (25.8, -8.0, 5.2)), ((24.0, 10.5, 6.2), (21.5, 10.5, 6.0)), ((24.0, -10.5, 6.2), (21.5, -10.5, 6.0))]
    bt = None
    for a, b in tubes:
        c = cyl(P3(*a), P3(*b), 0.42)
        if bt is None: bt = c
        else: TB.booleanOperation(bt, c, UNION)
        for p in (a, b): TB.booleanOperation(bt, TB.createSphere(P3(*p), 0.42), UNION)
    add_temp(comp, bt, 'Front bumper tube', (30, 30, 30), 'RR27 bumper black')
    sk = TB.createBox(adsk.core.OrientedBoundingBox3D.create(P3(25.4, 0, 3.9), V3(0.42, 0, 0.91), V3(0, 1, 0), 0.4, 17.0, 3.6))
    for k in range(5):
        TB.booleanOperation(sk, cyl(P3(24.8, -6 + 3 * k, 3.6), P3(26.2, -6 + 3 * k, 4.2), 0.55), CUT)
    add_temp(comp, sk, 'Front skid plate', (35, 35, 35), 'RR27 bumper black')
    bf.finishEdit()
    if with_body:
        side, front = body_temp()
        s1 = poly_sketch(comp, comp.xZConstructionPlane, [(x, 0, z) for x, z in side])
        prof = max((s1.profiles.item(i) for i in range(s1.profiles.count)), key=lambda p: p.areaProperties().area)
        ei = comp.features.extrudeFeatures.createInput(prof, adsk.fusion.FeatureOperations.NewBodyFeatureOperation)
        ei.setSymmetricExtent(adsk.core.ValueInput.createByReal(15.0), True); bA = comp.features.extrudeFeatures.add(ei).bodies.item(0)
        s2 = poly_sketch(comp, comp.yZConstructionPlane, [(0, y, z) for y, z in front])
        prof2 = max((s2.profiles.item(i) for i in range(s2.profiles.count)), key=lambda p: p.areaProperties().area)
        ei2 = comp.features.extrudeFeatures.createInput(prof2, adsk.fusion.FeatureOperations.NewBodyFeatureOperation)
        ei2.setSymmetricExtent(adsk.core.ValueInput.createByReal(30.0), True); bB = comp.features.extrudeFeatures.add(ei2).bodies.item(0)
        tools = adsk.core.ObjectCollection.create(); tools.add(bB)
        ci = comp.features.combineFeatures.createInput(bA, tools); ci.operation = adsk.fusion.FeatureOperations.IntersectFeatureOperation
        comp.features.combineFeatures.add(ci)
        body = comp.bRepBodies.item(comp.bRepBodies.count - 1); body.name = 'Body shell 68386-4 (from spec photos)'
        try:
            low = min((body.faces.item(i) for i in range(body.faces.count)), key=lambda f: f.boundingBox.minPoint.z + f.boundingBox.maxPoint.z)
            fc = adsk.core.ObjectCollection.create(); fc.add(low)
            si = comp.features.shellFeatures.createInput(fc, False); si.insideThickness = adsk.core.ValueInput.createByReal(0.15)
            comp.features.shellFeatures.add(si); L('body shelled')
        except Exception as e: L('shell failed', e)
        body = [comp.bRepBodies.item(i) for i in range(comp.bRepBodies.count) if comp.bRepBodies.item(i).name.startswith('Body shell')][0]
        set_color(body, (200, 25, 30), 'RR27 body red')
        for s in (s1, s2): s.isVisible = False
    return comp

def hide(occ, names):
    def f(o):
        if any(o.name.startswith(n) for n in names): o.isLightBulbOn = False; L('hidden', o.name)
    walk(occ, f)

def snap(nm):
    v = app.activeViewport
    for tag, ori in (('iso', adsk.core.ViewOrientations.IsoTopRightViewOrientation), ('side', adsk.core.ViewOrientations.FrontViewOrientation), ('front', adsk.core.ViewOrientations.RightViewOrientation)):
        cam = v.camera; cam.viewOrientation = ori; cam.isFitView = True; v.camera = cam; v.refresh(); adsk.doEvents()
        v.saveAsImageFile(OUT + nm + '_' + tag + '.png', 1800, 1100)

try:
    hub = app.data.activeHub
    src = [p for p in hub.dataProjects if p.name == 'roboraccer'][0]
    proj = [p for p in hub.dataProjects if p.name == 'RR27 Full Car (Slash 68386-4)'][0]
    def files_of(p): return {p.rootFolder.dataFiles.item(i).name: p.rootFolder.dataFiles.item(i) for i in range(p.rootFolder.dataFiles.count)}
    fs, fp = files_of(src), files_of(proj)
    # 1) stock look
    doc = app.documents.add(adsk.core.DocumentTypes.FusionDesignDocumentType)
    des = adsk.fusion.Design.cast(app.activeProduct); des.designType = adsk.fusion.DesignTypes.ParametricDesignType
    root = des.rootComponent
    sl = root.occurrences.addByInsert(fs['RR27 Traxxas Slash 4x4 VXL detailed chassis'], adsk.core.Matrix3D.create(), False)
    hide(sl, ['Slash chassis', 'Slash wheels', 'Slash stock electronics'])
    T = adsk.core.Matrix3D.create(); T.setWithArray([-1, 0, 0, 14.6, 0, -1, 0, 0, 0, 0, 1, 2.2, 0, 0, 0, 1])
    root.occurrences.addByInsert(fs['RR27 aluminium tub v3 - flat drop-in plate for Slash 4x4 (6822)'], T, False)
    realistic_parts(root, True)
    des.activateRootComponent(); snap('RR27_slash_realistic_stock')
    doc.saveAs('RR27 Slash 68386-4 - realistic stock look (body on)', proj.rootFolder, 'Traxxas Slash 4x4 VXL look from the 68386-4 spec photos, on aluminium tub v3', '')
    L('saved stock look')
    # 2) race car rev F
    doc2 = app.documents.add(adsk.core.DocumentTypes.FusionDesignDocumentType)
    des2 = adsk.fusion.Design.cast(app.activeProduct); des2.designType = adsk.fusion.DesignTypes.ParametricDesignType
    root2 = des2.rootComponent
    ce = root2.occurrences.addByInsert(fp['RR27 full car rev E - Slash 68386-4 on aluminium tub v3'], adsk.core.Matrix3D.create(), False)
    hide(ce, ['Slash wheels'])
    realistic_parts(root2, False)
    des2.activateRootComponent(); snap('RR27_fullcar_revF')
    doc2.saveAs('RR27 full car rev F - race car on realistic Slash 68386-4', proj.rootFolder, 'rev E + realistic tyres, wheels, bumper', '')
    L('saved rev F')
except:
    L(traceback.format_exc())
open(OUT + 'realistic_log.txt', 'w').write('\n'.join(log))
print('realistic:', log[-1][:300])
