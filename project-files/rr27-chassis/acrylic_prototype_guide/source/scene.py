"""Scene for the acrylic prototype guide: meshes from rev D + added standoffs, groups, colours."""
import pickle, numpy as np, trimesh
M = pickle.load(open('/home/user/rr27/out_revD/meshes.pkl', 'rb'))
LASER = {'CP01','CP02','CP06','CP08','CP09','CP11a','CP11b','CP11c','CP11d','CP11e','CP11f','CP12','CP15'}
PRINT = {'CP03','CP05a','CP05b','CP07a','CP07b','CP10a','CP10b','CP13','CP14'}
POSTS = {'CP11g1','CP11g2','CP11g3','CP11g4'}
ACRYL = (0.55, 0.80, 0.97); ORANGE = (0.98, 0.55, 0.15); BRASS = (0.86, 0.70, 0.30); ALU = (0.75, 0.76, 0.78)
def hexpost(x, y, z0, z1, af=5.5):
    m = trimesh.creation.cylinder(radius=af/2/np.cos(np.pi/6), height=z1-z0, sections=6)
    m.apply_translation((x, y, (z0+z1)/2)); return m
extra = []
for x, y in [(100,20),(100,-20),(-124,20),(-124,-20),(-20,-20)]:
    extra.append(('SO57', hexpost(x, y, 29, 86)))
for x, y in [(-116,56),(44,56)]:
    extra.append(('SO26', hexpost(x, y, 29, 55)))
meshes = []
for m in M:
    if m['grp'] == 'reserved': continue
    meshes.append(dict(key=m['key'], grp=m['grp'], V=np.asarray(m['V'], float), F=np.asarray(m['F'], np.int64), color=tuple(m['color'])))
for k, t in extra:
    meshes.append(dict(key=k, grp='hw', V=np.asarray(t.vertices), F=np.asarray(t.faces, np.int64), color=BRASS))
for m in meshes:
    k = m['key']
    if k in LASER: m['color'] = ACRYL; m['kind'] = 'acrylic'
    elif k in PRINT: m['color'] = ORANGE; m['kind'] = 'print'
    elif k in POSTS: m['color'] = ALU; m['kind'] = 'post'
    elif m['grp'] == 'ref': m['kind'] = 'slash'
    else: m['kind'] = 'elec'
    if k == 'JETSON': m['color'] = (0.2, 0.22, 0.25)
    if k == 'W_FPC': m['color'] = (0.93, 0.88, 0.65)
# assembly step of each key
STEP = {}
def setk(keys, s):
    for k in keys: STEP[k] = s
setk(['CP01'], 1)
setk(['CP03','MO3351R','EB3354R','PG3943','SG3956','SC6878','SS6893','N5552A','DH6888','S6888GS','S2743','CP05a','CP05b','SV2075','SH6846','CP12','CP13','IMU','ISO1','ISO2','ISO3','ISO4','HW_LOW','CP14','ENC_RING','ENC_PCB','VESC','CP07a','CP07b','SO57','SO26','W_PH1','W_PH2','W_PH3'], 2)
setk(['BA_LIPO','CP06','W_BATT'], 3)
setk(['CP02'], 4)
setk(['CP08','HW_DECK','HW_DECKNUT','JET_CARRIER','JETSON','NUCLEO','HAT','W_JET','W_SIG','W_VESC_PWR'], 5)
setk(['CP10a','CP10b','CP09','CAM_FL','CAM_FR','CAM_FL_STEP','CAM_FR_STEP','HW_MAST','W_FPC','HW_BOARDS'], 6)
setk(['CP11a','CP11b','CP11c','CP11d','CP11e','CP11f','CP11g1','CP11g2','CP11g3','CP11g4','PWR','RX','PBTN','HW_BOX'], 7)
setk(['CP15','FOAM'], 8)
for m in meshes:
    m['step'] = STEP.get(m['key'], 1 if m['kind'] == 'slash' else 8)
