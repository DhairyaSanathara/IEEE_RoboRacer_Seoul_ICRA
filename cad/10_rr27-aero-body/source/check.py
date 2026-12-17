"""Fast clearance checks of the aero OML (mesh-based): tyre sweep, camera keep-out, parts crossing the skin, envelope.
python3 check.py <outdir> <asm.pkl from load_asm.py>"""
import sys, os, math, pickle, json
import numpy as np
sys.path.insert(0, os.path.dirname(__file__))
import aero_body as A
from OCP.BRepClass3d import BRepClass3d_SolidClassifier
from OCP.gp import gp_Pnt
from OCP.TopAbs import TopAbs_IN

od = sys.argv[1]; asm = pickle.load(open(sys.argv[2], 'rb'))
S = A.build()
def verts(s, tol=0.4):
    v, f = s.tessellate(tol, 0.2); return np.array([[p.x, p.y, p.z] for p in v])
Vb = {k: verts(s) for k, s in S.items()}
res = {}

# ---- 1 tyre envelope (R 55.5, width 43) at front steer -25..25 about kingpin, bump -20..+35; rear bump -20..+40
def tyre_clear(P, xc, yc, steer, dz, kpy):
    a = math.radians(-steer)
    Q = P - [xc, kpy, 0]
    q = np.c_[Q[:, 0] * math.cos(a) - Q[:, 1] * math.sin(a), Q[:, 0] * math.sin(a) + Q[:, 1] * math.cos(a), Q[:, 2]]
    q[:, 1] -= (yc - kpy)
    r = np.hypot(q[:, 0], q[:, 2] - (55.5 + dz)); ax = np.abs(q[:, 1])
    dr = r - 55.5; da = ax - 21.5
    d = np.where((dr > 0) & (da > 0), np.hypot(np.maximum(dr, 0), np.maximum(da, 0)), np.maximum(dr, da))
    i = int(np.argmin(d)); return float(d[i]), P[i]
P_body = np.vstack([Vb['RR27_AERO_01_main_body_OML']])
worst = []
for sy in (1, -1):
    for steer in range(-25, 26, 5):
        for dz in (-20, 0, 20, 35):
            d, p = tyre_clear(P_body, 162, sy * 126.5, steer, dz, sy * 104)
            worst.append((d, 'front', sy, steer, dz, [round(v) for v in p]))
    for dz in (-20, 0, 20, 40):
        d, p = tyre_clear(P_body, -162, sy * 126.5, 0, dz, sy * 104)
        worst.append((d, 'rear', sy, 0, dz, [round(v) for v in p]))
worst.sort(key=lambda w: w[0])
res['tyre_min_clearance_mm'] = [dict(gap=round(w[0], 1), wheel=w[1], side=w[2], steer=w[3], bump=w[4], body_point=w[5]) for w in worst[:6]]

# ---- 2 camera keep-out frusta
tl = math.tan(math.radians(A.FOV_DOWN_DEG)); tu = math.tan(math.radians(32.0)); th = math.tan(math.radians(A.FOV_HALF_H_DEG))
def in_cone(P):
    d = P[:, 0] - (A.LENS_X + 0.5)
    m = np.zeros(len(P), bool)
    for yc in A.CAM_WIN_Y:
        m |= (d > 0) & (P[:, 2] > A.LENS_Z - 12.5 - tl * d) & (P[:, 2] < A.LENS_Z + 12.5 + tu * d) & (np.abs(P[:, 1] - yc) < 45 + th * d)
    return m
def cone_gap(P):
    d = P[:, 0] - (A.LENS_X + 0.5); ok = d > 0
    zlow = A.LENS_Z - 12.5 - tl * d
    g = (zlow - P[:, 2]) * math.cos(math.atan(tl))
    return float(np.min(g[ok])) if ok.any() else None
for k, P in Vb.items():
    if '04' in k.split('_')[2]: continue
    res.setdefault('keepout_points_inside', {})[k] = int(in_cone(P).sum())
res['keepout_min_gap_below_lower_ray_main_body_mm'] = round(cone_gap(Vb['RR27_AERO_01_main_body_OML']), 1)

# ---- 3 parts that poke through the main body skin above its lower edge (the shell is open underneath)
main = S['RR27_AERO_01_main_body_OML']; bbm = main.BoundingBox()
cls = BRepClass3d_SolidClassifier(main.wrapped)
xs = [st[0] for st in A.MAIN][::-1]; zbs = [st[3] for st in A.MAIN][::-1]
cross = []
for V, F, bb in asm:
    if bb[3] < bbm.xmin or bb[0] > bbm.xmax or bb[5] < 50 or bb[2] > bbm.zmax or bb[4] < bbm.ymin or bb[1] > bbm.ymax: continue
    sub = V[:: max(1, len(V) // 60)]
    zb = np.interp(sub[:, 0], xs, zbs, left=1e9, right=1e9)
    sub = sub[(sub[:, 2] > zb + 3) & (sub[:, 0] > bbm.xmin + 1) & (sub[:, 0] < bbm.xmax - 1)]
    if len(sub) == 0: continue
    out = []
    for p in sub:
        cls.Perform(gp_Pnt(*map(float, p)), 0.05)
        if cls.State() != TopAbs_IN: out.append(p)
    n_in = len(sub) - len(out)
    if out and n_in:
        o = np.array(out)
        cross.append(dict(bbox=[round(v) for v in bb], pts_outside=len(out), pts_inside=n_in, outside_extent=[round(v) for v in list(o.min(0)) + list(o.max(0))]))
res['asm_parts_crossing_main_skin'] = cross

# ---- 4 envelope
allp = np.vstack(list(Vb.values()))
res['body_envelope_mm'] = dict(min=[round(v, 1) for v in allp.min(0)], max=[round(v, 1) for v in allp.max(0)])
json.dump(res, open(os.path.join(od, 'checks.json'), 'w'), indent=1)
print(json.dumps(res, indent=1))
