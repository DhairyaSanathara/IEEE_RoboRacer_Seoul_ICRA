import sys, os, pickle, json
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import cadquery as cq
from cq_build import build_part, place
import slash_model as S, rr27_chassis_design as R
OUT = sys.argv[1] if len(sys.argv) > 1 else 'out'
os.makedirs(OUT + '/step', exist_ok=True)
from ref_filter import REMOVED, REF
errs = []; mine = {}
for p in R.PARTS:
    s, e = build_part(p.data()); errs += e
    if s is None: errs.append(p.key + ' empty'); continue
    n = len(s.Solids()); 
    if n != 1: errs.append('%s has %d solids' % (p.key, n))
    mine[p.key] = s
    cq.exporters.export(cq.Workplane().add(s), '%s/step/%s.step' % (OUT, p.key))
print('mine', len(mine), 'errors', errs)
shapes = {}
for k in set(k for k, *_ in REF):
    s, e = build_part(S.PARTS[k].data()); shapes[k] = s
refsh = []
for k, Rm, t, g in REF:
    if shapes.get(k) is None: continue
    refsh.append((k, place(shapes[k], Rm, t)))
# clash check: my parts vs reference and vs each other
def bb(s): b = s.BoundingBox(); return (b.xmin, b.ymin, b.zmin, b.xmax, b.ymax, b.zmax)
def ov(a, b): return all(a[i] < b[i + 3] and b[i] < a[i + 3] for i in range(3))
clash = []
items = list(mine.items())
for i, (k, s) in enumerate(items):
    A = bb(s)
    others = [(kk, ss) for kk, ss in items[i + 1:]] + refsh
    for kk, ss in others:
        if not ov(A, bb(ss)): continue
        try: v = s.intersect(ss).Volume()
        except Exception as e: v = -1
        if v > 0.5 or v < 0: clash.append((k, kk, round(v, 1)))
print('clashes', len(clash)); [print(c) for c in clash]
meshes = []
for k, s in list(mine.items()) + refsh:
    v, f = s.tessellate(0.15, 0.4)
    col = next((p.color for p in R.PARTS if p.key == k), None) or S.PARTS[k].color
    meshes.append(dict(key=k, grp='mine' if k in mine else 'ref', color=col, V=[(a.x, a.y, a.z) for a in v], F=f))
pickle.dump(meshes, open(OUT + '/meshes.pkl', 'wb'))
asm = cq.Assembly()
for k, s in mine.items(): asm.add(s, name=k)
asm.save(OUT + '/step/RR27_chassis_parts_assembly.step')
import numpy as np
allv = np.array([p for m in meshes for p in m['V']]); mn, mx = allv.min(0), allv.max(0)
print('envelope', (mx - mn).round(0), mn.round(0), mx.round(0))
json.dump(dict(errors=errs, clashes=clash), open(OUT + '/check.json', 'w'), indent=1)
