"""RR27 print pack v1 (16 Dec 2026): board trays and small parts that depend only on the bought parts and the
mount standard RR27-MS1 (20 mm deck grid, M3 heat-set inserts, steel dowels, <=2 screws per module).
Every part is modelled in its PRINT orientation (flat face on z = 0). Units mm.
Run: python print_pack.py OUTDIR"""
import sys, os, json, math
import cadquery as cq

OUT = sys.argv[1] if len(sys.argv) > 1 else 'out'
os.makedirs(OUT + '/stl', exist_ok=True); os.makedirs(OUT + '/step', exist_ok=True)

G = 20.0                 # deck grid pitch
CLR = 0.4                # footprint = n*20 - 0.4
BASE_T = 3.0             # tray base
M3_CLR = 3.4             # M3 clearance
WASH_CB = (8.5, 1.0)     # counterbore for the 7 mm washer + O-ring under the thumb screw
DOWEL = 2.95             # press fit for steel 3 x 8 dowel, 5 deep from below
INS_M3 = (4.0, 7.0)      # M3 heat-set insert hole dia, depth (insert 5.7 L)
INS_M25 = (3.4, 6.0)     # M2.5 heat-set insert hole dia, depth (insert 4 L)
BOSS_OD = 8.0

def tray(nx, ny, screw_cells, dowel_cells):
    """base plate n x m grid cells; screw/dowel cells are grid-hole indices (i, j) from the tray corner"""
    L, W = nx * G - CLR, ny * G - CLR
    p = cq.Workplane('XY').box(L, W, BASE_T, centered=(True, True, False)).edges('|Z').fillet(3)
    def gp(i, j): return (-nx * G / 2 + G / 2 + i * G, -ny * G / 2 + G / 2 + j * G)
    for c in screw_cells:
        x, y = gp(*c)
        p = p.cut(cq.Workplane('XY').center(x, y).circle(M3_CLR / 2).extrude(BASE_T))
        p = p.cut(cq.Workplane('XY').workplane(offset=BASE_T - WASH_CB[1]).center(x, y).circle(WASH_CB[0] / 2).extrude(WASH_CB[1]))
    for c in dowel_cells:
        x, y = gp(*c)
        p = p.cut(cq.Workplane('XY').center(x, y).circle(DOWEL / 2).extrude(min(5.0, BASE_T + 2)))
    return p, gp

def boss(p, pts, h, ins):
    for x, y in pts:
        p = p.union(cq.Workplane('XY').workplane(offset=BASE_T).center(x, y).circle(BOSS_OD / 2).extrude(h))
        p = p.cut(cq.Workplane('XY').workplane(offset=BASE_T + h - ins[1]).center(x, y).circle(ins[0] / 2).extrude(ins[1]))
    return p

def cradle(p, L, W, H, wall=2.4, cx=0.0, cy=0.0, open_ends=True):
    """U-cradle walls around a device L x W x H (0.3 clearance each side); ends open for cables"""
    iL, iW = L + 0.6, W + 0.6
    outer = cq.Workplane('XY').workplane(offset=BASE_T).center(cx, cy).rect(iL + 2 * wall, iW + 2 * wall).extrude(H * 0.6)
    inner = cq.Workplane('XY').workplane(offset=BASE_T).center(cx, cy).rect(iL, iW).extrude(H * 0.6)
    w = outer.cut(inner)
    if open_ends:
        w = w.cut(cq.Workplane('XY').workplane(offset=BASE_T).center(cx, cy).rect(iL + 2 * wall + 1, iW * 0.6).extrude(H))
    return p.union(w)

def clamp_bar(span, W=10.0, T=4.0, drop=0.0):
    """bar screwed down over a device by 2 M3 into inserts on the tray; drop = rib depth pressing on the device"""
    b = cq.Workplane('XY').box(span, W, T, centered=(True, True, False)).edges('|Z').fillet(2)
    for s in (-1, 1):
        b = b.cut(cq.Workplane('XY').center(s * (span / 2 - 5), 0).circle(M3_CLR / 2).extrude(T))
    return b

PARTS = []   # (id, name, material, qty, shape, orient, walls, infill, supports, inserts, screws, notes)
def add(*a): PARTS.append(a)

# ---- M01 Jetson Nano B01 tray: holes 86 x 58 M2.5, footprint 6 x 4 cells
p, gp = tray(7, 5, [(0, 0), (6, 4)], [(6, 0), (0, 4)])
p = boss(p, [(sx * 43, sy * 29) for sx in (-1, 1) for sy in (-1, 1)], 6.0, INS_M25)
for sx in (-1, 1):                                                   # cable-tie slots for the barrel / USB leads
    p = p.cut(cq.Workplane('XY').center(sx * 55, 0).rect(4, 12).extrude(BASE_T))
add('RR27-M-01', 'Jetson Nano B01 tray', 'PETG', 1, p, 'flat, base down', '4 walls (6 at bosses)', '30% gyroid', 'no',
    '4x M2.5 heat-set (3.4 hole, 6 deep)', '4x M2.5x6 board screws, 2x M3 thumb screws, 2x steel dowel 3x8',
    'Holes 86 x 58 (NVIDIA B01). Bosses 6 mm tall give air under the carrier.')

# ---- M02 FS-iA10B receiver tray + clamp: 51 x 34 x 15
p, gp = tray(5, 3, [(0, 0), (4, 2)], [(4, 0), (0, 2)])
p = cradle(p, 51, 34, 15)
p = boss(p, [(-(51 / 2 + 8), 0), (51 / 2 + 8, 0)], 15.0, INS_M3)
add('RR27-M-02', 'Receiver FS-iA10B tray', 'PETG', 1, p, 'flat, base down', '5 walls', '30% gyroid', 'no',
    '2x M3 heat-set', '2x M3x8 for the clamp bar, 2x M3 thumb screws, 2x dowel 3x8', 'Clamp bar M-02b holds it upside down (rollover rule).')
add('RR27-M-02b', 'Receiver clamp bar', 'PETG', 1, clamp_bar(51 + 16 + 2), 'flat', '4 walls', '40%', 'no', '-', '(listed in M-02)', '')

# ---- M03 UBEC tray: 45 x 25 x 10
p, gp = tray(4, 2, [(0, 0), (3, 1)], [(3, 0), (0, 1)])
p = cradle(p, 45, 25, 10)
p = boss(p, [(-(45 / 2 + 8), 0), (45 / 2 + 8, 0)], 10.0, INS_M3)
add('RR27-M-03', 'UBEC 5V 7A tray', 'PETG', 1, p, 'flat, base down', '5 walls', '30% gyroid', 'no', '2x M3 heat-set',
    '2x M3x8 clamp, 2x M3 thumb screws, 2x dowel 3x8', 'UBEC size 45 x 25 x 10 is from the listing (VERIFY with calipers before printing).')
add('RR27-M-03b', 'UBEC clamp bar', 'PETG', 1, clamp_bar(45 + 16 + 2), 'flat', '4 walls', '40%', 'no', '-', '(listed in M-03)', '')

# ---- M04 RC relay (kill chain) tray: 40 x 22 x 18
p, gp = tray(4, 2, [(0, 0), (3, 1)], [(3, 0), (0, 1)])
p = cradle(p, 40, 22, 18)
p = boss(p, [(-(40 / 2 + 7), 0), (40 / 2 + 7, 0)], 18.0, INS_M3)
add('RR27-M-04', 'Kill relay 10A tray', 'PETG', 1, p, 'flat, base down', '5 walls', '30% gyroid', 'no', '2x M3 heat-set',
    '2x M3x8 clamp, 2x M3 thumb screws, 2x dowel 3x8', 'Relay size from the listing (VERIFY).')
add('RR27-M-04b', 'Relay clamp bar', 'PETG', 1, clamp_bar(40 + 14 + 2), 'flat', '4 walls', '40%', 'no', '-', '(listed in M-04)', '')

# ---- M05 XT60 panel holder (2 sockets), screws to 2 grid holes
L = 2 * G - CLR
p = cq.Workplane('XY').box(L, 14, 22, centered=(True, True, False)).edges('|Z').fillet(2)
for s in (-1, 1):
    p = p.cut(cq.Workplane('XY').workplane(offset=6).center(s * 10, 0).rect(16.1, 8.5).extrude(16))   # XT60 housing 15.5 x 8 + 0.3
    p = p.cut(cq.Workplane('XY').center(s * 10, 0).rect(10, 5).extrude(6))                             # solder cups / wires out below
p = cq.Workplane('XY').add(p.val())
foot = cq.Workplane('XY').box(L, 30, 3, centered=(True, True, False)).edges('|Z').fillet(2)
for s in (-1, 1): foot = foot.cut(cq.Workplane('XY').center(s * 10, 11).circle(M3_CLR / 2).extrude(3))
p = foot.union(p.translate((0, -8, 0)))
add('RR27-M-05', 'XT60 double holder (pack / VESC / compute)', 'PETG', 2, p, 'flat, foot down', '4 walls', '40%', 'no', '-',
    '2x M3 per holder into the grid', 'Socket pocket 16.1 x 8.5 for Amass XT60 (15.5 x 8). Glue sockets with a drop of CA if loose.')

# ---- M06 Cable clip, TPU (12 AWG pair or one USB-C cable), M3 into the grid; ring axis along y, opening on top
c = cq.Workplane('XY').box(20, 10, 2.4, centered=(True, True, False)).edges('|Z').fillet(2)
c = c.cut(cq.Workplane('XY').center(-6, 0).circle(M3_CLR / 2).extrude(2.4))
ring = cq.Workplane('XZ').center(4, 6.0).circle(6.0).circle(4.0).extrude(5, both=True)
ring = ring.cut(cq.Workplane('XY').workplane(offset=9.0).center(4, 0).rect(5.0, 12).extrude(5))      # 5 mm snap opening on top
c = c.union(ring)
add('RR27-M-06', 'Cable clip, snap (12 AWG pair / USB-C)', 'TPU 95A', 12, c, 'flat, tab down', '3 walls', '100%', 'no', '-',
    '1x M3x6 + washer each', '8 mm bore, 5 mm snap opening. Print a sheet of 12.')

# ---- M07 Receiver antenna tube holder, TPU: 2 tubes at 90 deg (diversity)
a = cq.Workplane('XY').box(30, 12, 3, centered=(True, True, False)).edges('|Z').fillet(2)
a = a.cut(cq.Workplane('XY').center(-10, 0).circle(M3_CLR / 2).extrude(3))
a = a.union(cq.Workplane('XY').center(3, 0).circle(3.5).extrude(25))                                # vertical tube
a = a.union(cq.Workplane('YZ').workplane(offset=3).center(0, 3.5).circle(3.5).extrude(26))           # horizontal tube along +x, on the bed
a = a.cut(cq.Workplane('XY').center(3, 0).circle(1.6).extrude(25))
a = a.cut(cq.Workplane('YZ').workplane(offset=7).center(0, 3.5).circle(1.6).extrude(22))
add('RR27-M-07', 'Antenna tube holder (2 tubes, 90 deg)', 'TPU 95A', 1, a, 'flat, base down', '3 walls', '100%', 'no', '-',
    '1x M3x6', 'For 3 mm antenna tubes; the two FS-iA10B aerials at 90 deg to each other, tips outside the box.')

# ---- M08 Deck nut rail (under a carbon deck): hex pockets 5.6 AF, nuts epoxied, 20 mm pitch
def rail(n):
    r = cq.Workplane('XY').box(n * G - 2, 10, 4, centered=(True, True, False)).edges('|Z').fillet(2)
    for k in range(n):
        x = -(n - 1) * G / 2 + k * G
        r = r.cut(cq.Workplane('XY').center(x, 0).circle(M3_CLR / 2).extrude(4))
        r = r.cut(cq.Workplane('XY').center(x, 0).polygon(6, 5.75 / math.cos(math.pi / 6)).extrude(2.6))
    return r
add('RR27-M-08a', 'Deck nut rail, 5 holes', 'PETG', 4, rail(5), 'flat, hex pockets up', '4 walls', '60%', 'no', '-',
    '5x M3 nut per rail, epoxy', 'Glue under the CF deck along a grid row; screws go in from ABOVE (RR27-MS1).')
add('RR27-M-08b', 'Deck nut rail, 8 holes', 'PETG', 2, rail(8), 'pockets up', '4 walls', '60%', 'no', '-', '8x M3 nut per rail, epoxy', '')

# ---- M09 Thumb knob for M3 socket-head screws (captive: O-ring under the tray counterbore)
k = cq.Workplane('XY').circle(6).extrude(6)
for t in range(12):
    a_ = math.radians(30 * t)
    k = k.cut(cq.Workplane('XY').center(6.2 * math.cos(a_), 6.2 * math.sin(a_)).circle(0.9).extrude(6))
k = k.cut(cq.Workplane('XY').workplane(offset=1.5).circle(5.5 / 2).extrude(4.5))   # M3 SHCS head 5.5 x 3, press in
k = k.cut(cq.Workplane('XY').circle(M3_CLR / 2).extrude(1.5))
add('RR27-M-09', 'Thumb knob for M3 SHCS (makes any M3 x 12 a thumb screw)', 'PETG', 16, k, 'head pocket up', '4 walls', '100%', 'no', '-',
    'press onto an M3x12 SHCS head', 'Use if you do not buy knurled thumb screws. 2 per tray.')

# ---- check: every thumb-screw counterbore and dowel hole is still open (nothing grew into it)
def tray_holes_ok(shp, nx, ny, cells):
    s_ = shp.val()
    for i, j in cells:
        x, y = -nx * G / 2 + G / 2 + i * G, -ny * G / 2 + G / 2 + j * G
        probe = cq.Solid.makeCylinder(4.2, 40, cq.Vector(x, y, BASE_T - 0.9))
        v = s_.intersect(probe).Volume()
        if v > 0.05: print('BLOCKED access above grid hole', (i, j), round(v, 2))
CHECK = {'RR27-M-01': (7, 5, [(0, 0), (6, 4)]), 'RR27-M-02': (5, 3, [(0, 0), (4, 2)]), 'RR27-M-03': (4, 2, [(0, 0), (3, 1)]), 'RR27-M-04': (4, 2, [(0, 0), (3, 1)])}
for pid, name, mat, qty, shp, *_ in PARTS:
    if pid in CHECK: print(pid, 'check'); tray_holes_ok(shp, *CHECK[pid])

# ---- export + stats
rows = []
for pid, name, mat, qty, shp, orient, walls, infill, sup, ins, screws, notes in PARTS:
    s = shp.val() if hasattr(shp, 'val') else shp
    sh = cq.Workplane('XY').add(s)
    fn = '%s_%s_%s_x%d' % (pid, name.split(' (')[0].replace(' ', '-').replace('/', '-').replace(',', ''), mat.split()[0], qty)
    cq.exporters.export(sh, '%s/stl/%s.stl' % (OUT, fn), tolerance=0.02, angularTolerance=0.1)
    cq.exporters.export(sh, '%s/step/%s.step' % (OUT, fn))
    bb = s.BoundingBox(); vol = s.Volume() / 1000.0
    rho = 1.21 if 'TPU' in mat else 1.27
    fill = 1.0 if '100' in infill else 0.6
    mass = vol * rho * fill
    tmin = 4 + mass * 3.0 * (1.6 if 'TPU' in mat else 1.0)
    rows.append(dict(id=pid, name=name, material=mat, qty=qty, file=fn + '.stl', size='%.0f x %.0f x %.0f' % (bb.xlen, bb.ylen, bb.zlen),
                     mass_g=round(mass, 1), time_min_each=round(tmin), orient=orient, walls=walls, infill=infill, supports=sup,
                     inserts=ins, screws=screws, notes=notes))
json.dump(rows, open(OUT + '/parts.json', 'w'), indent=1)
for r in rows: print(r['id'], r['size'], r['mass_g'], r['time_min_each'])
