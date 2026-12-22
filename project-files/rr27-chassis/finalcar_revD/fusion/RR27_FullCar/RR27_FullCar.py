# RR27 full race car rev B (lead's camera-only architecture): Fusion builder + manufacturing export.
# Install: Fusion > Utilities > Scripts and Add-Ins > Scripts "+" > pick this RR27_Chassis folder > Run.
# It reads rr27_data.json from this folder, makes a NEW design, builds every part we make (CPxx) as its own
# component in car coordinates, optionally the bought Slash reference parts around it, then exports
# STEP per part, DXF per flat plate, and saves the design to the Fusion project named below.
# Car frame (mm): origin on the ground at mid-wheelbase, x forward, y left, z up.
import adsk.core, adsk.fusion, json, math, os, time, traceback

# ------------------------------------------------------------------ settings (edit if you want)
PROJECT = 'roboraccer'                       # Fusion project to save into (created if missing; None = don't save)
DOCNAME = 'RR27 final car rev D - real maker models'
BUILD_REFERENCE = True                       # also build the bought Slash parts around our parts (slower, ~230 parts)
EXPORT_DIR = os.path.join(os.path.expanduser('~'), 'RR27_finalcar_revD_export')
BUILD_ELECTRONICS = True                     # cameras, Jetson, STM32, IMU, VESC, power, e-stop, foam (+ reserved LiDAR / rear cameras, see-through)
# ------------------------------------------------------------------

HERE = os.path.dirname(os.path.abspath(__file__))
handlers = []


def run(context):
    app = adsk.core.Application.get(); ui = app.userInterface
    try:
        msg = build(app)
        ui.messageBox(msg, 'RR27 full car rev B')
    except Exception:
        ui.messageBox('Failed:\n' + traceback.format_exc(), 'RR27 full car rev B')


def build(app):
    D = json.load(open(os.path.join(HERE, 'rr27_fullcar_data.json')))
    os.makedirs(EXPORT_DIR, exist_ok=True)
    LOGF = os.path.join(EXPORT_DIR, 'build_log.txt')
    open(LOGF, 'w').close()

    def log(m):
        with open(LOGF, 'a') as f: f.write(time.strftime('%H:%M:%S ') + m + '\n')

    doc = app.documents.add(adsk.core.DocumentTypes.FusionDesignDocumentType)
    des = adsk.fusion.Design.cast(app.activeProduct)
    des.designType = adsk.fusion.DesignTypes.DirectDesignType
    root = des.rootComponent; VI = adsk.core.ValueInput; P3 = adsk.core.Point3D
    tb = adsk.fusion.TemporaryBRepManager.get(); FO = adsk.fusion.FeatureOperations
    try: ZUP = app.preferences.generalPreferences.defaultModelingOrientation == adsk.core.DefaultModelingOrientations.ZUpModelingOrientation
    except Exception: ZUP = True
    t0 = time.time(); errs = []

    # ---------------- appearances
    lib = None
    for i in range(app.materialLibraries.count):
        L = app.materialLibraries.item(i)
        if 'Appearance' in L.name: lib = L; break
    cache = {}

    def appear(rgb):
        key = 'RR %02x%02x%02x' % tuple(int(c * 255) for c in rgb)
        if key in cache: return cache[key]
        a = des.appearances.itemByName(key)
        if not a and lib:
            names = [lib.appearances.item(i).name for i in range(lib.appearances.count)]
            base = None
            for n in ('Plastic - Matte (Black)', 'Plastic - Matte (White)', 'Plastic - Glossy (Black)', 'Paint - Enamel Glossy (Black)', 'Powder Coat (Black)'):
                if n in names: base = lib.appearances.itemByName(n); break
            if base is None:
                for n in names:
                    l = n.lower()
                    if ('plastic' in l or 'paint' in l or 'powder' in l) and not any(w in l for w in ('glass', 'transl', 'clear', 'transp', 'tint', 'frost')):
                        base = lib.appearances.itemByName(n); break
            if base is None: base = lib.appearances.item(0)
            a = des.appearances.addByCopy(base, key)
            for pr in a.appearanceProperties:      # only the base colour: setting every colour property made parts see-through
                idn = (pr.id + ' ' + pr.name).lower()
                if pr.objectType == adsk.core.ColorProperty.classType() and ('albedo' in idn or idn.strip().endswith('color')) and 'transp' not in idn and 'lumin' not in idn:
                    try: pr.value = adsk.core.Color.create(int(rgb[0] * 255), int(rgb[1] * 255), int(rgb[2] * 255), 255)
                    except Exception: pass
        cache[key] = a; return a

    # ---------------- matrices (rotations re-orthonormalised: rounded matrices silently fail in Fusion)
    def ortho(R):
        a = R[0][:]; b = R[1][:]
        n = math.sqrt(sum(x * x for x in a)) or 1; a = [x / n for x in a]
        d = sum(x * y for x, y in zip(a, b)); b = [y - d * x for x, y in zip(a, b)]
        n = math.sqrt(sum(x * x for x in b)) or 1; b = [x / n for x in b]
        c = [a[1] * b[2] - a[2] * b[1], a[2] * b[0] - a[0] * b[2], a[0] * b[1] - a[1] * b[0]]
        if sum(x * y for x, y in zip(c, R[2])) < 0: c = [-x for x in c]
        return [a, b, c]

    def mat(R, t):
        R = ortho(R); m = adsk.core.Matrix3D.create()
        m.setWithArray([R[0][0], R[0][1], R[0][2], t[0] / 10.0, R[1][0], R[1][1], R[1][2], t[1] / 10.0,
                        R[2][0], R[2][1], R[2][2], t[2] / 10.0, 0, 0, 0, 1])
        return m

    # ---------------- part ops (same DSL as the container checker)
    def to3(pl, u, v):
        if pl == 'XY': return (u, v, 0.0)
        if pl == 'XZ': return (u, 0.0, v)
        return (0.0, u, v)
    AXV = {'XY': (0, 0, 1), 'XZ': (0, 1, 0), 'YZ': (1, 0, 0)}

    def area(loop):
        if loop[0] == 'c': return math.pi * loop[3] ** 2
        s = 0.0
        for i in range(len(loop)):
            x1, y1 = loop[i - 1]; x2, y2 = loop[i]; s += x1 * y2 - x2 * y1
        return abs(s) / 2.0

    def draw_loop(sk, pl, loop):
        if loop[0] == 'c':
            c = to3(pl, loop[1], loop[2])
            sk.sketchCurves.sketchCircles.addByCenterRadius(sk.modelToSketchSpace(P3.create(c[0] / 10, c[1] / 10, c[2] / 10)), loop[3] / 10.0)
            return
        pts = [sk.modelToSketchSpace(P3.create(*[q / 10.0 for q in to3(pl, u, v)])) for u, v in loop]
        L = sk.sketchCurves.sketchLines
        first = L.addByTwoPoints(pts[0], pts[1]); prev = first
        for p in pts[2:]: prev = L.addByTwoPoints(prev.endSketchPoint, p)
        L.addByTwoPoints(prev.endSketchPoint, first.startSketchPoint)

    def pick(sk, targets):
        col = adsk.core.ObjectCollection.create()
        for i in range(sk.profiles.count):
            pr = sk.profiles.item(i); a = pr.areaProperties(adsk.fusion.CalculationAccuracy.LowCalculationAccuracy).area * 100.0
            for t in targets:
                if abs(a - t) <= 0.006 * t + 0.05: col.add(pr); break
        return col

    def plane(c, pl):
        return {'XY': c.xYConstructionPlane, 'XZ': c.xZConstructionPlane, 'YZ': c.yZConstructionPlane}[pl]

    def add_temp(c, tbody, op):
        main = c.bRepBodies.item(0) if c.bRepBodies.count else None
        b = c.bRepBodies.add(tbody)
        if main is None or op == 'new': return
        tools = adsk.core.ObjectCollection.create(); tools.add(b)
        ci = c.features.combineFeatures.createInput(main, tools)
        ci.operation = FO.CutFeatureOperation if op == 'cut' else FO.JoinFeatureOperation
        c.features.combineFeatures.add(ci)

    def run_op(c, o):
        """returns the sketch for ext ops (kept for DXF export)."""
        op = o['op'] if c.bRepBodies.count > 0 else 'new'
        fop = {'new': FO.NewBodyFeatureOperation, 'join': FO.JoinFeatureOperation, 'cut': FO.CutFeatureOperation}[op]
        t = o['t']
        if t == 'ext':
            if not o['regions']: return None
            sk = c.sketches.add(plane(c, o['pl'])); sk.isComputeDeferred = True
            targets = []
            for outer, holes in o['regions']:
                draw_loop(sk, o['pl'], outer)
                for h in holes: draw_loop(sk, o['pl'], h)
                targets.append(area(outer) - sum(area(h) for h in holes))
            sk.isComputeDeferred = False
            profs = pick(sk, targets)
            if profs.count == 0: raise Exception('no profile')
            xd = sk.xDirection; yd = sk.yDirection; n = xd.crossProduct(yd)
            ax = AXV[o['pl']]; sgn = n.x * ax[0] + n.y * ax[1] + n.z * ax[2]
            ei = c.features.extrudeFeatures.createInput(profs, fop)
            if abs(o['o']) > 1e-6:
                ei.startExtent = adsk.fusion.OffsetStartDefinition.create(VI.createByReal(o['o'] / 10.0 * (1 if sgn > 0 else -1)))
            ei.setOneSideExtent(adsk.fusion.DistanceExtentDefinition.create(VI.createByReal(o['h'] / 10.0)),
                                adsk.fusion.ExtentDirections.PositiveExtentDirection if sgn > 0 else adsk.fusion.ExtentDirections.NegativeExtentDirection)
            c.features.extrudeFeatures.add(ei)
            sk.isVisible = False
            return sk
        if t == 'rev':
            sk = c.sketches.add(c.xZConstructionPlane); sk.isComputeDeferred = True
            loop = [[r, z] for r, z in o['prof']]
            pts = [sk.modelToSketchSpace(P3.create(r / 10.0, 0, z / 10.0)) for r, z in loop]
            L = sk.sketchCurves.sketchLines
            first = L.addByTwoPoints(pts[0], pts[1]); prev = first
            for p in pts[2:]: prev = L.addByTwoPoints(prev.endSketchPoint, p)
            L.addByTwoPoints(prev.endSketchPoint, first.startSketchPoint)
            sk.isComputeDeferred = False
            profs = pick(sk, [area(loop)])
            if profs.count == 0: raise Exception('no rev profile')
            ri = c.features.revolveFeatures.createInput(profs.item(0), c.zConstructionAxis, fop)
            ri.setAngleExtent(False, VI.createByString('360 deg'))
            c.features.revolveFeatures.add(ri)
            sk.isVisible = False
        elif t == 'cyl':
            p, q = o['p'], o['q']
            add_temp(c, tb.createCylinderOrCone(P3.create(p[0] / 10, p[1] / 10, p[2] / 10), o['r'] / 10.0,
                                                P3.create(q[0] / 10, q[1] / 10, q[2] / 10), o['r2'] / 10.0), op)
        elif t == 'box':
            cc, s = o['c'], o['s']
            obb = adsk.core.OrientedBoundingBox3D.create(P3.create(cc[0] / 10, cc[1] / 10, cc[2] / 10), adsk.core.Vector3D.create(1, 0, 0),
                                                         adsk.core.Vector3D.create(0, 1, 0), s[0] / 10.0, s[1] / 10.0, s[2] / 10.0)
            add_temp(c, tb.createBox(obb), op)
        elif t == 'pipe':     # springs etc: union of cylinders + spheres (spline sweeps crashed Fusion)
            pts = o['pts']; r = o['r'] / 10.0; acc = None
            for i in range(len(pts) - 1):
                a, b = pts[i], pts[i + 1]
                pa = P3.create(a[0] / 10, a[1] / 10, a[2] / 10); pb = P3.create(b[0] / 10, b[1] / 10, b[2] / 10)
                if pa.distanceTo(pb) < 1e-4: continue
                for tbx in (tb.createCylinderOrCone(pa, r, pb, r), tb.createSphere(pb, r)):
                    if acc is None: acc = tbx
                    else: tb.booleanOperation(acc, tbx, adsk.fusion.BooleanTypes.UnionBooleanType)
            if acc is not None: add_temp(c, acc, op)
        return None

    def make_part(parent, p, R, t):
        """new component placed at (R, t) from the start (no transform edits on nested occurrences)."""
        occ = parent.occurrences.addNewComponent(mat(R, t)); c = occ.component
        c.name = ('%s  [%s]' % (p['name'], p['pn']))[:120]
        sketches = []
        for j, o in enumerate(p['ops']):
            try:
                sk = run_op(c, o)
                if sk is not None: sketches.append(sk)
            except Exception as e: errs.append('%s op%d %s: %s' % (p['key'], j, o['t'], str(e)[:80]))
            adsk.doEvents()
        try:
            a = appear(p['color'])
            for i in range(c.bRepBodies.count): c.bRepBodies.item(i).appearance = a
        except Exception: pass
        c.attributes.add('RR', 'key', p['key'])
        return c, sketches

    # ---------------- structure
    I3 = [[1, 0, 0], [0, 1, 0], [0, 0, 1]]
    R0 = I3 if ZUP else [[1, 0, 0], [0, 0, 1], [0, -1, 0]]
    topo = root.occurrences.addNewComponent(mat(R0, (0, 0, 0))); top = topo.component; top.name = 'RR27 final car rev D (car frame)'
    mine_g = top.occurrences.addNewComponent(adsk.core.Matrix3D.create()).component; mine_g.name = 'WE MAKE - RR27 chassis parts'
    mine = {}
    for p in D['mine']:
        log('START ' + p['key'])
        c, sks = make_part(mine_g, p, I3, (0, 0, 0))
        try:
            c.description = '%s | %s | qty %s | %s' % (p['mfg']['material'], p['mfg']['process'], p['mfg']['qty'], p['mfg']['finish'])
        except Exception: pass
        mine[p['key']] = (c, sks); log('OK ' + p['key'])

    n_ref = 0
    if BUILD_REFERENCE:
        ref_g = top.occurrences.addNewComponent(adsk.core.Matrix3D.create()).component; ref_g.name = 'BOUGHT - Traxxas Slash parts (reference)'
        groups = {}; defs = {}; first = {}; parts = {p['key']: p for p in D['ref_parts']}
        def rel(R, t, R1, t1):
            Rr = [[sum(R[i][k] * R1[j][k] for k in range(3)) for j in range(3)] for i in range(3)]       # R * R1^T
            tr = [t[i] - sum(Rr[i][k] * t1[k] for k in range(3)) for i in range(3)]
            m = adsk.core.Matrix3D.create()
            m.setWithArray([Rr[0][0], Rr[0][1], Rr[0][2], tr[0] / 10.0, Rr[1][0], Rr[1][1], Rr[1][2], tr[1] / 10.0,
                            Rr[2][0], Rr[2][1], Rr[2][2], tr[2] / 10.0, 0, 0, 0, 1])
            return m
        for key, R, t, g in D['ref_inst']:
            try:
                if g not in groups:
                    groups[g] = ref_g.occurrences.addNewComponent(adsk.core.Matrix3D.create()).component; groups[g].name = g
                if key not in defs:
                    defs[key], _ = make_part(groups[g], parts[key], R, t); first[key] = (ortho(R), t)
                    for i in range(defs[key].sketches.count): defs[key].sketches.item(i).isVisible = False
                else:
                    # Fusion composes the new transform with the first occurrence's one, so pass T * T_first^-1
                    groups[g].occurrences.addExistingComponent(defs[key], rel(ortho(R), t, *first[key]))
                n_ref += 1
                if n_ref % 10 == 0: adsk.doEvents()
            except Exception as e:
                errs.append('%s ref: %s' % (key, str(e)[:80]))

    n_el = 0
    if BUILD_ELECTRONICS and D.get('elec'):
        el_g = top.occurrences.addNewComponent(adsk.core.Matrix3D.create()).component; el_g.name = 'BOUGHT - electronics, sensors, hardware, wiring (+ OPTIONAL hidden)'
        egroups = {}; hidden = []
        for e in D['elec']:
            g = e['group']
            try:
                if g not in egroups:
                    go = el_g.occurrences.addNewComponent(adsk.core.Matrix3D.create()); egroups[g] = go.component; egroups[g].name = g
                    if e['reserved']: hidden.append(go)
                c, _ = make_part(egroups[g], e['part'], I3, (0, 0, 0))
                for i in range(c.sketches.count): c.sketches.item(i).isVisible = False
                n_el += 1; adsk.doEvents()
            except Exception as ex:
                errs.append('%s elec: %s' % (e['part']['key'], str(ex)[:80]))

        # makers' real models: STEP files in models/ next to this script, placed in car coordinates
        n_stp = 0
        im = app.importManager
        for m in D.get('step_models', []):
            try:
                g = m['group']
                if g not in egroups:
                    go = el_g.occurrences.addNewComponent(adsk.core.Matrix3D.create()); egroups[g] = go.component; egroups[g].name = g
                occ = egroups[g].occurrences.addNewComponent(mat(m['R'], m['t'])); c = occ.component
                c.name = ('%s  [%s]' % (m['name'], m['pn']))[:120]
                opts = im.createSTEPImportOptions(os.path.join(HERE, 'models', m['file']))
                try: opts.isViewFit = False
                except Exception: pass
                im.importToTarget(opts, c)
                n_stp += 1; n_el += 1; adsk.doEvents()
                log('STEP %s ok' % m['key'])
            except Exception as ex:
                errs.append('%s STEP: %s' % (m['key'], str(ex)[:100]))

        for go in hidden:
            try: go.isLightBulbOn = False          # optional LiDAR + rear cameras: switch on in the browser to see them
            except Exception as ex: errs.append('hide: %s' % str(ex)[:60])

    # ---------------- exports
    em = des.exportManager
    sdir = os.path.join(EXPORT_DIR, 'step'); ddir = os.path.join(EXPORT_DIR, 'dxf'); os.makedirs(sdir, exist_ok=True); os.makedirs(ddir, exist_ok=True)
    n_step = n_dxf = 0
    for p in D['mine']:
        c, sks = mine[p['key']]
        try:
            em.execute(em.createSTEPExportOptions(os.path.join(sdir, p['key'] + '.step'), c)); n_step += 1
        except Exception as e: errs.append('STEP %s: %s' % (p['key'], str(e)[:80]))
        if p['key'] in D['flat'] and sks:
            try:
                sks[0].saveAsDXF(os.path.join(ddir, p['key'] + '.dxf')); n_dxf += 1
            except Exception as e: errs.append('DXF %s: %s' % (p['key'], str(e)[:80]))
    try:
        em.execute(em.createSTEPExportOptions(os.path.join(sdir, 'RR27_full_assembly.step'), root))
    except Exception as e: errs.append('STEP assembly: %s' % str(e)[:80])

    try: des.activateRootComponent()      # an active sub-component makes everything else look see-through
    except Exception: pass
    # ---------------- save
    saved = 'not saved'
    if PROJECT:
        try:
            proj = None
            for i in range(app.data.dataProjects.count):
                if app.data.dataProjects.item(i).name == PROJECT: proj = app.data.dataProjects.item(i)
            if proj is None: proj = app.data.dataProjects.add(PROJECT)
            doc.saveAs(DOCNAME, proj.rootFolder, 'RR27 final car rev D (maker STEP models) built by RR27_FullCar.py', '')
            saved = 'saved to %s / %s' % (PROJECT, DOCNAME)
        except Exception as e: errs.append('save: %s' % str(e)[:80])

    try: app.activeViewport.viewOrientation = adsk.core.ViewOrientations.IsoTopRightViewOrientation
    except Exception: pass
    app.activeViewport.fit()
    env = ''
    bb = root.boundingBox
    if bb:
        Lx = (bb.maxPoint.x - bb.minPoint.x) * 10
        Wy = ((bb.maxPoint.y - bb.minPoint.y) if ZUP else (bb.maxPoint.z - bb.minPoint.z)) * 10
        Hz = ((bb.maxPoint.z - bb.minPoint.z) if ZUP else (bb.maxPoint.y - bb.minPoint.y)) * 10
        env = 'Envelope L %.0f  W %.0f  H %.0f mm (rules: L 511-625, W 266-326, H <= 400)' % (Lx, Wy, Hz)
    res = ('%d parts we make, %d reference parts, %d electronics/reserved, %.0f s\n%s\nExported %d STEP + %d DXF to\n%s\n%s\n%s'
           % (len(mine), n_ref, n_el, time.time() - t0, env, n_step, n_dxf, EXPORT_DIR, saved,
              ('Errors (%d):\n' % len(errs) + '\n'.join(errs[:15])) if errs else 'No errors.'))
    log(res)
    return res
