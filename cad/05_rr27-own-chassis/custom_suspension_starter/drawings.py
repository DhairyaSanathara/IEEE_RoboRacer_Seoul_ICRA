"""Top / side / front layout drawing (PNG+PDF) and DXF cut files for the team-cut flat parts. Usage: python3 drawings.py <outdir>"""
import sys, os, math, json
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import importlib; G = importlib.import_module(os.environ.get("MOD", "rr27_chassis"))
import matplotlib; matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import Rectangle, Circle, Polygon
import ezdxf
out = sys.argv[1]; os.makedirs(os.path.join(out, 'dxf'), exist_ok=True)

def seg_pts(segs, n=8):
    pts = []
    for s in segs:
        if s[0] == 'L': pts += [s[1], s[2]]
        else:
            _, p1, mid, p2, c, r = s
            a1 = math.atan2(p1[1] - c[1], p1[0] - c[0]); a2 = math.atan2(p2[1] - c[1], p2[0] - c[0]); am = math.atan2(mid[1] - c[1], mid[0] - c[0])
            # choose the sweep that passes through mid
            d = (a2 - a1) % (2 * math.pi); dm = (am - a1) % (2 * math.pi)
            if dm > d: d -= 2 * math.pi
            pts += [(c[0] + r * math.cos(a1 + d * i / n), c[1] + r * math.sin(a1 + d * i / n)) for i in range(n + 1)]
    return pts

def proj(p, view):
    k = p['kind']
    if k in ('box', 'shell'):
        x0, x1, y0, y1, z0, z1 = p['b']
        return [('rect', {'top': (x0, y0, x1, y1), 'side': (x0, z0, x1, z1), 'front': (-y1, z0, -y0, z1)}[view])]
    if k == 'cyl':
        (x0, y0, z0), (x1, y1, z1), r = p['p'], p['q'], p['r']
        A = {'top': ((x0, y0), (x1, y1)), 'side': ((x0, z0), (x1, z1)), 'front': ((-y0, z0), (-y1, z1))}[view]
        (a, b), (c, d) = A; L = math.hypot(c - a, d - b)
        if L < 1e-6: return [('circ', (a, b, r))]
        nx, ny = -(d - b) / L * r, (c - a) / L * r
        return [('poly', [(a + nx, b + ny), (c + nx, d + ny), (c - nx, d - ny), (a - nx, b - ny)])]
    if k == 'tyre':
        x, y, z = p['c']; R, w = p['d'] / 2, p['w']
        return [('rect', {'top': (x - R, y - w / 2, x + R, y + w / 2), 'front': (-y - w / 2, z - R, -y + w / 2, z + R)}[view])] if view != 'side' else [('circ', (x, z, R))]
    if k in ('plate', 'arm'):
        pts = seg_pts(G.rounded(p['out'], p['r']))
        if view == 'top': return [('poly', pts)]
        xs = [q[0] for q in p['out']]; ys = [q[1] for q in p['out']]
        return [('rect', (min(xs), p['z0'], max(xs), p['z0'] + p['t']) if view == 'side' else (-max(ys), p['z0'], -min(ys), p['z0'] + p['t']))]
    if k == 'tower':
        pts = seg_pts(G.rounded(p['out'], p['r'])); ys = [q[0] for q in p['out']]; zs = [q[1] for q in p['out']]
        if view == 'front': return [('poly', [(-a, b) for a, b in pts])]
        if view == 'top': return [('rect', (p['x'] - p['t'] / 2, min(ys), p['x'] + p['t'] / 2, max(ys)))]
        return [('rect', (p['x'] - p['t'] / 2, min(zs), p['x'] + p['t'] / 2, max(zs)))]
    return []

fig, axs = plt.subplots(2, 2, figsize=(17, 12), gridspec_kw=dict(width_ratios=[2.1, 1.1]))
views = [('top', axs[0, 0], 'TOP (x forward ->, y left up)'), ('side', axs[1, 0], 'SIDE (left side, x forward ->)'), ('front', axs[1, 1], 'FRONT (from ahead, car left on the right)')]
order = sorted(G.PARTS, key=lambda p: {'top': (p['b'][5] if 'b' in p else 0)}.get('top', 0))
for view, ax, title in views:
    parts = sorted(G.PARTS, key=lambda p: (p['kind'] == 'tyre', ) if view != 'side' else (p['kind'] != 'tyre',))
    for p in parts:
        ec = 'k' if p['src'] == 'MAKE' else (0.35, 0.35, 0.35)
        for kind, g in proj(p, view):
            kw = dict(fc=p['color'] + (0.55,), ec=ec, lw=0.6)
            if kind == 'rect': ax.add_patch(Rectangle((g[0], g[1]), g[2] - g[0], g[3] - g[1], **kw))
            elif kind == 'circ': ax.add_patch(Circle((g[0], g[1]), g[2], **kw))
            else: ax.add_patch(Polygon(g, closed=True, **kw))
    ax.set_aspect('equal'); ax.grid(alpha=0.25); ax.set_title(title, fontsize=11)
    if view != 'top': ax.axhline(0, color='brown', lw=1.5)
axs[0, 0].set_xlim(-340, 320); axs[0, 0].set_ylim(-165, 165)
axs[1, 0].set_xlim(-340, 320); axs[1, 0].set_ylim(-10, 360)
axs[1, 1].set_xlim(-165, 165); axs[1, 1].set_ylim(-10, 360)
# rule lines
for ax in (axs[0, 0],):
    for y in (133, -133, 163, -163): ax.axhline(y, color='r', ls=':', lw=0.8)
axs[1, 0].axhspan(100, 300, xmin=0, xmax=1, color='y', alpha=0.06)
an = json.load(open(os.path.join(out, 'analysis.json')))
txt = [getattr(G, 'TITLE', 'RR27 chassis starter (fully custom suspension), 9 Dec 2026'),
       'Envelope L %.0f x W %.0f x H %.0f mm  (rule 511-625 x 266-326 x <=400)' % (an['rules']['length'][0], an['rules']['width'][0], an['rules']['height'][0]),
       'WB %.0f  track %.0f  tyre %.0fx%.0f  deck/plate underside %.0f mm' % (G.P['wb'], G.P['track'], G.P['tyre_d'], G.P['tyre_w'], G.P['plate_z']),
       'Approach %.1f deg  departure %.1f  breakover %.1f' % (an['geometry']['approach_deg'], an['geometry']['departure_deg'], an['geometry']['breakover_deg'])]
for e in an['kinematics']:
    k = an['kinematics'][e]
    txt.append('%s: RC %.0f mm, camber gain %.2f deg/10 mm, shock %.0f mm static, stroke %.0f, CVD max %.0f deg' %
               (e, k['roll_centre_static_mm'], k['camber_gain_deg_per_10mm'], k['shock_static_mm'], k['shock_stroke_needed_mm'], max(abs(k['cvd_angle_bump_deg']), abs(k['cvd_angle_droop_deg']))))
txt += ['', 'Colours: blue = printed (team-made), grey-metal = cut alu, black = carbon,', 'light grey = bought, orange = foam, yellow = signature box.', 'Red dotted lines in TOP = width band 266-326 mm.',
        'Starter layout, not a finished design: every bought part is VERIFY.']
axs[0, 1].axis('off'); axs[0, 1].text(0, 1, '\n'.join(txt), va='top', fontsize=10, family='monospace', wrap=True)
plt.tight_layout(); tag = getattr(G, 'TAG', 'RR27'); plt.savefig(os.path.join(out, tag + '_layout_views.png'), dpi=110); plt.savefig(os.path.join(out, tag + '_layout_views.pdf'))

# DXF cut files (2D, mm) for flat team-cut parts
def dxf(name, segs_list, holes, to2d=lambda q: q):
    d = ezdxf.new('R2010'); d.units = ezdxf.units.MM; m = d.modelspace()
    for segs in segs_list:
        for s in segs:
            if s[0] == 'L': m.add_line(to2d(s[1]), to2d(s[2]), dxfattribs={'layer': 'CUT'})
            else:
                _, p1, mid, p2, c, r = s; c2 = to2d(c); a1 = math.degrees(math.atan2(to2d(p1)[1] - c2[1], to2d(p1)[0] - c2[0])); a2 = math.degrees(math.atan2(to2d(p2)[1] - c2[1], to2d(p2)[0] - c2[0]))
                am = math.degrees(math.atan2(to2d(mid)[1] - c2[1], to2d(mid)[0] - c2[0]))
                if (am - a1) % 360 <= (a2 - a1) % 360: m.add_arc(c2, r, a1, a2, dxfattribs={'layer': 'CUT'})
                else: m.add_arc(c2, r, a2, a1, dxfattribs={'layer': 'CUT'})
    for h in holes: m.add_circle(to2d(h[1]), h[2], dxfattribs={'layer': 'HOLES_M3'})
    d.saveas(os.path.join(out, 'dxf', name))
for p in G.PARTS:
    if p['pid'] in (('P01', 'P02') if not hasattr(G, 'TAG') else ('P01',)):
        import re; dxf('%s_%s.dxf' % (p['pid'], re.sub(r'[^A-Za-z0-9]+', '_', p['name']).strip('_')), [G.rounded(p['out'], p['r'])] + p['slots'], p['holes'])
    if p['pid'] == 'P03F' and not hasattr(G, 'TAG'):
        dxf('P03_shock_tower_x2.dxf', [G.rounded(p['out'], p['r'])] + p['slots'], p['holes'])
    if p['pid'] in ('P05FL', 'P05RL') and not hasattr(G, 'TAG'):
        ax = p['out'][0][0]
        off = G.AX if p['pid'] == 'P05FL' else -G.AX
        dxf('%s_lower_arm_plan.dxf' % p['pid'], [G.rounded([(x - off, y) for x, y in p['out']], p['r'])], [])
print('ok')
