# RR27-S: our ICRA 2027 car built the way previous RoboRacer teams build theirs.
# Base = bought Traxxas Slash 4x4 rolling chassis (official RoboRacer build; ForzaETH, TUM and the organisers' own
# 3D-race car use it, and the 2026 size rule 568 x 296 mm +-10% is the Slash's own size). On top: one deck on 4 x 45 mm
# standoffs (official build layout, our own deck + printed mounts), adapted to the 3D race: ZED X Mini instead of LiDAR,
# 4 x HC-SR04, soft front foam bumper, 12 x 12 cm signature box with the VESC inside, e-stop.
# Same two uses as rr27_chassis.py: run in Fusion (new design each run) or import in Python for drawings/checks.
# Car frame (mm): origin on the ground at mid-wheelbase, x forward, y left, z up. Values marked VERIFY: measure the real car.
import math
TITLE = 'RR27-S: Slash 4x4 + our deck (previous-teams layout, 3D race), 9 Dec 2026'
TAG = 'RR27S'

P = dict(wb=324.0, track=251.0, tyre_d=110.0, tyre_w=45.0,  # Slash 4x4 spec: WB 324, width 296 (VERIFY tyre size)
         standoff_seat_z=30.0,   # VERIFY top of nerf-bar screw bosses above ground
         standoff_len=45.0,      # official build: M3 x 45 F-F standoffs
         plate_z=75.0, plate_t=5.0,   # deck underside / thickness (5 mm acrylic, or 3 mm CF/G10)
         deck_z=75.0, deck_t=5.0, tower_t=4.0, arm_t=8.0)
AX = P['wb'] / 2.0; WY = P['track'] / 2.0; R = P['tyre_d'] / 2.0
DZ = P['plate_z'] + P['plate_t']   # deck top = 80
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


# --- deck (P01): official-build style 340 x 160 plate, slots at the 4 chassis standoffs ---
DECK_OUT = [(170, 70), (150, 80), (-150, 80), (-170, 70), (-170, -70), (-150, -80), (150, -80), (170, -70)]
STANDOFFS = [(-90, 40), (-90, -40), (100, 40), (100, -40)]   # VERIFY (old package values)
DECK_SLOTS = [stadium(x - 10, x + 10, y - 1.7, y + 1.7) for x, y in STANDOFFS] + \
             [stadium(-40, -10, -30, 30), stadium(85, 105, -12, 12)]          # cable pass-throughs
DECK_HOLES = ([('C', (x, y), 1.7) for x in (21, 79) for y in (-43, 43)]       # Jetson carrier (VERIFY 58 x 86)
              + [('C', (x, y), 1.7) for x in (122, 158) for y in (-22, 22)]  # camera mast
              + [('C', (x, y), 1.7) for x in (-160, -48) for y in (-56, 56)] # signature box posts
              + [('C', (x, sy * 70), 1.7) for x in (-12, 12) for sy in (1, -1)])   # side sonar brackets

PARTS = []
def add(pid, name, kind, src, color, **kw): PARTS.append(dict(pid=pid, name=name, kind=kind, src=src, color=color, **kw))
C_CF = (0.12, 0.12, 0.13); C_PRINT = (0.10, 0.45, 0.85); C_BUY = (0.80, 0.80, 0.82); C_TRX = (0.55, 0.55, 0.6)
C_TYRE = (0.10, 0.10, 0.11); C_FOAM = (0.98, 0.50, 0.08); C_ELEC = (0.10, 0.55, 0.25); C_RED = (0.85, 0.06, 0.06); C_BOX = (1.0, 0.85, 0.0)

# ---- bought: Traxxas Slash 4x4 rolling chassis (simplified envelopes for clearance only, VERIFY on the real car) ----
add('T01', 'Slash 4x4 chassis tub (REF)', 'box', 'BUY', C_TRX, b=(-185, 185, -62, 62, 35, 70))
for s, E in ((1, 'F'), (-1, 'R')):
    ax = s * AX
    add('T02' + E, 'Slash gearbox/bulkhead ' + E + ' (REF)', 'box', 'BUY', C_TRX, b=(min(ax - s * 30, ax + s * 40), max(ax - s * 30, ax + s * 40), -40, 40, 28, 70))
    add('T03' + E, 'Slash shock tower ' + E + ' (REF)', 'box', 'BUY', C_TRX, b=(min(ax + s * 22, ax + s * 28), max(ax + s * 22, ax + s * 28), -95, 95, 70, 150))
    for sy, SY in ((1, 'L'), (-1, 'R')):
        add('T04' + E + SY, 'Slash arm ' + E + SY + ' (REF)', 'box', 'BUY', C_TRX, b=(ax - 22, ax + 22, min(sy * 40, sy * 105), max(sy * 40, sy * 105), 25, 37))
        add('T05' + E + SY, 'Slash wheel + SC tyre ' + E + SY, 'tyre', 'BUY', C_TYRE, c=(ax, sy * WY, R), d=P['tyre_d'], w=P['tyre_w'])
        add('T06' + E + SY, 'Slash shock ' + E + SY + ' (REF)', 'cyl', 'BUY', (0.75, 0.1, 0.1), p=(ax + s * 18, sy * 85, 40), q=(ax + s * 18, sy * 70, 145), r=8)
add('P10', 'Rear bumper, printed, raised (stock one sits too low for ramps)', 'box', 'MAKE', C_PRINT, b=(-250, -AX - 40, -70, 70, 50, 75))
add('T08', 'Velineon 3500 motor (stock, rule <= 0.26 N.m: VERIFY)', 'cyl', 'BUY', (0.3, 0.3, 0.35), p=(-20, -30, 50), q=(40, -30, 50), r=18)
add('T09', 'LiPo 3S 5000 (Slash tray)', 'box', 'BUY', (0.15, 0.25, 0.6), b=(-80, 75, 15, 62, 25, 62))
for x, y in STANDOFFS:
    add('B01', 'Standoff M3 x 45 F-F (bought)', 'cyl', 'BUY', C_BUY, p=(x, y, P['standoff_seat_z']), q=(x, y, P['plate_z']), r=3)

# ---- team-made: deck + mounts ----
add('P01', 'Deck (laser-cut 5 mm acrylic / 3 mm CF)', 'plate', 'MAKE', C_CF, out=DECK_OUT, r=10, holes=DECK_HOLES, slots=DECK_SLOTS,
    z0=P['plate_z'], t=P['plate_t'], param_z='plate_z', param_t='plate_t')
add('P02', 'Camera mast (printed PETG)', 'box', 'MAKE', C_PRINT, b=(118, 162, -28, 28, DZ, DZ + 8))
add('P02u', 'Camera mast upright', 'box', 'MAKE', C_PRINT, b=(118, 128, -15, 15, DZ + 8, 175))
add('P02s', 'ZED bracket (10 deg down-tilt; optional 2D LiDAR seat under it)', 'box', 'MAKE', C_PRINT, b=(118, 172, -50, 50, 175, 180))
add('B02', 'ZED X Mini 94 x 32 x 37', 'box', 'BUY', (0.2, 0.2, 0.22), b=(140, 172, -47, 47, 180, 217))
add('P03L', 'Compute bridge leg L', 'box', 'MAKE', C_PRINT, b=(0, 100, 48, 54, DZ, DZ + 45))
add('P03R', 'Compute bridge leg R', 'box', 'MAKE', C_PRINT, b=(0, 100, -54, -48, DZ, DZ + 45))
add('P04', 'Bridge top (antenna / e-stop receiver plate)', 'box', 'MAKE', C_PRINT, b=(0, 100, -54, 54, DZ + 45, DZ + 49))
add('B03', 'Jetson Orin NX/Nano carrier + fan', 'box', 'BUY', C_ELEC, b=(0, 100, -40, 40, DZ + 8, DZ + 41))
add('B04', 'ZED Link capture card / GMSL (VERIFY)', 'box', 'BUY', C_ELEC, b=(20, 80, -40, 40, DZ + 2, DZ + 8))
add('P05', 'STM32 + buck tray', 'box', 'MAKE', C_PRINT, b=(-40, 0, 5, 57, DZ, DZ + 3))
add('B05', 'STM32 board', 'box', 'BUY', (0.1, 0.3, 0.6), b=(-38, -2, 7, 55, DZ + 3, DZ + 18))
add('B06', 'Buck 12 V', 'box', 'BUY', C_ELEC, b=(-40, -5, -57, -17, DZ, DZ + 15))
# signature box with VESC inside (rule 12 x 12 cm at 10-30 cm), from the old package P09-P11
SB = dict(x0=-164.5, x1=-43.5, y=60.5, z0=83.0, z1=305.0, wall=4.0)
add('P06', 'Signature box: printed rings + posts, 4 mm Coroplast panels', 'shell', 'MAKE', C_BOX, b=(SB['x0'], SB['x1'], -SB['y'], SB['y'], SB['z0'], SB['z1']), wall=SB['wall'])
add('B07', 'VESC (inside box, chimney cooling)', 'box', 'BUY', C_ELEC, b=(-140, -70, -21, 21, DZ + 3, DZ + 19))
add('P07', 'VESC tray', 'box', 'MAKE', C_PRINT, b=(-145, -65, -25, 25, DZ, DZ + 3))
add('B08', 'E-stop mushroom 22 mm', 'cyl', 'BUY', C_RED, p=(-104, 0, SB['z1']), q=(-104, 0, SB['z1'] + 25), r=14)
# ultrasonics
for sy, SY in ((1, 'L'), (-1, 'R')):
    add('P08' + SY, 'Side sonar bracket ' + SY, 'box', 'MAKE', C_PRINT, b=(-25, 25, min(sy * 62, sy * 80), max(sy * 62, sy * 80), DZ, DZ + 3))
    add('B09' + SY, 'HC-SR04 side ' + SY, 'box', 'BUY', (0.1, 0.4, 0.8), b=(-22, 23, min(sy * 65, sy * 80), max(sy * 65, sy * 80), DZ + 3, DZ + 23))
    add('B10' + SY, 'HC-SR04 rear ' + SY + ' (on box back panel)', 'box', 'BUY', (0.1, 0.4, 0.8), b=(-180, -165, min(sy * 5, sy * 50), max(sy * 5, sy * 50), 110, 130))
# soft front bumper (rule >= 5 cm), replaces the stock front bumper
add('P09', 'Front bumper carrier (printed, on stock bumper mount)', 'box', 'MAKE', C_PRINT, b=(AX + 40, 245, -40, 40, 60, 80))
add('P09p', 'Front bumper plate', 'box', 'MAKE', C_PRINT, b=(237, 245, -100, 100, 65, 120))
add('B11', 'EVA foam 55 mm', 'box', 'BUY', C_FOAM, b=(245, 300, -100, 100, 65, 120))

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
