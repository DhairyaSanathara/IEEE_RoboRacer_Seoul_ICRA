"""RR27 structural validation engine (16 Dec 2026).
Every load case is derived from mass, speed and geometry in INPUTS; every printed part is checked against the cases.
Units: N, mm, MPa, kg, m/s, g = 9.81 m/s^2.  Status codes: DLP = design-lead package 16 Dec (authority),
DS = datasheet, EST = estimate (must be verified), RULE = ICRA 2027 draft rules, TEST = to be measured by the bench plan."""
import math, json

G = 9.81

# ------------------------------------------------------------------ inputs
# key: (value, unit, label, status, source)
INPUTS = {
    'm_car':     (4.722, 'kg', 'Car mass, nominal (incl. 150 g body allowance)', 'DLP', 'design-lead package sheet 3 (range 4.13-5.55)'),
    'm_design':  (5.0,   'kg', 'Design mass used for all load cases (rule max)', 'RULE', 'General Rules v3.2026-draft: <= 5 kg'),
    'h_cg':      (92.0,  'mm', 'CG height', 'DLP', '110 mm if the 47 mm Traxxas clearance is real'),
    'track':     (253.0, 'mm', 'Track, tyre centre to centre', 'DLP EST', 'master dim G5'),
    'wb':        (324.0, 'mm', 'Wheelbase', 'DS', 'Traxxas 68277-4'),
    'kv':        (3500.0, 'rpm/V', 'Velineon 3500 Kv', 'DS', 'Traxxas'),
    'v_batt':    (11.1,  'V', 'Drive pack nominal (3S)', 'DS', 'purchase list'),
    'pinion':    (15.0,  'T', 'Pinion teeth', 'DLP', 'master dim G15'),
    'spur':      (54.0,  'T', 'Spur teeth', 'DLP EST', 'master dim G14 (VERIFY on the Ultimate)'),
    'diff':      (2.72,  ':1', 'Diff (ring/pinion) ratio', 'EST', 'Slash 4x4 family value (VERIFY)'),
    'tyre_d':    (111.0, 'mm', 'Tyre outside diameter', 'DLP EST', 'master dim G3'),
    'eta_v':     (0.80,  '-', 'Loaded speed fraction of no-load', 'EST', 'typical brushless under load'),
    'v_race':    (8.0,   'm/s', 'Design race speed for a hard wall crash', 'EST', 'indoor 3D track straights; confirm from S1 hall log'),
    'foam_t':    (55.0,  'mm', 'Bumper foam depth', 'DLP', 'master dim D2 (rule >= 50)'),
    'foam_w':    (200.0, 'mm', 'Bumper foam width', 'DLP', 'master dim D4'),
    'foam_h':    (40.0,  'mm', 'Bumper foam height', 'DLP', 'master dim D5 (z 20-60)'),
    'foam_sig':  (0.25,  'MPa', 'EVA foam plateau stress', 'EST', 'EVA 45-60 kg/m3 sheet; measure with weights (test T3)'),
    'foam_eff':  (0.70,  '-', 'Usable crush fraction before bottoming', 'EST', 'typical closed-cell foam densification'),
    's_bumper':  (8.0,   'mm', 'Stroke of stock bumper/skid after foam bottoms', 'EST', 'plastic skid flex'),
    'h_jump':    (0.43,  'm', 'Worst ramp drop height (organiser jumbo ramp)', 'EST', 'organiser sim track iv26: jumbo 0.43, jump 0.30, mini 0.17'),
    's_susp':    (50.0,  'mm', 'Usable suspension travel (wheel)', 'EST', 'Slash Ultimate GTR shocks (measure)'),
    's_tyre':    (8.0,   'mm', 'Tyre deflection at bottom-out', 'EST', ''),
    'k_peak':    (2.0,   '-', 'Peak / average deceleration (spring + damper, foam)', 'EST', 'linear spring -> 2.0'),
    'v_slap':    (1.5,   'm/s', 'Chassis slap speed when suspension bottoms (nose-first)', 'EST', 'video at 240 fps (test T4)'),
    's_slap':    (5.0,   'mm', 'Stroke of skid + ply at chassis slap', 'EST', ''),
    'v_roll':    (3.0,   'm/s', 'Box-top contact speed in a tumble', 'EST', 'video (test T5)'),
    's_roll':    (6.0,   'mm', 'Stroke of box top + turf at tumble contact', 'EST', ''),
    'f_meff':    (0.5,   '-', 'Effective mass fraction at the contact point in a tumble', 'EST', 'rigid body rotating about a far contact'),
    'mu':        (1.2,   '-', 'Tyre friction (carpet / turf)', 'EST', 'measure with tilt or pull test (T8)'),
    'a_bump':    (3.0,   'g', 'Vertical bump load while cornering (curbs, wave panel)', 'EST', 'IMU log'),
    'i_max':     (90.0,  'A', 'VESC motor current limit', 'DLP', 'sets the 0.237 N.m rule torque'),
    'servo_t':   (0.88,  'N.m', 'Servo stall torque (Traxxas 2075R, 6 V)', 'DS EST', '125 oz-in'),
}
V = {k: v[0] for k, v in INPUTS.items()}

# ------------------------------------------------------------------ load cases
LC = []
def lc(i, name, value, unit, derivation, use, req_sf, direction):
    LC.append(dict(id=i, name=name, value=value, unit=unit, derivation=derivation, use=use, req_sf=req_sf, dir=direction))

m = V['m_design']
# speed
ratio = V['spur'] / V['pinion'] * V['diff']
rpm_nl = V['kv'] * V['v_batt']
v_top = rpm_nl * V['eta_v'] / ratio / 60 * math.pi * V['tyre_d'] / 1000
shaft_rpm = rpm_nl * V['eta_v'] / (V['spur'] / V['pinion'])
TOP = dict(ratio=ratio, rpm_nl=rpm_nl, v_top=v_top, shaft_rpm=shaft_rpm)

# LC1 wall crash
A_f = V['foam_w'] * V['foam_h']
F_foam = V['foam_sig'] * A_f
s_foam = V['foam_eff'] * V['foam_t']
E_foam = F_foam * s_foam / 1000
a_foam = F_foam / m / G
v_foam = math.sqrt(2 * E_foam / m)
E_race = 0.5 * m * V['v_race'] ** 2
F_hard = (E_race - E_foam) / (V['s_bumper'] / 1000) if E_race > E_foam else F_foam
a_hard_rigid = F_hard / m / G
lc('LC1a', 'Wall crash within foam capacity', round(a_foam * 1.2, 0), 'g',
   'Foam plateau force F = sigma_p x A = %.2f MPa x %.0f mm2 = %.0f N. Usable stroke %.0f%% x %.0f = %.1f mm, energy %.0f J. '
   'Deceleration while crushing = F/m = %.0f g; x1.2 for plateau rise = %.0f g. Foam alone stops the car up to v = sqrt(2E/m) = %.1f m/s.'
   % (V['foam_sig'], A_f, F_foam, V['foam_eff'] * 100, V['foam_t'], s_foam, E_foam, a_foam, a_foam * 1.2, v_foam),
   'Every horizontal-forward check. Happens every session: no damage allowed.', 1.5, 'x (forward)')
A_C1 = 50.0  # rounded design value
lc('LC1b', 'Hard wall crash at %.0f m/s (foam bottoms out)' % V['v_race'], round(a_hard_rigid, 0), 'g (rigid upper bound)',
   'Kinetic energy 1/2 m v2 = %.0f J; foam takes %.0f J; the rest (%.0f J) goes into %.0f mm of skid/bumper flex: F = %.0f N, a = %.0f g at a rigid chassis. '
   'Mounted parts see less because every joint flexes: design value 100 g on parts (confirm with the ADXL375 crash log, test T6).'
   % (E_race, E_foam, E_race - E_foam, V['s_bumper'], F_hard, a_hard_rigid),
   'Crash survival: part may crack but must not let its device go (SF >= 1.0).', 1.0, 'x, y (any horizontal)')
A_C2 = 100.0
# LC2 ramp landing
vz = math.sqrt(2 * G * V['h_jump'])
s_l = (V['s_susp'] + V['s_tyre']) / 1000
a_avg = vz ** 2 / (2 * s_l)
a_land = (V['k_peak'] * a_avg + G) / G
lc('LC2a', 'Flat landing from the %.2f m ramp' % V['h_jump'], round(a_land, 1), 'g',
   'Vertical impact speed sqrt(2 g h) = %.2f m/s, stopped over suspension + tyre %.0f mm: average %.1f g; x%.1f peak (spring) + 1 g = %.1f g. '
   'From the 0.30 m jump: %.1f g; from the 0.17 m mini ramp: %.1f g.'
   % (vz, s_l * 1000, a_avg / G, V['k_peak'], a_land,
      (V['k_peak'] * (2 * G * 0.30) / (2 * s_l) + G) / G, (V['k_peak'] * (2 * G * 0.17) / (2 * s_l) + G) / G),
   'Repeated every lap: fatigue allowable (30% of strength), SF >= 1.0 on that.', 1.0, '-z (down)')
A_L = 16.0
a_slap = (V['k_peak'] * V['v_slap'] ** 2 / (2 * V['s_slap'] / 1000) + G) / G
lc('LC2b', 'Nose-first landing / suspension bottom-out', round(a_slap, 0), 'g',
   'After the shocks bottom, the chassis slaps at %.1f m/s over %.0f mm: %.0f m/s2 average x%.1f + 1 g = %.0f g.'
   % (V['v_slap'], V['s_slap'], V['v_slap'] ** 2 / (2 * V['s_slap'] / 1000), V['k_peak'], a_slap),
   'Occasional: SF >= 1.5 on design allowable.', 1.5, '-z (down)')
A_B = 45.0
# LC3 rollover
m_eff = V['f_meff'] * m
F_roll = m_eff * V['v_roll'] ** 2 / (2 * V['s_roll'] / 1000) * 1.5
a_roll = F_roll / m / G
lc('LC3', 'Rollover / tumble onto the signature box top', round(a_roll, 0), 'g (upside down)',
   'Effective mass at the box top %.0f%% x m = %.1f kg, contact speed %.1f m/s, stroke %.0f mm: F = m_eff v2 / 2s x1.5 peak = %.0f N on the box top (%.0f N per corner post). '
   'Every part above the deck is thrown towards its own roof: a = F/m = %.0f g, i.e. a pull-OFF load on every tray.'
   % (V['f_meff'] * 100, m_eff, V['v_roll'], V['s_roll'], F_roll, F_roll / 4, a_roll),
   'Occasional: SF >= 1.2. Clips, zip ties and Velcro alone fail this case.', 1.2, '+z (up), and y')
A_R = 60.0
# LC4 cornering
a_y = min(V['mu'], V['track'] / (2 * V['h_cg']))
dFz = m * a_y * G * V['h_cg'] / V['track']
lc('LC4', 'Cornering at the grip / rollover limit', round(a_y, 2), 'g lateral (+%.0f g vertical bumps)' % V['a_bump'],
   'Lateral limit = min(mu, track/(2h)) = min(%.2f, %.2f) = %.2f g. Load transfer m a h / t = %.0f N per axle pair. Combined with %.0f g vertical from curbs and wave panels.'
   % (V['mu'], V['track'] / (2 * V['h_cg']), a_y, dFz, V['a_bump']),
   'Sustained in every corner: fatigue/creep allowable, SF >= 1.0.', 1.0, 'y + z')
# LC5 braking / acceleration
kt = 9.55 / V['kv']
T_m = kt * V['i_max']
F_wheel = T_m * ratio * 0.9 / (V['tyre_d'] / 2000)
a_x = min(F_wheel / m / G, V['mu'])
lc('LC5', 'Braking and acceleration', round(max(a_x, V['mu']), 2), 'g longitudinal',
   'Motor torque Kt x I = (9.55/%.0f) x %.0f A = %.3f N.m; at the wheels x ratio %.2f x 0.9 = %.0f N -> %.2f g drive. Brake on all 4 wheels can reach mu g = %.2f g. Design %.2f g.'
   % (V['kv'], V['i_max'], T_m, ratio, F_wheel, F_wheel / m / G, V['mu'], max(a_x, V['mu'])),
   'Sustained: fatigue allowable, SF >= 1.0.', 1.0, 'x')
# LC6 motor torque reaction
r_p = 0.8 * V['pinion'] / 2
F_t = T_m / (r_p / 1000)
lc('LC6', 'Motor torque reaction + gear mesh force', round(T_m, 3), 'N.m (x2 for current overshoot)',
   'Reaction torque on the motor mount = %.3f N.m (rule cap 0.237 +10%%). Pinion pitch radius 0.8 x %d / 2 = %.1f mm: tangential force %.0f N, separating force %.0f N (20 deg). '
   'Doubled for VESC current overshoot on a stalled start: %.2f N.m. Plus motor heat: can up to 80 C.'
   % (T_m, V['pinion'], r_p, F_t, F_t * math.tan(math.radians(20)), 2 * T_m),
   'Motor mount only. Heat governs, not force.', 2.0, 'about motor axis')
# LC7 vibration
v8 = V['v_race']
f_wheel = v8 / (math.pi * V['tyre_d'] / 1000)
f_shaft = f_wheel * V['diff']
f_motor = f_shaft * V['spur'] / V['pinion']
f_terrain = (v8 / 0.30, v8 / 0.20)
lc('LC7', 'Vibration (forcing frequencies at %.0f m/s)' % v8, round(f_shaft, 0), 'Hz (centre shaft)',
   'Wheel %.0f Hz, centre shaft %.0f Hz, motor %.0f Hz (mechanical), wave/turf panels at 0.2-0.3 m pitch %.0f-%.0f Hz. '
   'Rule used: a mount carrying a camera or IMU needs its first natural frequency > 150 Hz (above 1.5x the shaft and well above the terrain band) and not within +/-15%% of the motor line.'
   % (f_wheel, f_shaft, f_motor, f_terrain[0], f_terrain[1]),
   'Frequency study for camera pod, IMU cradle, hall bracket, Jetson tray.', None, '-')
F_MIN = 150.0
# LC8 clamping
K_nut = 0.2
def preload(T, d): return T / (K_nut * d / 1000)
A_w7 = math.pi / 4 * (7 ** 2 - 3.2 ** 2)
A_w9 = math.pi / 4 * (9 ** 2 - 3.2 ** 2)
A_h = math.pi / 4 * (5.5 ** 2 - 3.2 ** 2)
CLAMP = []
for T in (0.3, 0.4, 0.6, 0.8):
    F = preload(T, 3)
    CLAMP.append(dict(T=T, F=F, s_head=F / A_h, s_w7=F / A_w7, s_w9=F / A_w9))
lc('LC8', 'Screw clamping on printed parts (M3)', 0.4, 'N.m max torque',
   'Preload F = T / (K d), K = 0.2: 0.4 N.m -> %.0f N. Bearing stress under a bare SHCS head (%.1f mm2) %.0f MPa (crushes PETG); on a 7 mm washer %.0f MPa; on a 9 mm DIN 9021 washer %.0f MPa. '
   'PETG holds about 12 MPa long-term without creeping loose: use 9 mm washers or metal compression sleeves, 0.4 N.m max.'
   % (CLAMP[1]['F'], A_h, CLAMP[1]['s_head'], CLAMP[1]['s_w7'], CLAMP[1]['s_w9']),
   'Every screwed joint on plastic.', None, '-')
# LC9 servo reaction
lc('LC9', 'Steering servo reaction (wheel hits wall, servo back-driven)', round(V['servo_t'] * 1.5, 2), 'N.m',
   'Stall %.2f N.m x1.5 back-drive through the servo saver = %.2f N.m, reacted by the two servo blocks 47 mm apart: %.0f N per block.'
   % (V['servo_t'], V['servo_t'] * 1.5, V['servo_t'] * 1.5 / 0.047),
   'Servo blocks CP05.', 2.0, 'about servo axis')

# ------------------------------------------------------------------ materials (MPa, GPa, C)
# nominal = typical good print; design = nominal x 0.75 process knock-down; fatigue = 0.30 x nominal
MAT = {
    'PETG':  dict(name='PETG (Creality CR-PETG, bought)', E=1.7, rho=1.27, sxy=40.0, sz=20.0, hdt=68, tmax=55,
                  src='Prusament PETG TDS: 39-42 MPa yield, 1.7-1.8 GPa, HDT 68 C @1.8 MPa. Z (layer bond) taken as 50% of XY: printed-PETG literature range 40-70%. VERIFY by coupon test T1.'),
    'TPU':   dict(name='TPU 95A (Numakers, bought)', E=0.03, rho=1.21, sxy=8.0, sz=6.0, hdt=60, tmax=50,
                  src='Breaks at 25-35 MPa but at 400%+ strain; usable working stress before it deforms visibly ~8 MPa. Energy absorber, not a structure.'),
    'PA-CF': dict(name='PA-CF (PA6/PA12 + carbon fibre) - NOT bought yet', E=5.0, rho=1.15, sxy=70.0, sz=25.0, hdt=150, tmax=100,
                  src='Typical PA-CF TDS: 60-90 MPa, 4-7 GPa XY; Z 30-40% of XY. Needs hardened nozzle, dry filament, enclosure.'),
    'Al6061': dict(name='Aluminium 6061-T6', E=69.0, rho=2.70, sxy=240.0, sz=240.0, hdt=200, tmax=150, src='Yield 240-276 MPa'),
    'CF':    dict(name='Carbon fibre plate 3K twill', E=50.0, rho=1.55, sxy=500.0, sz=500.0, hdt=120, tmax=100, src='Typical CF sheet, VERIFY'),
    'PVC':   dict(name='PVC foam board 3 mm (box panels)', E=0.8, rho=0.5, sxy=12.0, sz=12.0, hdt=60, tmax=55, src='Forex-type 0.5 g/cc, VERIFY'),
}
KD = 0.75   # process knock-down
KF = 0.30   # fatigue / creep fraction
for k, mt in MAT.items():
    if k in ('Al6061', 'CF'):
        mt['dxy'] = mt['sxy'] / 1.0; mt['dz'] = mt['sz']; mt['fxy'] = mt['sxy'] * 0.4; mt['fz'] = mt['fxy']
    else:
        mt['dxy'] = mt['sxy'] * KD; mt['dz'] = mt['sz'] * KD; mt['fxy'] = mt['sxy'] * KF; mt['fz'] = mt['sz'] * KF
INSERT = dict(M3=dict(nom=800.0, design=400.0, src='Sculpteo M3 short brass heat-set in PA12: 813 N; threaded-insert white paper avg 1304 N. Design = 50% for hobby install in PETG. VERIFY T2.'),
              M25=dict(nom=560.0, design=280.0, src='scaled 0.7 x M3'))

# ------------------------------------------------------------------ parts
# Geometry is the PLAN (sibling thread RR27-M list + design-lead package); every value is VERIFY against the SLDPRT.
# m_dev g carried, m_p g part, h mm CG height above the fixing plane, a mm lever arm between fixing rows (worst direction),
# n fixings, fix: 'insert' | 'thumb' (screw through part into metal nut) | 'clip' | 'zip',
# root: (b, t) mm of the critical wall/leg resisting the overturning moment, orient: 'xy' (bending in layer plane) or 'z' (across layers),
# temp C service, freq: None or (E-key, I mm4, L mm) cantilever.
PARTS = [
 dict(id='RR27-M-01', name='Jetson Nano tray + fan', mat='PETG', m_dev=155, m_p=45, h=22, a=58, n=4, fix='insert25', root=(80, 3), orient='xy', temp=50, shape='tray',
      note='Jetson on 4 x M2.5 inserts (86 x 58); tray to deck 2 thumb screws. Fan blows down onto the tray: keep 15 mm air gap.'),
 dict(id='RR27-M-02', name='Camera pod, 2 x D435i (PETG as drawn)', mat='PETG', m_dev=144, m_p=70, h=106, a=40, n=4, fix='thumb', root=(40, 2.4), orient='z', temp=40,
      shape='box', freq=('box', 20, 30, 2.4, 106), note='Cameras at z 211, deck at ~105. Spine assumed a 30 x 20 printed box, 2.4 walls, printed upright (layers horizontal).'),
 dict(id='RR27-M-02b', name='Camera pod, PA-CF spine printed lying down', mat='PA-CF', m_dev=144, m_p=60, h=106, a=40, n=4, fix='thumb', root=(40, 3.0), orient='xy', temp=40,
      shape='box', freq=('box', 24, 36, 3.0, 106), note='Same pod, spine 36 x 24 walls 3.0, printed on its back so bending runs along the layers.'),
 dict(id='RR27-M-02c', name='Camera pod on 20x20 Al extrusion spine + printed clamps', mat='Al6061', m_dev=144, m_p=90, h=106, a=40, n=4, fix='thumb', root=(20, 20), orient='xy', temp=40,
      shape='box', sec=(7000, 10, 150), freq=('I', 7000, 106), note='2020 extrusion I ~ 7,000 mm4 (VERIFY profile); cameras on printed PETG clamps with dowels.'),
 dict(id='RR27-M-03', name='Nucleo-64 tray', mat='PETG', m_dev=40, m_p=25, h=12, a=60, n=3, fix='insert', root=(70, 3), orient='xy', temp=40, shape='tray', note=''),
 dict(id='RR27-M-04', name='BNO085 cradle (rigid, per team decision 13 Dec)', mat='PETG', m_dev=3, m_p=9, h=8, a=20, n=2, fix='insert', root=(25, 3), orient='xy', temp=40, shape='tray',
      freq=('I', 25 * 3 ** 3 / 12, 8), note='Planned as ISOLATED in the CAD thread: conflicts with the team decision to mount the IMU rigidly. Decide before printing.'),
 dict(id='RR27-M-05', name='FSESC 6.7 PRO tray (PETG as drawn)', mat='PETG', m_dev=380, m_p=50, h=14, a=90, n=4, fix='insert', root=(92, 3), orient='xy', temp=75, shape='tray',
      note='Case reaches 60-85 C at race current inside the box: PETG softens (HDT 68 C).'),
 dict(id='RR27-M-05z', name='FSESC held by 2 zip ties on foam (current CAD I18)', mat='PETG', m_dev=380, m_p=10, h=14, a=90, n=2, fix='zip', root=(92, 3), orient='xy', temp=75, shape='tray',
      note='Zip tie 4.8 mm = 18 kg rated (176 N) but cuts on the case edge: design 90 N each.'),
 dict(id='RR27-M-06', name='Bosch power board tray', mat='PETG', m_dev=50, m_p=30, h=10, a=60, n=4, fix='insert', root=(60, 3), orient='xy', temp=50, shape='tray', note='Outline unknown (VERIFY).'),
 dict(id='RR27-M-07', name='Box shelf: receiver, UBEC, relay, fuses, V-sensor (4 snap clips as drawn)', mat='PETG', m_dev=65, m_p=35, h=10, a=100, n=4, fix='clip', root=(100, 3), orient='xy', temp=55, shape='tray',
      note='Snap clip retention ~15 N each (design).'),
 dict(id='RR27-M-07s', name='Box shelf on 4 screws into the corner posts', mat='PETG', m_dev=65, m_p=35, h=10, a=100, n=4, fix='thumb', root=(100, 3), orient='xy', temp=55, shape='tray', note=''),
 dict(id='RR27-M-08', name='URM37 rear bracket', mat='PETG', m_dev=25, m_p=10, h=20, a=30, n=2, fix='thumb', root=(30, 3), orient='xy', temp=40,
      note='Bolts through the 3 mm PVC rear panel: washers both sides (PVC pull-through governs).'),
 dict(id='RR27-M-09', name='Status LED mount', mat='PETG', m_dev=3, m_p=4, h=5, a=20, n=2, fix='insert', root=(20, 2), orient='xy', temp=40, shape='tray', note=''),
 dict(id='RR27-M-10', name='Hall S1 bracket (SS451A)', mat='PETG', m_dev=1, m_p=4, h=20, a=14, n=2, fix='insert', root=(10, 3), orient='xy', temp=50,
      freq=('I', 10 * 3 ** 3 / 12, 20), note='Gap 2-3 mm to the magnets must hold to +/-0.5 mm. Print lying flat so the arm bends along the layers.'),
 dict(id='RR27-M-11', name='S1 split magnet collar (2 x M2 clamp)', mat='PETG', m_dev=1.6, m_p=3, h=0, a=12, n=2, fix='collar', root=(8, 2.5), orient='xy', temp=50,
      note='Spins at the centre-shaft speed; clamp preload creeps: re-torque after the first run, nyloc nuts.'),
 dict(id='RR27-M-12', name='Drive pack end stop (PETG, printed upright as drawn)', mat='PETG', m_dev=370, m_p=8, h=18, a=8, n=2, fix='thumb', root=(30, 8), orient='z', temp=45,
      note='Pack 370 g pushes on the stop in a frontal crash. Printed standing up, the bending pulls the layers apart.'),
 dict(id='RR27-M-12b', name='Drive pack end stop printed on its side + 3 mm TPU pad', mat='PETG', m_dev=370, m_p=10, h=18, a=8, n=2, fix='thumb', root=(30, 10), orient='xy', temp=45, note=''),
 dict(id='RR27-M-13', name='Drive pack strap (Velcro through slots + CF strap, 2 thumb screws)', mat='CF', m_dev=370, m_p=6, h=18, a=160, n=2, fix='thumb', root=(25, 2), orient='xy', temp=45, shape='strap',
      note='Rollover throws the pack against the strap.'),
 dict(id='RR27-M-14', name='Compute pack holder + strap', mat='PETG', m_dev=190, m_p=20, h=15, a=100, n=2, fix='thumb', root=(25, 4), orient='xy', temp=40, shape='strap', note='Printed PETG strap 25 x 4 lying flat, or Velcro + CF like M-13.'),
 dict(id='RR27-M-15', name='XT60 holder', mat='PETG', m_dev=60, m_p=6, h=8, a=20, n=2, fix='insert', root=(20, 3), orient='xy', temp=50, shape='tray',
      note='m_dev here = 60 N unplug pull expressed as an equivalent 60 g x 100 g; holder must take the pull, not the solder joints.'),
 dict(id='RR27-M-16', name='Cable clips and guides (TPU)', mat='TPU', m_dev=10, m_p=2, h=5, a=10, n=1, fix='insert', root=(8, 2), orient='xy', temp=50, shape='flex', note=''),
 dict(id='RR27-M-17', name='Antenna tube mounts (TPU)', mat='TPU', m_dev=2, m_p=2, h=40, a=10, n=1, fix='insert', root=(8, 3), orient='xy', temp=40, shape='flex', note='Meant to bend in a tumble.'),
 dict(id='RR27-M-18', name='Bumper foam carrier: flat 3 mm plate, 2 centre screws (as CP15)', mat='PETG', m_dev=0, m_p=20, h=0, a=40, n=2, fix='thumb', root=(40, 3), orient='xy', temp=40,
      bumper=dict(span=80), note='Foam load 2.0 kN spread over 200 mm; wings overhang 80 mm past the screws.'),
 dict(id='RR27-M-18b', name='Bumper foam carrier: 40 x 35 ribbed C-beam + 2 extra screws into the Traxxas bumper at y +/-60', mat='PETG', m_dev=0, m_p=45, h=0, a=120, n=4, fix='thumb', root=(40, 3), orient='xy', temp=40,
      bumper=dict(span=40, Z=2 * 3 * 35 ** 2 / 6 + 40 * 3 ** 2 / 6), note='Ribs 3 mm x 35 deep top and bottom; overhang cut to 40 mm by the outer screws.'),
 dict(id='RR27-M-19', name='Body quick-release posts (TPU)', mat='TPU', m_dev=40, m_p=5, h=40, a=10, n=1, fix='insert', root=(10, 10), orient='xy', temp=40, shape='flex', note='155 g shell on 4 posts; posts are the intended break link.'),
 dict(id='CP03p', name='Motor mount CP03 IF printed (PETG)', mat='PETG', m_dev=181, m_p=30, h=30, a=25, n=2, fix='insert', root=(40, 5), orient='xy', temp=80,
      note='Motor can 60-80 C at race pace; mount is also its heat sink.'),
 dict(id='CP03', name='Motor mount CP03 in 6061 (as designed)', mat='Al6061', m_dev=181, m_p=42, h=30, a=25, n=2, fix='metal', root=(40, 5), orient='xy', temp=80, note='Keep metal.'),
 dict(id='CP05p', name='Servo blocks CP05a/b IF printed (PETG, inserts)', mat='PETG', m_dev=60, m_p=8, h=10, a=47, n=2, fix='insert', root=(12, 10), orient='xy', temp=45, servo=True, note=''),
 dict(id='CP10p', name='Mast foot blocks CP10 IF printed (PETG), screws all on x = 85', mat='PETG', m_dev=334, m_p=20, h=80, a=12, n=4, fix='insert', root=(18, 16), orient='z', temp=40,
      note='Screws on one line: fore-aft moment is carried only by the 18 mm block heel.'),
 dict(id='CP11gp', name='Signature box corner posts IF printed (PETG 8 x 8)', mat='PETG', m_dev=0, m_p=8, h=0, a=0, n=0, fix='post', root=(8, 8), orient='z', temp=55, post=dict(L=216), note=''),
 dict(id='CP11g', name='Signature box corner posts 6061 8 x 8 (as designed)', mat='Al6061', m_dev=0, m_p=34, h=0, a=0, n=0, fix='post', root=(8, 8), orient='xy', temp=55, post=dict(L=216), note=''),
]

CASES = [  # id, accel g, kind: 'lat' (overturning moment about the fixings) | 'pull' (pulls part off its fixings) , material allowable to use, required SF
    ('LC2a landing', A_L, 'pull_down', 'fatigue', 1.0),
    ('LC4/5 corner+brake', 1.3, 'lat', 'fatigue', 1.0),
    ('LC1a foam crash', A_C1, 'lat', 'design', 1.5),
    ('LC2b bottom-out', A_B, 'pull_down', 'design', 1.5),
    ('LC3 rollover', A_R, 'pull', 'design', 1.2),
    ('LC1b hard crash', A_C2, 'lat', 'design', 1.0),
]

def fix_cap(p):
    f = p['fix']
    if f == 'insert': return INSERT['M3']['design']
    if f == 'insert25': return INSERT['M25']['design']
    if f == 'thumb':  # screw through printed part into metal nut: washer pull-through of the printed floor (shear across thickness, XY shear 0.6)
        t = max(p['root'][1], 3); mt = MAT[p['mat'] if p['mat'] in ('PETG','PA-CF','TPU') else 'PETG']
        return min(math.pi * 9 * t * 0.6 * mt['dxy'], 1500.0)
    if f == 'clip': return 15.0
    if f == 'zip': return 90.0
    if f == 'metal': return 1500.0
    if f == 'collar': return 375.0
    return 1e9

def allow(mt, orient, kind):
    if kind == 'fatigue': return mt['fxy'] if orient == 'xy' else mt['fz']
    return mt['dxy'] if orient == 'xy' else mt['dz']

def section(p):
    """(Z mm3, A mm2) of the critical section."""
    if p.get('sec'): return p['sec'][0] / p['sec'][1], p['sec'][2]
    if p.get('shape') == 'box' and p.get('freq', (None,))[0] == 'box':
        _, bb, dd, tt, L = p['freq']
        I = (bb * dd ** 3 - (bb - 2 * tt) * (dd - 2 * tt) ** 3) / 12
        return I / (dd / 2), bb * dd - (bb - 2 * tt) * (dd - 2 * tt)
    b, t = p['root']
    return b * t ** 2 / 6, b * t

def check(p):
    mt = MAT[p['mat']]
    mass = (p['m_dev'] + p['m_p']) / 1000.0
    res = []
    for cid, g, kind, akind, req in CASES:
        F = mass * g * G
        b, t = p['root']
        sa = allow(mt, p['orient'], akind)
        detail = ''
        if p.get('bumper'):
            if not cid.startswith('LC1'): continue
            w = F_foam / V['foam_w']            # N/mm
            if cid.startswith('LC1b'): w = w * 1.0  # foam at plateau either way; bottomed impact goes into the skid
            L = p['bumper']['span']
            M = w * L ** 2 / 2
            Z = p['bumper'].get('Z', b * t ** 2 / 6)
            sig = M / Z
            sf_s = sa / sig
            T = F_foam / p['n']
            sf_f = fix_cap(p) / T
            detail = 'w %.0f N/mm, overhang %d mm: M %.1f N.m, Z %.0f mm3, sigma %.1f MPa; screw load %.0f N' % (w, L, M / 1000, Z, sig, T)
        elif p.get('post'):
            if not cid.startswith('LC3'): continue
            Fp = F_roll / 4
            I = b ** 4 / 12
            Pcr = math.pi ** 2 * mt['E'] * 1000 * I / p['post']['L'] ** 2
            sig = Fp / (b * b)
            sf_s = min(Pcr / Fp, sa / sig)
            sf_f = 99
            detail = 'post load %.0f N, Euler (pinned) %.0f N, stress %.1f MPa' % (Fp, Pcr, sig)
        elif p.get('servo'):
            Tq = V['servo_t'] * 1.5
            Fs = Tq / (p['a'] / 1000) + F / 2
            sig = Fs * p['h'] / (b * t ** 2 / 6) + Fs / (b * t)
            sf_s = sa / sig
            sf_f = fix_cap(p) / (Fs / 1)
            detail = 'servo reaction %.0f N per block' % Fs
        elif p['fix'] == 'collar':
            if cid != 'LC2a landing': continue
            w = shaft_rpm * 2 * math.pi / 60
            Fm = 0.4e-3 * 8.4e-3 * w ** 2
            sig = Fm / (b * t)      # magnet pocket wall shear-ish
            sf_s = sa / sig
            sf_f = fix_cap(p) * 0.3 * 2 * 6e-3 / (1e-6 * 3e-3 * (w / 0.05))  # hold torque vs accel torque (shaft accel 0->w in 0.05 s)
            detail = 'shaft %.0f rpm at top speed; magnet pull %.1f N; clamp hold torque %.2f N.m' % (shaft_rpm, Fm, fix_cap(p) * 0.3 * 2 * 6e-3)
        else:
            Z, A = section(p)
            shp = p.get('shape', 'bracket')
            if kind == 'lat':
                M = F * p['h']
                T = M / (p['a'] * max(p['n'] / 2, 1)) if p['a'] else F
                sig = (M / Z if p['h'] else 0) + F / A
                detail = 'F %.0f N, M %.2f N.m, fixing tension %.0f N each' % (F, M / 1000, T)
            elif kind == 'pull':
                T = F / max(p['n'], 1)
                M = F * p['h'] * 0.5           # rollover also side-loads
                sig = F / A + (M / Z if p['h'] else 0)
                detail = 'F %.0f N pulling off, %.0f N per fixing' % (F, T)
            else:  # pull_down: pushes the part onto its seat; fixings only see rebound (half)
                T = 0.5 * F / max(p['n'], 1)
                M = 0.3 * F * p['h']  # landing at an angle
                sig = F / A + (M / Z if p['h'] else 0)
                detail = 'F %.0f N, rebound %.0f N per fixing' % (F, T)
            if shp == 'tray':
                sig = 0   # flat tray on the deck: the fixings govern, not wall bending
            if shp == 'strap':
                if kind == 'lat': continue   # end stops take horizontal loads
                Mb = F * p['a'] / 8           # pack load spread along the strap span
                sig = Mb / Z
                detail = 'pack load %.0f N on a %d mm strap span: M %.1f N.m, sigma %.0f MPa; %.0f N per screw' % (F, p['a'], Mb / 1000, sig, T)
            if shp == 'flex':
                sig = 0   # TPU parts are meant to bend: only the fixing is checked
            sf_s = sa / sig if sig else 99
            sf_f = fix_cap(p) / T if T else 99
            if p['fix'] in ('thumb',) and shp == 'tray' and kind == 'lat':
                peg = (F / 2) / (math.pi / 4 * 3 ** 2)
                pk = (mt['dz'] * 0.6) / peg
                detail += '; if pegs are printed Ø3: shear %.1f MPa across layers (SF %.1f), steel dowels remove the issue' % (peg, pk)
        sf = min(sf_s, sf_f)
        res.append(dict(case=cid, g=g, req=req, sf_sec=round(sf_s, 2), sf_fix=round(sf_f, 2), sf=round(sf, 2), ok=sf >= req, detail=detail))
    out = dict(res=res)
    # temperature
    out['temp_ok'] = p['temp'] <= mt['tmax']
    # frequency
    if p.get('freq'):
        fq = p['freq']
        E = mt['E'] * 1000.0
        if fq[0] == 'box':
            _, bb, dd, tt, L = fq
            I = (bb * dd ** 3 - (bb - 2 * tt) * (dd - 2 * tt) ** 3) / 12
        else:
            _, I, L = fq
        m_eff = (p['m_dev'] + 0.24 * p['m_p']) / 1000.0
        k = 3 * E * I / L ** 3 * 1000  # N/m
        f = math.sqrt(k / m_eff) / (2 * math.pi)
        need = F_MIN if p['m_dev'] > 2 else 300
        out['freq'] = dict(I=I, f=f, need=need, ok=f >= need)
    worst = min(res, key=lambda r: r['sf'] / r['req']) if res else None
    ok = all(r['ok'] for r in res) and out['temp_ok'] and out.get('freq', {}).get('ok', True)
    out['worst'] = worst
    out['verdict'] = 'PASS' if ok else 'FAIL'
    if ok and worst and worst['sf'] / worst['req'] < 1.3: out['verdict'] = 'MARGINAL'
    return out

FIX = {
 'RR27-M-01': 'PASS. Use steel Ø3 x 8 dowel pins instead of printed pegs; keep 15 mm under the fan.',
 'RR27-M-02': 'FAIL: printed PETG upright gives ~%s Hz (needs 150) and the spine bends across layers in a crash. Use M-02c (Al 20x20 spine) or M-02b (PA-CF lying down).',
 'RR27-M-02b': 'Strength passes; frequency %s Hz: passes only if the spine is this size or bigger. PA-CF is NOT on the purchase list (needs hardened nozzle).',
 'RR27-M-02c': 'Recommended: aluminium 2020 spine, printed PETG camera clamps on dowels. ~%s Hz.',
 'RR27-M-03': 'PASS.',
 'RR27-M-04': 'PASS on strength. Decide rigid vs isolated first (team chose rigid on 13 Dec).',
 'RR27-M-05': 'FAIL on heat (case 60-85 C vs PETG 55 C max). Make the tray a 2 mm 6061 plate (also a heat sink) with printed PETG corner guides, 4 x M3 into the case tabs.',
 'RR27-M-05z': 'FAIL: two zip ties do not hold 380 g at the 60 g rollover or 100 g crash. Screw the case down.',
 'RR27-M-06': 'PASS (re-check with the real outline).',
 'RR27-M-07': 'FAIL: snap clips let go upside down. Use 4 M3 screws into the posts (M-07s).',
 'RR27-M-07s': 'PASS.',
 'RR27-M-08': 'PASS; 9 mm washers both sides of the PVC panel. TPU if it sticks out behind the box.',
 'RR27-M-09': 'PASS.',
 'RR27-M-10': 'PASS; print flat, 100% infill, check the gap after every crash.',
 'RR27-M-11': 'PASS; 100% infill, nyloc M2, re-torque after the first run.',
 'RR27-M-12': 'FAIL: printed upright the stop bends across layers. Print on its side (M-12b) with a TPU face pad.',
 'RR27-M-12b': 'PASS.',
 'RR27-M-13': 'PASS with the CF strap and thumb screws; Velcro alone is a back-up, not the restraint.',
 'RR27-M-14': 'MARGINAL in a rollover: make the printed strap 4 mm or thicker with 9 mm washers, or use Velcro plus a CF strap as on M-13.',
 'RR27-M-15': 'PASS: holder takes the unplug pull.',
 'RR27-M-16': 'PASS.',
 'RR27-M-17': 'PASS (designed to bend).',
 'RR27-M-18': 'FAIL: a flat 3 mm plate cannot carry the foam load on 80 mm wings. Use the ribbed C-beam with 4 screws (M-18b) or keep the stock Traxxas bumper behind the foam.',
 'RR27-M-18b': 'Ribbed beam, 4 screws.',
 'RR27-M-19': 'PASS (break link by design: print spares).',
 'CP03p': 'FAIL on heat and creep: keep CP03 aluminium.',
 'CP03': 'PASS: keep.',
 'CP05p': 'PASS if printed with inserts; aluminium is still better for steering precision.',
 'CP10p': 'FAIL: a frontal crash levers the mast off the 18 mm heel. Keep the 6061 blocks, or give a printed foot a 50 mm fore-aft screw spacing.',
 'CP11gp': 'FAIL: 8 x 8 PETG posts buckle in a rollover. Keep aluminium posts.',
 'CP11g': 'PASS.',
}

def run():
    out = []
    for p in PARTS:
        c = check(p)
        fx = FIX.get(p['id'], '')
        if '%s' in fx: fx = fx % ('%.0f' % c['freq']['f'] if c.get('freq') else '?')
        out.append(dict(part=p, chk=c, fix=fx))
    return out

if __name__ == '__main__':
    print('top speed %.1f m/s, ratio %.2f, shaft %.0f rpm' % (v_top, ratio, shaft_rpm))
    for l in LC: print(l['id'], l['value'], l['unit'], '|', l['derivation'][:160])
    for o in run():
        c = o['chk']; w = c['worst']
        print('%-11s %-8s %-6s worst %s sf %s/%s temp %s freq %s' % (o['part']['id'], c['verdict'], o['part']['mat'], w and w['case'], w and w['sf'], w and w['req'], c['temp_ok'],
              ('%.0f' % c['freq']['f']) if c.get('freq') else '-'))
