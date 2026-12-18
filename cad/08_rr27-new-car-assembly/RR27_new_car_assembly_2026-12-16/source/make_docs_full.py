"""DXF cut files, PDF drawings (one page per part + cover), manufacturer parts list (xlsx)."""
import sys, os, math, datetime
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import ezdxf
import matplotlib; matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.backends.backend_pdf import PdfPages
from matplotlib.patches import Polygon, Circle
import rr27_chassis_design as R, rr27_full_car as FC
OUT = sys.argv[1] if len(sys.argv) > 1 else 'out'
os.makedirs(OUT + '/dxf', exist_ok=True)
FLAT = ['CP01', 'CP02', 'CP06', 'CP08', 'CP11a', 'CP11b']
REV = 'C (2026-12-12, final race car, all parts mounted; pre-measurement: positions marked VERIFY)'
GEN_TOL = 'ISO 2768-m unless stated. Hole positions +/-0.1. H7 bore 15.000/+0.018. Break sharp edges 0.3.'

def loops(o):
    for outer, holes in o['regions']:
        yield outer, holes

def lp_pts(l):
    if l[0] == 'c': return None
    return [tuple(p) for p in l]

# ------------------------------------------------------------ DXF (flat plates), datum = lower-left of the outline
for p in R.PARTS:
    if p.key not in FLAT: continue
    o = p.ops[0]; outer, holes = o['regions'][0]
    x0 = min(a for a, b in outer); y0 = min(b for a, b in outer)
    doc = ezdxf.new('R2010', setup=True); doc.units = ezdxf.units.MM; msp = doc.modelspace()
    for n, col in (('CUT_OUTLINE', 7), ('CUT_HOLES', 1), ('CSK_NOTE', 3), ('TEXT', 5)): doc.layers.add(n, color=col)
    msp.add_lwpolyline([(a - x0, b - y0) for a, b in outer], close=True, dxfattribs={'layer': 'CUT_OUTLINE'})
    for h in holes:
        if h[0] == 'c': msp.add_circle((h[1] - x0, h[2] - y0), h[3], dxfattribs={'layer': 'CUT_HOLES'})
        else: msp.add_lwpolyline([(a - x0, b - y0) for a, b in h], close=True, dxfattribs={'layer': 'CUT_OUTLINE'})
    for x, y, d, k, n in p.holes:
        if k == 'csk': msp.add_circle((x - x0, y - y0), R.CSK[d] / 2, dxfattribs={'layer': 'CSK_NOTE'})
    msp.add_text('%s %s  t=%.1f  %s  (CSK_NOTE layer = countersink outer dia, do not cut)' % (p.key, p.name[:40], p.mfg['thick'], p.mfg['material'][:40]),
                 dxfattribs={'layer': 'TEXT', 'height': 3}).set_placement((0, -10))
    doc.saveas('%s/dxf/%s.dxf' % (OUT, p.key))
print('dxf', os.listdir(OUT + '/dxf'))

# ------------------------------------------------------------ PDF drawings
VIEWNAME = {'XY': ('top view (looking down -z)', 'x', 'y'), 'YZ': ('front view (looking along -x)', 'y', 'z'), 'XZ': ('side view', 'x', 'z')}
def draw_view(ax, o, holes_info, title):
    allp = []
    for outer, holes in loops(o):
        pts = lp_pts(outer); allp += pts
        ax.add_patch(Polygon(pts, closed=True, fc='#dfe3e8', ec='k', lw=1.0))
        for h in holes:
            if h[0] == 'c': ax.add_patch(Circle((h[1], h[2]), h[3], fc='white', ec='k', lw=0.7))
            else: ax.add_patch(Polygon(lp_pts(h), closed=True, fc='white', ec='k', lw=0.7))
    xs = [a for a, b in allp]; ys = [b for a, b in allp]
    x0, x1, y0, y1 = min(xs), max(xs), min(ys), max(ys)
    # overall dims
    off = 0.08 * max(x1 - x0, y1 - y0) + 4
    ax.annotate('', (x0, y0 - off), (x1, y0 - off), arrowprops=dict(arrowstyle='<->', lw=0.6))
    ax.text((x0 + x1) / 2, y0 - off - 1, '%.1f' % (x1 - x0), ha='center', va='top', fontsize=7)
    ax.annotate('', (x0 - off, y0), (x0 - off, y1), arrowprops=dict(arrowstyle='<->', lw=0.6))
    ax.text(x0 - off - 1, (y0 + y1) / 2, '%.1f' % (y1 - y0), ha='right', va='center', fontsize=7, rotation=90)
    ax.plot([x0], [y0], marker='+', ms=12, color='r'); ax.text(x0, y0, ' datum 0,0', color='r', fontsize=6, va='top')
    for i, (u, v, d, k, n) in enumerate(holes_info):
        ax.text(u, v, ' H%d' % (i + 1), fontsize=5.5, color='#b00', va='bottom')
    ax.set_aspect('equal'); ax.set_xlim(x0 - off - 12, x1 + 8); ax.set_ylim(y0 - off - 10, y1 + 8)
    ax.set_title(title, fontsize=8); ax.tick_params(labelsize=6); ax.grid(lw=0.2)
    return x0, y0

def title_block(fig, p, page, npages):
    m = p.mfg
    txt = ('%s   %s\nMaterial: %s%s\nProcess: %s    Finish: %s    Qty per car: %s\nTolerances: %s\nNote: %s\nRev %s    Units mm    Sheet %d/%d    RR27 RoboRacer team'
           % (p.key, p.name, m['material'], ('   thickness %.1f mm' % m['thick']) if m['thick'] and p.key in FLAT else '', m['process'], m['finish'] or '-',
              m['qty'], GEN_TOL, m['note'] or '-', REV, page, npages))
    fig.text(0.04, 0.03, txt, fontsize=7, family='DejaVu Sans', va='bottom', bbox=dict(fc='white', ec='k', lw=0.8))

mine = [p for p in R.PARTS if p.key not in ('CP05b', 'CP10b', 'CP11g2', 'CP11g3', 'CP11g4')]     # CP05b is the same drawing as CP05a
with PdfPages(OUT + '/RR27_finalcar_revC_drawings.pdf') as pdf:
    npg = len(mine) + 1
    fig = plt.figure(figsize=(11.69, 8.27))
    fig.text(0.05, 0.92, 'RR27 full car: manufacturing drawings, rev C (final, camera-only race car)', fontsize=16, weight='bold')
    lines = ['Plate chassis built around bought Traxxas Slash 4x4 VXL parts (suspension, diffs, shocks, steering, driveline).',
             'Car frame: origin on the ground at mid-wheelbase, x forward, y left, z up. Drawing datums: lower-left of each view (red +).',
             'STEP models (one per part) are the master geometry. DXF files are supplied for the flat carbon plates.',
             'General tolerances: ' + GEN_TOL,
             'IMPORTANT: hole positions that mate with Slash parts are estimated from Traxxas exploded views.',
             'Do NOT cut parts until the team confirms rev B (measured on a real Slash with calipers).', '', 'Parts we make:']
    for p in R.PARTS:
        lines.append('   %-6s %-55s qty %-2s %s, %s' % (p.key, p.name[:55], p.mfg['qty'], p.mfg['material'][:45], p.mfg['process']))
    lines += ['', 'Bought hardware for these parts:']
    for k, d, q, n in R.BOUGHT + FC.BOUGHT_B: lines.append('   %-10s x%-3d %s' % (k, q, d))
    fig.text(0.05, 0.86, '\n'.join(lines), fontsize=6.3, va='top', family='DejaVu Sans Mono')
    if os.path.exists(OUT + '/iso_hi.png'):
        a = fig.add_axes([0.55, 0.05, 0.42, 0.38]); a.imshow(plt.imread(OUT + '/iso_hi.png')); a.axis('off')
    pdf.savefig(fig); plt.close(fig)
    for pg, p in enumerate(mine, 2):
        exts = [o for o in p.ops if o['t'] == 'ext' and o['regions']]
        fig = plt.figure(figsize=(11.69, 8.27))
        n = len(exts)
        datums = []
        for i, o in enumerate(exts):
            ax = fig.add_axes([0.05 + i * 0.47, 0.36, 0.42, 0.56] if n > 1 else [0.04, 0.30, 0.50, 0.64])
            vn = VIEWNAME[o['pl']]
            hi = [h for h in p.holes] if i == 0 else []
            if p.key == 'CP03': hi = p.holes[:4] if i == 0 else p.holes[4:]
            datums.append(draw_view(ax, o, hi, '%s: %s, extrude %.1f along +%s from %s=%.1f' % (p.key, vn[0], o['h'], 'zxy'[['XY', 'YZ', 'XZ'].index(o['pl'])],
                                                                                         'zxy'[['XY', 'YZ', 'XZ'].index(o['pl'])], o['o'])))
        # hole table
        rows = []
        for i, (u, v, d, k, note) in enumerate(p.holes):
            vi = 0 if (p.key != 'CP03' or i < 4) else 1
            dx, dy = datums[min(vi, len(datums) - 1)]
            extra = ('  CSK 90deg to dia %.1f (%s side)' % (R.CSK[d], 'bottom' if p.key != 'CP02' else 'top')) if k == 'csk' else ''
            rows.append('H%-3d %7.2f %7.2f  %4.1f %-6s %s%s' % (i + 1, u - dx, v - dy, d, k.replace('tap M3 x8 deep', 'M3x8'), note[:30], extra.replace('  CSK 90deg to dia', ', CSK90 dia').replace(' side)', ')')))
        if not rows: rows = ['(no holes)']
        fig.text(0.56 if n == 1 else 0.05, 0.33 if n > 1 else 0.93, 'Hole table (from datum)\nID       X       Y   dia  type   note\n' + '\n'.join(rows[:30]),
                 fontsize=5.8, family='DejaVu Sans Mono', va='top')
        if p.key == 'CP03':
            fig.text(0.52, 0.33, 'Upright: bearing seat dia 15 H7 through (5119 bearing 10x15x4 pressed flush with the spur-side face).\n'
                     'Motor slots: 6 mm travel for gear mesh. Foot top face tapped M3 x2 from below.\nFoot and upright are one part (mill from solid).', fontsize=7, va='top')
        title_block(fig, p, pg, npg)
        pdf.savefig(fig); plt.close(fig)
print('pdf ok')
