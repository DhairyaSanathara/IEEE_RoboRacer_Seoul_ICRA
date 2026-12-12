import numpy as np
from scipy.interpolate import CubicSpline
from shapely.geometry import LineString, Polygon, box
from shapely.ops import unary_union

def spline_closed(pts, n=1200):
    P = np.array(pts + [pts[0]], float)
    d = np.r_[0, np.cumsum(np.hypot(*np.diff(P, axis=0).T))]
    cs = CubicSpline(d, P, bc_type="periodic")
    t = np.linspace(0, d[-1], n, endpoint=False)
    xy = cs(t); d1 = cs(t, 1); d2 = cs(t, 2)
    k = (d1[:,0]*d2[:,1]-d1[:,1]*d2[:,0])/np.hypot(*d1.T)**3
    return xy, k

def spline_open(pts, n=300):
    P = np.array(pts, float)
    d = np.r_[0, np.cumsum(np.hypot(*np.diff(P, axis=0).T))]
    cs = CubicSpline(d, P, bc_type="clamped")
    t = np.linspace(0, d[-1], n)
    return cs(t)

def arclen(xy, closed=True):
    q = np.vstack([xy, xy[:1]]) if closed else xy
    s = np.r_[0, np.cumsum(np.hypot(*np.diff(q, axis=0).T))]
    return s

def build(opt):
    xy, k = spline_closed(opt["pts"])
    w = opt["width"]
    main = Polygon(xy).exterior
    drive = LineString(np.vstack([xy, xy[:1]])).buffer(w/2, resolution=32)
    if opt.get("bypass"):
        b = spline_open(opt["bypass"])
        drive = unary_union([drive, LineString(b).buffer(opt.get("bypass_width", w)/2, resolution=32)])
    else:
        b = None
    s = arclen(xy)
    L = s[-1]
    R = 1/np.maximum(np.abs(k), 1e-6)
    room = box(0, 0, *opt["room"])
    wall_t = opt.get("wall_t", 0.11)
    ok_room = room.buffer(-(opt.get("margin", 0.3)+wall_t)).contains(drive)
    islands = [Polygon(r) for r in drive.interiors]
    island_min = [round(isl.area/ (isl.length/2), 2) for isl in islands]   # rough mean width
    # thinnest island width check: negative buffer of wall_t/2 must survive
    thin_ok = all(not isl.buffer(-wall_t/2).is_empty for isl in islands)
    wall_len = drive.exterior.length + sum(Polygon(r).exterior.length for r in drive.interiors)
    return dict(xy=xy, k=k, s=s, L=L, Rmin=R.min(), drive=drive, bypass=b, ok_room=ok_room,
                n_islands=len(islands), thin_ok=thin_ok, wall_len=wall_len,
                outer_len=drive.exterior.length, inner_len=wall_len-drive.exterior.length,
                area=drive.area)

def pose_at(res, frac):
    xy, s = res["xy"], res["s"]
    L = s[-1]; t = (frac % 1.0)*L
    i = np.searchsorted(s, t) - 1; i = max(0, min(i, len(xy)-1))
    j = (i+1) % len(xy)
    p = xy[i]; d = xy[j]-xy[i]; d = d/np.linalg.norm(d)
    return p, d
