"""PRELIMINARY aluminium replacement for the Slash 4x4 tub 6822 (68386-4). Positions = estimated model (slash_model.py),
NOT measured. Origin = mid-wheelbase on the car centre line, X forward, Y left, top view. Layer CUT only."""
import sys, os, math, ezdxf
from shapely.geometry import Polygon
def poly_round(pts, r):
    g = Polygon(pts).buffer(-r, join_style=2).buffer(r, resolution=16)
    return [tuple(c) for c in g.exterior.coords][:-1]
OUT = sys.argv[1]; os.makedirs(OUT, exist_ok=True)
CH_OUT = poly_round([(130, 45), (112, 70), (62, 82), (-60, 82), (-118, 72), (-148, 46), (-148, -46), (-118, -72), (-60, -82), (62, -82), (112, -70), (130, -45)], 10)
H = []  # (x, y, dia, label)
for x, y in ((122, 32), (122, -32), (108, 40), (108, -40)): H.append((x, y, 3.4, 'front bulkhead/diff housing clip (3937 screw)'))
for x, y in ((-140, 32), (-140, -32), (-126, 40), (-126, -40)): H.append((x, y, 3.4, 'rear bulkhead/diff housing clip (3937 screw)'))
for y in (-40, 6): H.append((-88, y, 3.4, 'motor mount 6860 foot (2577 screw)'))
for x, y in ((-103, 31), (52, 31)): H.append((x, y, 3.4, 'battery hold-down post 5827 (M3 aluminium post)'))
for x, y in ((45, 29), (45, 41), (95, 29), (95, 41)): H.append((x, y, 3.4, 'servo 2075 mount bracket (aluminium angle)'))
for x, y in ((-32, -55), (6, -55)): H.append((x, y, 3.4, 'ESC / VESC mount'))
for x, y in ((-60, 68), (-60, -68), (100, 62), (100, -62)): H.append((x, y, 3.4, 'deck / body-mount standoff'))
SLOTS = [(-30, 20, -22, 9), (-30, 20, 22, 9), (60, 95, 0, 8)]  # x0, x1, y, width
doc = ezdxf.new('R2010', setup=True); doc.units = ezdxf.units.MM; doc.header['$INSUNITS'] = 4
doc.layers.add('CUT', color=1); m = doc.modelspace()
m.add_lwpolyline(CH_OUT, close=True, dxfattribs={'layer': 'CUT'})
for x, y, d, _ in H: m.add_circle((x, y), d / 2, dxfattribs={'layer': 'CUT'})
for x0, x1, y, w in SLOTS:
    r = w / 2
    m.add_lwpolyline([(x0, y - r, 0), (x1, y - r, 1), (x1, y + r, 0), (x0, y + r, 1)], format='xyb', close=True, dxfattribs={'layer': 'CUT'})
fn = 'RR27_AluTub_6822-replacement_6061-T6_4mm_PRELIM_rev0.dxf'; doc.saveas(os.path.join(OUT, fn))
xs = [p[0] for p in CH_OUT]; ys = [p[1] for p in CH_OUT]
print(fn, 'size %.1f x %.1f' % (max(xs) - min(xs), max(ys) - min(ys)), 'holes', len(H))
with open(os.path.join(OUT, 'hole_table.csv'), 'w') as f:
    f.write('x_mm,y_mm,dia_mm,purpose (ESTIMATED - verify on the real 6822 tub)\n')
    for x, y, d, l in H: f.write(f'{x},{y},{d},{l}\n')
