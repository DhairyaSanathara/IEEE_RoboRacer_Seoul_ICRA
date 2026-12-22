# Fix placement of repeated reference parts in the open RR27 full car rev B design, re-export assembly STEP, save a new version.
import adsk.core, adsk.fusion, json, os, math
app = adsk.core.Application.get(); des = adsk.fusion.Design.cast(app.activeProduct); root = des.rootComponent
HERE = os.path.join(os.path.expanduser('~'), 'Downloads', 'RR27_FullCar')
D = json.load(open(os.path.join(HERE, 'rr27_fullcar_data.json')))
def ortho(R):
    a = R[0][:]; b = R[1][:]
    n = math.sqrt(sum(x * x for x in a)) or 1; a = [x / n for x in a]
    d = sum(x * y for x, y in zip(a, b)); b = [y - d * x for x, y in zip(a, b)]
    n = math.sqrt(sum(x * x for x in b)) or 1; b = [x / n for x in b]
    c = [a[1] * b[2] - a[2] * b[1], a[2] * b[0] - a[0] * b[2], a[0] * b[1] - a[1] * b[0]]
    if sum(x * y for x, y in zip(c, R[2])) < 0: c = [-x for x in c]
    return [a, b, c]
def rel(R, t, R1, t1):
    Rr = [[sum(R[i][k] * R1[j][k] for k in range(3)) for j in range(3)] for i in range(3)]
    tr = [t[i] - sum(Rr[i][k] * t1[k] for k in range(3)) for i in range(3)]
    m = adsk.core.Matrix3D.create()
    m.setWithArray([Rr[0][0], Rr[0][1], Rr[0][2], tr[0] / 10.0, Rr[1][0], Rr[1][1], Rr[1][2], tr[1] / 10.0, Rr[2][0], Rr[2][1], Rr[2][2], tr[2] / 10.0, 0, 0, 0, 1])
    return m
top = [o for o in root.occurrences if o.component.name.startswith('RR27 full car rev B')][0].component
ref_g = [o for o in top.occurrences if o.component.name.startswith('BOUGHT - Traxxas')][0].component
groups = {o.component.name: o.component for o in ref_g.occurrences}
snap = {g: [o for o in c.occurrences] for g, c in groups.items()}   # creation order
idx = {g: 0 for g in groups}; first = {}; defs = {}; todo = []
for key, R, t, g in D['ref_inst']:
    occ = snap[g][idx[g]]; idx[g] += 1
    if key not in first:
        first[key] = (ortho(R), t); defs[key] = occ.component
    else:
        todo.append((g, occ, key, ortho(R), t))
n = 0; errs = []
for g, occ, key, R, t in todo:
    try:
        occ.deleteMe(); groups[g].occurrences.addExistingComponent(defs[key], rel(R, t, *first[key])); n += 1
    except Exception as e: errs.append('%s %s' % (key, str(e)[:60]))
    if n % 10 == 0: adsk.doEvents()
bb = root.boundingBox
env = 'L %.0f W %.0f H %.0f' % ((bb.maxPoint.x - bb.minPoint.x) * 10, (bb.maxPoint.y - bb.minPoint.y) * 10, (bb.maxPoint.z - bb.minPoint.z) * 10)
try:
    em = des.exportManager; p = os.path.join(os.path.expanduser('~'), 'RR27_fullcar_revB_export', 'step', 'RR27_full_assembly.step')
    em.execute(em.createSTEPExportOptions(p, root))
except Exception as e: errs.append('step ' + str(e)[:60])
try: app.activeDocument.save('Fixed placement of repeated Slash reference parts'); sv = 'saved new version'
except Exception as e: sv = 'save failed ' + str(e)[:60]
print('fixed', n, 'of', len(todo), env, sv, errs[:5])
