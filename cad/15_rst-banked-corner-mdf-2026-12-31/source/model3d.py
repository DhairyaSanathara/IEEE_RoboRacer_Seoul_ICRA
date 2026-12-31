"""3D solids of every part (module-local frame) and placement of modules into a full corner."""
import math
import numpy as np
import trimesh
import triangle as tr
from shapely.geometry import Polygon, MultiPolygon

import params as P

D = P.DEG


def planar_mesh(part, poly=None):
    poly = part.poly if poly is None else poly
    f = part.frame
    w0, w1 = f["w0"], f["w1"]
    m = trimesh.creation.extrude_polygon(poly, w1 - w0, engine="earcut")
    M = np.eye(4)
    M[:3, 0] = f["xhat"]
    M[:3, 1] = f["yhat"]
    M[:3, 2] = f["nhat"]
    M[:3, 3] = w0 * np.asarray(f["nhat"])
    m.apply_transform(M)
    if m.volume < 0:
        m.invert()
    return m


def _resample_ring(coords, step):
    pts = np.array(coords)[:-1]
    # drop repeated points (a zero-length edge makes duplicate boundary segments -> non-manifold side walls)
    keep = [0]
    for i in range(1, len(pts)):
        if np.linalg.norm(pts[i] - pts[keep[-1]]) > 1e-6:
            keep.append(i)
    if np.linalg.norm(pts[keep[-1]] - pts[keep[0]]) <= 1e-6 and len(keep) > 1:
        keep.pop()
    pts = pts[keep]
    out = []
    n = len(pts)
    for i in range(n):
        a, b = pts[i], pts[(i + 1) % n]
        L = np.linalg.norm(b - a)
        k = max(1, int(math.ceil(L / step)))
        for j in range(k):
            out.append(a + (b - a) * j / k)
    return np.array(out)


def deck_mesh(part, max_area=150.0, step=8.0):
    poly = part.poly
    surf = part.surf
    F = part.flat
    rings = [poly.exterior] + list(poly.interiors)
    verts = []
    segs = []
    holes = []
    for ri, ring in enumerate(rings):
        pts = _resample_ring(ring.coords, step)
        base = len(verts)
        verts.extend(pts.tolist())
        n = len(pts)
        segs.extend([[base + i, base + (i + 1) % n] for i in range(n)])
        if ri > 0:
            hp = Polygon(ring.coords).representative_point()
            holes.append([hp.x, hp.y])
    A = dict(vertices=np.array(verts), segments=np.array(segs))
    if holes:
        A["holes"] = np.array(holes)
    B = tr.triangulate(A, f"pq25a{max_area}Y")
    V2 = B["vertices"]
    Tn = B["triangles"]
    rp = F.to_rphi(V2)
    if np.isnan(rp).any():
        raise RuntimeError(f"{part.id}: flattening inverse out of range")
    r, phi = rp[:, 0], rp[:, 1]
    bot = surf.pu(r, phi)
    top = bot + P.T * surf.normal(r, phi)
    nv = len(V2)
    faces = [Tn[:, ::-1], Tn + nv]
    # side walls along boundary segments
    segs_out = np.unique(np.sort(B.get("segments"), axis=1), axis=0)
    for a, b in segs_out:
        faces.append(np.array([[a, b, b + nv], [a, b + nv, a + nv]]))
    m = trimesh.Trimesh(np.vstack([bot, top]), np.vstack(faces), process=True)
    trimesh.repair.fix_normals(m)
    return m


def part_mesh(part, **kw):
    if part.kind == "deck":
        return deck_mesh(part, **kw)
    return planar_mesh(part)


def module_transform(index, mirrored):
    """module i of a corner starts at 15*i deg; a primed (exit) module is the mirror image."""
    a = index * P.MODULE_DEG * D
    Rz = np.array([[math.cos(a), -math.sin(a), 0, 0], [math.sin(a), math.cos(a), 0, 0], [0, 0, 1, 0], [0, 0, 0, 1]])
    if not mirrored:
        return Rz
    h = P.MODULE_DEG / 2 * D
    t = np.array([-math.sin(h), math.cos(h), 0.0])
    Mref = np.eye(4)
    Mref[:3, :3] = np.eye(3) - 2 * np.outer(t, t)
    return Rz @ Mref


def place(mesh, M):
    m = mesh.copy()
    m.apply_transform(M)
    if m.volume < 0:
        m.invert()
    return m


def ramp_mesh(length=245.0, run=70.0, h_hi=None, h_lo=0.4):
    """3D-printed lead-in ramp that sits on the floor against the free bank-0 deck edge."""
    h_hi = P.T + 0.15 if h_hi is None else h_hi
    prof = Polygon([(0, 0), (run, 0), (run, h_hi), (0, h_lo)])
    m = trimesh.creation.extrude_polygon(prof, length, engine="earcut")
    return m
