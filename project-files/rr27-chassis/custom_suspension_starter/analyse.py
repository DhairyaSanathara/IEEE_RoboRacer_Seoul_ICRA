"""Kinematics, rule envelope, clash and weight checks for the RR27 starter. Usage: python3 analyse.py <outdir>"""
import sys, os, math, json
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import importlib; G = importlib.import_module(os.environ.get("MOD", "rr27_chassis"))
out = sys.argv[1]; os.makedirs(out, exist_ok=True)

def circ_int(c0, r0, c1, r1, pick_up=True):
    dx, dy = c1[0] - c0[0], c1[1] - c0[1]; d = math.hypot(dx, dy)
    a = (r0 * r0 - r1 * r1 + d * d) / (2 * d); h = math.sqrt(max(0.0, r0 * r0 - a * a))
    xm, ym = c0[0] + a * dx / d, c0[1] + a * dy / d
    p1 = (xm + h * dy / d, ym - h * dx / d); p2 = (xm - h * dy / d, ym + h * dx / d)
    return max((p1, p2), key=lambda p: p[1]) if pick_up else min((p1, p2), key=lambda p: p[1])
def rot(p, c, a):
    s, co = math.sin(a), math.cos(a); x, y = p[0] - c[0], p[1] - c[1]
    return (c[0] + co * x - s * y, c[1] + s * x + co * y)
def line_int(p1, p2, p3, p4):
    x1, y1 = p1; x2, y2 = p2; x3, y3 = p3; x4, y4 = p4
    den = (x1 - x2) * (y3 - y4) - (y1 - y2) * (x3 - x4)
    if abs(den) < 1e-9: return None
    t = ((x1 - x3) * (y3 - y4) - (y1 - y3) * (x3 - x4)) / den
    return (x1 + t * (x2 - x1), y1 + t * (y2 - y1))

def sweep(end):
    h = G.HP[end]; W = (G.WY, G.R); C0 = (G.WY, 0.0)
    li, lo, ui, uo = h['lo_in'], h['lo_out'], h['up_in'], h['up_out']
    Llo = math.dist(li, lo); Lup = math.dist(ui, uo)
    hub_in = (90.0, G.R)
    rows = []
    base = None
    for a_deg in [x * 0.25 for x in range(-120, 121)]:
        a = math.radians(a_deg)
        lo2 = rot(lo, li, a)
        uo2 = circ_int(ui, Lup, lo2, math.dist(lo, uo))
        # knuckle rotation from lo->uo vector
        v0 = (uo[0] - lo[0], uo[1] - lo[1]); v1 = (uo2[0] - lo2[0], uo2[1] - lo2[1])
        th = math.atan2(v1[1], v1[0]) - math.atan2(v0[1], v0[0])
        tr = lambda p: (lo2[0] + math.cos(th) * (p[0] - lo[0]) - math.sin(th) * (p[1] - lo[1]),
                        lo2[1] + math.sin(th) * (p[0] - lo[0]) + math.cos(th) * (p[1] - lo[1]))
        w2 = tr(W); c2 = tr(C0); hub2 = tr(hub_in)
        sh_lo2 = rot(h['shock_lo'], li, a)
        ic = line_int(li, lo2, ui, uo2)
        rc = None
        if ic:
            # roll centre: contact patch -> IC line at y = 0 (symmetric car)
            cp = (c2[0], c2[1])
            if abs(ic[0] - cp[0]) > 1e-6: rc = cp[1] + (0 - cp[0]) * (ic[1] - cp[1]) / (ic[0] - cp[0])
        d = h['diff_out']
        rows.append(dict(a=a_deg, wheel_dz=w2[1] - G.R, camber=-math.degrees(th), half_track=c2[0], rc=rc,
                         shock=math.dist(sh_lo2, h['shock_hi']), cvd_len=math.dist(d, hub2),
                         cvd_ang=math.degrees(math.atan2(hub2[1] - d[1], hub2[0] - d[0]))))
    return rows

res = {}
for end in (('front', 'rear') if hasattr(G, 'HP') else ()):
    rows = sweep(end)
    st = min(rows, key=lambda r: abs(r['a']))
    def at(dz): return min(rows, key=lambda r: abs(r['wheel_dz'] - dz))
    bump, droop = at(G.TRAVEL['bump']), at(-G.TRAVEL['droop'])
    res[end] = dict(
        roll_centre_static_mm=round(st['rc'], 1),
        camber_at_bump_deg=round(bump['camber'], 2), camber_at_droop_deg=round(droop['camber'], 2),
        camber_gain_deg_per_10mm=round((at(10)['camber'] - at(-10)['camber']) / 2, 3),
        half_track_change_bump_mm=round(bump['half_track'] - st['half_track'], 1),
        shock_static_mm=round(st['shock'], 1), shock_at_bump_mm=round(bump['shock'], 1), shock_at_droop_mm=round(droop['shock'], 1),
        shock_stroke_needed_mm=round(droop['shock'] - bump['shock'], 1),
        motion_ratio=round((droop['shock'] - bump['shock']) / (G.TRAVEL['bump'] + G.TRAVEL['droop']), 2),
        cvd_len_static=round(st['cvd_len'], 1), cvd_plunge_mm=round(max(bump['cvd_len'], droop['cvd_len']) - min(bump['cvd_len'], droop['cvd_len'], st['cvd_len']), 1),
        cvd_angle_bump_deg=round(bump['cvd_ang'], 1), cvd_angle_droop_deg=round(droop['cvd_ang'], 1),
        rc_at_bump=round(bump['rc'], 1), rc_at_droop=round(droop['rc'], 1))

# envelope from parts
def aabb(p):
    k = p['kind']
    if k in ('box', 'shell'): return p['b']
    if k == 'cyl':
        (x0, y0, z0), (x1, y1, z1), r = p['p'], p['q'], p['r']
        return (min(x0, x1) - r * (x0 == x1), max(x0, x1) + r * (x0 == x1), min(y0, y1) - r * (y0 == y1), max(y0, y1) + r * (y0 == y1), min(z0, z1) - r, max(z0, z1) + r)
    if k == 'tyre':
        x, y, z = p['c']; return (x - p['d'] / 2, x + p['d'] / 2, y - p['w'] / 2, y + p['w'] / 2, z - p['d'] / 2, z + p['d'] / 2)
    if k in ('plate', 'arm'):
        xs = [q[0] for q in p['out']]; ys = [q[1] for q in p['out']]; return (min(xs), max(xs), min(ys), max(ys), p['z0'], p['z0'] + p['t'])
    if k == 'tower':
        ys = [q[0] for q in p['out']]; zs = [q[1] for q in p['out']]; return (p['x'] - p['t'] / 2, p['x'] + p['t'] / 2, min(ys), max(ys), min(zs), max(zs))
bbs = [aabb(p) for p in G.PARTS]
env = [min(b[0] for b in bbs), max(b[1] for b in bbs), min(b[2] for b in bbs), max(b[3] for b in bbs), min(b[4] for b in bbs), max(b[5] for b in bbs)]
L, W, H = env[1] - env[0], env[3] - env[2], env[5]
rules = dict(length=(round(L, 1), 511 <= L <= 625), width=(round(W, 1), 266 <= W <= 326), height=(round(H, 1), H <= 400))
sb = G.SB
rules['signature_box'] = ('%gx%g mm, z %g-%g' % (sb['x1'] - sb['x0'], 2 * sb['y'], sb['z0'], sb['z1']), sb['x1'] - sb['x0'] >= 120 and 2 * sb['y'] >= 120 and sb['z0'] <= 100 and sb['z1'] >= 300)
foam = [p for p in G.PARTS if 'foam' in p['name'].lower()][0]['b']; rules['front_foam_mm'] = (foam[1] - foam[0], foam[1] - foam[0] >= 50)

# angles (side view)
front_x = foam[1]; foam_z = foam[4]
approach = math.degrees(math.atan2(foam_z, front_x - G.AX))
rear_low = [(b[0], b[4]) for p, b in zip(G.PARTS, bbs) if b[0] < -G.AX - G.R]
departure = min(math.degrees(math.atan2(z, -x - G.AX)) for x, z in rear_low)
breakover = 2 * math.degrees(math.atan2(min(b[4] for p, b in zip(G.PARTS, bbs) if p['kind'] != 'tyre' and abs(b[0]+b[1]) < 200 and b[1]-b[0] < 400 or p['pid'] == 'T01'), G.AX))
geo = dict(approach_deg=round(approach, 1), departure_deg=round(departure, 1), breakover_deg=round(breakover, 1),
           lowest_point_mm=min(b[4] for p, b in zip(G.PARTS, bbs) if p['kind'] != 'tyre'))

# AABB clash list between boxes/plates (cylinders skipped: their AABBs are loose)
solid = [(p, b) for p, b in zip(G.PARTS, bbs) if p['kind'] in ('box', 'plate', 'shell', 'arm', 'tower')]
clash = []
for i in range(len(solid)):
    for j in range(i + 1, len(solid)):
        a, b = solid[i][1], solid[j][1]
        ov = [min(a[1], b[1]) - max(a[0], b[0]), min(a[3], b[3]) - max(a[2], b[2]), min(a[5], b[5]) - max(a[4], b[4])]
        if all(o > 0.5 for o in ov): clash.append((solid[i][0]['pid'], solid[j][0]['pid'], [round(o, 1) for o in ov]))

json.dump(dict(kinematics=res, rules=rules, envelope=env, geometry=geo, aabb_overlaps=clash), open(os.path.join(out, 'analysis.json'), 'w'), indent=1)
print(json.dumps(res, indent=1)); print(rules); print(geo); print('overlaps:', len(clash))
for c in clash: print(' ', c)
