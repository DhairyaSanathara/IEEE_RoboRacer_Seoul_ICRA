"""Printed-only version of race car v1: the chassis plus every 3D-printed part, no bought products
(no electronics, motor, battery, Atom suspension, tyres, foam or screws).
python make_printed_only.py REVB_SCENE_PKL COMPS_PKL RACE_OUTDIR OUTDIR
Writes OUTDIR/stl/*.stl (car frame, mm), OUTDIR/parts.json and OUTDIR/_scene.pkl for render_rr.py / annotate_rr.py."""
import sys, os, json, glob, pickle, numpy as np, trimesh
sc = pickle.load(open(sys.argv[1], 'rb')); comps = pickle.load(open(sys.argv[2], 'rb')); RD, OUT = sys.argv[3], sys.argv[4]
os.makedirs(os.path.join(OUT, 'stl'), exist_ok=True)
BV, BF = sc['BV'], sc['BF']
# team BFMC parts that are printed (or plate), kept as they are; mesh component ids matched to the Fusion parts by bounding box
BFMC = [
    ('B01 Chassis plate + connecting plates', [227]),
    ('B02 Final Mount (Jetson deck)', [285]),
    ('B03 Sponge holder + front case holder', [233]),
    ('B04 Rear case holders (body posts)', [279, 280]),
    ('B05 Battery holder', [283]),
    ('B06 Battery limiter, rear', [282]),
    ('B07 Servo fixing', [236, 242]),
    ('B08 Rear gear cover', [262]),
    ('B09 Rear gear cover connectors', [260, 261]),
    ('B10 Rear suspension pole connector', [276]),
    ('B11 IMU support', [2447]),
    ('B12 STM32 supports', [2507, 2799]),
    ('B13 PDB support', [2801]),
]
keep = np.zeros(len(BF), bool); meta = []
def save(name, m, kind):
    fn = name.split(' ')[0] + '_' + '_'.join(w for w in name.split(' ')[1:] if w.isalnum())[:40]
    m.export(os.path.join(OUT, 'stl', fn + '.stl'))
    meta.append(dict(name=name, file=fn, kind=kind, lo=m.bounds[0].round(2).tolist(), hi=m.bounds[1].round(2).tolist(),
                     volume_cm3=round(abs(m.volume) / 1000, 2) if m.is_watertight else None))
for name, ids in BFMC:
    fs = np.concatenate([comps[i][0] for i in ids]); keep[fs] = True
    F = BF[fs]; u, inv = np.unique(F, return_inverse=True)
    save(name, trimesh.Trimesh(BV[u], inv.reshape(-1, 3)), 'BFMC printed (kept)')
pick = ['M1_*', 'M2_*', 'M3_*', 'M4_*', 'M5_*', 'M5b_*', 'M5c_*', 'M6_*', 'WFL_rim*', 'WFR_rim*', 'WRL_rim*', 'WRR_rim*']
new = []
for pat in pick:
    for f in sorted(glob.glob(os.path.join(RD, 'stl', pat + '.stl'))):
        t = trimesh.load(f); n = os.path.basename(f)[:-4]
        mm = json.load(open(os.path.join(RD, 'parts.json')))
        nm = next((m['name'] for m in mm if m['file'] == n), n.replace('_', ' '))
        save(nm, t, 'new printed (RoboRacer)')
        col = (0.93, 0.93, 0.93) if n.startswith(('M5', 'M6')) else ((0.2, 0.2, 0.22) if '_rim' in n else (0.1, 0.45, 0.85))
        new.append(dict(name=nm, V=np.asarray(t.vertices), F=np.asarray(t.faces), color=col))
LIFT = 10.52
pickle.dump(dict(BV=BV + [0, 0, LIFT], BF=BF, keep=keep, new=[dict(n, V=n['V'] + [0, 0, LIFT]) for n in new], lift=LIFT),
            open(os.path.join(OUT, '_scene.pkl'), 'wb'))
json.dump(meta, open(os.path.join(OUT, 'parts.json'), 'w'), indent=1)
print(len(meta), 'parts'); [print(' ', m['name'], m['volume_cm3']) for m in meta]
