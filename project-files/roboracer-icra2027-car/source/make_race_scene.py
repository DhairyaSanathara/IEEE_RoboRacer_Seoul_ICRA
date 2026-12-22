"""Build the race-car v1 render scene: BFMC mesh minus the parts the kit replaces, plus the kit parts.
python make_race_scene.py REVB_SCENE_PKL COMPS_PKL RACE_OUTDIR OUT_SCENE_PKL   (lifts everything so the new tyres touch z=0)"""
import sys, json, pickle, numpy as np, trimesh, glob, os
sc = pickle.load(open(sys.argv[1], 'rb')); comps = pickle.load(open(sys.argv[2], 'rb')); RD = sys.argv[3]
HIDE = [198, 157, 200, 155, 156, 197, 199, 154, 2800, 281]   # stock tyres, rims, PDB tray+lid, battery limiter
BV, BF = sc['BV'], sc['BF']
keep = np.ones(len(BF), bool)
for i in HIDE: keep[comps[i][0]] = False
meta = json.load(open(os.path.join(RD, 'parts.json')))
new = []
for m in meta:
    t = trimesh.load(os.path.join(RD, 'stl', m['file'] + '.stl'))
    new.append(dict(name=m['name'], V=np.asarray(t.vertices), F=np.asarray(t.faces), color=tuple(m['rgb'])))
for f in sorted(glob.glob(os.path.join(RD, 'stl', 'M5*.stl')) + glob.glob(os.path.join(RD, 'stl', 'M6*.stl'))):
    t = trimesh.load(f); new.append(dict(name=os.path.basename(f)[:-4], V=np.asarray(t.vertices), F=np.asarray(t.faces), color=(0.93, 0.93, 0.93)))
lift = -min(n['V'][:, 2].min() for n in new if n['name'].startswith('W'))
BV2 = BV + [0, 0, lift]
for n in new: n['V'] = n['V'] + [0, 0, lift]
pickle.dump(dict(BV=BV2, BF=BF, keep=keep, new=new, lift=lift), open(sys.argv[4], 'wb'))
print('lift %.2f mm, %d kit parts' % (lift, len(new)))
