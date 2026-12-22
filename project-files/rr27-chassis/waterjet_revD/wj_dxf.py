"""Waterjet DXF pack for the RR27 aluminium chassis plates on Slash 4x4 VXL 68386-4 running gear.
Source: rr27_chassis_design (rev D). Layers: CUT (outline, slots, holes >= 3.2 mm), PILOT (1.5 mm pierce at holes to drill/ream after cutting)."""
import sys, os, ezdxf, math
import rr27_chassis_design as R
OUT = sys.argv[1]; os.makedirs(OUT, exist_ok=True)
PLATES = {'CP01': (4.0, 'BOTTOM PLATE (main chassis, replaces Slash tub 6822)'),
          'CP02': (3.0, 'TOP DECK / upper brace (replaces tie bars 6823)'),
          'CP06': (2.0, 'BATTERY HOLD-DOWN STRAP')}
MIN_CUT_HOLE = 3.2
def new_doc():
    d = ezdxf.new('R2010', setup=True); d.units = ezdxf.units.MM; d.header['$INSUNITS'] = 4
    d.layers.add('CUT', color=1); d.layers.add('PILOT', color=3); return d
def add(m, key, dx=0, dy=0):
    p = [p for p in R.PARTS if p.key == key][0]; d = p.data()
    o = [o for o in d['ops'] if o['t'] == 'ext'][0]; outer, inner = o['regions'][0]
    m.add_lwpolyline([(x + dx, y + dy) for x, y in outer], close=True, dxfattribs={'layer': 'CUT'})
    n_cut = n_pilot = 0; info = []
    for h in inner:
        if h[0] == 'c':
            _, u, v, r = h; dia = 2 * r
            if dia + 1e-6 >= MIN_CUT_HOLE:
                m.add_circle((u + dx, v + dy), r, dxfattribs={'layer': 'CUT'}); n_cut += 1
            else:
                m.add_circle((u + dx, v + dy), 0.75, dxfattribs={'layer': 'PILOT'}); n_pilot += 1
                info.append('%.1f mm at (%.1f, %.1f)' % (dia, u, v))
        else:
            m.add_lwpolyline([(x + dx, y + dy) for x, y in h], close=True, dxfattribs={'layer': 'CUT'})
    xs = [x for x, _ in outer]; ys = [y for _, y in outer]
    return d, (min(xs), min(ys), max(xs), max(ys)), n_cut, len([h for h in inner if h[0] != 'c']), n_pilot, info
rows = []
for k, (t, title) in PLATES.items():
    doc = new_doc(); d, bb, nc, ns, npl, info = add(doc.modelspace(), k)
    fn = f'RR27_{k}_6061-T6_{t:g}mm_WATERJET.dxf'; doc.saveas(os.path.join(OUT, fn))
    csk = [h for h in d.get('holes', []) if h[3] == 'csk']
    rows.append((k, title, t, bb, nc, ns, npl, info, len(csk), fn))
# all-in-one, placed side by side
doc = new_doc(); m = doc.modelspace(); x = 0
for k, title, t, bb, *_ in rows:
    add(m, k, dx=x - bb[0], dy=-bb[1]); x += (bb[2] - bb[0]) + 15
doc.saveas(os.path.join(OUT, 'RR27_ALL_PLATES_WATERJET_check-thickness-per-part.dxf'))
for r in rows: print(r[0], r[2], 'mm', 'size %.1f x %.1f' % (r[3][2]-r[3][0], r[3][3]-r[3][1]), 'cut holes', r[4], 'slots', r[5], 'pilot', r[6], r[7], 'csk', r[8])
