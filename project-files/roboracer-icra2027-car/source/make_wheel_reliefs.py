"""Cut the 85 mm front-wheel steering sweep out of the team's PDB tray, PDB lid and battery limiter (mesh version of the Fusion step).
python make_wheel_reliefs.py SCENE_PKL COMPS_PKL OUTDIR/stl"""
import sys, pickle, numpy as np, trimesh
d = pickle.load(open(sys.argv[1], 'rb')); BV, BF = d['BV'], d['BF']; del d
c = pickle.load(open(sys.argv[2], 'rb')); OUT = sys.argv[3]
XF, R, Y0, WW = 115.7, 42.5, 75.2, 35.0
AXS = {1: 32.0, -1: 33.9}
def sweep(sg, margin=3.0):
    sw = []
    for a in (-30, -20, -10, 0, 10, 20, 30):
        cy = trimesh.creation.cylinder(radius=R + margin, height=WW + 2 * margin, sections=96)
        cy.apply_transform(trimesh.transformations.rotation_matrix(np.pi / 2, [1, 0, 0]))
        cy.apply_translation([XF, sg * Y0, AXS[sg]])
        cy.apply_transform(trimesh.transformations.rotation_matrix(np.radians(a), [0, 0, 1], [XF, sg * 62, AXS[sg]]))
        sw.append(cy)
    return trimesh.boolean.union(sw, engine='manifold')
SW = trimesh.boolean.union([sweep(1, 2.0), sweep(-1)], engine='manifold')   # 2 mm on the left keeps the battery limiter in one piece
def mesh(i):
    F = BF[c[i][0]]; u, inv = np.unique(F, return_inverse=True); return trimesh.Trimesh(BV[u], inv.reshape(-1, 3))
pdb = sorted(mesh(2800).split(only_watertight=False), key=lambda p: -len(p.faces))
jobs = [('M5_PDB_tray_wheel_relief', pdb[0]), ('M5b_PDB_lid_wheel_relief', pdb[1]), ('M5c_PDB_standoff', pdb[2]),
        ('M6_Battery_limiter_wheel_relief', trimesh.boolean.difference([mesh(281), trimesh.creation.box(bounds=[[50, 53, 20], [70, 62, 70]])], engine='manifold'))]   # drop the thin outer lip the wheel cuts off
for n, m in jobs:
    r = trimesh.boolean.difference([m, SW], engine='manifold')
    print('%-34s %.1f -> %.1f cm3 watertight=%s pieces=%d' % (n, m.volume / 1000, r.volume / 1000, r.is_watertight, len(r.split(only_watertight=False))))
    r.export('%s/%s.stl' % (OUT, n))
