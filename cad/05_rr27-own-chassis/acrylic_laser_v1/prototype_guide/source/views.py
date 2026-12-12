import sys; sys.path.insert(0, '.')
import numpy as np, scene, rend
S = scene.meshes; K = {}
for m in S: K.setdefault(m['key'], []).append(m)
def c(m): return np.asarray(m['V']).mean(0)
def bbc(key):
    V = np.vstack([m['V'] for m in K[key]]); return (V.min(0) + V.max(0)) / 2
def top(key):
    V = np.vstack([m['V'] for m in K[key]]); a = (V.min(0) + V.max(0)) / 2; a[2] = V.max(0)[2]; return a
WHEELS = ('WH_SCT', 'TY_SCT')
O = (0, 0, 0)
ISO = ((820, -620, 560), (0, 0, 110), 30)
def items(filt=lambda m: True, off=lambda m: O, fade=lambda m: False, slash_op=1.0):
    out = []
    for m in S:
        if not filt(m): continue
        col, op = m['color'], (0.85 if m['kind'] == 'acrylic' else 1.0)
        if m['key'] in ('CP11c', 'CP11d', 'CP11e', 'CP11f'): op = 0.4
        if m['kind'] == 'slash': op = slash_op
        if fade(m): col = tuple(0.55 + 0.45 * v for v in col); op = min(op, 0.35)
        out.append((m, off(m), col, op))
    return out
out = sys.argv[1]
# 1 hero
rend.render(items(), ISO, out + '/01_hero.png', labels=[
    ('Camera mast CP09', top('CP09'), (140, -120)), ('Signature box CP11', top('CP11b'), (-420, -40)),
    ('Electronics deck CP08', bbc('HAT') + (0, 0, 0), (180, 60)), ('Soft bumper', bbc('FOAM'), (60, 120)),
    ('Bottom plate CP01', (-60, -82, 28), (-80, 160))], title=None)
# 2 exploded
DZ = {1: 0, 2: 0, 3: 0, 4: 80, 5: 170, 6: 170, 7: 270, 8: 0}
def eoff(m):
    k = m['key']; dz = DZ[m['step']]; dx = 0; dy = 0
    if k == 'CP11b': dz += 70
    if k in ('CP11c',): dx = 45
    if k in ('CP11d', 'PBTN'): dx = -45
    if k == 'CP11e': dy = 45
    if k == 'CP11f': dy = -45
    if m['step'] == 8: dx = 90 if m['key'] == 'CP15' else 160
    if k == 'CP06': dz = 45
    if k in ('CP09', 'CAM_FL', 'CAM_FR', 'CAM_FL_STEP', 'CAM_FR_STEP', 'W_FPC', 'HW_MAST'): dx = 50; dz += 40
    return (dx, dy, dz)
def L(key, d, txt=None, a=None):
    p = (top(key) if a is None else np.asarray(a)) + np.asarray(eoff(K[key][0])); return (txt or key, p, d)
EXC = lambda m: m['key'] not in WHEELS + ('W_FPC',)
rend.render(items(EXC, eoff, slash_op=0.35), ((1250, -1450, 900), (-20, 0, 230), 30), out + '/02_exploded.png', size=(1800, 1600), labels=[
    L('CP01', (-150, 120), 'CP01 bottom plate', a=(-100, -82, 29)), L('CP06', (-200, -60), 'CP06 battery strap'), L('CP12', (60, 200), 'CP12 IMU base', a=bbc('CP12')),
    L('CP02', (-330, 60), 'CP02 top deck', a=(-120, -32, 89)), L('CP08', (-260, 40), 'CP08 electronics deck', a=(-30, -95, 102)),
    L('CP09', (150, -60), 'CP09 camera mast'), L('CP11b', (-220, -40), 'CP11b box lid', a=(-155, -60, 308)),
    L('CP11f', (-330, 0), 'CP11c-f box walls (4)', a=(-120, -60, 250)), L('CP11a', (-300, 60), 'CP11a box floor', a=(-155, -60, 91)),
    L('CP15', (120, 80), 'CP15 bumper plate', a=(258, -60, 40))], title=None)
print('ok')
# 3 steps
STEPS = {
 1: ('Step 1: Slash drivetrain on CP01', [('CP01 bottom plate', (60, -82, 29), (-200, 150))]),
 2: ('Step 2: everything that sits on CP01', [('57 mm standoffs (5)', (-124, -20, 86), (-200, -60)), ('Motor mount CP03 (print)', top('CP03'), (-120, -170)),
      ('Servo blocks CP05 (print)', top('CP05b'), (60, -190)), ('VESC (zip ties)', top('VESC'), (150, 150)),
      ('IMU on CP12 + isolators', top('CP12'), (-150, 210)), ('Encoder bracket CP14', top('CP14'), (230, 60)), ('26 mm battery posts (2)', (44, 56, 55), (100, -150))]),
 3: ('Step 3: battery + strap CP06', [('CP06 battery strap', top('CP06'), (-200, -150)), ('3S LiPo', top('BA_LIPO') + (40, 0, -5), (150, -150))]),
 4: ('Step 4: top deck CP02', [('CP02 top deck', (60, -32, 89), (150, 150))]),
 5: ('Step 5: electronics deck CP08 + boards', [('CP08 deck', (150, -60, 102), (120, 160)), ('Jetson Orin Nano + carrier', top('JETSON'), (-200, -170)),
      ('STM32 Nucleo', top('NUCLEO'), (-120, 160)), ('Camera HAT', top('HAT'), (180, -120)), ('10 mm M-F standoffs (4)', (-20, -20, 95), (-120, 200))]),
 6: ('Step 6: camera mast', [('CP09 mast', top('CP09'), (150, -100)), ('Mast feet CP10 (print)', top('CP10a'), (220, 120)), ('OV9281 camera (2)', top('CAM_FR_STEP'), (200, 40))]),
 7: ('Step 7: signature box', [('CP11a floor', (-60, -60, 91), (160, 120)), ('8 x 8 corner posts (4)', top('CP11g4'), (220, -140)),
      ('Power board', top('PWR'), (-250, 140)), ('CP11b lid', top('CP11b'), (-200, -100)), ('Walls CP11c-f', (-100, -60, 220), (250, 40))]),
 8: ('Step 8: bumper plate + foam', [('CP15 bumper plate', (258, -60, 58), (-120, -150)), ('EVA foam 55 mm', top('FOAM'), (120, -120))]),
}
CAMS = {1: ((620, -520, 420), (0, 0, 40), 30), 2: ((520, -440, 380), (-10, 0, 40), 30), 3: ((520, -440, 380), (-10, 0, 40), 30),
        4: ((620, -520, 460), (0, 0, 60), 30), 5: ((560, -480, 470), (40, 0, 100), 30), 6: ((560, -480, 420), (80, 0, 140), 30),
        7: ((-420, -620, 520), (-90, 0, 180), 30), 8: ((700, -560, 420), (100, 0, 60), 30)}
for st, (ttl, labs) in STEPS.items():
    hidew = st in (2, 3, 4, 5)
    filt = lambda m, st=st, hidew=hidew: m['step'] <= st and not (hidew and m['key'] in WHEELS)
    fade = lambda m, st=st: m['step'] < st
    rend.render(items(filt, fade=fade), CAMS[st], out + '/step%d.png' % st, labels=labs, title=ttl, size=(1600, 1100))
# 4 top layouts (parallel)
TOPC = lambda c, s: ((c[0], c[1], 1500), (c[0], c[1], 0), 'par', s, (1, 0, 0))
rend.render(items(lambda m: m['step'] in (1, 2, 3) and m['key'] not in WHEELS and (m['kind'] != 'slash' or m['key'] in ('BA_LIPO', 'MO3351R', 'SV2075', 'SG3956')) and m['key'] not in ('CP06',), slash_op=1), ((0, 0, 1500), (0, 0, 0), 'par', 215, (1, 0, 0)), out + '/top_cp01.png', size=(1500, 1700), title='CP01 from above (front is up)', labels=[
    ('Battery 3S LiPo', top('BA_LIPO'), (-80, 420)), ('VESC', top('VESC'), (200, -150)), ('IMU on CP12', top('CP12'), (260, 110)),
    ('Encoder CP14', top('CP14'), (300, 30)), ('Servo + blocks CP05', top('CP05a'), (-60, -200)), ('Motor + mount CP03', top('CP03'), (230, 60)),
    ('57 mm standoff', (-20, -20, 86), (200, 190)), ('Battery post 26 mm', (44, 56, 55), (-90, -110))])
rend.render(items(lambda m: m['step'] in (5, 6) and m['key'] not in ('W_JET', 'W_SIG', 'W_VESC_PWR')), ((65, 0, 1500), (65, 0, 0), 'par', 150, (1, 0, 0)), out + '/top_cp08.png', size=(1500, 1500), title='CP08 from above (front is up)', labels=[
    ('Jetson carrier (4 x M2.5)', top('JET_CARRIER') + (0, 20, 0), (40, 380)), ('STM32 Nucleo (3 x M3)', top('NUCLEO'), (60, 320)),
    ('Camera HAT (4 x M2.5)', top('HAT'), (180, -60)), ('Mast feet CP10 (2)', top('CP10b'), (-200, 60)), ('Camera mast CP09', top('CP09') + (0, 40, 0), (-200, -90))])
print('steps ok')
rend.render(items(lambda m: m['key'] not in ('W_FPC',), slash_op=0.45), ((15, -1500, 150), (15, 0, 150), 'par', 255), out + '/side_layers.png', size=(1800, 1150), title='Side view: the layers (front is right)', labels=[
    ('CP01 bottom plate, top at 29 mm', (20, -82, 28), (-80, 230)), ('CP02 top deck, 89 mm', (160, -32, 88), (90, 170)),
    ('CP08 electronics deck, 102 mm', (150, -95, 101), (50, -150)), ('Cameras, lens ~211 mm high', (115, -80, 211), (120, -90)),
    ('Signature box, top at 308 mm', (-95, -60, 307), (180, -40)), ('Battery + motor: lowest', (-60, 23, 42), (-120, 160)),
    ('57 mm standoffs', (-124, -20, 60), (-200, 60))])
