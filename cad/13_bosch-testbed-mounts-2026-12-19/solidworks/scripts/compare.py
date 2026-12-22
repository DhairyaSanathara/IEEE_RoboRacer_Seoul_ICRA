"""SolidWorks parts vs the cloud design, and exported parts vs the full-detail Bosch mesh.  python compare.py REPO_CAD13_DIR KEPT_NPZ"""
import sys, os, json, glob, math, numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from stlio import load, comps, vol
R, NP = sys.argv[1], sys.argv[2]; H = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..')
M = {m['id']: m for m in json.load(open(R + '/parts.json'))['meta']}
def inside(t, P):
    """points inside a closed mesh, by counting crossings of a ray to +z"""
    P = P + np.array([1.7e-4, 2.3e-4, 0]); c = np.zeros(len(P), int); a, b, d = t[:, 0], t[:, 1], t[:, 2]
    den = (b[:, 1]-d[:, 1])*(a[:, 0]-d[:, 0])+(d[:, 0]-b[:, 0])*(a[:, 1]-d[:, 1]); ok = np.abs(den) > 1e-12; a, b, d, den = a[ok], b[ok], d[ok], den[ok]
    for s in range(0, len(P), 400):
        p = P[s:s+400]; x = p[:, None, 0]-d[None, :, 0]; y = p[:, None, 1]-d[None, :, 1]
        u = ((b[:, 1]-d[:, 1])*x+(d[:, 0]-b[:, 0])*y)/den; v = ((d[:, 1]-a[:, 1])*x+(a[:, 0]-d[:, 0])*y)/den; w = 1-u-v
        z = u*a[:, 2]+v*b[:, 2]+w*d[:, 2]; c[s:s+400] = ((u >= 0)&(v >= 0)&(w >= 0)&(z > p[:, None, 2])).sum(1)
    return c % 2 == 1
def place(pid, t):  # local parts -> car frame, front and rear
    if not pid.startswith(('RR27-TB-11', 'RR27-TB-12', 'RR27-TB-14')): return {pid: t}
    out = {}
    for tag, px, f, p in (('front', 152, 1, 10), ('rear', -125, -1, 5)):
        if pid.startswith('RR27-TB-14') and pid != f'RR27-TB-14-{p:02d}': continue
        q = t.copy()
        if pid.startswith('RR27-TB-12'):
            a = math.radians(p); q = q @ np.array([[math.cos(a), 0, math.sin(a)], [0, 1, 0], [-math.sin(a), 0, math.cos(a)]]).T; q[:, :, 0] += 19.75+20*math.tan(a)
        if pid.startswith('RR27-TB-14'): q[:, :, 0] += 17.75
        if f < 0: q[:, :, :2] *= -1
        out[pid+'_'+tag] = q + np.array([px, .5, 150.])
    return out
rows, placed = [], {}
for l in open(H + '/reference/sw_parts.csv'):
    n, v, g, b, c, nb, s = l.strip().split('|'); pid = n.split('_')[0]; b = np.array(b.split(), float); t = load(H + '/reference/stl_sw/' + n + '.stl')[:, :, [2, 0, 1]]
    m = M.get(pid); ref = np.array(m['bbox']) if m else None; k, _ = comps(t); pl = place(pid, t); placed.update(pl)
    tv = m['volume_cm3']; mb = b
    if pid in ('RR27-TB-11', 'RR27-TB-12'): mb = np.r_[pl[pid+'_front'].reshape(-1, 3).min(0), pl[pid+'_front'].reshape(-1, 3).max(0)]
    if pid.startswith('RR27-TB-14'): mb = b + np.array([17.75, 0, 0]*2) + (np.array([152, .5, 150]*2) if pid.endswith('-10') else 0)
    dv = 100*(float(v)/tv-1); db = np.abs(mb-ref).max(); rows.append((pid, float(v), tv, dv, db, int(nb), k, float(g)))
    print(f'{pid:14s} {float(v):7.3f} vs {tv:6.2f} cm3 {dv:+6.2f} %  bbox max diff {db:5.2f} mm  bodies {nb} shells {k}', '' if abs(dv) <= 1 and db <= .3 and k == 1 else '  <-- differs')
json.dump(rows, open(H + '/reference/compare.json', 'w'))
# rear positions against the cloud STEPs
for pid in ('RR27-TB-11', 'RR27-TB-12', 'RR27-TB-14-05'):
    q = placed[pid+'_rear'].reshape(-1, 3); print(pid+'_rear bbox diff', np.abs(np.r_[q.min(0), q.max(0)]-np.array(M[pid+'_rear']['bbox'])).max().round(2))
# ---- against the Bosch car
z = np.load(NP); T = z['tri'].astype(float); L = z['lab']; lo, hi = T.min(1), T.max(1); rng = np.random.default_rng(0); out = []
gone = {113: 'old keel screw', 114: 'old keel screw', 121: 'old tower screw', 122: 'old tower screw', 123: 'old tower screw', 127: 'old tower screw', 128: 'old tower screw', 257: 'old body-post screw head', 258: 'old body-post screw head', 259: 'old bumper screw', 260: 'old bumper screw', 261: 'old bumper screw', 262: 'old bumper screw', 266: 'old body-post screw head', 267: 'old body-post screw head'}
for nm, t in placed.items():
    if nm.startswith(('RR27-TB-10c', 'RR27-TB-J1')): continue
    b0, b1 = t.reshape(-1, 3).min(0), t.reshape(-1, 3).max(0); m = ((lo <= b1)&(hi >= b0)).all(1)
    if not m.any(): continue
    q, ql = T[m], L[m]; n = np.clip((np.linalg.norm(np.cross(q[:, 1]-q[:, 0], q[:, 2]-q[:, 0]), axis=1)/2*3).astype(int), 1, 4000); i = np.repeat(np.arange(len(q)), n); r = rng.random((len(i), 2)); f = r.sum(1) > 1; r[f] = 1-r[f]
    P = np.r_[q.reshape(-1, 3), q[i, 0]+r[:, :1]*(q[i, 1]-q[i, 0])+r[:, 1:]*(q[i, 2]-q[i, 0])]; pl = np.r_[np.repeat(ql, 3), ql[i]]; s = ((P > b0)&(P < b1)).all(1); P, pl = P[s], pl[s]
    if len(P) > 60000: s = rng.choice(len(P), 60000, False); P, pl = P[s], pl[s]
    c = t.mean(1)  # ignore pure surface contact: the point must stay inside when moved 0.1 mm each way
    k = np.ones(len(P), bool)
    for d in ((0, 0, 0), (.1, 0, 0), (-.1, 0, 0), (0, .1, 0), (0, -.1, 0), (0, 0, .1), (0, 0, -.1)): k[k] = inside(t, P[k]+np.array(d))
    for j in np.unique(pl[k]): w = P[k&(pl == j)]; out.append((nm, int(j), gone.get(int(j), 'KEPT PART'), len(w), w.min(0).round(1).tolist(), w.max(0).round(1).tolist())); print('CAR', *out[-1])
json.dump(out, open(H + '/reference/car_clash.json', 'w')); print('contacts with kept Bosch parts:', sum(o[2] == 'KEPT PART' for o in out))
