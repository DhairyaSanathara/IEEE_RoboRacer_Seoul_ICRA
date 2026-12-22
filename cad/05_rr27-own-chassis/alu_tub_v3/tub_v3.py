"""RR27 aluminium copy of Traxxas Slash 4x4 tub 6822 - v3 flat drop-in plate (Fusion master) (shape traced from Traxxas 68386-4 chassis exploded view,
overall size from published 6822 spec: 310 x 180 mm). Plan view, X = 0 at front tip, X positive rearward, Y positive = car left.
Hole positions APPROXIMATE (read off the exploded view). Writes DXF + JSON for the Fusion builder."""
import json, ezdxf, sys, os
from shapely.geometry import Polygon
OUT = sys.argv[1]; os.makedirs(OUT, exist_ok=True)
T = 4.0  # 6061-T6 plate thickness
raw = [(0, -46), (0, 46), (85, 90), (288, 90), (310, 64), (310, -64), (288, -90), (85, -90)]  # front = long taper (narrow nose), rear = wide with chamfers (D&D 6822 photo + Traxxas view)
g = Polygon(raw).buffer(-8, join_style=2).buffer(8, resolution=8)
OUTLINE = [(round(x, 3), round(y, 3)) for x, y in g.exterior.coords][:-1]
H = []
def h(x, y, d, what): H.append({'x': x, 'y': y, 'd': d, 'what': what})
for y in (28, -28): h(10, y, 3.5, 'front bulkhead / diff housing 6881 (countersink, from bottom)')
for y in (38, -38): h(30, y, 3.5, 'front bulkhead / diff housing 6881 (countersink, from bottom)')
for y in (28, -28): h(300, y, 3.5, 'rear bulkhead / diff housing 6880 (countersink, from bottom)')
for y in (38, -38): h(280, y, 3.5, 'rear bulkhead / diff housing 6880 (countersink, from bottom)')
for x in (110, 255):
    for y in (82, -82): h(x, y, 3.2, 'nerf bar 5823 (2575 3x6 BCS)')
for x, y in ((80, -60), (272, -60)): h(x, y, 3.2, 'battery hold-down 5827 post')
for x, y in ((150, 52), (196, 52)): h(x, y, 3.2, 'ESC 3355R (2579 3x15 BCS)')
for x, y in ((40, -22), (40, -50), (60, -50)): h(x, y, 3.2, 'receiver box 3924 (2577 3x10 BCS)')
for x, y in ((60, 40), (60, 62), (108, 40), (108, 62)): h(x, y, 3.2, 'servo 2075 mount bracket')
for x, y in ((70, 6), (246, 6)): h(x, y, 3.2, 'centre driveshaft cover 6841 (2575 3x6 BCS)')

for x, y in ((228, 30), (262, 30), (228, 74), (262, 74)): h(x, y, 3.2, 'motor mount / slipper (centre transmission) - VERIFY pattern')
SLOTS = [{'x0': 95, 'x1': 250, 'y': -60, 'w': 10, 'what': 'battery strap / lightening slot under battery'},
         {'x0': 110, 'x1': 220, 'y': 0, 'w': 14, 'what': 'centre driveshaft clearance'}]
CUTS = [{'x': 245, 'y': 52, 'd': 44, 'what': 'spur gear / motor clearance (rear left)'}]
STANDOFFS = [  # aluminium posts that replace moulded lugs of the plastic tub (height = VERIFY on real tub)
 *[{'x': x, 'y': y, 'd': 8, 'h': 12, 'what': 'servo mount post'} for x, y in ((60, 40), (60, 62), (108, 40), (108, 62))],
 *[{'x': x, 'y': y, 'd': 8, 'h': 20, 'what': 'battery hold-down 5827 post'} for x, y in ((80, -60), (272, -60))],
 *[{'x': x, 'y': y, 'd': 7, 'h': 6, 'what': 'receiver box 3924 post'} for x, y in ((40, -22), (40, -50), (60, -50))],
 *[{'x': x, 'y': y, 'd': 7, 'h': 4, 'what': 'ESC pad'} for x, y in ((150, 52), (196, 52))]]
json.dump({'standoffs': STANDOFFS, 'thickness': T, 'outline': OUTLINE, 'holes': H, 'slots': SLOTS, 'cuts': CUTS}, open(os.path.join(OUT, 'tub_v3.json'), 'w'), indent=1)
doc = ezdxf.new('R2010', setup=True); doc.units = ezdxf.units.MM; doc.header['$INSUNITS'] = 4
doc.layers.add('CUT', color=1); m = doc.modelspace(); A = {'layer': 'CUT'}
m.add_lwpolyline(OUTLINE, close=True, dxfattribs=A)
for q in H: m.add_circle((q['x'], q['y']), q['d'] / 2, dxfattribs=A)
for c in CUTS: m.add_circle((c['x'], c['y']), c['d'] / 2, dxfattribs=A)
for s in SLOTS:
    r = s['w'] / 2; y = s['y']
    m.add_lwpolyline([(s['x0'], y - r, 0), (s['x1'], y - r, 1), (s['x1'], y + r, 0), (s['x0'], y + r, 1)], format='xyb', close=True, dxfattribs=A)
doc.layers.add('LABEL_NOT_CUT', color=3)
import collections
lab=collections.OrderedDict()
for q in H:
    k=q['what'].split(' ')[0]+' '+q['what'].split(' ')[1]
    m.add_text(k, height=3, dxfattribs={'layer':'LABEL_NOT_CUT'}).set_placement((q['x']+3, q['y']+2))
doc.saveas(os.path.join(OUT, 'RR27_AluTub_6822-copy_6061-T6_4mm_v3.dxf'))
with open(os.path.join(OUT, 'hole_table_v3.csv'), 'w') as f:
    f.write('x_mm_from_front,y_mm_left_positive,dia_mm,what\n')
    for q in H: f.write(f"{q['x']},{q['y']},{q['d']},{q['what']}\n")
print(len(H), 'holes')
