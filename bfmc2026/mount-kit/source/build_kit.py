"""BFMC 2026 electronics mount kit for the Reely Deathwatcher EVO BL 4WD (b23 CAD).

Car frame of the b23 CAD (Samarth030312/reelydeathwatchercad, params.py), mm:
  X = right (+) / left (-), Y = up, ground at Y = 0, Z = rearward, front axle Z = 0, rear axle Z = 260.

Run:  python build_kit.py <out_dir>
Writes STEP + STL per part, the kit assembly STEP, purchased-part envelopes, DXF of the deck and parts.json.
Every position that depends on the car is tied to a named b23 feature (see the ANCHORS block).
"""
import sys, os, json, math
import cadquery as cq

OUT = sys.argv[1] if len(sys.argv) > 1 else 'out'
os.makedirs(OUT, exist_ok=True)

# ---------------- ANCHORS taken from the b23 CAD (params.py / parts.py) ----------------
BELL_POST = [(28.0, 43.7), (-28.0, 43.7)]      # upper_deck M3 holes on the bellcrank posts (X, Z), deck top Y 41
MOTOR_DECK = [(7.7, 213.0), (-7.7, 213.0)]     # upper_deck M3 holes into the motor mount
SPINE_EAR = (-13.0, 148.0)                     # upper_deck side-ear M3 hole, Y 41 (IMU pad)
SPINE_TOP = 41.0
FT_SCREWS = [(11.5, 56.0), (-11.5, 56.0)]      # front shock tower screws (X, Y), through Z -14..0, tower face Z -12
FT_FACE_Z = -12.0
RT_HOLES = [(51.0, 78.5), (51.0, 71.5)]        # rear shock tower body holes (|X|, Y), tower front face Z 266
RT_FACE_Z = 266.0
BATT_SLOTS = (-55.5, -11.5)                    # chassis plate battery-slot X range (left side)
PLATE_TOP = 12.0

# ---------------- KIT PARAMETERS ----------------
DECK_Y = 88.0          # underside of the main deck (front tower top ~76, rear tower top 83, tyre top at full bump 76)
DECK_T = 3.0           # 3 mm laser-cut sheet (acrylic / G10 / 5052 alu), or 3 mm printed PETG
DECK_TOP = DECK_Y + DECK_T
CAM_LENS_Y = 230.0     # camera lens height above ground (rule: nothing above 300)
CAM_PITCH = 20.0       # default pitch down, adjustable 5..35 deg with the arc slot
M3 = 3.3; M25 = 2.75; M2 = 2.2

def box(x0, x1, y0, y1, z0, z1):
    return cq.Workplane('XY').box(x1 - x0, y1 - y0, z1 - z0, centered=False).translate((x0, y0, z0))

def cyl_y(x, z, r, y0, y1):
    return cq.Workplane('XY').cylinder(y1 - y0, r, direct=(0, 1, 0), centered=(True, True, False)).translate((x, y0, z))

def cyl_z(x, y, r, z0, z1):
    return cq.Workplane('XY').cylinder(z1 - z0, r, direct=(0, 0, 1), centered=(True, True, False)).translate((x, y, z0))

def cyl_x(y, z, r, x0, x1):
    return cq.Workplane('XY').cylinder(x1 - x0, r, direct=(1, 0, 0), centered=(True, True, False)).translate((x0, y, z))

def holes_y(solid, pts, d, y0=-50, y1=400):
    for x, z in pts:
        solid = solid.cut(cyl_y(x, z, d / 2, y0, y1))
    return solid

# ---------------- LAYOUT on the deck (X, Z of board centre) ----------------
PB = dict(name='BFMC power board', w=90.0, d=60.0, cx=0.0, cz=70.0)      # envelope, VERIFY real board outline
PI = dict(name='Raspberry Pi 5 + Active Cooler', w=85.0, d=56.0, cx=0.0, cz=138.0)
NU = dict(name='Nucleo-F401RE', w=82.5, d=70.0, cx=0.0, cz=226.0)
PI_HOLES = [(-42.5 + 3.5 + dx, PI['cz'] - 24.5 + dz) for dx in (0, 58) for dz in (0, 49)]
PB_GRID = [(x, z) for x in range(-40, 41, 10) for z in range(45, 96, 10)]
CAM_BASE = [(sx * 9.0, z) for sx in (1, -1) for z in (-14.0, 4.0)]
FT_FLANGE = [(sx * 12.0, -9.0) for sx in (1, -1)]
RT_FLANGE = [(sx * 51.0, 256.0) for sx in (1, -1)]
NU_TRAY = [(sx * 46.0, NU['cz'] + sz * 30.0) for sx in (1, -1) for sz in (1, -1)]

parts = {}      # name -> (solid, meta)
def add(name, solid, **meta):
    parts[name] = (solid, meta)

# ---------------- B01 main deck ----------------
outline = [(-34, -24), (34, -24), (62, 10), (70, 30), (70, 240), (62, 272), (-62, 272), (-70, 240), (-70, 30), (-62, 10)]
deck = cq.Workplane('XZ', origin=(0, DECK_Y, 0)).polyline(outline).close().extrude(-DECK_T)
# XZ workplane: local y = +Z, normal = -Y, so a negative extrude grows +Y
deck = holes_y(deck, BELL_POST + MOTOR_DECK + FT_FLANGE + RT_FLANGE + NU_TRAY + CAM_BASE, M3)
deck = holes_y(deck, PI_HOLES, M25)
deck = holes_y(deck, PB_GRID, M3)
# cable slots: battery lead (left edge), IMU + servo/ESC loom (centre-left), camera ribbon (front of Pi), rear loom
for x0, x1, z0, z1 in [(-70, -58, 100, 150), (-30, -18, 160, 196), (-20, 20, 104, 110), (30, 44, 176, 196), (-52, -40, 200, 250), (40, 52, 200, 250)]:
    deck = deck.cut(box(x0, x1, DECK_Y - 1, DECK_TOP + 1, z0, z1))
# lightening windows where nothing sits (outboard of the boards)
for sx in (1, -1):
    deck = deck.cut(box(*sorted((sx * 50, sx * 63)), DECK_Y - 1, DECK_TOP + 1, 40, 95))
    deck = deck.cut(box(*sorted((sx * 50, sx * 63)), DECK_Y - 1, DECK_TOP + 1, 158, 196))
add('RR-BF-01_main-deck', deck, material='3 mm acrylic / G10 / 5052-H32 alu (laser cut), or PETG printed', qty=1, make='laser cut (DXF) or print',
    note='Top deck on 4 standoffs + front and rear tower brackets. Underside Y 88.')

# ---------------- B02 front tower bracket ----------------
ft = box(-18, 18, 50, DECK_Y, FT_FACE_Z - 5.5, FT_FACE_Z)                 # plate on the tower front face
ft = ft.union(box(-18, 18, DECK_Y - 4, DECK_Y, FT_FACE_Z - 5.5, -2))     # top flange under the deck
ft = ft.cut(box(-12, 12, 63, DECK_Y - 8, FT_FACE_Z - 6, FT_FACE_Z + 1)).union(box(-3, 3, 60, DECK_Y - 4, FT_FACE_Z - 5.5, FT_FACE_Z))
for x, y in FT_SCREWS:
    ft = ft.cut(cyl_z(x, y, M3 / 2, FT_FACE_Z - 10, FT_FACE_Z + 1))
ft = holes_y(ft, FT_FLANGE, 2.6)                                          # M3 self-tap / heat-set insert
add('RR-BF-02_front-tower-bracket', ft, material='PETG, 4 walls, 40% gyroid', qty=1, make='3D print',
    note='Uses the 2 existing front-tower screws (replace with M3x20). Deck screws into it from above.')

# ---------------- B03 rear tower tabs (L, R) ----------------
for sx, side in ((1, 'R'), (-1, 'L')):
    x0, x1 = sorted((sx * 44, sx * 58))
    rt = box(x0, x1, 66, DECK_Y, RT_FACE_Z - 5, RT_FACE_Z)
    rt = rt.union(box(x0, x1, DECK_Y - 4, DECK_Y, 250, RT_FACE_Z))
    rt = rt.union(box(*sorted((sx * 49.5, sx * 52.5)), 70, DECK_Y - 4, 252, RT_FACE_Z - 5))
    for ax, y in RT_HOLES:
        rt = rt.cut(cyl_z(sx * ax, y, M3 / 2, RT_FACE_Z - 8, RT_FACE_Z + 1))
    rt = holes_y(rt, [(sx * 51.0, 256.0)], 2.6)
    add(f'RR-BF-03{side}_rear-tower-tab', rt, material='PETG, 4 walls, 40% gyroid', qty=1, make='3D print',
        note='Bolts through the rear tower body-post holes (M3x16 + nyloc). Replaces the body posts.')

# ---------------- B04 Nucleo tray ----------------
ncx, ncz, nw, nd = NU['cx'], NU['cz'], NU['w'], NU['d']
tray = box(-52, 52, DECK_TOP, DECK_TOP + 2.5, ncz - 36, ncz + 36)
lip = box(ncx - nw / 2 - 2, ncx + nw / 2 + 2, DECK_TOP + 2.5, DECK_TOP + 9, ncz - nd / 2 - 2, ncz + nd / 2 + 2)
lip = lip.cut(box(ncx - nw / 2 - .3, ncx + nw / 2 + .3, DECK_TOP + 2, DECK_TOP + 10, ncz - nd / 2 - .3, ncz + nd / 2 + .3))
# open the lip at the ST-LINK USB end (+X) and the two Morpho header rows along Z
lip = lip.cut(box(ncx + nw / 2 - 5, ncx + nw / 2 + 5, DECK_TOP, DECK_TOP + 12, ncz - 14, ncz + 14))
tray = tray.union(lip)
# board rests on 4 printed pads 4 mm high so the bottom-side Morpho pins clear the tray
for px in (-33, 33):
    for pz in (-27, 27):
        tray = tray.union(box(px - 4, px + 4, DECK_TOP + 2.5, DECK_TOP + 6.5, ncz + pz - 4, ncz + pz + 4))
tray = holes_y(tray, NU_TRAY, M3)
tray = tray.cut(box(-12, 12, DECK_TOP - 1, DECK_TOP + 3, ncz - 20, ncz + 20))   # wire window under the board
for x, z in MOTOR_DECK:                                                            # relief over the deck screw heads
    tray = tray.cut(cyl_y(x, z, 3.5, DECK_TOP - 1, DECK_TOP + 2.0))
add('RR-BF-04_nucleo-tray', tray, material='PETG', qty=1, make='3D print',
    note='Edge-located tray: no reliance on Nucleo hole positions. Strap with 2 zip ties through the side slots.')

# ---------------- B05 IMU pad on the aluminium spine ----------------
ix, iz = -7.0, 148.0
imu = box(-19, 4, SPINE_TOP, SPINE_TOP + 4, iz - 12, iz + 12)
imu = imu.union(box(-2.7, 2.7, SPINE_TOP - 2, SPINE_TOP, iz + 6, iz + 12))     # key into the spine lightening slot (Z 153..199)
imu = imu.cut(cyl_y(*SPINE_EAR, M3 / 2, SPINE_TOP - 3, SPINE_TOP + 6))
imu = imu.cut(cyl_y(SPINE_EAR[0], SPINE_EAR[1], 3.2, SPINE_TOP + 1.5, SPINE_TOP + 6))   # screw head counterbore
for dz in (-9.5, 9.5):
    imu = imu.cut(cyl_y(ix, iz + dz, 1.1, SPINE_TOP, SPINE_TOP + 5))     # M2.5 pilots 19 mm apart along the car; drill to suit the IMU board (VERIFY)
add('RR-BF-05_imu-pad', imu, material='PETG 100% infill (rigid)', qty=1, make='3D print',
    note='IMU sits on the aluminium spine, 8 mm from the car centreline, at the car CoG station (Z 148). Uses the existing side-ear screw (M3x10) + key into the spine slot.')

# ---------------- B06 camera mast (base + tube) ----------------
MAST_Z = -5.0
PIV_Y = CAM_LENS_Y - 20
mast_top = PIV_Y - 16
base = box(-15, 15, DECK_TOP, DECK_TOP + 5, -20, 10)
base = base.union(box(-10, 10, DECK_TOP + 5, mast_top, MAST_Z - 10, MAST_Z + 10))
base = base.cut(box(-7.5, 7.5, DECK_TOP + 5, mast_top + 1, MAST_Z - 7.5, MAST_Z + 7.5))   # hollow 20x20x2.5 for the ribbon
base = base.cut(box(-6, 6, DECK_TOP - 1, DECK_TOP + 6, MAST_Z - 6, MAST_Z + 6))           # ribbon exit at the base
base = base.cut(box(-4, 4, DECK_TOP + 8, DECK_TOP + 30, MAST_Z + 7, MAST_Z + 11))        # ribbon side exit (rear) toward the Pi
for sx in (1, -1):                                                                        # gussets
    base = base.union(box(min(sx * 10, sx * 12), max(sx * 10, sx * 12), DECK_TOP + 5, DECK_TOP + 30, -20, 10))
base = holes_y(base, CAM_BASE, M3, DECK_TOP - 1, DECK_TOP + 6)
for x, z in CAM_BASE:
    base = base.cut(cyl_y(x, z, 3.2, DECK_TOP + 5, DECK_TOP + 40))
# fork at the top: two cheeks with the pitch pivot (M3) and an arc slot 5..35 deg
for sx in (1, -1):
    cheek = box(*sorted((sx * 10, sx * 13)), mast_top - 4, PIV_Y + 8, MAST_Z - 6, MAST_Z + 10)
    base = base.union(cheek)
base = base.cut(cyl_x(PIV_Y, MAST_Z, M3 / 2, -14, 14))
for a in range(5, 36, 3):
    r = 8.0
    base = base.cut(cyl_x(PIV_Y - r * math.cos(math.radians(a)), MAST_Z + r * math.sin(math.radians(a)), 1.7, -14, 14))
add('RR-BF-06_camera-mast', base, material='PETG (or swap the tube for 20x20 alu/CF square tube)', qty=1, make='3D print, upright',
    note=f'Lens at Y {CAM_LENS_Y:.0f} mm (rule limit 300). Hollow tube carries the 30 cm CSI ribbon down to the Pi.')

# ---------------- B07 camera head (pitch plate for Camera Module 3 Wide) ----------------
head = box(-9.8, 9.8, PIV_Y - 11, PIV_Y + 4, MAST_Z - 4, MAST_Z + 4)               # hub between the cheeks
head = head.union(box(-9.8, 9.8, PIV_Y - 2, PIV_Y + 30, MAST_Z - 10, MAST_Z - 4))  # neck
plate = box(-14, 14, PIV_Y + 2, PIV_Y + 30, MAST_Z - 10, MAST_Z - 7.0)              # camera plate, in front of the cheeks
head = head.union(plate)
for dx in (-10.5, 10.5):
    for dy in (0.0, 12.5):
        head = head.cut(cq.Workplane('XY').cylinder(20, M2 / 2, direct=(0, 0, 1)).translate((dx, PIV_Y + 6 + dy, MAST_Z - 8)))
head = head.cut(cq.Workplane('XY').cylinder(20, 4.5, direct=(0, 0, 1)).translate((0, PIV_Y + 6 + 9.5, MAST_Z - 8)))   # lens clearance
head = head.cut(cyl_x(PIV_Y, MAST_Z, M3 / 2, -14, 14))
head = head.cut(cyl_x(PIV_Y - 8, MAST_Z, 1.7, -14, 14))
head = head.rotate((0, PIV_Y, MAST_Z), (1, PIV_Y, MAST_Z), -CAM_PITCH)
add('RR-BF-07_camera-head', head, material='PETG', qty=1, make='3D print',
    note='Camera Module 3 Wide on 4x M2 (21 x 12.5 mm pattern). Pivot M3x30 + nyloc; locking pin M3 in the arc slot.')

# ---------------- B08 battery hold-down bar ----------------
bat = dict(x0=-59.0, x1=-12.5, y0=PLATE_TOP, y1=PLATE_TOP + 25.0, z0=80.0, z1=218.0)
hb = box(-64, -13, bat['y1'], bat['y1'] + 3, 176, 192)                    # top bridge, stays below the spine ear and the upper deck
for xx in (-61.0, -16.0):
    hb = hb.cut(box(xx - 1.5, xx + 1.5, bat['y1'] - 1, bat['y1'] + 4, 178, 190))   # strap slots (20 mm velcro)
hb = hb.union(box(-56, -20, bat['y1'] + 3, bat['y1'] + 4.5, 182, 186))     # stiffening rib
add('RR-BF-08_battery-strap-bridge', hb, material='PETG', qty=1, make='3D print',
    note='Bridge for the stock velcro strap over the 2S hard-case pack; strap runs through the plate battery slots.')

# ---------------- purchased parts (envelopes, for clash + mass) ----------------
env = {}
def envp(name, solid, mass, **m): env[name] = (solid, dict(mass_g=mass, **m))
envp('PP_battery_2S_hardcase_5000', box(bat['x0'], bat['x1'], bat['y0'], bat['y1'], bat['z0'], bat['z1']), 290, note='2S LiPo hard case ~138x47x25 (BFMC: 2S 4500-6200 mAh)')
envp('PP_raspberry_pi5_active_cooler', box(PI['cx'] - 42.5, PI['cx'] + 42.5, DECK_TOP + 6, DECK_TOP + 6 + 19, PI['cz'] - 28, PI['cz'] + 28), 62, note='board on M2.5x6 spacers; envelope incl. cooler and USB stack')
envp('PP_bfmc_power_board', box(PB['cx'] - 45, PB['cx'] + 45, DECK_TOP + 6, DECK_TOP + 26, PB['cz'] - 30, PB['cz'] + 30), 60, note='ASSUMED 90x60x20 envelope - measure the real board')
envp('PP_nucleo_f401re', box(-41.25, 41.25, DECK_TOP + 6.5, DECK_TOP + 6.5 + 16, NU['cz'] - 35, NU['cz'] + 35), 35, note='70 x 82.5 board + headers')
envp('PP_imu_board', box(-17, 3, SPINE_TOP + 4, SPINE_TOP + 8, 138, 158), 4, note='BFMC IMU / Adafruit 9-DOF class board')
envp('PP_camera_module3_wide', box(-12.5, 12.5, PIV_Y + 5, PIV_Y + 29, MAST_Z - 21.5, MAST_Z - 10.0).rotate((0, PIV_Y, MAST_Z), (1, PIV_Y, MAST_Z), -CAM_PITCH), 4, note='25x24x11.5 incl. lens')
for i, (x, z) in enumerate(BELL_POST + MOTOR_DECK):
    envp(f'PP_standoff_M3_47mm_{i+1}', cyl_y(x, z, 2.75, SPINE_TOP, DECK_Y), 2.5, note='M3 male-female 25 mm + 20 mm + washers, hex 5.5')
envp('PP_wiring_loom', box(-30, 30, DECK_TOP, DECK_TOP + 1, 100, 200), 60, note='lumped wiring, connectors, zip ties (mass only)')

# ---------------- export ----------------
DENS = {'PETG': 1.27 * 0.55, 'deck': 1.19}   # printed parts ~55% solid; acrylic deck
meta_out = {}
asm = cq.Assembly(name='RR-BF_kit')
for name, (s, m) in parts.items():
    v = s.val().Volume() / 1000.0
    mass = v * (DENS['deck'] if name.endswith('main-deck') else DENS['PETG'])
    c = s.val().Center()
    bb = s.val().BoundingBox()
    meta_out[name] = dict(m, volume_cm3=round(v, 2), mass_g=round(mass, 1), cog_mm=[round(c.x, 1), round(c.y, 1), round(c.z, 1)],
                          bbox_mm=[round(bb.xmin, 1), round(bb.ymin, 1), round(bb.zmin, 1), round(bb.xmax, 1), round(bb.ymax, 1), round(bb.zmax, 1)], kind='made')
    cq.exporters.export(s, os.path.join(OUT, name + '.step'))
    cq.exporters.export(s, os.path.join(OUT, name + '.stl'), tolerance=0.05, angularTolerance=0.2)
    asm.add(s, name=name, color=cq.Color(0.15, 0.45, 0.85) if 'deck' in name else cq.Color(0.95, 0.55, 0.1))
for name, (s, m) in env.items():
    c = s.val().Center()
    meta_out[name] = dict(m, cog_mm=[round(c.x, 1), round(c.y, 1), round(c.z, 1)], kind='purchased envelope')
    cq.exporters.export(s, os.path.join(OUT, name + '.stl'), tolerance=0.1)
    asm.add(s, name=name, color=cq.Color(0.2, 0.6, 0.25) if 'nucleo' in name or 'pi5' in name or 'power' in name else cq.Color(0.3, 0.3, 0.3))
asm.save(os.path.join(OUT, 'RR-BF_kit_ASSEMBLY_car-frame.step'))
# deck DXF (top view, X across, Z along)
sec = parts['RR-BF-01_main-deck'][0].section(DECK_Y + 1.5)
cq.exporters.export(sec, os.path.join(OUT, 'RR-BF-01_main-deck_laser.dxf'), cq.exporters.ExportTypes.DXF)
json.dump(dict(frame='b23 car frame: X right, Y up (ground 0), Z rearward (front axle 0)', deck_underside_Y=DECK_Y, camera_lens_Y=CAM_LENS_Y,
               camera_pitch_deg=CAM_PITCH, parts=meta_out), open(os.path.join(OUT, 'parts.json'), 'w'), indent=1)
print(json.dumps({k: (v.get('mass_g'), v['cog_mm']) for k, v in meta_out.items()}, indent=0))
