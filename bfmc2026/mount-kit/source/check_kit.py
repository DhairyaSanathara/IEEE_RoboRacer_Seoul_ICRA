"""Clash and clearance check of the RR-BF kit against the b23 car mesh (+ envelopes for the unmodelled motor and servo).
python check_kit.py <car_stl> <kit_out_dir>   -> writes clash_check.json in kit_out_dir"""
import sys, os, json, glob, numpy as np, trimesh

car = trimesh.load(sys.argv[1]); OUT = sys.argv[2]
# unmodelled b23 items, as placed in the b23 dynamics build-up (b23_dynamics.py items) with generous size
motor = trimesh.creation.cylinder(radius=18.5, height=60, sections=48); motor.apply_translation((24.9, 32.0, 180.0))  # Fusion SE 1200KV, axis along Z, can ahead of the mount wall Z 210
servo = trimesh.creation.box(extents=(22, 42, 44)); servo.apply_translation((38.0, 33.0, 92.0))                      # RS-610WP-class servo keep-out at the horn (38, 72)
others = {'b23 car (CAD)': car, 'motor keep-out (not in b23 CAD)': motor, 'servo keep-out (not in b23 CAD)': servo}
rng = np.random.default_rng(0)
samp = {k: trimesh.sample.sample_surface(m, 300000 if k.startswith('b23') else 20000, seed=1)[0] for k, m in others.items()}

from scipy.spatial import cKDTree
TREE = cKDTree(samp['b23 car (CAD)'])
kit = {os.path.basename(f)[:-4]: trimesh.load(f) for f in sorted(glob.glob(os.path.join(OUT, '*.stl'))) if 'loom' not in f}
TOL = 0.3
INTENDED = {'PP_standoff_M3_47mm': 'the standoff replaces the existing upper-deck screw; the overlap is that screw head'}     # mm penetration allowed for intended face contacts
res = {}
for name, km in kit.items():
    lo, hi = km.bounds[0] - 2, km.bounds[1] + 2
    rep = {}
    for on, pts in samp.items():
        sel = pts[np.all((pts > lo) & (pts < hi), axis=1)]
        if len(sel) == 0:
            continue
        sd = trimesh.proximity.signed_distance(km, sel)            # + inside the kit part
        deep = sd > TOL
        rep[on] = dict(points_near=int(len(sel)), points_inside=int(deep.sum()), max_depth_mm=round(float(sd.max()), 2) if len(sd) else None)
    # clearance from the kit part to the car surface
    kp = trimesh.sample.sample_surface(km, 20000, seed=2)[0]
    d, _ = TREE.query(kp)
    rep['min_gap_to_car_mm'] = round(float(d.min()), 2)
    hit = [k for k in INTENDED if name.startswith(k)]
    if hit: rep['intended_overlap'] = INTENDED[hit[0]]
    rep['clash'] = (not hit) and any(v.get('points_inside', 0) > 0 for v in rep.values() if isinstance(v, dict))
    res[name] = rep
    print(name, 'CLASH' if rep['clash'] else 'ok', {k: (v['points_inside'], v['max_depth_mm']) for k, v in rep.items() if isinstance(v, dict)}, 'gap', rep['min_gap_to_car_mm'])
# kit against kit
names = list(kit); pair = []
for i, a in enumerate(names):
    pa = trimesh.sample.sample_surface(kit[a], 20000, seed=3)[0]
    for b in names[i + 1:]:
        km = kit[b]; lo, hi = km.bounds[0] - 1, km.bounds[1] + 1
        sel = pa[np.all((pa > lo) & (pa < hi), axis=1)]
        if len(sel) == 0: continue
        sd = trimesh.proximity.signed_distance(km, sel)
        n = int((sd > TOL).sum())
        if n: pair.append(dict(a=a, b=b, points_inside=n, max_depth_mm=round(float(sd.max()), 2)))
print('kit-kit overlaps:', pair)
json.dump(dict(tolerance_mm=TOL, method='car surface sampled (300k pts) and tested inside each kit solid; kit surface sampled for the gap', parts=res, kit_vs_kit=pair),
          open(os.path.join(OUT, 'clash_check.json'), 'w'), indent=1)
