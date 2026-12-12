"""Laser-cut DXF pack (acrylic mock-up) for the RR27 chassis plates.
Layers: CUT (red) = outlines + holes, ENGRAVE_FILL (blue) = part names / labels (closed text outlines, fill-engrave),
ENGRAVE_LINE (green) = footprints of what mounts on the plate (line-engrave / score).
Writes one DXF per part + one nested sheet DXF per thickness + a PDF preview.  Usage: python3 laser_dxf.py OUTDIR"""
import sys, os, math, json
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import ezdxf, cadquery as cq
from shapely.geometry import Polygon, Point, box as sbox
from shapely.affinity import translate, rotate as srot
from matplotlib.textpath import TextPath
from matplotlib.font_manager import FontProperties
import matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
from matplotlib.backends.backend_pdf import PdfPages
import rr27_chassis_design as R, rr27_full_car as F
from cq_build import build_part, place

OUT = sys.argv[1] if len(sys.argv) > 1 else 'laser_out'
os.makedirs(OUT + '/parts', exist_ok=True); os.makedirs(OUT + '/sheets', exist_ok=True)
SHEET = (600.0, 400.0); GAP = 6.0; MARGIN = 8.0
FONT = FontProperties(family='DejaVu Sans', weight='bold')

LASER = {  # part -> acrylic thickness (mm), view note
    'CP01': 3, 'CP02': 3, 'CP08': 3, 'CP15': 3, 'CP11c': 3, 'CP11d': 3, 'CP11e': 3, 'CP11f': 3,
    'CP06': 2, 'CP11a': 2, 'CP11b': 2, 'CP09': 6, 'CP12': 4}
TITLE = {'CP01': 'CP01 BOTTOM PLATE', 'CP02': 'CP02 TOP DECK', 'CP08': 'CP08 ELECTRONICS DECK', 'CP15': 'CP15 BUMPER PLATE',
         'CP11c': 'CP11c SIG BOX FRONT', 'CP11d': 'CP11d SIG BOX REAR', 'CP11e': 'CP11e SIG BOX LEFT', 'CP11f': 'CP11f SIG BOX RIGHT',
         'CP06': 'CP06 BATTERY STRAP', 'CP11a': 'CP11a SIG BOX FLOOR', 'CP11b': 'CP11b SIG BOX TOP', 'CP09': 'CP09 CAMERA MAST', 'CP12': 'CP12 IMU BASE'}
LABEL = {'JET_CARRIER': 'JETSON ORIN NANO', 'NUCLEO': 'STM32 NUCLEO', 'HAT': 'CAMERA HAT', 'CP10a': 'MAST FOOT', 'CP10b': 'MAST FOOT',
         'VESC': 'VESC 6', 'CP12': 'IMU', 'CP14': 'ENC', 'CP03': 'MOTOR', 'CP05a': 'SERVO', 'CP05b': 'SERVO', 'CP07a': 'BATT STOP',
         'CP07b': 'BATT STOP', 'CP11a': 'SIGNATURE BOX', 'CAM_FL_STEP': 'CAMERA L', 'CAM_FR_STEP': 'CAMERA R', 'FOAM': 'FOAM BUMPER',
         'PBTN': 'E-STOP BTN', 'PWR': 'POWER BOARD', 'RX': 'E-STOP RX', 'IMU': 'BMI088', 'CP13': 'IMU CRADLE', 'ENC_PCB': 'HALL',
         'CP11g1': 'POST', 'CP11g2': 'POST', 'CP11g3': 'POST', 'CP11g4': 'POST', 'ISO': 'ISOLATORS'}
SKIP_FP = ('HW_', 'W_', 'CAM_FL', 'CAM_FR')

# ---------------------------------------------------------------- 2D geometry of each plate (in its own u,v plane)
def circle(u, v, r, n=None):
    n = n or max(24, int(2 * math.pi * r / 0.6))
    return [(u + r * math.cos(2 * math.pi * i / n), v + r * math.sin(2 * math.pi * i / n)) for i in range(n)]
def loops(p):
    o = [o for o in p.data()['ops'] if o['t'] == 'ext'][0]
    outer, inner = o['regions'][0]
    holes, circs = [], []
    for h in inner:
        if h[0] == 'c': circs.append((h[1], h[2], h[3]))
        else: holes.append([tuple(q) for q in h])
    return o, [tuple(q) for q in outer], holes, circs

def uv(pl, x, y, z):
    return {'XY': (x, y), 'YZ': (y, z), 'XZ': (x, z)}[pl]

# ---------------------------------------------------------------- footprints: what touches each plate face
print('building parts for footprints ...')
shapes = {}
for p in R.PARTS:
    s, e = build_part(p.data())
    if s is not None: shapes[p.key] = s
for p, g, res in F.ELEC:
    if res or p.key.startswith(SKIP_FP): continue
    s, e = build_part(p.data())
    if s is not None: shapes[p.key] = s
for key, name, pn, g, fn, Rm, t in F.STEP_MODELS:
    shapes[key] = place(cq.importers.importStep(os.path.join(os.path.dirname(os.path.abspath(__file__)), F.MODELS_DIR, fn)).val(), Rm, t)
BB = {k: s.BoundingBox() for k, s in shapes.items()}

def footprints(key, o):
    pl, z0, h = o['pl'], o['o'], o['h']; ax = {'XY': 2, 'YZ': 0, 'XZ': 1}[pl]
    out = []
    for k, b in BB.items():
        if k == key: continue
        lo = (b.xmin, b.ymin, b.zmin)[ax]; hi = (b.xmax, b.ymax, b.zmax)[ax]
        side = 'top' if abs(lo - (z0 + h)) < 2.1 else ('under' if abs(hi - z0) < 2.1 else None)
        if side is None: continue
        u0, v0 = uv(pl, b.xmin, b.ymin, b.zmin); u1, v1 = uv(pl, b.xmax, b.ymax, b.zmax)
        out.append((k, side, (u0, v0, u1, v1)))
    return out

# ---------------------------------------------------------------- text -> closed polylines
def text_polys(s, x, y, hgt, anchor='center', angle=0):
    tp = TextPath((0, 0), s, size=1.0, prop=FONT)
    polys = [pp for pp in tp.to_polygons() if len(pp) > 2]
    if not polys: return []
    xs = [q[0] for pp in polys for q in pp]; ys = [q[1] for pp in polys for q in pp]
    w = max(xs) - min(xs); hh = max(ys) - min(ys); sc = hgt / max(hh, 1e-6)
    ox = -(min(xs) + w / 2) if anchor == 'center' else -min(xs)
    oy = -(min(ys) + hh / 2)
    res = []
    ca, sa = math.cos(math.radians(angle)), math.sin(math.radians(angle))
    for pp in polys:
        q = [((a + ox) * sc, (b + oy) * sc) for a, b in pp]
        res.append([(x + a * ca - b * sa, y + a * sa + b * ca) for a, b in q])
    return res
def text_width(s, hgt):
    tp = TextPath((0, 0), s, size=1.0, prop=FONT); e = tp.get_extents(); return e.width / max(e.height, 1e-6) * hgt

# ---------------------------------------------------------------- per-part layout in local coords
parts = {}
P = {p.key: p for p in R.PARTS}
for key, thick in LASER.items():
    p = P[key]; o, outer, holes, circs = loops(p)
    flip = False
    cut = [outer] + holes + [circle(u, v, r) for u, v, r in circs]
    plate = Polygon(outer, [h for h in holes] + [circle(u, v, r) for u, v, r in circs]).buffer(0)
    lines, fills = [], []
    blocked = [Point(u, v).buffer(r + 1.2) for u, v, r in circs] + [Polygon(h).buffer(1.2) for h in holes]
    for h in p.holes:                      # countersinks can't be lasered: ring marks them for hand countersinking
        if h[3] in ('csk', 'csk_top'): lines.append(circle(h[0], h[1], h[2] / 2 + 1.6, 40))
    for k, side, (u0, v0, u1, v1) in footprints(key, o):
        if key.startswith('CP11') and k.startswith('CP11'): continue
        rect = sbox(min(u0, u1), min(v0, v1), max(u0, u1), max(v0, v1))
        clip = rect.intersection(Polygon(outer))
        if clip.is_empty or clip.area < 20: continue
        g = clip.exterior if clip.geom_type == 'Polygon' else None
        if g is None: continue
        name = LABEL.get(k, k) + ((' (UNDER)' if o['pl'] == 'XY' else ' (BACK)') if side == 'under' else '')
        bx0, by0, bx1, by1 = clip.bounds; cw, ch = bx1 - bx0, by1 - by0
        vert = ch > cw * 1.6 and text_width(name, 3) > cw - 2
        span = (ch if vert else cw) - 3; hgt = min(6.0, max(2.2, (cw if vert else ch) * 0.25))
        while hgt > 2.2 and text_width(name, hgt) > span: hgt -= 0.2
        cx, cy = (bx0 + bx1) / 2, (by0 + by1) / 2
        # nudge label off holes
        best = None
        for dy in (0, 4, -4, 8, -8, 12, -12):
            tb = sbox(cx - text_width(name, hgt) / 2, cy + dy - hgt / 2, cx + text_width(name, hgt) / 2, cy + dy + hgt / 2)
            if vert: tb = srot(tb, 90, origin=(cx, cy + dy))
            if not any(tb.intersects(b) for b in blocked) and plate.contains(tb): best = dy; break
        if best is None: continue
        lines.append(list(g.coords))
        fills += text_polys(name, cx, cy + best, hgt, angle=90 if vert else 0)
        blocked.append(sbox(cx - text_width(name, hgt) / 2 - 1, cy + best - hgt / 2 - 1, cx + text_width(name, hgt) / 2 + 1, cy + best + hgt / 2 + 1) if not vert else srot(sbox(cx - text_width(name, hgt) / 2, cy - hgt / 2, cx + text_width(name, hgt) / 2, cy + hgt / 2), 90))
    # title (+ thickness) in the largest free spot
    title = TITLE[key]; sub = 'RR27 ICRA 2027'
    if o['pl'] == 'XY': sub += '  FRONT >'
    elif o['pl'] in ('YZ', 'XZ'): sub += '  TOP ^'
    free = plate.difference(Polygon()).buffer(0)
    for b in blocked: free = free.difference(b)
    for l in lines: free = free.difference(Polygon(l).buffer(0.8))
    placed = False
    minx, miny, maxx, maxy = plate.bounds
    for hgt in (8, 7, 6, 5, 4.5, 4, 3.5, 3, 2.5):
        w = max(text_width(title, hgt), text_width(sub, hgt * 0.6)); hh = hgt * 1.9
        cands = []
        step = 2.0
        yy = miny
        while yy < maxy and not placed:
            xx = minx
            while xx < maxx:
                tb = sbox(xx - w / 2 - 1, yy - hh / 2 - 1, xx + w / 2 + 1, yy + hh / 2 + 1)
                if free.contains(tb): cands.append((abs(xx - (minx + maxx) / 2) + abs(yy - (miny + maxy) / 2), xx, yy))
                xx += step
            yy += step
        if cands:
            _, xx, yy = min(cands)
            fills += text_polys(title, xx, yy + hgt * 0.45, hgt); fills += text_polys(sub, xx, yy - hgt * 0.6, hgt * 0.6)
            placed = True; break
    if not placed:      # small/covered plates: part code + thickness only, may sit inside a footprint
        free2 = plate
        for b in [Point(u, v).buffer(r + 1.2) for u, v, r in circs] + [Polygon(h).buffer(1.2) for h in holes]: free2 = free2.difference(b)
        short = key
        for hgt in (6, 5, 4, 3.5, 3, 2.5, 2.2):
            w = text_width(short, hgt); cands = []
            yy = miny
            while yy < maxy:
                xx = minx
                while xx < maxx:
                    if free2.contains(sbox(xx - w / 2 - 0.8, yy - hgt / 2 - 0.8, xx + w / 2 + 0.8, yy + hgt / 2 + 0.8)): cands.append((abs(xx - (minx + maxx) / 2) + abs(yy - (miny + maxy) / 2), xx, yy))
                    xx += 1.0
                yy += 1.0
            if cands:
                _, xx, yy = min(cands); fills += text_polys(short, xx, yy, hgt); placed = True; break
        if not placed: print('WARN title not placed', key)
    # YZ/XZ plates: u axis = y or x; view from outside
    parts[key] = dict(thick=thick, cut=cut, lines=lines, fills=fills, bounds=plate.bounds, n_holes=len(circs) + len(holes))
    print(key, thick, 'mm', 'holes', len(circs) + len(holes), 'footprints', len(lines), 'title', placed)

# ---------------------------------------------------------------- DXF writing
def new_doc():
    d = ezdxf.new('R2010', setup=True); d.units = ezdxf.units.MM
    d.header['$INSUNITS'] = 4
    for n, c in (('CUT', 1), ('ENGRAVE_FILL', 5), ('ENGRAVE_LINE', 3), ('SHEET', 8)): d.layers.add(n, color=c)
    return d
def add(msp, part, dx=0, dy=0, rot=False):
    def tf(pts):
        if rot: pts = [(-b, a) for a, b in pts]
        return [(a + dx, b + dy) for a, b in pts]
    for l in part['cut']: msp.add_lwpolyline(tf(l), close=True, dxfattribs={'layer': 'CUT'})
    for l in part['lines']: msp.add_lwpolyline(tf(l), close=True, dxfattribs={'layer': 'ENGRAVE_LINE'})
    for l in part['fills']: msp.add_lwpolyline(tf(l), close=True, dxfattribs={'layer': 'ENGRAVE_FILL'})

for k, part in parts.items():
    d = new_doc(); x0, y0, _, _ = part['bounds']; add(d.modelspace(), part, -x0, -y0)
    d.saveas('%s/parts/%s_%dmm.dxf' % (OUT, k, part['thick']))

# nest per thickness (shelf packing, optional 90 deg rotation); 'ALL3' = everything in 3 mm, mast as 2 glued layers
sheets = []
for thick in sorted(set(p['thick'] for p in parts.values())) + ['ALL3']:
    items = []
    keys = [k for k, p in parts.items() if p['thick'] == thick] if thick != 'ALL3' else list(parts) + ['CP09#2']
    for kk in keys:
        k = kk.split('#')[0]; p = parts[k]
        x0, y0, x1, y1 = p['bounds']; w, h = x1 - x0, y1 - y0
        rot = w > SHEET[0] - 2 * MARGIN or (h > w and h <= SHEET[0] - 2 * MARGIN)
        items.append((kk, rot, (h if rot else w), (w if rot else h)))
    items.sort(key=lambda t: -t[3])
    pages = [[]]; x = MARGIN; y = MARGIN; shelf = 0
    for k, rot, w, h in items:
        if x + w > SHEET[0] - MARGIN: x = MARGIN; y += shelf + GAP; shelf = 0
        if y + h > SHEET[1] - MARGIN: pages.append([]); x = MARGIN; y = MARGIN; shelf = 0
        pages[-1].append((k, rot, x, y)); x += w + GAP; shelf = max(shelf, h)
    for i, pg in enumerate(pages):
        d = new_doc(); msp = d.modelspace()
        msp.add_lwpolyline([(0, 0), (SHEET[0], 0), SHEET, (0, SHEET[1])], close=True, dxfattribs={'layer': 'SHEET'})
        for kk, rot, x, y in pg:
            p = parts[kk.split('#')[0]]; x0, y0, x1, y1 = p['bounds']
            if rot: add(msp, p, x + y1, y - x0, True)
            else: add(msp, p, x - x0, y - y0)
        fn = ('RR27_acrylic_%dmm_sheet%d.dxf' % (thick, i + 1)) if thick != 'ALL3' else ('RR27_acrylic_ALL-IN-3mm_sheet%d.dxf' % (i + 1))
        d.saveas(OUT + '/sheets/' + fn)
        sheets.append((fn, thick, [k for k, *_ in pg]))
        print('sheet', fn, [k for k, *_ in pg])

# ---------------------------------------------------------------- PDF preview of the sheets
with PdfPages(OUT + '/RR27_acrylic_laser_preview.pdf') as pdf:
    for fn, thick, ks in sheets:
        doc = ezdxf.readfile(OUT + '/sheets/' + fn)
        fig, ax = plt.subplots(figsize=(11.69, 8.27))
        col = {'CUT': 'red', 'ENGRAVE_FILL': 'blue', 'ENGRAVE_LINE': 'green', 'SHEET': '0.6'}
        for e in doc.modelspace().query('LWPOLYLINE'):
            pts = [(a, b) for a, b, *_ in e.get_points()]; pts.append(pts[0])
            ax.plot([q[0] for q in pts], [q[1] for q in pts], color=col[e.dxf.layer], lw=0.4 if e.dxf.layer != 'ENGRAVE_FILL' else 0.25)
        ax.set_aspect('equal'); ax.set_title('%s  (%s mm acrylic, %.0f x %.0f mm sheet)  red = cut, green = line engrave, blue = fill engrave' % (fn, thick if thick != 'ALL3' else '3', *SHEET), fontsize=9)
        ax.set_xlim(-5, SHEET[0] + 5); ax.set_ylim(-5, SHEET[1] + 5)
        pdf.savefig(fig); plt.close(fig)
json.dump(dict(parts={k: dict(thick=p['thick'], holes=p['n_holes'], footprints=len(p['lines']), size=[round(p['bounds'][2] - p['bounds'][0], 1), round(p['bounds'][3] - p['bounds'][1], 1)]) for k, p in parts.items()},
               sheets=sheets), open(OUT + '/laser_summary.json', 'w'), indent=1)
print('done')
