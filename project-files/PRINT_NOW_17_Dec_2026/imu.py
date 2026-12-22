"""RR27 IMU mounts, rigid (team decision 13 Dec): BNO085 Adafruit 4754, holes M2.5 at 20.4 x 17.8 (from Adafruit STEP).
M-10: deck version on the 20 mm grid (2 thumb screws + 2 steel dowels, keyed so it only fits one way).
M-11: clamp onto the 20 x 20 carbon camera spine (two halves, 2 x M3), so IMU and camera stay one rigid unit."""
import sys, os, json, cadquery as cq
OUT = sys.argv[1]; os.makedirs(OUT, exist_ok=True)
G = 20.0; M3 = 3.4; M25_INS = (3.4, 6.0); DOW = 2.95
HX, HY = 20.4 / 2, 17.8 / 2
def ins(p, z0, pts, d=M25_INS):
    for x, y in pts: p = p.cut(cq.Workplane('XY').workplane(offset=z0 - d[1]).center(x, y).circle(d[0] / 2).extrude(d[1]))
    return p
BH = [(sx * HX, sy * HY) for sx in (-1, 1) for sy in (-1, 1)]

# ---- M-10 deck version: 60 x 40 footprint (3 x 2 cells), base 4 mm, 4 bosses 3 mm, board 7 mm above the deck
L, Wd = 3 * G - 0.4, 2 * G - 0.4
p = cq.Workplane('XY').box(L, Wd, 4, centered=(True, True, False)).edges('|Z').fillet(3)
for x, y in BH: p = p.union(cq.Workplane('XY').workplane(offset=4).center(x, y).circle(3.5).extrude(3))
p = p.union(cq.Workplane('XY').workplane(offset=4).rect(26, 3).extrude(1.2))                 # x-axis rib (stiffness + direction)
p = p.union(cq.Workplane('XY').workplane(offset=4).center(-2, -13).polyline([(0, -3), (5, 0), (0, 3)]).close().extrude(1.2))   # +X arrow
p = ins(p, 7, BH)
for x, y in [(-20, -10), (20, 10)]:                                     # thumb screws on a diagonal (grid holes)
    p = p.cut(cq.Workplane('XY').center(x, y).circle(M3 / 2).extrude(4))
    p = p.cut(cq.Workplane('XY').workplane(offset=3).center(x, y).circle(4.25).extrude(1))
for x, y in [(20, -10)]:                                                # one dowel + one D-slot = keyed, one way only
    p = p.cut(cq.Workplane('XY').center(x, y).circle(DOW / 2).extrude(4))
p = p.cut(cq.Workplane('XY').center(-20, 10).slot2D(5.0, DOW, 0).extrude(4))
add = [('RR27-M-10', 'IMU BNO085 rigid deck mount', p, 'flat, base down', '6 walls', '100%', '4x M2.5 heat-set (3.4 hole, 6 deep)',
        '4x M2.5x6 + 2x M3x12 thumb screws + 1 steel dowel 3x8',
        'Rigid, no isolators (team decision 13 Dec). Board 7 mm above the deck. One dowel + one slot, so it only goes back one way and keeps the IMU calibration. Engraved arrow = IMU +X = car forward.')]

# ---- M-11 spine clamp: around a 20 x 20 tube (20.3 bore), split along the top face; IMU pad on top
W = 32.0; D = 34.0; Hb = 20.3 + 2 * 4
base = cq.Workplane('XY').box(D, W, Hb, centered=(True, True, False)).edges('|Z').fillet(2)
base = base.cut(cq.Workplane('XY').workplane(offset=4).box(D, 20.3, 20.3, centered=(True, True, False)))   # tube along x
low = base.cut(cq.Workplane('XY').workplane(offset=4 + 20.3 - 0.4).box(D, W, 10, centered=(True, True, False)))   # lower clamp (U)
for y in (-13, 13):
    low = low.cut(cq.Workplane('XY').center(0, y).circle(M3 / 2).extrude(Hb))
    low = low.cut(cq.Workplane('XY').center(0, y).polygon(6, 6.4).extrude(3))     # nut trap underneath, M3
cap = cq.Workplane('XY').box(D, W, 6, centered=(True, True, False)).edges('|Z').fillet(2)
for y in (-13, 13):
    cap = cap.cut(cq.Workplane('XY').center(0, y).circle(M3 / 2).extrude(6))
    cap = cap.cut(cq.Workplane('XY').workplane(offset=4.5).center(0, y).circle(3.2).extrude(1.5))
pad = cq.Workplane('XY').workplane(offset=6).box(28, 23, 3, centered=(True, True, False))
cap = cap.union(pad)
BH2 = [(sx * HX, sy * HY) for sx in (-1, 1) for sy in (-1, 1)]
cap = ins(cap, 9, BH2)
cap = cap.union(cq.Workplane('XY').workplane(offset=9).center(10, 0).polyline([(0, -2.5), (4, 0), (0, 2.5)]).close().extrude(0.8))
add += [('RR27-M-11a', 'IMU spine clamp, lower half (20x20 tube)', low, 'U opening up, flat bottom down', '6 walls', '100%', '-',
         '2x M3 nut in the traps', 'Clamps the 20 x 20 carbon camera spine, next to the front camera.'),
        ('RR27-M-11b', 'IMU spine clamp, cap with BNO085 pad', cap, 'flat, pad up', '6 walls', '100%', '4x M2.5 heat-set',
         '2x M3x30 SHCS + 4x M2.5x6', 'Use M-11 when the camera spine is built; until then use M-10 on the deck.')]
rows = []
for pid, name, shp, orient, walls, infill, insr, screws, notes in add:
    s = shp.val(); fn = '%s_%s_PETG_x1' % (pid, name.split(',')[0].replace(' ', '-'))
    cq.exporters.export(cq.Workplane().add(s), '%s/%s.stl' % (OUT, fn), tolerance=0.02, angularTolerance=0.1)
    cq.exporters.export(cq.Workplane().add(s), '%s/%s.step' % (OUT, fn))
    b = s.BoundingBox(); m = s.Volume() / 1000 * 1.27
    rows.append(dict(id=pid, name=name, file=fn + '.stl', size='%.0f x %.0f x %.0f' % (b.xlen, b.ylen, b.zlen), mass=round(m, 1), time=round(6 + m * 3.2),
                     orient=orient, walls=walls, infill=infill, inserts=insr, screws=screws, notes=notes, solids=len(s.Solids())))
json.dump(rows, open(OUT + '/imu.json', 'w'), indent=1)
for r in rows: print(r['id'], r['size'], r['mass'], r['time'], r['solids'])
