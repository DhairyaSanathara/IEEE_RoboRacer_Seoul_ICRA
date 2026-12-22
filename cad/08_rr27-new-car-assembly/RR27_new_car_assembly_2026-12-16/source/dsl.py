"""Tiny part DSL shared by the CadQuery checker and the Fusion builder.
Local part coords in mm. Ops:
  ext: sketch on plane XY (u,v)->(x,y) extrude +z | XZ (u,v)->(x,z) extrude +y | YZ (u,v)->(y,z) extrude +x,
       from offset o for height h. regions = [(outer, holes)], outer/hole = point list or ('c',u,v,r)
  rev: profile [(r,z)] revolved 360 about local Z
  cyl: cylinder/cone from p to q, radius r (r2 at q)
  box: centre c, size s (axis aligned)
  pipe: smooth spline path pts (3D), radius r
op = 'join' | 'cut' (first op of a part always makes the body)."""
import math

class Part:
    def __init__(self, key, name, pn, color, group, note=''):
        self.key, self.name, self.pn, self.color, self.group, self.note = key, name, pn, color, group, note
        self.ops = []
    def ext(self, pl, o, h, regions, op='join'):
        self.ops.append(dict(t='ext', pl=pl, o=o, h=h, regions=[(_c(a), [_c(x) for x in b]) for a, b in regions], op=op)); return self
    def rev(self, prof, op='join'):
        self.ops.append(dict(t='rev', prof=[tuple(map(float, p)) for p in prof], op=op)); return self
    def cyl(self, p, q, r, r2=None, op='join'):
        self.ops.append(dict(t='cyl', p=tuple(p), q=tuple(q), r=r, r2=r if r2 is None else r2, op=op)); return self
    def box(self, c, s, op='join'):
        self.ops.append(dict(t='box', c=tuple(c), s=tuple(s), op=op)); return self
    def pipe(self, pts, r, op='join'):
        self.ops.append(dict(t='pipe', pts=[tuple(map(float, p)) for p in pts], r=r, op=op)); return self
    def data(self):
        return dict(key=self.key, name=self.name, pn=self.pn, color=self.color, ops=self.ops)

def _c(x):
    if isinstance(x, tuple) and x and x[0] == 'c': return ['c', float(x[1]), float(x[2]), float(x[3])]
    return [[round(float(a), 3), round(float(b), 3)] for a, b in x]

# ---------- 2D helpers ----------
def C(u, v, r): return ('c', u, v, r)
def arcpts(cx, cy, r, a0, a1, n):
    return [(cx + r * math.cos(math.radians(a0 + (a1 - a0) * i / n)), cy + r * math.sin(math.radians(a0 + (a1 - a0) * i / n))) for i in range(n + 1)]
def rrect(x0, y0, x1, y1, r=0, n=4):
    if r <= 0: return [(x0, y0), (x1, y0), (x1, y1), (x0, y1)]
    r = min(r, (x1 - x0) / 2 - 1e-3, (y1 - y0) / 2 - 1e-3)
    p = []
    p += arcpts(x1 - r, y0 + r, r, -90, 0, n); p += arcpts(x1 - r, y1 - r, r, 0, 90, n)
    p += arcpts(x0 + r, y1 - r, r, 90, 180, n); p += arcpts(x0 + r, y0 + r, r, 180, 270, n)
    return _dedup(p)
def slot(x0, x1, y, w):  # stadium along u
    r = w / 2.0
    return _dedup(arcpts(x1, y, r, -90, 90, 6) + arcpts(x0, y, r, 90, 270, 6))
def hexagon(cx, cy, af, rot=0):
    R = af / math.sqrt(3)
    return [(cx + R * math.cos(math.radians(rot + 30 + 60 * i)), cy + R * math.sin(math.radians(rot + 30 + 60 * i))) for i in range(6)]
def poly_round(pts, r, n=3):
    """round every corner of a polygon by r (chamfer-arc approximation)."""
    out = []; m = len(pts)
    for i in range(m):
        a, b, c = pts[i - 1], pts[i], pts[(i + 1) % m]
        u = (a[0] - b[0], a[1] - b[1]); v = (c[0] - b[0], c[1] - b[1]); lu, lv = math.hypot(*u), math.hypot(*v)
        if lu < 1e-6 or lv < 1e-6: continue
        u = (u[0] / lu, u[1] / lu); v = (v[0] / lv, v[1] / lv)
        ang = math.acos(max(-1, min(1, u[0] * v[0] + u[1] * v[1])))
        if ang > math.radians(175) or r <= 0: out.append(b); continue
        rr = min(r, 0.45 * min(lu, lv) * math.tan(ang / 2)); d = rr / math.tan(ang / 2)
        p1 = (b[0] + u[0] * d, b[1] + u[1] * d); p2 = (b[0] + v[0] * d, b[1] + v[1] * d)
        bis = (u[0] + v[0], u[1] + v[1]); lb = math.hypot(*bis); bis = (bis[0] / lb, bis[1] / lb)
        h = rr / math.sin(ang / 2); cen = (b[0] + bis[0] * h, b[1] + bis[1] * h)
        a1 = math.atan2(p1[1] - cen[1], p1[0] - cen[0]); a2 = math.atan2(p2[1] - cen[1], p2[0] - cen[0])
        da = a2 - a1
        while da > math.pi: da -= 2 * math.pi
        while da < -math.pi: da += 2 * math.pi
        for k in range(n + 1):
            t = a1 + da * k / n; out.append((cen[0] + rr * math.cos(t), cen[1] + rr * math.sin(t)))
    return _dedup(out)
def gear(z, m, cx=0, cy=0, rot=0):
    """simple trapezoid-tooth spur outline: tip m above pitch, root 1.25 m below."""
    rp = z * m / 2; ra = rp + m; rf = rp - 1.25 * m; p = []
    for i in range(z):
        a = 2 * math.pi * i / z + math.radians(rot); s = 2 * math.pi / z
        for f, r in ((-0.5, rf), (-0.25, rf), (-0.14, ra), (0.14, ra), (0.25, rf)):
            p.append((cx + r * math.cos(a + f * s), cy + r * math.sin(a + f * s)))
    return _dedup(p)
def mirror_v(pts): return [(u, -v) for u, v in reversed(pts)]
def _dedup(p):
    o = []
    for q in p:
        if not o or math.hypot(q[0] - o[-1][0], q[1] - o[-1][1]) > 0.02: o.append(q)
    if len(o) > 2 and math.hypot(o[0][0] - o[-1][0], o[0][1] - o[-1][1]) < 0.02: o.pop()
    return o

# ---------- 3D transforms ----------
def I3(): return [[1, 0, 0], [0, 1, 0], [0, 0, 1]]
def mm(A, B): return [[sum(A[i][k] * B[k][j] for k in range(3)) for j in range(3)] for i in range(3)]
def rx(d):
    c, s = math.cos(math.radians(d)), math.sin(math.radians(d)); return [[1, 0, 0], [0, c, -s], [0, s, c]]
def ry(d):
    c, s = math.cos(math.radians(d)), math.sin(math.radians(d)); return [[c, 0, s], [0, 1, 0], [-s, 0, c]]
def rz(d):
    c, s = math.cos(math.radians(d)), math.sin(math.radians(d)); return [[c, -s, 0], [s, c, 0], [0, 0, 1]]
def z_to(d, spin=0):
    """rotation that maps local +Z onto direction d."""
    l = math.sqrt(sum(x * x for x in d)); d = [x / l for x in d]
    z = [0, 0, 1]; v = [z[1] * d[2] - z[2] * d[1], z[2] * d[0] - z[0] * d[2], z[0] * d[1] - z[1] * d[0]]
    c = d[2]; s = math.sqrt(sum(x * x for x in v))
    if s < 1e-9: R = I3() if c > 0 else rx(180)
    else:
        k = [x / s for x in v]; K = [[0, -k[2], k[1]], [k[2], 0, -k[0]], [-k[1], k[0], 0]]
        K2 = mm(K, K); R = [[(1 if i == j else 0) + s * K[i][j] + (1 - c) * K2[i][j] for j in range(3)] for i in range(3)]
    return mm(R, rz(spin))
def apply(R, t, p): return tuple(sum(R[i][k] * p[k] for k in range(3)) + t[i] for i in range(3))

def mirror_part(p, key, name):
    """copy of part p mirrored y -> -y (for right-hand versions of left parts built in car coords)."""
    import copy
    q = Part(key, name, p.pn, p.color, p.group, p.note)
    for op in p.ops:
        o = copy.deepcopy(op)
        if o['t'] == 'ext':
            if o['pl'] == 'XY': f = lambda L: [[u, -v] for u, v in L]; g = lambda c: ['c', c[1], -c[2], c[3]]
            elif o['pl'] == 'YZ': f = lambda L: [[-u, v] for u, v in L]; g = lambda c: ['c', -c[1], c[2], c[3]]
            else:
                f = lambda L: L; g = lambda c: c; o['o'] = -o['o'] - o['h']
            o['regions'] = [((g(a) if a[0] == 'c' else f(a)), [(g(b) if b[0] == 'c' else f(b)) for b in hs]) for a, hs in o['regions']]
        elif o['t'] in ('cyl',):
            o['p'] = (o['p'][0], -o['p'][1], o['p'][2]); o['q'] = (o['q'][0], -o['q'][1], o['q'][2])
        elif o['t'] == 'box':
            o['c'] = (o['c'][0], -o['c'][1], o['c'][2])
        elif o['t'] == 'pipe':
            o['pts'] = [(a, -b, c) for a, b, c in o['pts']]
        elif o['t'] == 'rev':
            pass
        q.ops.append(o)
    return q
