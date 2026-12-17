"""RR27 IMU base for laser cutting (3 mm acrylic), 17 Dec 2026.
Stack (bottom to top): P1 BASE, P2a NUT FRAME, P2b FRAME, P3 IMU DECK. P1+P2a+P2b are glued into one block
with 4 captive M3 nuts. The block bolts to the car's 19 mm aluminium bracket with its 4 existing holes;
the IMU (Adafruit 4754 BNO085, 25.4 x 22.86, M2.5 holes 20.32 x 17.78) bolts to the deck, and the deck
bolts to the block with 4 M3x10. Origin = centre of the bracket's 4-hole pattern. +Y = along the bracket,
towards its top holes (the end with the black printed part). Units mm.
"""
import math, json, os, sys
import ezdxf
from matplotlib.textpath import TextPath
from matplotlib.font_manager import FontProperties

OUT = sys.argv[1] if len(sys.argv) > 1 else 'out'
os.makedirs(OUT, exist_ok=True)

T = 3.0                       # acrylic sheet thickness
# --- bracket, measured from Sd's photos (VERIFY with calipers) ---
BR_W = 19.0
BR_HOLES = [(-7.10, 11.5), (5.90, 11.5), (-6.75, -11.5), (7.85, -11.5)]   # TL, TR, BL, BR
BR_HOLE_D = 3.3               # M3 through P1 (bracket holes measure ~4.3 top, ~3.3 bottom)
# --- IMU board ---
IMU_L, IMU_W = 25.4, 22.86    # board, 25.4 along Y
IMU_HX, IMU_HY = 17.78 / 2, 20.32 / 2
IMU_HOLE_D = 2.7              # M2.5 clearance
# --- block / deck ---
OW, OL, OR = 31.0, 53.0, 3.0  # outline width (X), length (Y), corner radius
WIN_X, WIN_Y, WIN_R = 12.4, 15.2, 3.0   # window half-sizes in the two frames
DS = [(-8.0, -20.5), (8.0, -20.5), (-8.0, 20.5), (8.0, 20.5)]   # deck screws
DS_SNUG = {0, 3}              # diagonal pair drawn snug = locating holes
NUT_AF = 5.7                  # M3 nut 5.5 AF + 0.2

def rrect(cx, cy, w, h, r, n=8):
    pts = []
    for (qx, qy, a0) in [(w/2-r, h/2-r, 0), (-w/2+r, h/2-r, 90), (-w/2+r, -h/2+r, 180), (w/2-r, -h/2+r, 270)]:
        for i in range(n + 1):
            a = math.radians(a0 + 90 * i / n)
            pts.append((cx + qx + r*math.cos(a), cy + qy + r*math.sin(a)))
    return pts

def hexagon(cx, cy, af):
    rc = af / math.sqrt(3)     # circumradius; flats parallel to X
    return [(cx + rc*math.cos(math.radians(60*i)), cy + rc*math.sin(math.radians(60*i))) for i in range(6)]

def arrow(cx, cy, L=14, w=1.6, hw=4.5, hl=5):
    y0, y1 = cy - L/2, cy + L/2 - hl
    return [(cx-w/2, y0), (cx+w/2, y0), (cx+w/2, y1), (cx+hw/2, y1), (cx, cy+L/2), (cx-hw/2, y1), (cx-w/2, y1)]

FP = FontProperties(family='DejaVu Sans', weight='bold')
def text_polys(s, x, y, size, center=True):
    tp = TextPath((0, 0), s, size=size, prop=FP)
    polys = [p for p in tp.to_polygons() if len(p) > 2]
    if not polys: return []
    xs = [q[0] for p in polys for q in p]; ys = [q[1] for p in polys for q in p]
    dx = x - ((min(xs)+max(xs))/2 if center else min(xs)); dy = y - (min(ys)+max(ys))/2
    return [[(q[0]+dx, q[1]+dy) for q in p] for p in polys]

# each part: dict(name, cut=[('poly',pts)|('circle',x,y,d)], eng=[...])
def outline(): return ('poly', rrect(0, 0, OW, OL, OR))
def window(): return ('poly', rrect(0, 0, 2*WIN_X, 2*WIN_Y, WIN_R))

parts = []
p1 = dict(id='P1', name='BASE', qty=1, cut=[outline()] + [('circle', x, y, BR_HOLE_D) for x, y in BR_HOLES]
          + [('circle', x, y, 3.4) for x, y in DS], eng=[])   # DS holes = room for the M3x10 tips
p1['eng'] += [('poly', p) for p in text_polys('P1', 0, 0, 5)]
p1['eng'] += [('line', (-BR_W/2, -24), (-BR_W/2, 24)), ('line', (BR_W/2, -24), (BR_W/2, 24))]   # bracket edges, underside guide
parts.append(p1)
p2a = dict(id='P2a', name='NUT FRAME', qty=1, cut=[outline(), window()] + [('poly', hexagon(x, y, NUT_AF)) for x, y in DS], eng=[])
p2a['eng'] += [('poly', p) for p in text_polys('P2a', 0, -23.8, 2.6)]
parts.append(p2a)
p2b = dict(id='P2b', name='FRAME', qty=1, cut=[outline(), window()] + [('circle', x, y, 3.4) for x, y in DS], eng=[])
p2b['eng'] += [('poly', p) for p in text_polys('P2b', 0, -23.8, 2.6)]
parts.append(p2b)
deck_cut = [outline()] + [('circle', x, y, 3.1 if i in DS_SNUG else 3.4) for i, (x, y) in enumerate(DS)]
deck_cut += [('circle', sx*IMU_HX, sy*IMU_HY, IMU_HOLE_D) for sx in (-1, 1) for sy in (-1, 1)]
p3 = dict(id='P3', name='IMU DECK', qty=1, cut=deck_cut, eng=[('poly', rrect(0, 0, IMU_W, IMU_L, 0.6, 2))])
p3['eng'] += [('poly', arrow(0, 0, 14))] + [('poly', p) for p in text_polys('+X', 5.2, 4.5, 3.2)]
p3['eng'] += [('poly', p) for p in text_polys('IMU', 0, -23.6, 2.6)]
parts.append(p3)
cw, cl = 25.0, 32.0
cp = dict(id='C1', name='TEST COUPON (cut first)', qty=1, cut=[('poly', rrect(0, 0, cw, cl, 2))] + [('circle', x, y, BR_HOLE_D) for x, y in BR_HOLES],
          eng=[('line', (-BR_W/2, -15), (-BR_W/2, 15)), ('line', (BR_W/2, -15), (BR_W/2, 15))])
cp['eng'] += [('poly', p) for p in text_polys('TEST', 0, 0, 3)]
parts.append(cp)

def add(msp, ent, dx, dy, layer):
    if ent[0] == 'poly':
        msp.add_lwpolyline([(x+dx, y+dy) for x, y in ent[1]], close=True, dxfattribs={'layer': layer})
    elif ent[0] == 'circle':
        msp.add_circle((ent[1]+dx, ent[2]+dy), ent[3]/2, dxfattribs={'layer': layer})
    elif ent[0] == 'line':
        msp.add_line((ent[1][0]+dx, ent[1][1]+dy), (ent[2][0]+dx, ent[2][1]+dy), dxfattribs={'layer': layer})

def new_doc():
    d = ezdxf.new('R2010', setup=False); d.units = ezdxf.units.MM
    d.header['$INSUNITS'] = 4; d.header['$MEASUREMENT'] = 1
    d.layers.add('CUT', color=1); d.layers.add('ENGRAVE', color=5)
    return d

def write(fname, items, with_eng=True):
    d = new_doc(); m = d.modelspace()
    for part, dx, dy in items:
        for e in part['cut']: add(m, e, dx, dy, 'CUT')
        if with_eng:
            for e in part['eng']: add(m, e, dx, dy, 'ENGRAVE')
    d.saveas(os.path.join(OUT, fname))

# nest on one sheet: 4 parts in a row + coupon, 5 mm gaps, origin bottom-left at (0,0)
gap = 5.0
layout = []; x = OW/2 + gap
for p in parts[:4]:
    layout.append((p, x, OL/2 + gap)); x += OW + gap
layout.append((parts[4], x + cw/2 - OW/2 + 0, cl/2 + gap)); x += cw + gap
sheet = (x, OL + 2*gap)
write('RR27_IMU_base_ALL_3mm_acrylic.dxf', layout)
write('RR27_IMU_base_ALL_3mm_acrylic_CUT_ONLY.dxf', layout, with_eng=False)
for p in parts:
    write('RR27_IMU_base_%s.dxf' % p['id'], [(p, 0, 0)])
json.dump(dict(sheet=sheet, parts=[(p['id'], p['name']) for p in parts], br_holes=BR_HOLES, ds=DS), open(os.path.join(OUT, 'layout.json'), 'w'), indent=1)
print('sheet', sheet)
