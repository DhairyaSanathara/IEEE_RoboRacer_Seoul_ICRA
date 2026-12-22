"""RR27 own chassis, designed for manufacturing (2026-12-09).
Plate chassis on the Traxxas Slash 4x4 geometry: we make the plates, motor mount, bearing support and servo
blocks; suspension, diffs, shocks, steering and driveline are bought Traxxas parts (see the spares sheet).
Car frame (mm): origin on the ground at mid-wheelbase, x forward, y left, z up.
EVERY position marked VERIFY must be measured on a real Slash (calipers) before parts are ordered."""
import math
from dsl import Part, C, rrect, slot, poly_round
import slash_model as S

AX, SHAFT_Z, SPUR_X, MOT_Y, SERVO_X = S.AX, S.SHAFT_Z, S.SPUR_X, S.MOT_Y, S.SERVO_X
PZ = 26.0            # bottom plate underside (sits on the skid/bulkhead bosses, top z 26)       VERIFY
PT = 3.0             # bottom plate thickness (carbon)
PTOP = PZ + PT       # 29
DZ = 86.0            # top deck underside = top of the diff-housing lid bosses (old tie-bar seat)  VERIFY
DT = 3.0             # top deck thickness

M3 = 3.2; M4 = 4.3   # clearance holes
TAP_M3 = 2.5         # drill for M3 thread
CSK = {3.2: 6.4, 4.3: 8.4}   # 90 deg countersink diameter at the face

CF = (0.13, 0.13, 0.14); ALU = (0.70, 0.72, 0.75); ANOD = (0.10, 0.10, 0.12); PET = (0.10, 0.45, 0.85)
PARTS = []
class MPart(Part):
    def __init__(self, key, name, color, material, process, qty, thick=None, finish='', note=''):
        super().__init__(key, name, key, color, 'RR27 chassis (we make)', note)
        self.mfg = dict(material=material, process=process, qty=qty, thick=thick, finish=finish, note=note)
        self.holes = []          # (x, y, d, kind, note) in the part's main sketch plane
        PARTS.append(self)
    def data(self):
        d = super().data(); d['mfg'] = self.mfg; d['holes'] = self.holes; return d

def plate(p, z0, t, outline, holes, pockets=(), csk_side='bottom'):
    """holes: (x, y, d, kind, note). kind: thru | csk (countersunk on csk_side) | tap (drill, then thread)."""
    p.ext('XY', z0, t, [(outline, [C(x, y, d / 2) for x, y, d, k, n in holes] + list(pockets))])
    for x, y, d, k, n in holes:
        if k in ('csk', 'csk_top'):
            dk = CSK.get(d, 2 * d); depth = (dk - d) / 2 + 0.05
            if csk_side == 'bottom' and k == 'csk': p.cyl((x, y, z0 - 0.05), (x, y, z0 + depth), dk / 2, d / 2, op='cut')
            else: p.cyl((x, y, z0 + t + 0.05), (x, y, z0 + t - depth), dk / 2, d / 2, op='cut')
    p.holes += [(round(x, 2), round(y, 2), d, k, n) for x, y, d, k, n in holes]
    return p

# ---------------------------------------------------------------- shared hole positions
SKID = [(sx * x, sy * y) for sx in (1, -1) for x, y in ((122, 32), (108, 40)) for sy in (1, -1)]   # Slash clip screws VERIFY
POSTS = [(100, 20), (100, -20), (-124, 20), (-124, -20), (-20, -20)]                                  # deck standoffs
BATT_POSTS = [(-116, 56), (44, 56)]
SERVO_BLK = [(45, 35), (95, 35)]           # block centres
SERVO_SCR = [(44, 35), (96, 35)]           # plate-to-block screws (offset outward to keep a web to the servo window)
MOTOR_FOOT = [(-93, 0), (-85, 8)]
GRID = []       # rev B: old ESC grid removed (VESC now held by zip ties through the slots below)
IMU_C = (4.0, -34.0)                       # IMU centre, as close to the CG as the deck post (-20,-20) and VESC allow (VERIFY CG by weighing)
IMU_SCR = [(IMU_C[0] - 15, IMU_C[1]), (IMU_C[0] + 15, IMU_C[1])]          # CP12 base to plate
IMU_DOWEL = [(IMU_C[0] - 15, IMU_C[1] - 11), (IMU_C[0] + 15, IMU_C[1] + 11)]        # diagonal dowels: base goes back in the same place after removal
ENC_SCR = [(41, -20), (55, -20)]           # encoder sensor bracket CP14
DECK2_ON_POSTS = [(-20, -20), (100, 20), (100, -20)]   # rev C: CP08 standoffs thread straight into the CP01-CP02 plate standoffs (no nut needed; diff housing blocks nuts at the front)
DECK2_POSTS = [(-28, 21)] + DECK2_ON_POSTS              # CP02 -> CP08 electronics deck
BOX_SCR = [(-100, 22), (-100, -22), (-45, 22), (-45, -22)]                          # CP02 -> CP11a signature box floor

# ---------------------------------------------------------------- CP01 bottom plate
p = MPart('CP01', 'Bottom plate (main chassis)', CF, 'Carbon fibre plate 3K twill, 3.0 mm (alt: 6061-T6 4 mm)', 'CNC routed (2D), countersinks', 1, PT,
          'Edges sanded/sealed with CA', 'Replaces the moulded Slash tub 6822')
holes = [(x, y, M4, 'csk', 'M4 FCS up into bulkhead/skid') for x, y in SKID]
holes += [(x, y, M3, 'csk', 'M3 FCS into deck standoff') for x, y in POSTS]
holes += [(x, y, M3, 'csk', 'M3 FCS into battery post') for x, y in BATT_POSTS]
holes += [(x, y, M3, 'csk', 'M3 FCS into servo block') for x, y in SERVO_SCR]
holes += [(x, y, M3, 'csk', 'M3 FCS into motor mount foot') for x, y in MOTOR_FOOT]
holes += [(x, y, M3, 'thru', 'electronics grid') for x, y in GRID]
# rev B (lead's camera-only architecture, 11 Dec 2026): IMU isolator base, encoder bracket, VESC tie slots
holes += [(x, y, M3, 'csk', 'M3 FCS into IMU base CP12 (tapped)') for x, y in IMU_SCR]
holes += [(x, y, 3.0, 'ream 3 H7', 'dowel pin 3 m6 x 8 locating IMU base CP12') for x, y in IMU_DOWEL]
holes += [(x, y, M3, 'csk', 'M3 FCS into heat-set insert, encoder bracket CP14') for x, y in ENC_SCR]
pockets = [slot(34, 40, -27.5, 4), slot(34, 40, -73, 4), slot(54, 60, -27.5, 4), slot(54, 60, -73, 4),   # VESC zip-tie slots
           rrect(49.5, 24, 90.5, 46, 2),   # servo window
           rrect(-60, -76, -45, -30, 4), rrect(-113, -25, -103, 25, 3)]                               # spur clearance slot
PLATE_OUT = poly_round([(130, 45), (112, 70), (62, 82), (-60, 82), (-120, 72), (-130, 52), (-130, -52), (-120, -72), (-60, -82), (62, -82), (112, -70), (130, -45)], 10)
plate(p, PZ, PT, PLATE_OUT, holes, pockets)

# ---------------------------------------------------------------- CP02 top deck (replaces both 6823 tie bars)
p = MPart('CP02', 'Top deck / upper brace (replaces tie bars 6823 F+R)', CF, 'Carbon fibre plate 3K twill, 2.5 mm', 'CNC routed (2D)', 1, DT,
          'Edges sanded/sealed with CA', 'Ends copy the tie-bar holes: VERIFY on the diff housings')
out = poly_round([(AX + 10, -32), (AX + 10, 32), (AX - 30, 30), (60, 28), (-AX + 30, 28), (-AX - 10, 32), (-AX - 10, -32), (-AX + 30, -28), (60, -28), (AX - 30, -30)], 6)
holes = []
for sx in (1, -1):
    holes += [(sx * AX - sx * 16, sy * 22, M3, 'thru', 'M3x10 BCS into diff housing (was tie bar)') for sy in (1, -1)]
    holes += [(sx * AX, sy * 26, M3, 'thru', 'M3 BCS into diff housing (was tie bar)') for sy in (1, -1)]
holes += [(x, y, M3, 'thru' if (x, y) in DECK2_ON_POSTS else 'csk', 'M3 M-F standoff (to CP08) threads through into the plate standoff' if (x, y) in DECK2_ON_POSTS else 'M3 FCS into deck standoff') for x, y in POSTS]
holes += [(x, y, M3, 'thru', 'M3 male thread of M-F standoff to CP08, nylock nut below') for x, y in DECK2_POSTS if (x, y) not in DECK2_ON_POSTS]
holes += [(x, y, M3, 'thru', 'M3 BCS + nylock, signature box floor CP11a') for x, y in BOX_SCR]
pockets = [rrect(-110, -14, -35, 14, 6), rrect(5, -14, 80, 14, 6), slot(AX - 6, AX + 2, 0, 8), slot(-AX - 2, -AX + 6, 0, 8)]
plate(p, DZ, DT, out, holes, pockets, csk_side='top')

# ---------------------------------------------------------------- CP03 motor mount (L bracket)
p = MPart('CP03', 'Motor mount, L bracket (540 motor, slotted for gear mesh)', ANOD, 'Aluminium 6061-T6 (or 7075-T6)', 'CNC milled, 2 setups', 1, 5,
          'Black anodised', 'Front bearing seat for the slipper shaft (Traxxas 5119 10x15x4)')
x0 = SPUR_X + 6          # face toward the spur (-102); motor face at x0 + 5
up = poly_round([(-50, PTOP), (18, PTOP), (18, 72), (-50, 72)], 5)
mesh = [slot(MOT_Y - 3, MOT_Y + 3, SHAFT_Z + 12.5, M3), slot(MOT_Y - 3, MOT_Y + 3, SHAFT_Z - 12.5, M3), slot(MOT_Y - 3, MOT_Y + 3, SHAFT_Z, 13)]
p.ext('YZ', x0, 5, [(up, mesh + [C(0, SHAFT_Z, 7.5)])])
p.ext('XY', PTOP, 6, [(rrect(x0, -9, x0 + 21, 18, 3), [C(x, y, TAP_M3 / 2) for x, y in MOTOR_FOOT])])   # foot beside the motor
p.holes = [(MOT_Y, SHAFT_Z + 12.5, M3, 'slot 6', 'M3 motor screw, slot for mesh'), (MOT_Y, SHAFT_Z - 12.5, M3, 'slot 6', 'M3 motor screw, slot for mesh'),
           (MOT_Y, SHAFT_Z, 13, 'slot 6', 'motor boss clearance'), (0, SHAFT_Z, 15, 'bore H7', 'bearing seat 10x15x4, H7 through'),
           (MOTOR_FOOT[0][0], MOTOR_FOOT[0][1], TAP_M3, 'tap M3', 'foot, from plate'), (MOTOR_FOOT[1][0], MOTOR_FOOT[1][1], TAP_M3, 'tap M3', 'foot, from plate')]

# CP04 (centre/slipper-shaft rear bearing support) is left out on purpose: the Slash centre transmission must be
# measured on a real car first. Design it after teardown.

# ---------------------------------------------------------------- CP05 servo blocks (2 identical)
for i, (bx, by) in enumerate(SERVO_BLK):
    p = MPart('CP05' + 'ab'[i], 'Servo mount block', ANOD, 'Aluminium 6061-T6', 'CNC milled', 1, 20, 'Black anodised',
              'Two identical blocks (order qty 2 of one drawing). Standard servo 20 mm wide, tabs at z 49')
    p.ext('XY', PTOP, 20, [(rrect(bx - 4, 24, bx + 4, 46, 1), [C(bx + (1.5 if i == 0 else -1.5), 30, TAP_M3 / 2), C(bx + (1.5 if i == 0 else -1.5), 40, TAP_M3 / 2), C(SERVO_SCR[i][0], by, TAP_M3 / 2)])])
    p.holes = [(SERVO_SCR[i][0], by, TAP_M3, 'tap M3 x8 deep', 'bottom, from plate'), (bx + (1.5 if i == 0 else -1.5), 30, TAP_M3, 'tap M3 x8 deep', 'top, servo tab'), (bx + (1.5 if i == 0 else -1.5), 40, TAP_M3, 'tap M3 x8 deep', 'top, servo tab')]
PARTS[-1].mfg['qty'] = 0; PARTS[-1].mfg['note'] = 'Same part as CP05a (qty counted there)'; PARTS[-2].mfg['qty'] = 2

# ---------------------------------------------------------------- CP06 battery strap
p = MPart('CP06', 'Battery hold-down strap', CF, 'Carbon fibre plate 3K twill, 2.0 mm', 'CNC routed (2D)', 1, 2.0, 'Edges sanded',
          'Sits on 2 x M3 standoffs 26 mm; 3S 5000 mAh pack 139x47x26 (VERIFY your pack height)')
plate(p, PTOP + 26, 2.0, poly_round([(-123, 49), (51, 49), (51, 63), (-123, 63)], 5),
      [(x, y, M3, 'thru', 'M3 BCS + washer into standoff') for x, y in BATT_POSTS], [slot(-95, -10, 56, 5), slot(0, 30, 56, 5)])

# ---------------------------------------------------------------- CP07 battery end stops (printed, 2)
for i, x0 in enumerate((-112, 35)):
    p = MPart('CP07' + 'ab'[i], 'Battery end stop', PET, 'PETG (or TPU 95A)', '3D printed, 4 walls, 40 % infill', 1, None, '',
              'Glued + 2 x M3 through the plate grid is optional')
    p.ext('XY', PTOP, 16, [(rrect(x0, 23, x0 + 5, 68, 1.5), [])])

# ---------------------------------------------------------------- bought hardware for the chassis we make
BOUGHT = [
    ('HX-M3-57', 'Standoff M3 x 57 F-F, aluminium hex 6 mm (plate to deck)', len(POSTS), 'Not a stock length: 55 mm + 2 mm washer, or have them turned. = deck underside - plate top, VERIFY'),
    ('HX-M3-26', 'Standoff M3 x 26 F-F, aluminium hex 6 mm (battery posts)', 2, ''),
    ('FCS-M4-12', 'Screw M4 x 12 countersunk (ISO 10642), steel black', len(SKID), 'Plate to Slash skids/bulkheads'),
    ('FCS-M3-8', 'Screw M3 x 8 countersunk (ISO 10642), steel black', len(POSTS) * 2 + 2 + 2 + 2, 'Plate/deck to standoffs, servo blocks, motor foot'),
    ('BCS-M3-10', 'Screw M3 x 10 button head (ISO 7380)', 8 + 2 + 4, 'Deck ends into diff housings, strap, servo tabs'),
    ('BRG-5119', 'Ball bearing 10x15x4 rubber sealed (Traxxas 5119)', 1, 'In CP03 (slipper shaft front)'),
]
