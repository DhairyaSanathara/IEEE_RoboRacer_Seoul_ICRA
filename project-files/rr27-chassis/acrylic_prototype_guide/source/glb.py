import sys, json, numpy as np, trimesh, openpyxl, glob
sys.path.insert(0, '.'); import scene
import fast_simplification as fs
exec(open('views.py').read().split("out = sys.argv[1]")[0])  # helpers
exec("DZ = {1: 0, 2: 0, 3: 0, 4: 80, 5: 170, 6: 170, 7: 270, 8: 0}\n" + open('views.py').read().split("DZ = {1: 0, 2: 0, 3: 0, 4: 80, 5: 170, 6: 170, 7: 270, 8: 0}")[1].split("def L(")[0])
wb = openpyxl.load_workbook(glob.glob('/mnt/project-files/rr27-chassis/finalcar_revD/*parts_list.xlsx')[0], data_only=True)
NAME = {}
for ws, kc, nc in ((wb['Parts we make'], 0, 1), (wb['Electronics and sensors'], 0, 2), (wb['Bought Slash parts kept'], 0, 2)):
    for r in ws.iter_rows(min_row=2, values_only=True):
        if r[kc] and r[nc]: NAME[str(r[kc])] = str(r[nc])
NAME.update({'SO57': 'Standoff M3 x 57 (45 F-F + 12 M-F), CP01 to CP02', 'SO26': 'Battery post standoff M3 x 26 (or 25 + washer)',
  'JET_CARRIER': 'Waveshare Jetson Orin carrier board (maker 3D model)', 'CAM_FL_STEP': 'OV9281 camera, left (maker 3D model)', 'CAM_FR_STEP': 'OV9281 camera, right (maker 3D model)',
  'CP05b': NAME.get('CP05a', 'Servo mount block'), 'CP10b': NAME.get('CP10a', 'Mast foot block'), 'CP11g2': NAME.get('CP11g1'), 'CP11g3': NAME.get('CP11g1'), 'CP11g4': NAME.get('CP11g1')})
KIND = {'acrylic': 'Laser-cut acrylic', 'print': '3D print', 'post': 'Corner post', 'slash': 'Traxxas Slash part', 'elec': 'Electronics / hardware', 'hw': 'Standoff'}
sc = trimesh.Scene(); meta = []
for i, m in enumerate(S):
    V, F = m['V'].astype(np.float32), m['F']
    lim = 30000 if m['key'] == 'JET_CARRIER' else (12000 if 'STEP' in m['key'] else 4000)
    if len(F) > lim:
        V, F = fs.simplify(V, F.astype(np.int32), target_reduction=1 - lim / len(F))
    t = trimesh.Trimesh(V, F, process=False)
    col = list(m['color']); op = 0.55 if m['kind'] == 'acrylic' else 1.0
    if m['key'] in ('CP11c','CP11d','CP11e','CP11f'): op = 0.35
    t.visual = trimesh.visual.TextureVisuals(material=trimesh.visual.material.PBRMaterial(baseColorFactor=[*col, op], metallicFactor=0.1, roughnessFactor=0.6, alphaMode='BLEND' if op < 1 else 'OPAQUE', doubleSided=True))
    name = 'p%d' % i; sc.add_geometry(t, node_name=name, geom_name=name)
    off = eoff(m) if m['key'] not in WHEELS else (0, 0, 0)
    meta.append(dict(n=name, k=m['key'], nm=NAME.get(m['key'], m['key']), s=m['step'], kd=m['kind'], e=[round(float(v), 1) for v in off]))
sc.export('viewer/rr27_prototype.glb'); json.dump(meta, open('viewer/meta.json', 'w'), separators=(',', ':'))
import os; print(os.path.getsize('viewer/rr27_prototype.glb') / 1e6, 'MB', len(meta))
