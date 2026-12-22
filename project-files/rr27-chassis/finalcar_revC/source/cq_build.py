"""Build the DSL parts with CadQuery (OCC): per-part solids, placed instances, STEP, STL meshes, checks."""
import math, sys, pickle, os, traceback
import cadquery as cq
from OCP.gp import gp_Trsf, gp_Vec
from OCP.BRepBuilderAPI import BRepBuilderAPI_Transform

def to3(pl, o, u, v):
    if pl == 'XY': return (u, v, o)
    if pl == 'XZ': return (u, o, v)
    return (o, u, v)  # YZ
def norm(pl): return {'XY': (0, 0, 1), 'XZ': (0, 1, 0), 'YZ': (1, 0, 0)}[pl]
def wire(pl, o, loop):
    if loop[0] == 'c':
        _, u, v, r = loop; c = to3(pl, o, u, v)
        return cq.Wire.makeCircle(r, cq.Vector(*c), cq.Vector(*norm(pl)))
    return cq.Wire.makePolygon([cq.Vector(*to3(pl, o, u, v)) for u, v in loop], close=True)

def build_op(op):
    t = op['t']
    if t == 'ext':
        solids = []
        for outer, holes in op['regions']:
            f = cq.Face.makeFromWires(wire(op['pl'], op['o'], outer), [wire(op['pl'], op['o'], h) for h in holes])
            n = norm(op['pl']); solids.append(cq.Solid.extrudeLinear(f, cq.Vector(*[c * op['h'] for c in n])))
        return solids
    if t == 'rev':
        w = cq.Wire.makePolygon([cq.Vector(r, 0, z) for r, z in op['prof']], close=True)
        f = cq.Face.makeFromWires(w)
        return [cq.Solid.revolve(f, 360, cq.Vector(0, 0, 0), cq.Vector(0, 0, 1))]
    if t == 'cyl':
        p, q = cq.Vector(*op['p']), cq.Vector(*op['q']); d = q - p; h = d.Length
        if abs(op['r'] - op['r2']) < 1e-6: return [cq.Solid.makeCylinder(op['r'], h, p, d.normalized())]
        return [cq.Solid.makeCone(op['r'], op['r2'], h, p, d.normalized())]
    if t == 'box':
        c, s = op['c'], op['s']
        return [cq.Solid.makeBox(s[0], s[1], s[2], cq.Vector(c[0] - s[0] / 2, c[1] - s[1] / 2, c[2] - s[2] / 2))]
    if t == 'pipe':
        pts = [cq.Vector(*p) for p in op['pts']]
        path = cq.Wire.assembleEdges([cq.Edge.makeSpline(pts)])
        t0 = (pts[1] - pts[0]).normalized()
        prof = cq.Wire.makeCircle(op['r'], pts[0], t0)
        return [cq.Solid.sweep(prof, [], path, makeSolid=True, isFrenet=True)]
    raise ValueError(t)

def build_part(pd):
    shape = None; errs = []
    for i, op in enumerate(pd['ops']):
        try:
            sols = build_op(op)
        except Exception as e:
            errs.append('%s op%d %s: %s' % (pd['key'], i, op['t'], e)); continue
        for s in sols:
            if shape is None: shape = s; continue
            try:
                shape = shape.cut(s) if op['op'] == 'cut' else shape.fuse(s)
            except Exception as e:
                errs.append('%s op%d bool: %s' % (pd['key'], i, e))
    if shape is not None:
        try: shape = shape.clean()
        except Exception: pass
    return shape, errs

def place(shape, R, t):
    tr = gp_Trsf()
    tr.SetValues(R[0][0], R[0][1], R[0][2], t[0], R[1][0], R[1][1], R[1][2], t[1], R[2][0], R[2][1], R[2][2], t[2])
    return cq.Shape.cast(BRepBuilderAPI_Transform(shape.wrapped, tr, True).Shape())

if __name__ == '__main__':
    sys.path.insert(0, os.path.dirname(__file__))
    import slash_model as M
    out = sys.argv[1] if len(sys.argv) > 1 else '/home/user/rr27/slash/out'
    os.makedirs(out, exist_ok=True)
    shapes = {}; allerr = []
    for k, p in M.PARTS.items():
        s, e = build_part(p.data()); shapes[k] = s; allerr += e
    print('parts built', sum(1 for s in shapes.values() if s is not None), '/', len(shapes)); print('\n'.join(allerr[:40]))
    meshes = []
    for key, R, t, grp in M.INST:
        s = shapes.get(key)
        if s is None or not s.Solids(): continue
        ps = place(s, R, t)
        v, f = ps.tessellate(0.15, 0.4)
        meshes.append(dict(key=key, grp=grp, color=M.PARTS[key].color, V=[(a.x, a.y, a.z) for a in v], F=f))
    pickle.dump(meshes, open(out + '/meshes.pkl', 'wb'))
    import numpy as np
    allv = np.array([p for m in meshes for p in m['V']])
    mn, mx = allv.min(0), allv.max(0)
    print('envelope L %.1f (x %.1f..%.1f)  W %.1f  H %.1f (z %.1f..%.1f)' % (mx[0] - mn[0], mn[0], mx[0], mx[1] - mn[1], mx[2] - mn[2], mn[2], mx[2]))
