import sys; sys.path.insert(0, '.')
from shapely.geometry import Polygon, Point
import rr27_chassis_design as R
out = []
for p in R.PARTS:
    ex = [o for o in p.ops if o['t'] == 'ext' and o['pl'] == 'XY']
    if not ex or p.mfg['thick'] is None or p.key[:4] not in ('CP01', 'CP02', 'CP06'): continue
    outer, holes = ex[0]['regions'][0]
    poly = Polygon(outer); pk = [Polygon(h) for h in holes if h[0] != 'c']
    for x, y, d, k, n in p.holes:
        r = (R.CSK.get(d, d) if k == 'csk' else d) / 2
        e = poly.exterior.distance(Point(x, y)) - r
        ep = min([q.distance(Point(x, y)) - r for q in pk] or [99])
        if e < 2.0 or ep < 2.0: out.append('%s hole (%.0f,%.0f) d%.1f %s: edge web %.1f, pocket web %.1f' % (p.key, x, y, d, k, e, ep))
    hs = p.holes
    for i in range(len(hs)):
        for j in range(i + 1, len(hs)):
            a, b = hs[i], hs[j]; ra = (R.CSK.get(a[2], a[2]) if a[3] == 'csk' else a[2]) / 2; rb = (R.CSK.get(b[2], b[2]) if b[3] == 'csk' else b[2]) / 2
            w = Point(a[0], a[1]).distance(Point(b[0], b[1])) - ra - rb
            if w < 2.0: out.append('%s holes (%.0f,%.0f)-(%.0f,%.0f) web %.1f' % (p.key, a[0], a[1], b[0], b[1], w))
print('\n'.join(out) or 'DFM: all hole webs >= 2 mm')
