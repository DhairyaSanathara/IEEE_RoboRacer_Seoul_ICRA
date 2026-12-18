"""RR27 new car - first full assembly from the collected real parts (16 Dec 2026).

Base frame: the rev D car frame (origin on the ground at mid-wheelbase, x forward, y left, z up, mm).
- Slash Ultimate running gear = the team's Slash model (slash_model.py). Traxxas publishes no CAD, so every
  Slash part is PROVISIONAL (estimated geometry) and is named PROV_SLASH_* so it can be swapped after calipering.
- Our plates CP01-CP15 = rev D (unchanged).
- Electronics = the parts actually owned/bought (15 Dec purchase list), from the collected CAD in
  RR27_new_car_real_parts_2026-12-16/parts (RRP numbers in the component names).
Run:  python rr27_newcar_asm.py OUTDIR
"""
import sys, os, json, pickle, math
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np, cadquery as cq
from cq_build import build_part, place
import slash_model as S, rr27_chassis_design as R, rr27_full_car as F
from ref_filter import REF

OUT = sys.argv[1] if len(sys.argv) > 1 else '/home/user/asm/out'
os.makedirs(OUT, exist_ok=True)
PK = '/home/user/pk/out/RR27_new_car_real_parts_2026-12-16/parts'
def cad(rrp, name):
    d = [x for x in os.listdir(PK) if x.startswith(rrp + '_')][0]
    return '%s/%s/1_CAD/%s' % (PK, d, name)

# ------------------------------------------------------------------ helpers
def load(path):
    vals = cq.importers.importStep(path).vals()
    return vals[0] if len(vals) == 1 else cq.Compound.makeCompound(vals)
def rot(s, axis, deg): return s.rotate((0, 0, 0), axis, deg)
def fit(s, cx, cy, z0=None, z1=None, cz=None):
    """move so the bbox is centred on (cx, cy) and its bottom is at z0 (or top at z1, or centre at cz)"""
    b = s.BoundingBox()
    dz = (z0 - b.zmin) if z0 is not None else (z1 - b.zmax) if z1 is not None else (cz - (b.zmin + b.zmax) / 2)
    return s.translate(((cx - (b.xmin + b.xmax) / 2), (cy - (b.ymin + b.ymax) / 2), dz))
def bb(s): b = s.BoundingBox(); return (b.xmin, b.ymin, b.zmin, b.xmax, b.ymax, b.zmax)
def ov(a, b, e=0.0): return all(a[i] < b[i + 3] - e and b[i] < a[i + 3] - e for i in range(3))

# ------------------------------------------------------------------ 1. Slash running gear (PROVISIONAL)
DROP_REF = {'BA_LIPO'}                         # stock LiPo replaced by our drive pack
shapes = {}
for k in set(k for k, *_ in REF):
    s, e = build_part(S.PARTS[k].data()); shapes[k] = s
slash = []
for i, (k, Rm, t, g) in enumerate(REF):
    if k in DROP_REF or shapes.get(k) is None: continue
    slash.append(('PROV_SLASH_%s_%03d' % (k, i), place(shapes[k], Rm, t), S.PARTS[k].color, S.PARTS[k].name, g))

# ------------------------------------------------------------------ 2. our plates CP01-CP15 (rev D)
ours = []
DENS = {'Carbon': 1.55, '7075': 2.81, '6061': 2.70, 'PVC foam': 0.55, 'PETG': 1.27, 'PA12': 1.0, 'TPU': 1.21}
def dens(mat): return next((v for k, v in DENS.items() if k in mat), 2.7)
for p in R.PARTS:
    s, e = build_part(p.data())
    if s is None: continue
    ours.append((p.key, s, p.color, p.name, p.mfg['material']))

# rev D parts we keep (same board / still valid): Nucleo, foam bumper, power button, IMU isolators, deck/mast/box hardware
KEEP_ELEC = {'NUCLEO', 'FOAM', 'PBTN', 'ISO1', 'ISO2', 'ISO3', 'ISO4', 'HW_DECK', 'HW_DECKNUT', 'HW_MAST', 'HW_BOX', 'HW_LOW'}
kept = []
for p, g, res in F.ELEC:
    if p.key not in KEEP_ELEC: continue
    s, e = build_part(p.data())
    if s is not None: kept.append((p.key, s, p.color, p.name, g))

# ------------------------------------------------------------------ 3. collected parts, placed
D2TOP = F.D2TOP                     # CP08 deck top (102)
PTOP = R.PTOP                       # CP01 bottom plate top (29)
x0, x1, hw = F.BOX; zf = F.zf       # signature box x -155..-35, floor top 91
BC = ((x0 + x1) / 2, 0.0)
CB_X, CB_Y = 68.0, -66.0      # compute pack centre
VESC_PAD = 4.0               # foam pads under the VESC case (clear the box-floor screw heads)
BOSCH_DZ = 52.0              # Bosch board level above the shelf (clear of the rear power button)
new = []   # (name, shape, color, rrp, mass_g, note)
def add(name, s, col, rrp, m, note=''): new.append((name, s, col, rrp, m, note))
PCB = (0.05, 0.40, 0.18); BLK = (0.08, 0.08, 0.09); ALU = (0.70, 0.72, 0.75); BLU = (0.12, 0.22, 0.55)

# Jetson Nano B01 on 8 mm standoffs on CP08, where the Orin carrier was (needs new CP08 holes 86 x 58, VERIFY)
jet = fit(load(cad('RRP-060', 'Jetson_Nano_simplified_JetCar.step')), 22.0, 46.0, z0=D2TOP + 8)
add('RRP-060_Jetson_Nano_B01', jet, (0.10, 0.10, 0.11), 'RRP-060', 140, 'on 4 x M2.5 x 8 standoffs; CP08 needs the 86 x 58 Nano hole pattern')
for x, y in [(22 + a, 46 + b) for a in (-43, 43) for b in (-29, 29)]:
    add('RRP-095_standoff_Jetson_%d_%d' % (x, y), cq.Solid.makeCylinder(2.5, 8, cq.Vector(x, y, D2TOP)), ALU, 'RRP-095', 1, '')
jb = bb(jet)
fan = fit(load(cad('RRP-061', 'Cooling-fan-5-V-40-x-40-x-20-Jetson_datasheet_envelope.step')), 22.0, 46.0, z0=jb[5])
add('RRP-061_Jetson_fan_40x40x20', fan, BLK, 'RRP-061', 15, 'on the heatsink (VERIFY: B01 heatsink takes a 40 x 40 fan)')

# 2 x D435i on the CP09 mast front face, optical axis +x, centres y +-60, z 211 (same as the OV9281 pair)
d435 = load(cad('RRP-062', 'D435_robotont_solid.step'))           # width along x, depth along y (0..25)
d435 = rot(d435, (0, 0, 1), -90)                                    # width along y, depth along x
for s, tag in ((1, 'L'), (-1, 'R')):
    c = fit(d435, F.MAST_X + F.MAST_T + 12.5 + 0.5, s * F.CAM_Y, cz=F.CAM_Z)
    add('RRP-062_RealSense_D435i_%s' % tag, c, (0.55, 0.56, 0.58), 'RRP-062', 72, 'on the mast front face; CP09 needs D435i holes (2 x M3 on the back, 45 mm apart) instead of the OV9281 34 x 34')

# BNO085 in the CP13 cradle (replaces the BMI088 board)
ix, iy = R.IMU_C
imu = fit(load(cad('RRP-063', 'Adafruit_4754_BNO085_STEMMA_QT.step')), ix, iy, z0=F.CR_Z0 + 3)
add('RRP-063_BNO085_Adafruit_4754', imu, (0.10, 0.10, 0.45), 'RRP-063', 3, 'cradle pocket was 16.4 x 17.4 for the BMI088: widen to 25.4 x 22.9 (VERIFY which board is owned)')

# Drive pack 3S 5200 hard case: in the stock LiPo position (between the battery posts)
lipo_ref = [place(shapes['BA_LIPO'], Rm, t) for k, Rm, t, g in REF if k == 'BA_LIPO'][0]
lb = bb(lipo_ref)
bat = fit(load(cad('RRP-049', 'Drive-battery-3S-5200-mAh-45C-hard-case_datasheet_envelope.step')), (lb[0] + lb[3]) / 2, (lb[1] + lb[4]) / 2, z0=lb[2])
add('RRP-049_Drive_pack_3S_5200', bat, (0.12, 0.22, 0.55), 'RRP-049', 370, '37 mm tall (VERIFY) vs about 26 mm for the stock pack: check CP06 strap height')

# Compute pack 3S 2500: right side of CP01, behind the old VESC zone
cbat = fit(load(cad('RRP-050', 'Compute-battery-3S-2500-mAh-3C_datasheet_envelope.step')), CB_X, CB_Y, z0=PTOP)
add('RRP-050_Compute_pack_3S_2500', cbat, (0.55, 0.12, 0.12), 'RRP-050', 190, 'strap to CP01 through the old VESC zip-tie slots')

# Signature box: FSESC 6.7 PRO on the box floor, small boards on a printed shelf above it (shelf to design)
vesc = fit(load(cad('RRP-047', 'VESC-motor-controller-FSESC-6-7-PRO-aluminium-ca_datasheet_envelope.step')), BC[0], 0.0, z0=zf + VESC_PAD)
add('RRP-047_FSESC_6.7_PRO_alu_case', vesc, (0.15, 0.30, 0.60), 'RRP-047', 380, 'case 100 x 92 x 22.5 (Flipsky page, VERIFY); fits inside the 114 x 114 box interior')
vt = bb(vesc)[5]
shelf_z = vt + 6
shelf = cq.Solid.makeBox(100, 100, 3, cq.Vector(BC[0] - 50, -50, shelf_z))
for sx in (-1, 1):
    for sy in (-1, 1): shelf = shelf.cut(cq.Solid.makeBox(12, 12, 3, cq.Vector(BC[0] + sx * 44 - 6, sy * 44 - 6, shelf_z)))
add('NEW_shelf_in_signature_box_PROVISIONAL', shelf, (0.10, 0.45, 0.85), '-', 35, 'NEW part to design: PETG shelf on 4 corner clips, 6 mm above the VESC case')
st = shelf_z + 3
for nm, rrp, path, cx, cy, m, col in [
        ('RRP-068_FlySky_FS-iA10B_receiver', 'RRP-068', cad('RRP-068', 'RC-receiver-FlySky-FS-iA10B_datasheet_envelope.step'), BC[0] - 22, 25, 19.3, BLK),
        ('RRP-052_UBEC_5V_7A', 'RRP-052', cad('RRP-052', 'UBEC-5-V-7-A-servo-supply_datasheet_envelope.step'), BC[0] + 27, 28, 20, BLU),
        ('RRP-053_RC_relay_10A', 'RRP-053', cad('RRP-053', 'RC-relay-switch-10-A-kill-chain-layer-3_datasheet_envelope.step'), BC[0] - 20, -25, 15, BLU),
        ('RRP-057_Voltage_sensor_25V', 'RRP-057', cad('RRP-057', 'Battery-voltage-sensor-0-25-V_datasheet_envelope.step'), BC[0] + 25, -5, 3, PCB),
        ('RRP-054_Fuse_holder_1', 'RRP-054', cad('RRP-054', 'Blade-fuse-holder-medium-ATO-PCB-5-A-fuse_datasheet_envelope.step'), BC[0] + 22, -30, 4, (0.9, 0.75, 0.1)),
        ('RRP-054_Fuse_holder_2', 'RRP-054', cad('RRP-054', 'Blade-fuse-holder-medium-ATO-PCB-5-A-fuse_datasheet_envelope.step'), BC[0] + 22, -42, 4, (0.9, 0.75, 0.1))]:
    add(nm, fit(load(path), cx, cy, z0=st), col, rrp, m, 'on the box shelf')
# Bosch BFMC power board: outline unknown -> 80 x 60 x 15 placeholder on a second level
bosch = cq.Solid.makeBox(80, 60, 15, cq.Vector(BC[0] - 40, -30, st + BOSCH_DZ))
add('RRP-051_Bosch_power_board_PLACEHOLDER', bosch, (0.10, 0.35, 0.15), 'RRP-051', 50, 'outline UNKNOWN: placeholder 80 x 60 x 15 until measured (maybe in the BFMC Inventor export)')
# URM37 on the box rear face, looking backwards
urm = load(cad('RRP-067', 'Ultrasonic-sensor-DFRobot-URM37-V5-0_datasheet_envelope.step'))
urm = rot(urm, (0, 1, 0), -90)                                          # +z (transducer side) -> -x
urm = fit(urm, 0, 0, cz=200); ub = bb(urm); urm = urm.translate((x0 - ub[3] - 0.5 - 0, 0, 0))
add('RRP-067_URM37_rear', urm, (0.10, 0.25, 0.55), 'RRP-067', 25, 'on the box rear face, facing back (bracket = RRP-080, to design)')
# status LED on the box top
led = fit(load(cad('RRP-069', 'Status-LED-WS2812B-4x4-module_datasheet_envelope.step')), BC[0], 0, z0=F.BOX_ZT + F.BOX_FT)
add('RRP-069_Status_LED_4x4', led, (0.9, 0.9, 0.9), 'RRP-069', 3, 'on the box top, seen from every side')

# Wheel-speed S1: magnet collar on the front centre shaft (x 44-52, shaft z 48) + SS451A on the CP14 bracket
SZ = S.SHAFT_Z
col = cq.Solid.makeCylinder(10.5, 8, cq.Vector(44, 0, SZ), cq.Vector(1, 0, 0)).cut(cq.Solid.makeCylinder(6.05, 8, cq.Vector(44, 0, SZ), cq.Vector(1, 0, 0)))
for k in range(4):
    a = math.radians(90 * k)
    col = col.cut(cq.Solid.makeCylinder(3.05, 2.2, cq.Vector(48, 8.4 * math.cos(a), SZ + 8.4 * math.sin(a)), cq.Vector(0, math.cos(a), math.sin(a))))
add('RRP-079_Magnet_collar_S1_PROVISIONAL', col, (0.10, 0.45, 0.85), 'RRP-079', 3, 'NEW part: PETG split collar 21 OD; bore 12.1 until the shaft OD is measured')
mag = load(cad('RRP-066', 'magnet_6x2.step'))
for k in range(4):
    a = 90 * k
    m = fit(mag, 0, 0, z0=8.4).rotate((0, 0, 0), (1, 0, 0), a - 90).translate((48, 0, SZ))
    add('RRP-066_Magnet_S1_%d' % k, m, (0.75, 0.75, 0.78), 'RRP-066', 0.42, '')
to92 = load(cad('RRP-065', 'TO-92_Inline_KiCad.step'))
h1 = fit(to92, 48, 0, cz=SZ); _b = bb(h1); h1 = h1.translate((0, -15.35 - _b[1], 0))                   # flat face toward the shaft, 3.4 mm air gap
add('RRP-065_SS451A_S1', h1, BLK, 'RRP-065', 0.3, 'on CP14 bracket; air gap 3.4 mm to the magnets')
# S2: 4 magnets on the outer face of the spur/slipper plate (r 10), hall facing them on a small bracket (to design).
#     The Slash model here is the VXL slipper-clutch layout; the Ultimate has a centre diff instead (PROVISIONAL).
PLATE_FACE = S.SPUR_X - 3.2 - 2.0          # outer face of the -x (rear) plate
for k in range(4):
    a = math.radians(90 * k + 45)
    m = fit(mag, 0, 0, z0=0).rotate((0, 0, 0), (0, 1, 0), -90).translate((PLATE_FACE, 10 * math.cos(a), SZ + 10 * math.sin(a)))
    add('RRP-066_Magnet_S2_%d' % k, m, (0.75, 0.75, 0.78), 'RRP-066', 0.42, 'glued to the spur/centre-diff face (or Traxxas 6538 magnet holder)')
_others = [s_ for n_, s_, *_ in slash] + [s_ for k_, s_, *_ in ours] + [s_ for k_, s_, *_ in kept]
_h = rot(to92, (0, 0, 1), 90); _hb = bb(_h)
h2 = None
for ang in range(0, 360, 15):
    a = math.radians(ang)
    cand = fit(_h, 0, 10 * math.cos(a), cz=SZ + 10 * math.sin(a)); cb = bb(cand)
    cand = cand.translate((PLATE_FACE - 2.0 - 1.5 - cb[3], 0, 0))
    if not any(ov(bb(cand), bb(o)) and cand.intersect(o).Volume() > 0.01 for o in _others):
        h2 = cand; S2_ANG = ang; break
OPEN = []
if h2 is None:
    OPEN.append('S2 hall (RRP-065): no free spot at 1.5 mm from the spur magnets on either face in the provisional Slash transmission model. Not placed. Decide after measuring the real centre diff/gear cover, or use Traxxas 6538/6539 telemetry parts.')
else:
    add('RRP-065_SS451A_S2', h2, BLK, 'RRP-065', 0.3, 'faces the S2 magnets with a 1.5 mm gap at %d deg; needs a small bracket (to design)' % S2_ANG)

# ------------------------------------------------------------------ 4. checks
items = [(n, s, 'slash') for n, s, *_ in slash] + [(k, s, 'ours') for k, s, *_ in ours] + [(k, s, 'kept') for k, s, *_ in kept] + [(n, s, 'new') for n, s, *_ in new]
boxes = {n: bb(s) for n, s, _ in items}
def vol_int(a, b):
    v = 0.0
    for p in (a.Solids() or [a]):
        for q in (b.Solids() or [b]):
            if ov(bb(p), bb(q)):
                try: v += p.intersect(q).Volume()
                except Exception: return -1
    return v
clash = []
newn = [(n, s) for n, s, *_ in new]
for i, (n, s) in enumerate(newn):
    for m, t, kind in items:
        if m == n or (kind == 'new' and [x for x, _ in newn].index(m) <= i): continue
        if not ov(boxes[n], boxes[m], 0.01): continue
        v = vol_int(s, t)
        if v > 0.5 or v < 0: clash.append((n, m, round(v, 1)))
B = np.array(list(boxes.values())); mn, mx = B[:, :3].min(0), B[:, 3:].max(0)
# mass
mass = [('Slash rolling chassis (kept Slash parts incl. motor + servo, est.)', 1650.0, (0, -8, 52))]
for k, s, c, nm, mat in ours:
    cc = cq.Shape.centerOfMass(s); mass.append((k, s.Volume() / 1000 * dens(mat), (cc.x, cc.y, cc.z)))
KM = dict(NUCLEO=40, FOAM=30, PBTN=12)
for k, s, c, nm, g in kept:
    cc = cq.Shape.centerOfMass(s); mass.append((k, KM.get(k, 3.0), (cc.x, cc.y, cc.z)))
for n, s, c, rrp, m, note in new:
    cc = cq.Shape.centerOfMass(s); mass.append((n, m, (cc.x, cc.y, cc.z)))
mass.append(('Wiring, connectors, screws (est.)', 250.0, (0, 0, 90)))
M = sum(m for _, m, _ in mass); G = np.sum([np.array(c) * m for _, m, c in mass], 0) / M
EXPECTED = {('RRP-063_BNO085_Adafruit_4754', 'CP13'): 'CP13 cradle pocket was cut for the 15 x 16 BMI088 board: widen it to 25.4 x 22.9 for the BNO085 (design change)',
            ('RRP-049_Drive_pack_3S_5200', 'CP06'): 'Battery strap CP06 sits about 26 mm above CP01 (stock pack height); the 3S 5200 hard case is about 37 mm: lengthen the 2 battery posts by 12 mm after measuring the pack (design change)'}
design_changes = [dict(parts=[a, b], overlap_mm3=v, fix=EXPECTED[(a, b)]) for a, b, v in clash if (a, b) in EXPECTED]
clash = [c for c in clash if (c[0], c[1]) not in EXPECTED]
res = dict(unexpected_clashes=clash, design_changes_needed=design_changes, open_items=OPEN, envelope_mm=dict(L=round(mx[0] - mn[0], 1), W=round(mx[1] - mn[1], 1), H=round(mx[2] - mn[2], 1), min=mn.round(1).tolist(), max=mx.round(1).tolist()),
           mass_g=round(M), cg_mm=G.round(1).tolist(), counts=dict(slash_provisional=len(slash), our_plates=len(ours), kept_revD=len(kept), collected_parts=len(new)),
           rules=dict(L='511-625', W='266-326', H='<=400', mass='<=5000 g'))
json.dump(res, open(OUT + '/checks.json', 'w'), indent=1)
print(json.dumps(res, indent=1))

# ------------------------------------------------------------------ 5. export: STEP assembly (sub-assemblies) + per-part placed STEP + meshes
def C(c): return cq.Color(*c)
top = cq.Assembly(name='RR27_new_car_assembly_2026-12-16')
a1 = cq.Assembly(name='A_SLASH_running_gear_PROVISIONAL')
for n, s, c, nm, g in slash: a1.add(s, name=n, color=C(c))
a2 = cq.Assembly(name='B_OUR_PLATES_CP01-CP15_revD')
for k, s, c, nm, mat in ours: a2.add(s, name=k, color=C(c))
a3 = cq.Assembly(name='C_ELECTRONICS_AND_SENSORS_collected')
for n, s, c, rrp, m, note in new: a3.add(s, name=n.replace('.', 'p'), color=C(c))
a4 = cq.Assembly(name='D_KEPT_FROM_revD_Nucleo_bumper_hardware')
for k, s, c, nm, g in kept: a4.add(s, name=k, color=C(c))
for a in (a1, a2, a3, a4): top.add(a)
top.save(OUT + '/RR27_new_car_assembly_2026-12-16.step')
meshes = []
for grp, lst in (('slash', [(n, s, c) for n, s, c, *_ in slash]), ('ours', [(k, s, c) for k, s, c, *_ in ours]),
                 ('kept', [(k, s, c) for k, s, c, *_ in kept]), ('new', [(n, s, c) for n, s, c, *_ in new])):
    for n, s, c in lst:
        v, f = s.tessellate(0.25, 0.5)
        meshes.append(dict(key=n, grp=grp, color=c, V=[(p.x, p.y, p.z) for p in v], F=f))
pickle.dump(meshes, open(OUT + '/meshes.pkl', 'wb'))
json.dump([dict(name=n, rrp=rrp, mass_g=m, bbox=[round(x, 1) for x in bb(s)], note=note) for n, s, c, rrp, m, note in new], open(OUT + '/placed_parts.json', 'w'), indent=1)
print('saved')
