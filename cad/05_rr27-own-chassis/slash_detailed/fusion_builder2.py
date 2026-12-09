# Fusion 360 builder for the DSL model (data is injected as DATA = base64(zlib(json))).
# Run: paste the one-liner into Text Commands (Py). Makes a NEW design, direct modelling, one component per part,
# repeated parts as linked occurrences. Car frame: x forward, y left, z up (rotated automatically for Y-up Fusion).
import adsk.core, adsk.fusion, json, zlib, base64, math, traceback, time

def build(DATA):
    D = json.loads(zlib.decompress(base64.b64decode(DATA)).decode())
    app = adsk.core.Application.get(); ui = app.userInterface
    import os
    LOGF = os.path.join(os.path.expanduser('~'), 'rr_slash_build_log.txt')
    def log(m):
        with open(LOGF, 'a') as f: f.write(time.strftime('%H:%M:%S ') + m + '\n'); f.flush(); os.fsync(f.fileno())
    DOCNAME = D['docname']; proj = None
    for i in range(app.data.dataProjects.count):
        pj = app.data.dataProjects.item(i)
        if pj.name == D['project']: proj = pj; break
    doc = None
    for i in range(app.documents.count):
        dd = app.documents.item(i)
        if dd.name.startswith(DOCNAME): doc = dd; doc.activate(); break
    if doc is None and proj is not None:
        fs = proj.rootFolder.dataFiles
        for i in range(fs.count):
            if fs.item(i).name == DOCNAME: doc = app.documents.open(fs.item(i)); break
    fresh = doc is None
    if fresh:
        doc = app.documents.add(adsk.core.DocumentTypes.FusionDesignDocumentType)
    des = adsk.fusion.Design.cast(app.activeProduct)
    if fresh: des.designType = adsk.fusion.DesignTypes.DirectDesignType
    root = des.rootComponent; VI = adsk.core.ValueInput; P3 = adsk.core.Point3D
    tb = adsk.fusion.TemporaryBRepManager.get()
    FO = adsk.fusion.FeatureOperations
    try: ZUP = app.preferences.generalPreferences.defaultModelingOrientation == adsk.core.DefaultModelingOrientations.ZUpModelingOrientation
    except Exception: ZUP = True
    t0 = time.time(); errs = []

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
                    except Exception: pass
        cache[key] = a; return a

    def mat(R, t):
        m = adsk.core.Matrix3D.create()
        m.setWithArray([R[0][0], R[0][1], R[0][2], t[0] / 10.0, R[1][0], R[1][1], R[1][2], t[1] / 10.0,
                        R[2][0], R[2][1], R[2][2], t[2] / 10.0, 0, 0, 0, 1])
        return m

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

    def body_main(c):
        return c.bRepBodies.item(0) if c.bRepBodies.count else None

    def add_temp(c, tbody, op):
        main = body_main(c)
        b = c.bRepBodies.add(tbody)
        if main is None or op == 'new': return
        tools = adsk.core.ObjectCollection.create(); tools.add(b)
        ci = c.features.combineFeatures.createInput(main, tools)
        ci.operation = FO.CutFeatureOperation if op == 'cut' else FO.JoinFeatureOperation
        c.features.combineFeatures.add(ci)

    def run_op(c, o):
        has = c.bRepBodies.count > 0
        op = o['op'] if has else 'new'
        fop = {'new': FO.NewBodyFeatureOperation, 'join': FO.JoinFeatureOperation, 'cut': FO.CutFeatureOperation}[op]
        t = o['t']
        if t == 'ext':
            if not o['regions']: return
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
        elif t == 'rev':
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
            tbody = tb.createCylinderOrCone(P3.create(p[0] / 10, p[1] / 10, p[2] / 10), o['r'] / 10.0, P3.create(q[0] / 10, q[1] / 10, q[2] / 10), o['r2'] / 10.0)
            add_temp(c, tbody, op)
        elif t == 'box':
            cc, s = o['c'], o['s']
            obb = adsk.core.OrientedBoundingBox3D.create(P3.create(cc[0] / 10, cc[1] / 10, cc[2] / 10), adsk.core.Vector3D.create(1, 0, 0),
                                                         adsk.core.Vector3D.create(0, 1, 0), s[0] / 10.0, s[1] / 10.0, s[2] / 10.0)
            add_temp(c, tb.createBox(obb), op)
        elif t == 'pipe':
            pts = o['pts']; r = o['r'] / 10.0; acc = None
            for i in range(len(pts) - 1):
                a, b = pts[i], pts[i + 1]
                pa = P3.create(a[0] / 10, a[1] / 10, a[2] / 10); pb = P3.create(b[0] / 10, b[1] / 10, b[2] / 10)
                if pa.distanceTo(pb) < 1e-4: continue
                for tbx in (tb.createCylinderOrCone(pa, r, pb, r), tb.createSphere(pb, r)):
                    if acc is None: acc = tbx
                    else: tb.booleanOperation(acc, tbx, adsk.fusion.BooleanTypes.UnionBooleanType)
            if acc is not None: add_temp(c, acc, op)

    # top component + groups (resumable)
    R0 = [[1, 0, 0], [0, 1, 0], [0, 0, 1]] if ZUP else [[1, 0, 0], [0, 0, 1], [0, -1, 0]]
    top = None
    for i in range(root.occurrences.count):
        if root.occurrences.item(i).component.name == D['title']: top = root.occurrences.item(i).component
    if top is None:
        topo = root.occurrences.addNewComponent(mat(R0, (0, 0, 0))); top = topo.component; top.name = D['title']
    groups = {}
    for i in range(top.occurrences.count):
        groups[top.occurrences.item(i).component.name] = top.occurrences.item(i).component
    for g in D['groups']:
        if g not in groups:
            o = top.occurrences.addNewComponent(adsk.core.Matrix3D.create()); o.component.name = g; groups[g] = o.component
    defs = {}; parts = {p['key']: p for p in D['parts']}
    for i in range(des.allComponents.count):
        cc = des.allComponents.item(i); at = cc.attributes.itemByName('RR', 'key')
        if at: defs[at.value] = cc
    at = top.attributes.itemByName('RR', 'done'); done = int(at.value) if at else 0
    skip = set(D.get('skip', []))
    # a part that was STARTed in the log but never finished crashed Fusion last time: skip it
    try:
        L0 = [l.split() for l in open(LOGF).read().splitlines()]
        last = [l for l in L0 if len(l) > 2 and l[1] in ('START', 'OK')]
        if last and last[-1][1] == 'START': log('SKIP %s' % last[-1][2]); L0.append(['', 'SKIP', last[-1][2]])
        for l in L0:
            if len(l) > 2 and l[1] == 'SKIP' and l[2] not in skip: skip.add(l[2]); errs.append('skipped %s (it crashed Fusion)' % l[2])
    except Exception: pass
    saved = [not fresh]
    def save(desc):
        try:
            top.attributes.add('RR', 'done', str(n_occ))
            if saved[0]: doc.save(desc)
            elif proj is not None: doc.saveAs(DOCNAME, proj.rootFolder, desc, ''); saved[0] = True
            log('SAVED %d' % n_occ)
        except Exception as e: errs.append('save: %s' % str(e)[:80]); log('SAVEFAIL ' + str(e)[:80])
    log('RUN start done=%d skip=%s fresh=%s' % (done, ','.join(sorted(skip)), fresh))
    n_occ = done; new_parts = 0
    if fresh: save('start')
    for idx, (key, R, t, g) in enumerate(D['inst']):
        if idx < done: continue
        try:
            gc = groups[g]
            if key in skip: n_occ += 1; continue
            if key not in defs:
                p = parts[key]; log('START %s' % key)
                occ = gc.occurrences.addNewComponent(adsk.core.Matrix3D.create()); c = occ.component
                c.name = ('%s  [%s]' % (p['name'], p['pn']))[:120]
                for j, o in enumerate(p['ops']):
                    try: run_op(c, o)
                    except Exception as e: errs.append('%s op%d %s: %s' % (key, j, o['t'], str(e)[:80]))
                    adsk.doEvents()
                try:
                    a = appear(p['color'])
                    for i in range(c.bRepBodies.count): c.bRepBodies.item(i).appearance = a
                except Exception: pass
                for i in range(c.sketches.count): c.sketches.item(i).isVisible = False
                try: occ.transform2 = mat(R, t)
                except Exception: occ.transform = mat(R, t)
                c.attributes.add('RR', 'key', key)
                defs[key] = c; new_parts += 1; log('OK %s' % key)
            else:
                gc.occurrences.addExistingComponent(defs[key], mat(R, t))
            n_occ += 1
            if n_occ % 10 == 0: adsk.doEvents()
        except Exception as e:
            errs.append('%s inst: %s' % (key, str(e)[:80])); n_occ += 1
        if new_parts >= 12:
            save('auto %d' % n_occ); new_parts = 0
    save('complete')
    try:
        app.activeViewport.viewOrientation = adsk.core.ViewOrientations.IsoTopRightViewOrientation
    except Exception: pass
    app.activeViewport.fit()
    bb = top.boundingBox if hasattr(top, 'boundingBox') else root.boundingBox
    bb = root.boundingBox
    msg = ''
    if bb:
        Lx = (bb.maxPoint.x - bb.minPoint.x) * 10
        Wy = ((bb.maxPoint.y - bb.minPoint.y) if ZUP else (bb.maxPoint.z - bb.minPoint.z)) * 10
        Hz = ((bb.maxPoint.z - bb.minPoint.z) if ZUP else (bb.maxPoint.y - bb.minPoint.y)) * 10
        ok = lambda v, a, b: 'OK' if a <= v <= b else 'FAIL'
        msg = 'Envelope: L %.0f mm (511-625 %s), W %.0f mm (266-326 %s), H %.0f mm (<=400 %s)' % (Lx, ok(Lx, 511, 625), Wy, ok(Wy, 266, 326), Hz, ok(Hz, 0, 400))
    res = '%s\n%d unique parts, %d placed, %.0f s.\n%s\n%s' % (D['title'], len(defs), n_occ, time.time() - t0, msg,
                                                           ('Errors (%d):\n' % len(errs) + '\n'.join(errs[:20])) if errs else 'No errors.')
    try:
        app.log(res)
    except Exception: pass
    globals()['RR_RESULT'] = res
    ui.messageBox(res, 'Slash 4x4 VXL build'); log('RUN end')

if __name__ == 'slashbuild':
    import os
    build(open(os.path.join(os.path.expanduser('~'), 'rr_slash_data.txt')).read())
