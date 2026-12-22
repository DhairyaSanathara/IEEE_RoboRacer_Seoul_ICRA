"""Container build of the RoboRacer race kit v1 = same geometry as fusion/rr_race_car_v1.py (that script is the
source of truth; this runs its geometry section with a CadQuery shim). Outputs STL/STEP per part in the car frame.
    python build_race_car_v1.py FUSION_SCRIPT OUTDIR"""
import sys, os, math, re, json
import cadquery as cq
src, OUT = sys.argv[1], sys.argv[2]; os.makedirs(OUT, exist_ok=True)
code = open(src).read()
geo = code[code.index('# ---------- WHEELS'):code.index('# ---------- report')]
geo = re.sub(r"# M5 PDB tray.*?(?=# ---------- SOFT)", "", geo, flags=re.S)   # PDB relief is derived in Fusion / trimesh
class B:
    def __init__(s, sh): s.s = sh
def _v(x): return cq.Vector(*x)
def box(x0, x1, y0, y1, z0, z1): return B(cq.Solid.makeBox(x1 - x0, y1 - y0, z1 - z0, cq.Vector(x0, y0, z0)))
def obox(cx, cy, ang, L, W, z0, z1):
    s = cq.Solid.makeBox(L, W, z1 - z0, cq.Vector(-L / 2, -W / 2, z0)).rotate(cq.Vector(0, 0, 0), cq.Vector(0, 0, 1), ang).translate(cq.Vector(cx, cy, 0))
    return B(s)
def cyl(a, b, r1, r2=None):
    a, b = _v(a), _v(b); d = b - a; h = d.Length
    if r2 is None or abs(r2 - r1) < 1e-9: return B(cq.Solid.makeCylinder(r1, h, a, d.normalized()))
    return B(cq.Solid.makeCone(r1, r2, h, a, d.normalized()))
def U(a, *bs):
    for b in bs: a.s = a.s.fuse(b.s).clean()
    return a
def D(a, *bs):
    for b in bs: a.s = a.s.cut(b.s).clean()
    return a
def rbox(x0, x1, y0, y1, z0, z1, r):
    r = min(r, (x1 - x0) / 2.01, (y1 - y0) / 2.01)
    b = U(box(x0 + r, x1 - r, y0, y1, z0, z1), box(x0, x1, y0 + r, y1 - r, z0, z1))
    for x in (x0 + r, x1 - r):
        for y in (y0 + r, y1 - r): U(b, cyl((x, y, z0), (x, y, z1), r))
    return b
def rot(b, ang, axis, orig):
    o = _v(orig); b.s = b.s.rotate(o, o + _v(axis), ang); return b
def mv(b, dx, dy, dz): b.s = b.s.translate(cq.Vector(dx, dy, dz)); return b
def band(pts, w, z0, z1):
    b = None
    for (x0, y0), (x1, y1) in zip(pts[:-1], pts[1:]):
        s = obox((x0 + x1) / 2, (y0 + y1) / 2, math.degrees(math.atan2(y1 - y0, x1 - x0)), math.hypot(x1 - x0, y1 - y0), w, z0, z1)
        b = s if b is None else U(b, s)
    for x, y in pts: U(b, cyl((x, y, z0), (x, y, z1), w / 2.0))
    return b
parts = []
def group(name): return name
def part(name, bodies, rgb, parent, world=False):
    parts.append(dict(name=name, group=parent, rgb=rgb, shape=cq.Compound.makeCompound([b.s for b in bodies])))
class _TB:
    def transform(self, b, m): pass
    def copy(self, b): return B(b.s.copy())
tb = _TB(); M = None
PRINT = (0.1, 0.45, 0.85); FOAM = (0.98, 0.5, 0.08); BLACK = (0.08, 0.08, 0.09); STEEL = (0.72, 0.72, 0.75)
ALU = (0.55, 0.56, 0.6); RED = (0.85, 0.06, 0.06); YEL = (1.0, 0.85, 0.0); RUBBER = (0.12, 0.12, 0.13); RIMC = (0.15, 0.15, 0.16)
exec(geo)
os.makedirs(os.path.join(OUT, 'stl'), exist_ok=True); os.makedirs(os.path.join(OUT, 'step'), exist_ok=True)
meta = []
for p in parts:
    fn = re.sub(r'[^A-Za-z0-9]+', '_', p['name']).strip('_')
    cq.exporters.export(p['shape'], os.path.join(OUT, 'stl', fn + '.stl'), tolerance=0.05, angularTolerance=0.1)
    cq.exporters.export(p['shape'], os.path.join(OUT, 'step', fn + '.step'))
    bb = p['shape'].BoundingBox()
    meta.append(dict(name=p['name'], file=fn, group=p['group'], rgb=p['rgb'], lo=[bb.xmin, bb.ymin, bb.zmin], hi=[bb.xmax, bb.ymax, bb.zmax],
                     volume_cm3=round(p['shape'].Volume() / 1000, 2)))
    print(p['name'], meta[-1]['volume_cm3'])
json.dump(meta, open(os.path.join(OUT, 'parts.json'), 'w'), indent=1)
