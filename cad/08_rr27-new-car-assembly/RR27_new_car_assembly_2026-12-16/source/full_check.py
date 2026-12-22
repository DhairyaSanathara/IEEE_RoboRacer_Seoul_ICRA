"""Full-car check (rev B): builds our parts + electronics + reserved + Slash reference, then clashes, envelope, rules, mass, CG."""
import sys, os, pickle, json
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import cadquery as cq, numpy as np
from cq_build import build_part, place
import slash_model as S, rr27_chassis_design as R, rr27_full_car as F
from ref_filter import REF
OUT = sys.argv[1] if len(sys.argv) > 1 else 'out_full'
os.makedirs(OUT + '/step', exist_ok=True)
errs = []; mine = {}; elec = {}
for p in R.PARTS:
    s, e = build_part(p.data()); errs += e
    if s is None: errs.append(p.key + ' empty'); continue
    if len(s.Solids()) != 1: errs.append('%s has %d solids' % (p.key, len(s.Solids())))
    mine[p.key] = s; cq.exporters.export(cq.Workplane().add(s), '%s/step/%s.step' % (OUT, p.key))
for p, g, res in F.ELEC:
    s, e = build_part(p.data()); errs += e
    if s is None: errs.append(p.key + ' empty'); continue
    elec[p.key] = (s, g, res)
_stepcache = {}
for key, name, pn, g, fn, Rm, t in F.STEP_MODELS:
    if fn not in _stepcache: _stepcache[fn] = cq.importers.importStep(os.path.join(os.path.dirname(os.path.abspath(__file__)), F.MODELS_DIR, fn)).val()
    elec[key] = (place(_stepcache[fn], Rm, t), g, False)
print('mine', len(mine), 'elec', len(elec), 'errors', errs)
shapes = {k: build_part(S.PARTS[k].data())[0] for k in set(k for k, *_ in REF)}
refsh = [(k, place(shapes[k], Rm, t)) for k, Rm, t, g in REF if shapes.get(k) is not None]
def bb(s): b = s.BoundingBox(); return (b.xmin, b.ymin, b.zmin, b.xmax, b.ymax, b.zmax)
def ov(a, b): return all(a[i] < b[i + 3] and b[i] < a[i + 3] for i in range(3))
new = [(k, s) for k, s in mine.items()] + [(k, v[0]) for k, v in elec.items()]
allsh = new + refsh
clash = []
for i, (k, s) in enumerate(new):
    A = bb(s)
    for kk, ss in new[i + 1:] + refsh:
        if not ov(A, bb(ss)): continue
        v = 0
        try:
            for a in (s.Solids() if len(s.Solids()) > 1 else [s]):
                if not ov(bb(a), bb(ss)): continue
                for c in (ss.Solids() if len(ss.Solids()) > 1 else [ss]):
                    if ov(bb(a), bb(c)): v += a.intersect(c).Volume()
        except Exception: v = -1
        if v > 0.5 or v < 0: clash.append((k, kk, round(v, 1)))
print('clashes', len(clash)); [print(' ', c) for c in clash]
# envelope with and without reserved
def env(items):
    B = np.array([bb(s) for k, s in items]); mn = B[:, :3].min(0); mx = B[:, 3:].max(0); return mn, mx
res_keys = {k for k, v in elec.items() if v[2]}
mn, mx = env([x for x in allsh if x[0] not in res_keys]); mn2, mx2 = env(allsh)
print('envelope fitted  L %.0f W %.0f H %.0f' % tuple(mx - mn), mn.round(0), mx.round(0))
print('envelope w/ reserved L %.0f W %.0f H %.0f' % tuple(mx2 - mn2))
# signature box coverage
sb = [bb(mine[k]) for k in ('CP11c', 'CP11d', 'CP11e', 'CP11f')]
print('sig box panels z %.0f..%.0f, outer x %.0f..%.0f y %.0f..%.0f' % (min(b[2] for b in sb), max(b[5] for b in sb), min(b[0] for b in sb), max(b[3] for b in sb), min(b[1] for b in sb), max(b[4] for b in sb)))
foam = bb(elec['FOAM'][0]); print('front foam depth %.0f mm (x %.0f..%.0f)' % (foam[3] - foam[0], foam[0], foam[3]))
cams = [bb(elec[k][0]) for k in ('CAM_FL', 'CAM_FR')]; print('stereo baseline %.1f mm' % ((cams[0][1] + cams[0][4]) / 2 - (cams[1][1] + cams[1][4]) / 2))
# mass + CG
DENS = {'Carbon': 1.55, '7075': 2.81, '6061': 2.70, 'PVC foam': 0.55, 'PETG': 1.27, 'PA12': 1.0}
def dens(mat):
    for k, v in DENS.items():
        if k in mat: return v
    return 2.7
mass = []
for p in R.PARTS:
    s = mine.get(p.key)
    if s is None: continue
    c = s.Center() if hasattr(s, 'Center') else None
    m = s.Volume() / 1000 * dens(p.mfg['material']); cc = cq.Shape.centerOfMass(s)
    mass.append((p.key, m, (cc.x, cc.y, cc.z), 'made'))
BM = dict(W_BATT=0, CAM_FL=1, CAM_FR=1, CAM_FL_STEP=12, CAM_FR_STEP=12, JET_CARRIER=80, HAT=20, JETSON=100, NUCLEO=40, VESC=85, IMU=3, ENC_RING=6, ENC_PCB=3, PWR=50, RX=15, PBTN=12, FOAM=30,
          LIDAR_RES=230, RBAR_RES=60, CAM_RL=12, CAM_RR=12)
for k, (s, g, res) in elec.items():
    m = BM.get(k, 1.0); cc = cq.Shape.centerOfMass(s); mass.append((k, m, (cc.x, cc.y, cc.z), 'reserved' if res else 'bought'))
# Slash rolling chassis (kept parts) estimate: 1900 g at its own CG ~ (0, 0, 55); battery 3S 5000 390 g at its centre
lipo = [place(shapes['BA_LIPO'], Rm, t) for k, Rm, t, g in REF if k == 'BA_LIPO'][0]; cl = cq.Shape.centerOfMass(lipo)
mass.append(('Slash rolling chassis (kept parts, est.)', 1650, (0, -8, 52), 'slash'))
mass.append(('Steering servo + motor (in rolling chassis est. above)', 0, (0, 0, 0), 'slash'))
mass.append(('LiPo 3S 5000 mAh', 390, (cl.x, cl.y, cl.z), 'battery'))
mass.append(('Wiring, connectors, standoffs, screws (est.)', 220, (0, 0, 90), 'misc'))
def tot(filt):
    M = sum(m for k, m, c, t in mass if filt(t)); G = np.sum([np.array(c) * m for k, m, c, t in mass if filt(t)], 0) / M; return M, G
M1, G1 = tot(lambda t: t != 'reserved'); M2, G2 = tot(lambda t: True)
print('mass fitted %.0f g, CG (%.0f, %.0f, %.0f)' % (M1, *G1)); print('mass with reserved %.0f g, CG (%.0f, %.0f, %.0f)' % (M2, *G2))
imu = [c for k, m, c, t in mass if k == 'IMU'][0]
print('IMU at (%.0f, %.0f, %.0f), distance to CG %.0f mm (xy %.0f)' % (*imu, np.linalg.norm(np.array(imu) - G1), np.hypot(imu[0] - G1[0], imu[1] - G1[1])))
made = sum(m for k, m, c, t in mass if t == 'made'); print('our made parts %.0f g' % made)
meshes = []
for k, s in allsh:
    v, f = s.tessellate(0.2, 0.5)
    col = {'JET_CARRIER': (0.10, 0.35, 0.20), 'CAM_FL_STEP': (0.05, 0.40, 0.15), 'CAM_FR_STEP': (0.05, 0.40, 0.15)}.get(k) or next((p.color for p in R.PARTS if p.key == k), None) or (elec[k][0] and next(p.color for p, g, r in F.ELEC if p.key == k) if k in elec else S.PARTS[k].color)
    grp = 'mine' if k in mine else ('reserved' if k in res_keys else 'elec') if k in elec else 'ref'
    meshes.append(dict(key=k, grp=grp, color=col, V=[(a.x, a.y, a.z) for a in v], F=f))
pickle.dump(meshes, open(OUT + '/meshes.pkl', 'wb'))
asm = cq.Assembly()
for k, s in mine.items(): asm.add(s, name=k)
for k, (s, g, r) in elec.items(): asm.add(s, name=k)
asm.save(OUT + '/step/RR27_full_car_revB_assembly.step')
json.dump(dict(errors=errs, clashes=clash, env=[list(mn), list(mx)], env_res=[list(mn2), list(mx2)], mass=M1, mass_res=M2, cg=list(G1),
               masses=[(k, round(m, 1), t) for k, m, c, t in mass]), open(OUT + '/check.json', 'w'), indent=1)
