"""Build every laser-cut part of one module type as an exact 2D outline plus its 3D frame."""
import math
import numpy as np
from shapely.geometry import Polygon, Point, MultiPolygon, box
from shapely.ops import unary_union
from shapely import affinity

import params as P
import geom
from geom import Surface, Flattening, plane_clip_points, BOX_EDGES

D = P.DEG
HALF = P.MODULE_DEG / 2 * D                     # 7.5 deg
B_HAT = np.array([math.cos(HALF), math.sin(HALF), 0.0])     # module bisector (radial)
T_HAT = np.array([-math.sin(HALF), math.cos(HALF), 0.0])    # tangential at the bisector
Z = np.array([0.0, 0.0, 1.0])
D_F = P.R_O * math.cos(HALF)                    # wall inner face distance from the centre (2171.26)


class Part:
    def __init__(self, pid, module, kind, poly, frame=None, flat=None, band=None, note=""):
        self.id = pid
        self.module = module
        self.kind = kind
        self.poly = poly
        self.frame = frame          # planar parts: dict(xhat, yhat, nhat, w0, w1)
        self.flat = flat            # deck panels: Flattening
        self.band = band
        self.note = note
        self.engrave = []           # list of polylines (engraved label), filled later

    def to3d(self, x, y, w):
        f = self.frame
        return np.outer(x, f["xhat"]) + np.outer(y, f["yhat"]) + np.outer(w, f["nhat"])


def _poly(pts):
    p = Polygon(pts)
    if not p.is_valid:
        p = p.buffer(0)
    return p


def _largest(g):
    if isinstance(g, MultiPolygon):
        return max(g.geoms, key=lambda q: q.area)
    return g


def knob_shape(scale=1.0, grow=0.0):
    k = P.KNOB
    nw = k["neck"] * scale / 2 + grow
    nl = k["neck_len"] * scale
    hr = k["head_r"] * scale + grow
    neck = box(-nw, -2.0, nw, nl + hr * 0.5)
    head = Point(0, nl + hr * 0.8).buffer(hr, quad_segs=24)
    return unary_union([neck, head])


def place_local(shape, origin, tdir, ndir):
    """map a shape drawn in (s, n) local coords (s along tdir, n along ndir) to the 2D plane."""
    tdir = np.asarray(tdir, float) / np.linalg.norm(tdir)
    ndir = np.asarray(ndir, float) / np.linalg.norm(ndir)
    a, b, d, e = tdir[0], ndir[0], tdir[1], ndir[1]
    return affinity.affine_transform(shape, [a, b, d, e, origin[0], origin[1]])


# ------------------------------------------------------------------ ribs
class RibGeo:
    def __init__(self, surf, k):
        self.surf = surf
        self.k = k
        self.phi = P.RIB_DEG[k] * D
        self.xhat = np.array([math.cos(self.phi), math.sin(self.phi), 0.0])
        self.nhat = np.array([-math.sin(self.phi), math.cos(self.phi), 0.0])
        self.w0, self.w1 = {0: (0.0, P.T), 1: (-P.T / 2, P.T / 2), 2: (-P.T, 0.0)}[k]
        self.end = k in (0, 2)
        self.theta_b = float(surf.theta(self.phi))   # bank at the rib plane

    def top(self, u):
        u = np.asarray(u, float)
        zs = []
        for w in (self.w0, (self.w0 + self.w1) / 2, self.w1):
            x = u * self.xhat[0] + w * self.nhat[0]
            y = u * self.xhat[1] + w * self.nhat[1]
            zs.append(self.surf.zu_xy(x, y))
        return np.min(zs, axis=0)

    def u_at_height(self, h):
        lo, hi = P.R_I, P.R_O + 50
        for _ in range(80):
            mid = (lo + hi) / 2
            if self.top(mid) < h:
                lo = mid
            else:
                hi = mid
        return hi

    def u_wall(self, extra=0.0):
        c = float(self.xhat @ B_HAT)
        s = float(self.nhat @ B_HAT)
        return min((D_F + extra - w * s) / c for w in (self.w0, self.w1))

    def u_cross(self, d):
        """rib u where a stringer mid-plane at distance d crosses this rib's mid-plane."""
        wm = (self.w0 + self.w1) / 2
        return (d - wm * float(self.nhat @ B_HAT)) / float(self.xhat @ B_HAT)

    def deck_normal_2d(self, u):
        wm = (self.w0 + self.w1) / 2
        x = u * self.xhat[0] + wm * self.nhat[0]
        y = u * self.xhat[1] + wm * self.nhat[1]
        n = self.surf.normal(np.hypot(x, y), np.arctan2(y, x))
        v = np.array([n @ self.xhat, n[2]])
        return v / np.linalg.norm(v)


def tab_quad(rg, uc, length, height, grow_down=1.0):
    """rectangular tab standing on the rib top edge, perpendicular to the deck (rib 2D coords)."""
    u1, u2 = uc - length / 2, uc + length / 2
    b1 = np.array([u1, float(rg.top(u1))])
    b2 = np.array([u2, float(rg.top(u2))])
    n2 = rg.deck_normal_2d(uc)
    tdir = b2 - b1
    tdir /= np.linalg.norm(tdir)
    # make the tab ends perpendicular to the deck: re-project the base points
    q = [b1 - grow_down * n2, b2 - grow_down * n2, b2 + height * n2, b1 + height * n2]
    return np.array(q)


def stringer_top_fn(surf, d):
    def top(x):
        x = np.asarray(x, float)
        zs = []
        for w in (d - P.T / 2, d, d + P.T / 2):
            X = w * B_HAT[0] + x * T_HAT[0]
            Y = w * B_HAT[1] + x * T_HAT[1]
            zs.append(surf.zu_xy(X, Y))
        return np.min(zs, axis=0)
    return top


def build_module(mtype, log=print):
    surf = Surface(mtype)
    parts = []
    ribs = [RibGeo(surf, k) for k in range(3)]
    has_rib = [rg.theta_b > 1e-9 for rg in ribs]
    cos_h, tan_h = math.cos(HALF), math.tan(HALF)

    # ---------------- stringers: extents and heights first (ribs need them)
    strs = []
    for j, d in enumerate(P.STRINGER_D):
        top = stringer_top_fn(surf, d)
        ws = (d - P.T / 2, d + P.T / 2)
        x_body0 = max((P.T - w * math.sin(HALF)) / cos_h for w in ws)
        x_ten0 = max(-w * tan_h for w in ws)
        xs = np.linspace(x_body0, -x_body0, 2001)
        h = top(xs)
        ok = h >= P.H_MIN_STR
        if not ok.any():
            continue
        xa, xb = xs[ok][0], xs[ok][-1]
        info = dict(j=j, d=d, top=top, xa=xa, xb=xb, ten=[False, False], x_ten=(x_ten0, -x_ten0),
                    x_body=(x_body0, -x_body0))
        for side, xe, rib in ((0, x_body0, 0), (1, -x_body0, 2)):
            at_end = abs((xa if side == 0 else xb) - xe) < 1e-6
            if at_end and has_rib[rib] and float(top(xe)) >= P.H_TENON_MIN:
                info["ten"][side] = True
        info["cross_mid"] = (xa < -P.T and xb > P.T and has_rib[1])
        # a stringer must be long enough and fixed to something (the mid rib or an end-rib tenon)
        if (xb - xa) < 150.0 or not (info["cross_mid"] or any(info["ten"])):
            continue
        strs.append(info)

    # ---------------- ribs
    rib_tenon_boxes = {0: [], 2: []}      # filled from stringers
    for s in strs:
        for side, rib in ((0, 0), (1, 2)):
            if not s["ten"][side]:
                continue
            xe = s["x_body"][side]
            xt = s["x_ten"][side]
            h = float(s["top"](xe))
            ylo, yhi = 0.3 * h, 0.7 * h
            if side == 0:
                xs_ = (xt, xe + 1.0)
            else:
                xs_ = (xe - 1.0, xt)
            s.setdefault("tenons", []).append((xs_[0], xs_[1], ylo, yhi))
            # 3D box of the tenon
            corners = []
            for (xx, yy) in ((xs_[0], ylo), (xs_[1], ylo), (xs_[1], yhi), (xs_[0], yhi)):
                corners.append(xx * T_HAT + yy * Z + (s["d"] - P.T / 2) * B_HAT)
            for (xx, yy) in ((xs_[0], ylo), (xs_[1], ylo), (xs_[1], yhi), (xs_[0], yhi)):
                corners.append(xx * T_HAT + yy * Z + (s["d"] + P.T / 2) * B_HAT)
            rib_tenon_boxes[rib].append(np.array(corners))

    rib_info = {}
    wall_tab_boxes = []
    deck_tab_boxes = []          # (rib k, 3D corners, centre3d)
    for rg in ribs:
        if not (rg.theta_b > 1e-9):
            continue
        k = rg.k
        u0 = rg.u_at_height(P.H_MIN_RIB)
        u1 = rg.u_wall()
        u1t = rg.u_wall(P.T)
        us = np.linspace(u0, u1, 200)
        prof = rg.top(us)
        base = _poly([(u0, 0.0), (u1, 0.0)] + [(u, float(v)) for u, v in zip(us[::-1], prof[::-1])])
        h_end = float(rg.top(u1))
        # wall tabs
        adds = []
        if h_end >= 40:
            fr = P.WALL_TAB_FRAC
        elif h_end >= 16:
            fr = [(0.25, 0.75)]
        elif h_end >= 10:
            fr = [(0.2, 0.8)]      # low rib (T1 mid rib): one small tab still ties the wall in mid-length
        else:
            fr = []
        for (a, b) in fr:
            q = [(u1 - 1.0, a * h_end), (u1t, a * h_end), (u1t, b * h_end), (u1 - 1.0, b * h_end)]
            adds.append(_poly(q))
            corners = []
            for w in (rg.w0, rg.w1):
                for (uu, vv) in q:
                    corners.append(uu * rg.xhat + vv * Z + w * rg.nhat)
            c = np.array(corners)
            wall_tab_boxes.append(c[[0, 1, 2, 3, 4, 5, 6, 7]])
        # crossings and split
        cross = [rg.u_cross(s["d"]) for s in strs]
        total = u1t - u0
        split = None
        if total > P.MAX_PART[0] - 2:
            split = 1820.0
        # deck tabs
        # end ribs: keep clear of every nominal stringer crossing, even a stringer this module drops, so the two
        # end ribs that meet at a joint carry tabs at the same radii (the neighbour's deck needs that mortise notch)
        cross_keep = [rg.u_cross(d) for d in P.STRINGER_D] if rg.end else cross
        keep = list(P.DECK_BANDS) + cross_keep + ([split] if split else [])
        tabs = []
        for uc in P.TAB_U:
            if uc - P.TAB_LEN / 2 < u0 + 20 or uc + P.TAB_LEN / 2 > u1 - 15:
                continue
            if float(rg.top(uc)) < 10:
                continue
            if any(abs(uc - kk) < P.TAB_KEEPOUT + P.TAB_LEN / 2 - 10 for kk in keep):
                continue
            if rg.end and any(abs(uc - kr) < P.KEY["end"] / 2 + P.TAB_LEN / 2 + 8 for kr in P.KEY_R):
                continue
            q = tab_quad(rg, uc, P.TAB_LEN, P.TAB_H)
            adds.append(_poly([tuple(p) for p in q]))
            corners = []
            for w in (rg.w0, rg.w1):
                for (uu, vv) in q[[0, 1, 2, 3]]:
                    corners.append(uu * rg.xhat + vv * Z + w * rg.nhat)
            c = np.array(corners)
            cen = ((uc * rg.xhat) + float(rg.top(uc)) * Z + (rg.w0 + rg.w1) / 2 * rg.nhat)
            deck_tab_boxes.append((k, c, cen, uc))
            tabs.append(uc)
        poly = unary_union([base] + adds)
        cuts = []
        # half-lap slots in the mid rib
        if k == 1:
            for s in strs:
                if not s["cross_mid"]:
                    continue
                uc = rg.u_cross(s["d"])
                if uc < u0 + 8:
                    continue
                vc = 0.5 * min(float(rg.top(uc)), float(s["top"](0.0)))
                s["vc"] = vc
                hw = (P.T + P.FIT_HALFLAP + P.SLOT_TRIM) / 2
                cuts.append(box(uc - hw, -1.0, uc + hw, vc))
        # tenon mortises in the end ribs
        if rg.end:
            for c in rib_tenon_boxes[k]:
                cuts.append(project_to_plane(c, rg.xhat, Z, rg.nhat, rg.w0, rg.w1, P.FIT_TENON + P.SLOT_TRIM))
            # dowel holes, positioned from the boundary bank (identical on both sides of a joint)
            for ud in P.DOWEL_U:
                href = (ud - P.R_I) * math.tan(rg.theta_b)
                if href < 30 or ud < u0 + 15 or ud > u1 - 15:
                    continue
                cuts.append(Point(ud, 0.45 * href).buffer(P.DOWEL_HOLE / 2, quad_segs=32))
        poly = poly.difference(unary_union(cuts)) if cuts else poly
        rib_info[k] = dict(rg=rg, u0=u0, u1=u1, u1t=u1t, split=split, tabs=tabs, h_end=h_end)
        frame = dict(xhat=rg.xhat, yhat=Z, nhat=rg.nhat, w0=rg.w0, w1=rg.w1)
        pieces = split_rib(poly, split, rg) if split else [("", poly)]
        for suffix, pp in pieces:
            pid = f"{mtype}-R{k}{suffix}"
            parts.append(Part(pid, mtype, "rib", _largest(pp), frame=frame,
                              note=f"rib at {P.RIB_DEG[k]:g} deg, bank {math.degrees(rg.theta_b):.2f} deg"))

    # ---------------- stringers (outlines)
    for s in strs:
        top = s["top"]
        xa, xb = s["xa"], s["xb"]
        xs = np.linspace(xa, xb, 240)
        prof = top(xs)
        poly = _poly([(xa, 0.0), (xb, 0.0)] + [(x, float(v)) for x, v in zip(xs[::-1], prof[::-1])])
        adds = []
        for (x0, x1, y0, y1) in s.get("tenons", []):
            adds.append(box(min(x0, x1), y0, max(x0, x1), y1))
        poly = unary_union([poly] + adds)
        if "vc" in s:
            hw = (P.T + P.FIT_HALFLAP + P.SLOT_TRIM) / 2
            poly = poly.difference(box(-hw, s["vc"], hw, float(top(0.0)) + 5))
        frame = dict(xhat=T_HAT, yhat=Z, nhat=B_HAT, w0=s["d"] - P.T / 2, w1=s["d"] + P.T / 2)
        parts.append(Part(f"{mtype}-S{s['j'] + 1}", mtype, "stringer", _largest(poly), frame=frame,
                          note=f"stringer at {s['d']:g} mm from the corner centre"))

    # ---------------- wall
    xw = D_F * math.tan(HALF)
    xs = np.linspace(-xw, xw, 240)
    X = D_F * B_HAT[0] + xs * T_HAT[0]
    Y = D_F * B_HAT[1] + xs * T_HAT[1]
    ytop = surf.ztop_xy(X, Y) + P.WALL_UP
    wall = _poly([(-xw, 0.0), (xw, 0.0)] + [(x, float(v)) for x, v in zip(xs[::-1], ytop[::-1])])
    cuts = [project_to_plane(c, T_HAT, Z, B_HAT, D_F, D_F + P.T, P.FIT_TENON + P.SLOT_TRIM) for c in wall_tab_boxes]
    wall = wall.difference(unary_union(cuts))
    parts.append(Part(f"{mtype}-W", mtype, "wall", _largest(wall),
                      frame=dict(xhat=T_HAT, yhat=Z, nhat=B_HAT, w0=D_F, w1=D_F + P.T),
                      note="outer guard wall"))

    # ---------------- deck panels
    edges = [P.R_I] + list(P.DECK_BANDS) + [None]
    flats = []
    for b in range(3):
        ra = edges[b]
        rb = edges[b + 1]
        rmax = (P.R_O + 15) if rb is None else rb + 40
        F = Flattening(surf, ra - 30, rmax, -0.01, P.MODULE_DEG * D + 0.01)
        flats.append(F)
    deck_polys = []
    for b in range(3):
        F = flats[b]
        ra = edges[b]
        rb = edges[b + 1]
        n = 120
        ph = np.linspace(0, P.MODULE_DEG * D, n)
        rr_out = (D_F - P.DECK_EDGE_GAP) / np.cos(ph - HALF) if rb is None else np.full(n, rb)
        rr_in = np.full(n, ra)
        r_end1 = np.linspace(ra, rr_out[-1], 40)
        r_end0 = np.linspace(rr_out[0], ra, 40)
        R = np.concatenate([rr_in, r_end1, rr_out[::-1], r_end0])
        PH = np.concatenate([ph, np.full(40, ph[-1]), ph[::-1], np.full(40, ph[0])])
        xy = F.to2d(R, PH)
        poly = _poly([tuple(p) for p in xy])
        deck_polys.append(poly)
    # knobs on band joints: male on the inner band, female on the outer band
    for jb, rb in enumerate(P.DECK_BANDS):
        for phd in P.KNOB_PHI:
            for b, sign in ((jb, +1), (jb + 1, -1)):
                F = flats[b]
                ph = phd * D
                p = F.to2d([rb], [ph])[0]
                tdir = F.to2d([rb], [ph + 1e-3])[0] - F.to2d([rb], [ph - 1e-3])[0]
                ndir = F.to2d([rb + 1.0], [ph])[0] - F.to2d([rb - 1.0], [ph])[0]
                ndir = ndir - tdir * (ndir @ tdir) / (tdir @ tdir)
                k = place_local(knob_shape(), p, tdir, ndir)
                if sign > 0:
                    deck_polys[b] = unary_union([deck_polys[b], k])
                else:
                    deck_polys[b] = deck_polys[b].difference(k)
    # mortises for every rib tab
    for (k, c, cen, uc) in deck_tab_boxes:
        r_c = math.hypot(cen[0], cen[1])
        b = 0 if r_c < P.DECK_BANDS[0] else (1 if r_c < P.DECK_BANDS[1] else 2)
        cut = project_to_deck(surf, flats[b], c, P.FIT_DECK + P.SLOT_TRIM, P.DECK_MORTISE_LEN_CLR)
        deck_polys[b] = deck_polys[b].difference(cut)
    # bow-tie key pockets at module ends (not at a free bank-0 end)
    key_local = Polygon([(-P.KEY["neck"] / 2, -2.0), (P.KEY["neck"] / 2, -2.0), (P.KEY["neck"] / 2, 0.0),
                         (P.KEY["end"] / 2, P.KEY["half_len"]), (-P.KEY["end"] / 2, P.KEY["half_len"]),
                         (-P.KEY["neck"] / 2, 0.0)])
    for end, ph in ((0, 0.0), (1, P.MODULE_DEG * D)):
        if not has_rib[0 if end == 0 else 2]:
            continue
        for rk in P.KEY_R:
            b = 0 if rk < P.DECK_BANDS[0] else (1 if rk < P.DECK_BANDS[1] else 2)
            F = flats[b]
            p = F.to2d([rk], [ph])[0]
            tdir = F.to2d([rk + 1.0], [ph])[0] - F.to2d([rk - 1.0], [ph])[0]
            inward = F.to2d([rk], [ph + (1e-3 if end == 0 else -1e-3)])[0] - p
            inward = inward - tdir * (inward @ tdir) / (tdir @ tdir)
            pocket = place_local(key_local, p, tdir, inward)
            deck_polys[b] = deck_polys[b].difference(pocket)
    for b in range(3):
        parts.append(Part(f"{mtype}-D{b + 1}", mtype, "deck", _largest(deck_polys[b]), flat=flats[b],
                          band=b, note=f"deck panel, band {b + 1}"))
    for p in parts:
        p.surf = surf
    return parts, dict(surf=surf, ribs=rib_info, strs=strs, flats=flats, has_rib=has_rib)


def split_rib(poly, u_split, rg):
    """split a rib into an inner piece A and an outer piece B joined by a jigsaw knob (B -> A)."""
    h = float(rg.top(u_split))
    scale = min(1.0, max(0.35, (h - 8.0) / 30.0))
    knob = knob_shape(scale)
    # knob drawn pointing -u (into A), centred at mid-height of the joint
    k = place_local(knob, (u_split, h * 0.45), (0.0, 1.0), (-1.0, 0.0))
    big = 5000.0
    left = box(-big, -big, u_split, big)
    right = box(u_split, -big, big, big)
    A = poly.intersection(left).difference(k)
    B = unary_union([poly.intersection(right), k.intersection(poly.convex_hull)])
    return [("A", _largest(A)), ("B", _largest(B))]


def project_to_plane(corners, xhat, yhat, nhat, w0, w1, fit):
    """cut-out in a planar part for an intruding convex prism: the prism clipped to the part's slab,
    projected onto the part plane, as its 2D convex hull grown by fit/2."""
    planes = [(w0 * nhat, nhat), (w1 * nhat, -nhat)]
    pts = plane_clip_points(list(corners), BOX_EDGES, planes)
    uv = np.stack([pts @ xhat, pts @ yhat], axis=1)
    hull = Polygon(uv).convex_hull if len(uv) >= 3 else Polygon()
    from shapely.geometry import MultiPoint
    hull = MultiPoint([tuple(p) for p in uv]).convex_hull
    return hull.buffer(fit / 2, join_style=2) if fit > 0 else hull.buffer(fit / 2, join_style=2)


def project_to_deck(surf, F, corners, fit_across, len_clr):
    """deck mortise for a rib tab: tab prism clipped to the deck slab (local tangent planes), projected along
    the normal onto the mid-surface, developed, then an oriented box grown by the clearances."""
    corners = np.asarray(corners)
    base_mid = corners[[0, 1, 4, 5]].mean(axis=0)
    r, phi, s = surf.project(base_mid[None, :])
    Su = surf.pu(r, phi)[0]
    n = surf.normal(r, phi)[0]
    planes = [(Su - 0.01 * n, n), (Su + P.T * n + 0.01 * n, -n)]
    pts = plane_clip_points(list(corners), BOX_EDGES, planes)
    rr, pp, _ = surf.project(pts)
    xy = F.to2d(rr, pp)
    # tab axis = direction of the base edge
    a = corners[1] - corners[0]
    ra, pa, _ = surf.project(np.array([corners[0], corners[1]]))
    e = F.to2d(ra, pa)
    ax = e[1] - e[0]
    ax /= np.linalg.norm(ax)
    nx = np.array([-ax[1], ax[0]])
    c0 = xy.mean(axis=0)
    s_ = (xy - c0) @ ax
    t_ = (xy - c0) @ nx
    s0, s1 = s_.min() - len_clr / 2, s_.max() + len_clr / 2
    t0, t1 = t_.min() - fit_across / 2, t_.max() + fit_across / 2
    q = [c0 + s0 * ax + t0 * nx, c0 + s1 * ax + t0 * nx, c0 + s1 * ax + t1 * nx, c0 + s0 * ax + t1 * nx]
    return Polygon([tuple(p) for p in q])


def key_part():
    k = P.KEY
    poly = Polygon([(-k["end"] / 2, -k["half_len"]), (k["end"] / 2, -k["half_len"]), (k["neck"] / 2, 0.0),
                    (k["end"] / 2, k["half_len"]), (-k["end"] / 2, k["half_len"]), (-k["neck"] / 2, 0.0)])
    return Part("K", "joint", "key", poly, note="bow-tie key across a module joint")
