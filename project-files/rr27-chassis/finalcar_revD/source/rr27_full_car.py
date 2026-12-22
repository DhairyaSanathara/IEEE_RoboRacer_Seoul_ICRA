"""RR27 full race car, rev C (12 Dec 2026: everything mounted with hardware + wiring; LiDAR/rear cameras = hidden optional set). Rev B (11 Dec 2026): the team lead's camera-only architecture on our plate chassis.
Adds to rr27_chassis_design (CP01-CP07):
  we make  CP08 electronics deck, CP09 stereo camera T-mast, CP10 mast foot blocks, CP11 signature box (floor, top,
           4 LiDAR-visible panels), CP12/CP13 isolated IMU base + cradle, CP14 encoder sensor bracket,
           CP15 front bumper plate
  we buy   2 x OV9281 global-shutter cameras (hardware-synced), Arducam CamArray quad HAT, Jetson Orin Nano 8GB on the
           Waveshare carrier, STM32 Nucleo-64 (F401RE, team has it), BMI088 IMU + 4 silicone isolators, VESC 6 MkVI,
           encoder ring + hall board, power board, e-stop receiver, power push-button, EVA foam bumper
  reserved (not fitted, space + power + wiring kept): Unitree L2 3D LiDAR on the signature box top, rear camera pair.
Car frame (mm): origin on the ground at mid-wheelbase, x forward, y left, z up.  VERIFY = measure on the real parts."""
import math
from dsl import Part, C, rrect, slot, poly_round
import rr27_chassis_design as R
from rr27_chassis_design import MPart, plate, M3, TAP_M3, CF, ALU, ANOD, PET, DZ, DT, PTOP

M25 = 2.7; M2 = 2.2
D2Z = DZ + DT + 10.0          # CP08 underside: 10 mm standoffs on CP02 (top 89) -> 99
D2T = 3.0
D2TOP = D2Z + D2T             # 102
WHITE = (0.93, 0.93, 0.90); GREEN = (0.05, 0.40, 0.15); BLUEPCB = (0.08, 0.25, 0.55); BLK = (0.06, 0.06, 0.07)
GHOST = (0.75, 0.85, 0.95); RED = (0.80, 0.08, 0.08); SILI = (0.85, 0.35, 0.10); FOAM = (0.15, 0.15, 0.15); GOLD = (0.80, 0.65, 0.20)

# ---------------------------------------------------------------- layout (all VERIFY against the real boards)
JET = (-28.0, 2.0, 103.0, 90.5)            # Waveshare Orin Nano carrier: x0, y0, length x, width y
# Real Waveshare JETSON-ORIN-IO-BASE-B (maker STEP, 11 Dec 2026): PCB 100 x 79, 4 x M2.5 holes at (4|96, 17|75) = 92 x 58.
# Placed rotated 180 deg about z so the USB/RJ45/DC ports face +y: car = (JET_TX - mx, JET_TY - my, JET_TZ + mz)
JET_TX = 73.5; JET_TY = 91.4
JET_H = [(JET_TX - mx, JET_TY - my) for mx in (4.0, 96.0) for my in (17.0, 75.0)]
NUC = (-20.0, -90.0, 70.0, 82.5)           # Nucleo-64: 70 x 82.5, long side along y
# Real NUCLEO-64 MB1136 holes from ST's drill file (3 x 3.2 mm, Arduino pattern), board-local from the lower-left corner
NUC_H = [(NUC[0] + u, NUC[1] + v) for u, v in ((10.8, 53.8), (59.1, 52.6), (43.8, 1.76))]
HAT = (106.0, -32.5, 56.5, 65.0)           # CamArray HAT (RPi HAT size), holes 49 x 58
HAT_H = [(HAT[0] + 3.5 + a, HAT[1] + 3.5 + b) for a in (0, 49) for b in (0, 58)]
MAST_X = 94.0; MAST_T = 6.0                # T-mast rear face x, thickness (7075)
CAM_Y = 60.0; CAM_Z = 211.0                # baseline 120 mm, optical centre height
FOOT = [(-28.0, -12.0), (12.0, 28.0)]      # foot block y ranges
FOOT_X = (76.0, MAST_X)
BOX = (-155.0, -35.0, 60.0)                # signature box x0, x1, half width (outer 120 x 120)
BOX_Z0 = DZ + DT                           # 89, floor sits on CP02
BOX_FT = 2.0; PANEL_T = 3.0
BOX_ZT = 306.0                             # top plate underside
LIDAR_C = (-95.0, 0.0)
BUMP_X = 256.0                             # front of the Slash front skid / bumper mount VERIFY

ELEC = []        # bought / reserved parts built in car coordinates: (Part, group, reserved)
def E(key, name, pn, color, group, note='', reserved=False):
    p = Part(key, name, pn, color, group, note); ELEC.append((p, group, reserved)); return p

# ================================================================ CP08 electronics deck
p = MPart('CP08', 'Electronics deck (Jetson, STM32, camera HAT, mast)', CF, 'Carbon fibre plate 3K twill, 3.0 mm', 'CNC routed (2D)', 1, D2T,
          'Edges sanded/sealed with CA', 'On 6 x M3x10 M-F standoffs on CP02. Front part narrowed for wheel lock + bump (VERIFY)')
out = poly_round([(-32, -95), (95, -95), (110, -70), (165, -45), (165, 45), (110, 70), (95, 95), (-32, 95)], 6)
holes = [(x, y, M3, 'csk_top' if (x, y) == (-28, 21) else 'thru', 'M3 FCS flush (under the Jetson carrier base) into M-F standoff' if (x, y) == (-28, 21) else 'M3 BCS into M-F standoff from CP02') for x, y in R.DECK2_POSTS]
holes += [(x, y, M25, 'thru', 'M2.5 screw up into the Waveshare carrier base (92 x 58, maker STEP)') for x, y in JET_H]
holes += [(x, y, M3, 'thru', 'M2.5 x 8 standoff, Nucleo-64 (3 holes from ST drill file)') for x, y in NUC_H]
holes += [(x, y, M25, 'thru', 'M2.5 x 10 standoff, CamArray HAT') for x, y in HAT_H]
FOOT_SCR = [(85.0, y) for y0, y1 in FOOT for y in ((y0 + 4, y1 - 4))]
holes += [(x, y, M3, 'csk', 'M3 FCS up into mast foot block CP10') for x, y in FOOT_SCR]
pockets = [rrect(-15, -6, 35, 0, 3),                     # cable slot down to VESC / IMU / encoder
           rrect(54, -22, 66, 22, 4),                    # camera + STM32 harness slot
           rrect(118, 36, 140, 44, 3)]                   # tie-wrap slot
plate(p, D2Z, D2T, out, holes, pockets, csk_side='bottom')

# ================================================================ CP09 stereo camera T-mast (one piece = baseline cannot drift)
p = MPart('CP09', 'Stereo camera T-mast (one piece, fixed 120 mm baseline)', ANOD, 'Aluminium 7075-T6 plate, 6 mm', 'CNC milled (2D profile + holes)', 1, MAST_T,
          'Black anodised, camera faces flat to 0.05', 'One-piece bar: both cameras on one rigid part so the stereo calibration holds')
zb = D2TOP + 3.0
outline = poly_round([(-35, zb), (35, zb), (35, 186), (82, 190), (82, 234), (-82, 234), (-82, 190), (-35, 186)], 5)
cam_holes = [(s * CAM_Y + a, CAM_Z + b, M2, 'thru', 'M2 x 3 standoff, OV9281 board (34 x 34, maker STEP)') for s in (1, -1) for a in (-17, 17) for b in (-17, 17)]
foot_h = [(y, zb + z, M3, 'thru', 'M3 BCS into foot block CP10') for y0, y1 in FOOT for y in ((y0 + y1) / 2,) for z in (6, 18)]
fpc = [rrect(s * CAM_Y - 9, CAM_Z - 14, s * CAM_Y + 9, CAM_Z - 8, 2) for s in (1, -1)]       # FPC pass-through behind each board
light = [rrect(-24, zb + 32, 24, 176, 8)]
p.ext('YZ', MAST_X, MAST_T, [(outline, [C(u, v, d / 2) for u, v, d, k, n in cam_holes + foot_h] + fpc + light)])
p.holes = [(round(u, 2), round(v, 2), d, k, n) for u, v, d, k, n in cam_holes + foot_h]

# ================================================================ CP10 mast foot blocks (2)
for i, (y0, y1) in enumerate(FOOT):
    p = MPart('CP10' + 'ab'[i], 'Mast foot block', ANOD, 'Aluminium 7075-T6 (or 6061-T6)', 'CNC milled, 2 setups', 1, 18, 'Black anodised',
              '%d x tapped M3 bottom (from deck), 2 x tapped M3 front (from mast)' % 2)
    yc = (y0 + y1) / 2
    p.ext('XY', D2TOP, 26, [(rrect(FOOT_X[0], y0, FOOT_X[1], y1, 1), [])])
    for y in (y0 + 4, y1 - 4): p.cyl((85.0, y, D2TOP - 0.01), (85.0, y, D2TOP + 9), TAP_M3 / 2, op='cut')
    for z in (6, 18): p.cyl((MAST_X + 0.01, yc, zb + z), (MAST_X - 10, yc, zb + z), TAP_M3 / 2, op='cut')
    p.holes = [(85.0, y, TAP_M3, 'tap M3 x 8 deep', 'bottom, from deck') for y in (y0 + 4, y1 - 4)] + \
              [(yc, zb + z, TAP_M3, 'tap M3 x 8 deep', 'front face, from mast') for z in (6, 18)]
R.PARTS[-1].mfg['qty'] = 0; R.PARTS[-1].mfg['note'] = 'Same part as CP10a (qty counted there)'; R.PARTS[-2].mfg['qty'] = 2

# ================================================================ CP11 signature box (12 x 12 cm, covers 100-300 mm height)
x0, x1, hw = BOX
CORNERS = [(x, y) for x in (x0 + PANEL_T + 4, x1 - PANEL_T - 4) for y in (hw - PANEL_T - 4, -hw + PANEL_T + 4)]
PWR_H = [(-133, -40), (-83, -40)]; RX_H = [(-128, 22), (-88, 22)]
p = MPart('CP11a', 'Signature box floor', CF, 'Carbon fibre plate 3K twill, 2.0 mm', 'CNC routed (2D)', 1, BOX_FT, 'Edges sanded',
          'Bolts to CP02 with 4 x M3; inside it carries the power board and e-stop receiver')
holes = [(x, y, M3, 'thru', 'M3 BCS + nylock into CP02') for x, y in R.BOX_SCR]
holes += [(x, y, M3, 'thru', 'M3 power board / receiver standoff') for x, y in PWR_H + RX_H]
holes += [(x, y, M3, 'thru', 'M3 x 6 BCS into corner post (tapped)') for x, y in CORNERS]
holes += [(-146.0, y, 7.0, 'thru', 'clearance for CP02 tie screw head') for y in (22, -22)]
plate(p, BOX_Z0, BOX_FT, rrect(x0, -hw, x1, hw, 1), holes, [rrect(-75, -14, -55, 14, 3)])      # cable hole down to the deck
zf = BOX_Z0 + BOX_FT                       # 91
p = MPart('CP11b', 'Signature box top plate + LiDAR mount (reserved)', CF, 'Carbon fibre plate 3K twill, 2.0 mm', 'CNC routed (2D)', 1, BOX_FT, 'Edges sanded',
          'Unitree L2 pattern (4 x M3) + cable hole; rear camera bar brackets. Holes VERIFY on the LiDAR you buy')
holes = [(LIDAR_C[0] + a, LIDAR_C[1] + b, M3, 'thru', 'M3 LiDAR mount (Unitree L2, VERIFY pattern)') for a in (-27.5, 27.5) for b in (-27.5, 27.5)]
holes += [(x, y, M3, 'thru', 'M3 x 6 BCS into corner post (tapped)') for x, y in CORNERS]
holes += [(x0 + 6, y, M3, 'thru', 'M3 rear camera bar bracket (reserved)') for y in (-30, 30)]
plate(p, BOX_ZT, BOX_FT, rrect(x0, -hw, x1, hw, 1), holes, [C(LIDAR_C[0], 0, 8)])
for key, nm, pl, o, reg in (
        ('CP11c', 'Signature box panel, front', 'YZ', x1 - PANEL_T, rrect(-hw, zf, hw, BOX_ZT, 0)),
        ('CP11d', 'Signature box panel, rear (power button)', 'YZ', x0, rrect(-hw, zf, hw, BOX_ZT, 0)),
        ('CP11e', 'Signature box panel, left', 'XZ', hw - PANEL_T, rrect(x0 + PANEL_T, zf, x1 - PANEL_T, BOX_ZT, 0)),
        ('CP11f', 'Signature box panel, right', 'XZ', -hw, rrect(x0 + PANEL_T, zf, x1 - PANEL_T, BOX_ZT, 0))):
    p = MPart(key, nm, WHITE, 'PVC foam board 3 mm, matte white (Forex / Sintra): diffuse, LiDAR-visible', 'Knife / laser cut', 1, PANEL_T, '',
              'Glued (CA / PU) to the corner angles; replaceable after a crash. White = strong return for opponents\' LiDAR')
    hl = [C(0, 150, 8)] if key == 'CP11d' else [C(0, 108, 6)] if key == 'CP11c' else []
    p.ext(pl, o, PANEL_T, [(reg, hl)])
    p.holes = [(0.0, 150.0, 16.0, 'thru', 'power push-button 16 mm')] if key == 'CP11d' else [(0.0, 108.0, 12.0, 'thru', 'cable pass to the deck (grommet)')] if key == 'CP11c' else []
for i, (cx, cy) in enumerate(CORNERS):
    p = MPart('CP11g' + str(i + 1), 'Signature box corner post', ALU, 'Aluminium square bar 8 x 8 (6061-T6)', 'Saw cut to %.0f mm, face, tap M3 x 8 both ends' % (BOX_ZT - zf),
              1 if i == 0 else 0, None, '', 'Cut 4 from stock bar' if i == 0 else 'Same part as CP11g1')
    p.ext('XY', zf, BOX_ZT - zf, [(rrect(cx - 4, cy - 4, cx + 4, cy + 4, 0), [C(cx, cy, TAP_M3 / 2)])])
    p.holes = [(cx, cy, TAP_M3, 'tap M3 x 8 deep, both ends', 'floor / top plate screws')]
R.PARTS[-4].mfg['qty'] = 4

# ================================================================ CP12 / CP13 isolated IMU
ix, iy = R.IMU_C
p = MPart('CP12', 'IMU isolator base', ANOD, 'Aluminium 7075-T6', 'CNC milled', 1, 4, 'Black anodised',
          '2 dowels + 2 screws to CP01; 4 tapped M3 for the silicone isolators. Within ~30 mm of the CG')
p.ext('XY', PTOP, 4, [(rrect(ix - 20, iy - 15, ix + 20, iy + 15, 3), [C(x, y, TAP_M3 / 2) for x, y in R.IMU_SCR] + [C(x, y, 1.5) for x, y in R.IMU_DOWEL]
                       + [C(ix + a, iy + b, TAP_M3 / 2) for a in (-10, 10) for b in (-9, 9)])])
p.holes = [(x, y, TAP_M3, 'tap M3 thru', 'from CP01 (FCS)') for x, y in R.IMU_SCR] + [(x, y, 3.0, 'ream 3 H7', 'dowel') for x, y in R.IMU_DOWEL] + \
          [(ix + a, iy + b, TAP_M3, 'tap M3 thru', 'isolator stud') for a in (-10, 10) for b in (-9, 9)]
ISO_Z0 = PTOP + 4; ISO_H = 5.0; CR_Z0 = ISO_Z0 + ISO_H
p = MPart('CP13', 'IMU cradle (holds the BMI088 board)', ANOD, 'Aluminium 7075-T6', 'CNC milled, pocket 16.4 x 17.4 x 2', 1, 5, 'Black anodised',
          'Cradle + IMU mass ~12 g on 4 isolators gives ~100 Hz mount (VERIFY with a tap test)')
p.ext('XY', CR_Z0, 5, [(rrect(ix - 15, iy - 13, ix + 15, iy + 13, 3), [C(ix + a, iy + b, 1.65) for a in (-10, 10) for b in (-9, 9)])])
p.ext('XY', CR_Z0 + 3, 2.01, [(rrect(ix - 8.2, iy - 8.7, ix + 8.2, iy + 8.7, 1), [])], op='cut')
p.holes = [(ix + a, iy + b, 3.3, 'thru', 'isolator') for a in (-10, 10) for b in (-9, 9)]

# ================================================================ CP14 encoder sensor bracket
p = MPart('CP14', 'Drivetrain encoder sensor bracket', PET, 'PA12 / PETG (printed) or 6061', '3D printed, 100 % infill around inserts', 1, None, '',
          '2 x M3 heat-set inserts in the foot; hall board 2 x M2 on the upright. 1.0-1.5 mm air gap to the ring (VERIFY)')
p.ext('XY', PTOP, 3, [(rrect(37, -24, 59, -15, 1.5), [C(x, y, 2.0) for x, y in R.ENC_SCR])])
p.ext('XZ', -20.0, 3, [(rrect(40, PTOP, 56, 56, 1.5), [C(44, 48, 1.1), C(52, 48, 1.1)])])
p.holes = [(x, y, 4.0, 'heat-set insert M3', 'from CP01') for x, y in R.ENC_SCR]

# ================================================================ CP15 front bumper plate (carries the soft foam, >= 5 cm)
p = MPart('CP15', 'Front bumper plate (soft bumper carrier)', CF, 'Carbon fibre plate 3K twill, 3.0 mm', 'CNC routed (2D)', 1, 3, 'Edges sanded',
          'Bolts to the Slash front bumper mount; foam glued/strapped on the front. Holes VERIFY on the bumper mount')
p.ext('YZ', BUMP_X, 3, [(rrect(-60, 22, 60, 58, 4), [C(-20, 40, 1.6), C(20, 40, 1.6), C(-50, 40, 2.5), C(50, 40, 2.5)])])
p.holes = [(-20.0, 40.0, 3.2, 'thru', 'M3 into bumper mount'), (20.0, 40.0, 3.2, 'thru', 'M3 into bumper mount'),
           (-50.0, 40.0, 5.0, 'thru', 'strap slot'), (50.0, 40.0, 5.0, 'thru', 'strap slot')]

# ================================================================ bought electronics (shape-true models, dims VERIFY)
def standoffs(p, pts, z0, h, r):
    for x, y in pts: p.cyl((x, y, z0), (x, y, z0 + h), r)

def ov9281(key, s, reserved=False, rear=False):
    grp = 'OPTIONAL (hidden) - LiDAR + rear cameras, not in race config' if reserved else 'Sensors - front stereo pair'
    p = E(key, 'OV9281 1MP global-shutter camera, M12 lens (Arducam, hardware sync)', 'B0223 (Jetson) / B0165', GREEN, grp,
          'Front pair: body = maker STEP B0223 (CAM_FL_STEP/CAM_FR_STEP), this part = 4 x M2 x 1.5 nylon spacers to the mast (M2 x 10 screws from behind the mast into the module brass spacers). Board 40 x 40, holes 34 x 34', reserved)
    d = -1 if rear else 1
    xb = (MAST_X + MAST_T + 3) if not rear else REAR_BAR_X - 6 - 3  # board back face
    y = s * CAM_Y
    if not rear:
        standoffs_x = [(MAST_X + MAST_T, xb, y + a, CAM_Z + b) for a in (-17, 17) for b in (-17, 17)]
    else:
        p.box((xb - 0.8, y, RCAM_Z), (1.6, 40, 40))
        p.box((xb - 1.6 - 3.5, y, RCAM_Z), (7, 14, 14))
        p.cyl((xb - 8.6, y, RCAM_Z), (xb - 22, y, RCAM_Z), 7.0)
        standoffs_x = []
    for xa, xb2, yy, zz in standoffs_x: p.cyl((xa, yy, zz), (xb2 - 1.5, yy, zz), 1.6)   # 1.5 mm nylon spacer; the module's own M2 screws/spacers are in the maker STEP
    return p

ov9281('CAM_FL', 1); ov9281('CAM_FR', -1)

p = E('HAT', 'Arducam CamArray quad HAT (4-camera sync, 1 x CSI out to Jetson)', 'UC-512 / quad kit', BLUEPCB, 'Sensors - front stereo pair',
      'Quad version so the rear pair plugs in later without new hardware (VERIFY Orin Nano support)')
hz = D2TOP + 10
standoffs(p, HAT_H, D2TOP, 10, 2.5)
p.box((HAT[0] + HAT[2] / 2, 0, hz + 0.8), (HAT[2], HAT[3], 1.6))
for yy in (-14, -4, 6, 16): p.box((HAT[0] + HAT[2] - 4, yy, hz + 3), (5, 9, 3))
p.box((HAT[0] + 5, 0, hz + 3), (5, 22, 3)); p.box((HAT[0] + 28, 0, hz + 2.5), (12, 12, 2))

p = E('JETSON', 'NVIDIA Jetson Orin Nano 8GB module + heatsink/fan (on the Waveshare carrier)', '945-13767', BLK, 'Compute and control',
      'Carrier = maker STEP (JET_CARRIER). Module/heatsink are my shapes from the NVIDIA datasheet until the NVIDIA STEP (login) is in')
JET_TZ = D2TOP + 6.5                                                              # carrier PCB top face; its 6.5 mm base sits on CP08, M2.5 screws up through CP08
mcx, mcy = JET_TX - 48.05, 46.75                                                  # module centred over the SO-DIMM socket (socket x -13.3..64.2, y 37..62.9 in car)
mz = JET_TZ + 9.3                                                                 # module PCB bottom on top of the socket body (VERIFY with NVIDIA STEP)
p.box((mcx, mcy, mz + 0.6), (69.6, 42.5, 1.2))                                    # module PCB (69.6 x 45 nominal, kept clear of the USB stack)
p.box((mcx, mcy, mz + 3.2), (66, 42, 4))                                          # heatsink base
for k in range(11): p.box((mcx - 30 + 6 * k, mcy, mz + 12), (1.4, 42, 14))
p.box((mcx, mcy, mz + 24), (40, 40, 10)); p.cyl((mcx, mcy, mz + 29), (mcx, mcy, mz + 29.6), 12)
jx, jy, jl, jw = JET

p = E('NUCLEO', 'STM32 Nucleo-64 F401RE (low-level control: servo, VESC, IMU, encoder, e-stop)', 'NUCLEO-F401RE', (0.92, 0.92, 0.92), 'Compute and control',
      'Team already has it. 70 x 82.5; holes + header positions from ST MB1136 drill and pick-and-place files')
nx, ny, nl, nw = NUC; nz = D2TOP + 8
standoffs(p, NUC_H, D2TOP, 8, 2.75)
def nb(u, v): return (nx + u, ny + v)                                             # board-local (from ST files) -> car
p.box((nx + nl / 2, ny + nw / 2, nz + 0.8), (nl, nw, 1.6))
for u in (4.45, 65.4):                                                            # CN7 / CN10 ST morpho 2 x 19 (pins above and below)
    p.box((*nb(u, 27.2), nz + 1.6 + 4.25), (5.08, 48.3, 8.5)); p.box((*nb(u, 27.2), nz - 3.0), (5.08, 48.3, 6.0))
for u, v, n in ((10.8, 31.0, 8), (10.8, 10.65, 6), (59.06, 37.6, 10), (59.06, 13.2, 8)):   # Arduino CN6 CN8 CN5 CN9 (female 8.5 high)
    p.box((*nb(u, v), nz + 1.6 + 4.25), (2.54, 2.54 * n, 8.5))
p.box((*nb(47.0, 77.4), nz + 1.6 + 2.0), (8, 9, 4))                               # CN1 mini-USB (ST-LINK)
p.box((*nb(34.9, 66.5), nz + 1.6 + 0.7), (7, 7, 1.4)); p.box((*nb(32.4, 23.35), nz + 1.6 + 0.7), (10, 10, 1.4))   # ST-LINK MCU, F401 MCU

p = E('VESC', 'VESC 6 MkVI motor controller (Trampa) - F1TENTH standard, gives motor ERPM odometry', 'VESC6-MkVI', (0.15, 0.30, 0.60), 'Power and drive',
      'Approx 72 x 41 x 14 + caps (VERIFY); 2 zip ties through CP01 slots, foam tape')
p.box((62, -49.5, PTOP + 1.0), (72, 41, 2)); p.box((62, -49.5, PTOP + 2 + 7), (72, 41, 14))
for xx in (40, 50, 60): p.cyl((xx, -40, PTOP + 16), (xx, -40, PTOP + 26), 5)
for yy in (-40, -50, -60): p.box((96.5, yy, PTOP + 9), (3, 5, 5))

p = E('IMU', 'BMI088 6-axis IMU breakout (SPI, +/-24 g), in cradle CP13', 'BMI088', (0.10, 0.10, 0.45), 'Sensors - IMU and encoder',
      '20 x 15 PCB (VERIFY board); x axis to car +x')
p.box((ix, iy, CR_Z0 + 3 + 0.8), (15, 16, 1.6)); p.box((ix, iy, CR_Z0 + 4.6 + 0.5), (3, 4.5, 1.0))
for k, (a, b) in enumerate([(a, b) for a in (-10, 10) for b in (-9, 9)]):
    q = E('ISO%d' % (k + 1), 'Silicone vibration isolator M3, 8 x 5 (~100 Hz with 12 g)', 'ISO-M3-8x5', SILI, 'Sensors - IMU and encoder')
    q.cyl((ix + a, iy + b, ISO_Z0), (ix + a, iy + b, ISO_Z0 + ISO_H), 4.0)

p = E('ENC_RING', 'Multipole magnet ring 32 poles, 26 OD, on a printed split collar (centre driveshaft)', 'ENC-RING', (0.55, 0.15, 0.15), 'Sensors - IMU and encoder',
      'On the front centre driveshaft at x 44-52; 64 counts/shaft rev in quadrature (VERIFY shaft diameter)')
p.cyl((44, 0, 48), (52, 0, 48), 13.0); p.cyl((43.9, 0, 48), (52.1, 0, 48), 6.05, op='cut')
p = E('ENC_PCB', 'Quadrature hall sensor board (2 x hall IC), 16 x 12', 'ENC-HALL', GREEN, 'Sensors - IMU and encoder')
p.box((48, -16.2, 48), (16, 1.6, 12)); p.box((46, -14.95, 48), (3, 0.9, 3)); p.box((50, -14.95, 48), (3, 0.9, 3))

# power board + e-stop receiver live inside the signature box (plastic walls = RF-transparent, short wires)
p = E('PWR', 'Power board: XT60 in, 5 V 5 A (Jetson), 12 V 3 A (LiDAR reserve), fused outputs', 'PDB-60x45', (0.10, 0.35, 0.15), 'Power and drive',
      'Generic buck + distribution board, 60 x 45 (VERIFY); 12 V rail kept for the future LiDAR')
standoffs(p, PWR_H, zf, 6, 2.75)
p.box((-108, -29.5, zf + 6.8), (60, 45, 1.6)); p.box((-118, -29.5, zf + 13), (20, 20, 11)); p.box((-93, -29.5, zf + 12), (14, 14, 9))
p.box((-130, -29.5, zf + 12), (8, 16, 8))
p = E('RX', 'E-stop receiver (FlySky FS-iA6B class) on its own channel to the STM32 + VESC', 'FS-iA6B', BLK, 'Power and drive',
      'Wireless kill switch: loss of signal or switch = motor off, steering centred')
standoffs(p, RX_H, zf, 6, 2.75)
p.box((-108, 22, zf + 6 + 7.5), (47, 26.2, 15)); p.cyl((-95, 30, zf + 21), (-95, 30, zf + 80), 0.6); p.cyl((-121, 30, zf + 21), (-121, 30, zf + 80), 0.6)
p = E('PBTN', 'Power push-button 16 mm, latching, red (main power, reachable on the rear face)', 'BTN16-LATCH', RED, 'Power and drive')
p.cyl((x0 - 4, 0, 150), (x0, 0, 150), 9); p.cyl((x0, 0, 150), (x0 + 30, 0, 150), 7.9)
p = E('FOAM', 'Soft front bumper: EVA foam 55 x 200 x 40 (>= 5 cm, rule)', 'EVA-55', FOAM, 'Power and drive', 'Glued to CP15 + strap')
p.box((BUMP_X + 3 + 27.5, 0, 40), (55, 200, 40))

# reserved: LiDAR + rear camera pair
p = E('LIDAR_RES', 'OPTIONAL: Unitree L2 3D LiDAR (75 x 75 x 65, 230 g, 4 x M3) - hidden, not in race config', 'UNITREE-L2', (0.20, 0.20, 0.22), 'OPTIONAL (hidden) - LiDAR + rear cameras, not in race config',
      'Space, 12 V power and Ethernet run kept; fit later if the rules/strategy allow', True)
lz = BOX_ZT + BOX_FT
p.box((LIDAR_C[0], 0, lz + 20), (75, 75, 40)); p.cyl((LIDAR_C[0], 0, lz + 40), (LIDAR_C[0], 0, lz + 65), 30)
REAR_BAR_X = x0 - 1.0; RCAM_Z = 270.0
p = E('RBAR_RES', 'OPTIONAL: rear camera bar (7075, 6 mm, copy of CP09 top) - hidden, not in race config', 'CP09R', ANOD, 'OPTIONAL (hidden) - LiDAR + rear cameras, not in race config', '', True)
p.box((REAR_BAR_X - 3, 0, 284), (6, 164, 72))
p.box((x0 + 0.5 - 6, 0, BOX_ZT + BOX_FT + 6), (12, 70, 12))
ov9281('CAM_RL', 1, True, True); ov9281('CAM_RR', -1, True, True)

BOUGHT_B = [
    ('HX-M3-10MF', 'Standoff M3 x 10 M-F, aluminium hex (CP02 -> CP08)', 4, '3 thread into the plate standoffs, 1 with a nylock under CP02'),
    ('HX-M3-8', 'Standoff M3 x 8 F-F nylon (Jetson carrier, Nucleo)', 8, ''),
    ('HX-M25-10', 'Standoff M2.5 x 10 F-F (CamArray HAT)', 4, ''),
    ('HX-M2-3', 'Standoff M2 x 3 F-F (camera boards)', 8, ''),
    ('HX-M3-6', 'Standoff M3 x 6 F-F nylon (power board, receiver)', 4, ''),
    ('PIN-3x8', 'Dowel pin 3 m6 x 8 (IMU base)', 2, ''),
    ('INS-M3', 'Heat-set insert M3 x 4 (encoder bracket)', 2, ''),
    ('BCS-M3-8', 'Screw M3 x 8 button head (ISO 7380)', 6 + 8 + 4 + 8 + 4 + 4, 'Deck posts, boards, box, LiDAR reserve'),
    ('FCS-M3-8b', 'Screw M3 x 8 countersunk (ISO 10642)', 4 + 2 + 2, 'Mast feet, IMU base, encoder bracket'),
    ('BCS-M2-5', 'Screw M2 x 5 (camera boards)', 16, ''),
    ('NUT-M3-NL', 'Nut M3 nylock', 10, ''),
    ('CA-PU', 'PU glue / CA for box panels', 1, ''),
]

# ================================================================ rev C: mounting hardware + main wiring (fitted, race config)
HWC = (0.55, 0.57, 0.60); NUTC = (0.35, 0.35, 0.38); BRASS = (0.78, 0.62, 0.30)
WRED = (0.75, 0.10, 0.10); WBLK = (0.08, 0.08, 0.08); WPH = [(0.85, 0.15, 0.15), (0.95, 0.80, 0.10), (0.15, 0.25, 0.80)]; FPC = (0.85, 0.55, 0.15)
def bcs_head(p, x, y, z, up=True, r=2.85):  # ISO 7380 M3 head 5.7 x 1.65 (M2.5: r 2.35)
    p.cyl((x, y, z), (x, y, z + (1.65 if up else -1.65)), r)
def hexpost(p, x, y, z0, z1, af=5.5):
    from dsl import hexagon
    p.ext('XY', z0, z1 - z0, [(hexagon(x, y, af), [C(x, y, 1.25)])])
p = E('HW_DECK', 'CP08 deck standoffs M3 x 10 M-F hex (4) + M3 x 6 button heads', 'HX-M3-10MF', HWC, 'Hardware - fasteners')
for x, y in R.DECK2_POSTS:
    hexpost(p, x, y, DZ + DT, D2Z)
    if (x, y) != (-28, 21): bcs_head(p, x, y, D2TOP)      # (-28, 21) is a flush countersunk screw under the carrier
p = E('HW_DECKNUT', 'M3 nylock under CP02 (rear-left deck post)', 'NUT-M3-NL', NUTC, 'Hardware - fasteners')
for x, y in R.DECK2_POSTS:
    if (x, y) not in R.DECK2_ON_POSTS:
        from dsl import hexagon
        p.ext('XY', DZ - 4.0, 4.0, [(hexagon(x, y, 5.5), [C(x, y, 1.6)])])
p = E('HW_BOARDS', 'Board screws: M2.5 under CP08 into the Jetson carrier base, M2.5 on Nucleo + HAT standoffs, M2 behind the mast for the cameras', 'BCS-M3/M2.5/M2', HWC, 'Hardware - fasteners')
for x, y in JET_H: bcs_head(p, x, y, D2Z, up=False, r=2.35)          # M2.5 from under CP08 into the carrier base
for x, y in NUC_H: bcs_head(p, x, y, D2TOP + 8 + 1.6, r=2.35)       # M2.5 (head clears the Arduino header)
for x, y in HAT_H: p.cyl((x, y, D2TOP + 11.6), (x, y, D2TOP + 13.1), 2.25)
for s_ in (1, -1):                                                                # M2 heads behind the mast (screws go forward into the camera spacers)
    for a in (-17, 17):
        for b in (-17, 17): p.cyl((MAST_X - 1.3, s_ * CAM_Y + a, CAM_Z + b), (MAST_X, s_ * CAM_Y + a, CAM_Z + b), 1.9)
p = E('HW_MAST', 'Mast screws: 4 x M3 button heads through CP09 into CP10, 4 x M3 FCS up through CP08', 'BCS-M3-8', HWC, 'Hardware - fasteners')
for y0, y1 in FOOT:
    for z in (6, 18): p.cyl((MAST_X + MAST_T, (y0 + y1) / 2, zb + z), (MAST_X + MAST_T + 1.65, (y0 + y1) / 2, zb + z), 2.85)
p = E('HW_BOX', 'Signature box screws: 8 x M3 into corner posts, 4 x M3 floor to CP02 + nylocks', 'BCS-M3-6', HWC, 'Hardware - fasteners')
for cx, cy in CORNERS:
    bcs_head(p, cx, cy, BOX_Z0, up=False); bcs_head(p, cx, cy, BOX_ZT + BOX_FT)
for x, y in R.BOX_SCR:
    bcs_head(p, x, y, zf)
    from dsl import hexagon
    p.ext('XY', DZ - 4.0, 4.0, [(hexagon(x, y, 5.5), [C(x, y, 1.6)])])
p = E('HW_LOW', 'IMU / encoder / standoffs in the box: isolator nuts, insert screws, M3 x 6 nylon standoffs', 'MISC', HWC, 'Hardware - fasteners')
for a in (-10, 10):
    for b in (-9, 9): p.cyl((ix + a, iy + b, CR_Z0 + 5), (ix + a, iy + b, CR_Z0 + 6.5), 2.2)
for x, y in PWR_H + RX_H: pass

# ---------------- main wiring (route centre lines; real harness is tied to the deck)
def wire(key, name, pts, r, col, grp='Wiring - main harness'):
    p = E(key, name, 'WIRE', col, grp)
    for a, b in zip(pts[:-1], pts[1:]):
        p.cyl(a, b, r)
        p.box(b, (2 * r, 2 * r, 2 * r))       # elbow
    return p
BOXIN = (-60.0, 0.0)
wire('W_BATT', 'Battery lead 12 AWG pair (LiPo -> XT60 -> power board), through the CP02 pocket and box floor hole',
     [(-60, 40, 58), (-60, 8, 66), (-65, 0, 80), (-65, 0, 94), (-100, -12, 94)], 3.0, WRED)
wire('W_VESC_PWR', 'Power board -> VESC 12 AWG pair: box front hole, deck cable slot, under the deck',
     [(-82, -4, 104), (-45, -3, 109), (20, -3, 109), (20, -3, 94), (55, -48, 94), (55, -48, 52)], 2.5, WBLK)
for i, yy in enumerate((-36, -40, -44)):
    wire('W_PH%d' % (i + 1), 'Motor phase wire %d, 14 AWG (VESC -> motor)' % (i + 1), [(25, yy, 50), (-37, yy, 50)], 1.5, WPH[i])
wire('W_JET', 'Power board 5 V -> Jetson DC jack (18 AWG pair)', [(-82, 4, 104), (-45, 3, 105), (-31, 3, 105), (-31, 99, 105), (70.5, 99, 105), (70.5, 99, 112), (70.5, 95, 112)], 1.8, WBLK)
wire('W_SIG', 'Signal harness: Nucleo <-> VESC (UART), servo PWM, IMU SPI, encoder, e-stop channel', [(30, -3, 114), (30, -3, 70), (30, -30, 60), (15, -30, 54)], 1.5, (0.95, 0.95, 0.95))
p = E('W_FPC', 'Camera FPC ribbons 15-pin (front cameras -> CamArray HAT)', 'FPC-15', FPC, 'Wiring - main harness')
for s_, yc in ((1, 16), (-1, -14)):
    y = s_ * CAM_Y
    p.box((MAST_X + MAST_T + 1.4, y, (CAM_Z - 20 + 118) / 2), (0.4, 16, CAM_Z - 20 - 118))
    p.box(((MAST_X + MAST_T + 1.4 + 150) / 2, y, 118), (150 - MAST_X - MAST_T - 1.4, 16, 0.4))
    p.box((150, (y + yc) / 2, 118), (16, abs(y - yc) + 16, 0.4))


# ================================================================ makers' real 3D models (STEP), placed in car coordinates
# (key, name, part no., group, STEP file under models/, rotation R (car = R*m + t), t, replaces/notes)
MODELS_DIR = 'models'
def _xb(): return MAST_X + MAST_T + 3
R_CAM = [[0, 1, 0], [-1, 0, 0], [0, 0, 1]]                                        # model Y (lens) -> car +x, model X -> car -y
STEP_MODELS = [
    ('JET_CARRIER', 'Waveshare JETSON-ORIN-IO-BASE-B carrier (maker STEP)', 'JETSON-ORIN-IO-BASE-B', 'Compute and control',
     'jetson-orin-io-base-b_asm.stp', [[-1, 0, 0], [0, -1, 0], [0, 0, 1]], (JET_TX, JET_TY, D2TOP + 6.5)),
    ('CAM_FL_STEP', 'Arducam OV9281 1MP global shutter for Jetson, left (maker STEP)', 'B0223', 'Sensors - front stereo pair',
     'B0223.STP', R_CAM, (_xb() + 16.5, CAM_Y + 76.0, CAM_Z)),
    ('CAM_FR_STEP', 'Arducam OV9281 1MP global shutter for Jetson, right (maker STEP)', 'B0223', 'Sensors - front stereo pair',
     'B0223.STP', R_CAM, (_xb() + 16.5, -CAM_Y + 76.0, CAM_Z)),
]
