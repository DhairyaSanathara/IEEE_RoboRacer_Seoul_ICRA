"""Labels, kerf compensation, DXF writing, nesting onto laser sheets, sheet previews."""
import math
import numpy as np
import ezdxf
from shapely.geometry import Polygon, MultiPolygon, LineString, box
from shapely.ops import polylabel, unary_union
from shapely import affinity
from scipy.signal import fftconvolve

import params as P

# ------------------------------------------------------------------ single-stroke font (4 x 6 grid)
FONT = {
    "0": [[(0, 0), (4, 0), (4, 6), (0, 6), (0, 0)], [(0, 0), (4, 6)]],
    "1": [[(1, 5), (2, 6), (2, 0)], [(1, 0), (3, 0)]],
    "2": [[(0, 5), (1, 6), (3, 6), (4, 5), (4, 4), (0, 0), (4, 0)]],
    "3": [[(0, 6), (4, 6), (2, 3.5), (4, 2.5), (4, 1), (3, 0), (0, 0)]],
    "4": [[(3, 0), (3, 6), (0, 2), (4, 2)]],
    "5": [[(4, 6), (0, 6), (0, 3.5), (3, 3.5), (4, 2.5), (4, 1), (3, 0), (0, 0)]],
    "6": [[(4, 6), (1, 6), (0, 5), (0, 0), (4, 0), (4, 3), (0, 3)]],
    "7": [[(0, 6), (4, 6), (1.5, 0)]],
    "8": [[(0, 0), (4, 0), (4, 6), (0, 6), (0, 0)], [(0, 3), (4, 3)]],
    "9": [[(0, 0), (3, 0), (4, 1), (4, 6), (0, 6), (0, 3), (4, 3)]],
    "A": [[(0, 0), (0, 4), (2, 6), (4, 4), (4, 0)], [(0, 2.5), (4, 2.5)]],
    "B": [[(0, 0), (0, 6), (3, 6), (4, 5), (4, 4), (3, 3), (0, 3)], [(3, 3), (4, 2), (4, 1), (3, 0), (0, 0)]],
    "C": [[(4, 6), (0, 6), (0, 0), (4, 0)]],
    "D": [[(0, 0), (0, 6), (3, 6), (4, 5), (4, 1), (3, 0), (0, 0)]],
    "E": [[(4, 6), (0, 6), (0, 0), (4, 0)], [(0, 3), (3, 3)]],
    "F": [[(4, 6), (0, 6), (0, 0)], [(0, 3), (3, 3)]],
    "G": [[(4, 6), (0, 6), (0, 0), (4, 0), (4, 3), (2, 3)]],
    "H": [[(0, 0), (0, 6)], [(4, 0), (4, 6)], [(0, 3), (4, 3)]],
    "I": [[(1, 0), (3, 0)], [(2, 0), (2, 6)], [(1, 6), (3, 6)]],
    "K": [[(0, 0), (0, 6)], [(4, 6), (0, 2.5)], [(1.5, 3.5), (4, 0)]],
    "L": [[(0, 6), (0, 0), (4, 0)]],
    "M": [[(0, 0), (0, 6), (2, 3), (4, 6), (4, 0)]],
    "N": [[(0, 0), (0, 6), (4, 0), (4, 6)]],
    "O": [[(0, 0), (4, 0), (4, 6), (0, 6), (0, 0)]],
    "P": [[(0, 0), (0, 6), (4, 6), (4, 3), (0, 3)]],
    "R": [[(0, 0), (0, 6), (4, 6), (4, 3), (0, 3), (4, 0)]],
    "S": [[(4, 6), (0, 6), (0, 3), (4, 3), (4, 0), (0, 0)]],
    "T": [[(0, 6), (4, 6)], [(2, 6), (2, 0)]],
    "U": [[(0, 6), (0, 0), (4, 0), (4, 6)]],
    "W": [[(0, 6), (1, 0), (2, 3), (3, 0), (4, 6)]],
    "X": [[(0, 0), (4, 6)], [(0, 6), (4, 0)]],
    "-": [[(0.5, 3), (3.5, 3)]],
    ".": [[(1.8, 0), (2.2, 0), (2.2, 0.4), (1.8, 0.4), (1.8, 0)]],
    ">": [[(0.5, 6), (3.5, 3), (0.5, 0)]],
    "<": [[(3.5, 6), (0.5, 3), (3.5, 0)]],
    "+": [[(2, 1), (2, 5)], [(0, 3), (4, 3)]],
    " ": [],
}


def text_lines(s, height):
    sc = height / 6.0
    lines = []
    x = 0.0
    for ch in s.upper():
        for stroke in FONT.get(ch, []):
            lines.append([(x + px * sc, py * sc) for px, py in stroke])
        x += 5.6 * sc
    width = x - 1.6 * sc
    return lines, width


def label_part(part, text=None, hmax=8.0, hmin=3.5):
    """engrave the part id where the part is widest (pole of inaccessibility)."""
    text = text or part.id
    poly = part.poly
    try:
        pt = polylabel(poly, tolerance=0.5)
    except Exception:
        pt = poly.representative_point()
    r = poly.exterior.distance(pt)
    for hole in poly.interiors:
        r = min(r, hole.distance(pt))
    # orient the text along the part's long axis
    mrr = poly.minimum_rotated_rectangle
    c = list(mrr.exterior.coords)
    e1 = np.subtract(c[1], c[0])
    e2 = np.subtract(c[2], c[1])
    ax = e1 if np.linalg.norm(e1) >= np.linalg.norm(e2) else e2
    ang = math.degrees(math.atan2(ax[1], ax[0]))
    if ang > 90:
        ang -= 180
    if ang < -90:
        ang += 180
    for h in np.arange(hmax, hmin - 1e-9, -0.5):
        lines, w = text_lines(text, h)
        geom = [LineString(l) for l in lines if len(l) >= 2]
        g = unary_union(geom)
        g = affinity.translate(g, -w / 2, -h / 2)
        g = affinity.rotate(g, ang, origin=(0, 0))
        g = affinity.translate(g, pt.x, pt.y)
        if poly.buffer(-1.5).contains(g):
            out = []
            for l in lines:
                ls = affinity.translate(LineString(l), -w / 2, -h / 2)
                ls = affinity.rotate(ls, ang, origin=(0, 0))
                ls = affinity.translate(ls, pt.x, pt.y)
                out.append(list(ls.coords))
            part.engrave = out
            return True
    part.engrave = []
    return False


def kerf_comp(poly):
    """grow the outline (shrink holes) by half the kerf so the laser cuts parts to size."""
    g = poly.buffer(P.KERF / 2, join_style=2, mitre_limit=3.0)
    if isinstance(g, MultiPolygon):
        g = max(g.geoms, key=lambda q: q.area)
    return g


def poly_rings(poly):
    rings = [list(poly.exterior.coords)]
    rings += [list(r.coords) for r in poly.interiors]
    return rings


def new_doc():
    doc = ezdxf.new("R2000", setup=False)
    doc.units = ezdxf.units.MM
    doc.header["$INSUNITS"] = 4
    doc.header["$MEASUREMENT"] = 1
    doc.layers.add("CUT", color=1)
    doc.layers.add("ENGRAVE", color=5)
    doc.layers.add("SHEET", color=8)
    return doc


def add_part(msp, cut_poly, engrave, tf=None):
    """tf: function mapping Nx2 -> Nx2 (placement on a sheet)."""
    tf = tf or (lambda a: a)
    for ring in poly_rings(cut_poly):
        pts = tf(np.array(ring)[:, :2])
        msp.add_lwpolyline([tuple(map(float, p)) for p in pts[:-1]], close=True, dxfattribs={"layer": "CUT"})
    for l in engrave:
        pts = tf(np.array(l))
        msp.add_lwpolyline([tuple(map(float, p)) for p in pts], close=False, dxfattribs={"layer": "ENGRAVE"})


def write_part_dxf(path, part):
    doc = new_doc()
    add_part(doc.modelspace(), kerf_comp(part.poly), part.engrave)
    doc.saveas(path)


# ------------------------------------------------------------------ nesting (raster bottom-left fill)
RES = 1.0   # mm per raster cell


def _raster(poly, res=RES):
    """boolean mask of a polygon (grown by half the part gap) in a grid; returns mask and offset."""
    from matplotlib.path import Path
    g = poly.buffer(P.PART_GAP / 2, join_style=2)
    minx, miny, maxx, maxy = g.bounds
    nx = int(math.ceil((maxx - minx) / res)) + 1
    ny = int(math.ceil((maxy - miny) / res)) + 1
    xs = minx + (np.arange(nx) + 0.5) * res
    ys = miny + (np.arange(ny) + 0.5) * res
    X, Y = np.meshgrid(xs, ys)
    pts = np.stack([X.ravel(), Y.ravel()], axis=1)
    m = np.zeros(len(pts), bool)
    polys = g.geoms if isinstance(g, MultiPolygon) else [g]
    for pg in polys:
        inside = Path(np.array(pg.exterior.coords)).contains_points(pts, radius=res * 0.75)
        for hole in pg.interiors:
            hp = Path(np.array(hole.coords))
            inside &= ~hp.contains_points(pts, radius=-res * 0.75)
        m |= inside
    return m.reshape(ny, nx), (minx, miny)


def _orient(poly):
    """rotate a part so its minimum rotated rectangle is axis aligned (long side along x)."""
    mrr = poly.minimum_rotated_rectangle
    c = list(mrr.exterior.coords)
    e1 = np.subtract(c[1], c[0])
    e2 = np.subtract(c[2], c[1])
    ax = e1 if np.linalg.norm(e1) >= np.linalg.norm(e2) else e2
    return -math.degrees(math.atan2(ax[1], ax[0]))


def nest(items, sheet=P.SHEET, margin=P.SHEET_MARGIN, shape_of=None):
    """items: list of (key, poly). returns list of sheets; each sheet = list of (key, angle_deg, dx, dy).
    shape_of(key) -> shape id: copies of one shape that failed on a sheet are not tried again on it."""
    shape_of = shape_of or (lambda k: k)
    W, H = sheet
    gw = int((W - 2 * margin) / RES)
    gh = int((H - 2 * margin) / RES)
    prepared = []
    for key, poly in items:
        a0 = _orient(poly)
        opts = []
        for extra in (0, 180, 90, 270):
            ang = a0 + extra
            rp = affinity.rotate(poly, ang, origin=(0, 0))
            mask, off = _raster(rp)
            if mask.shape[0] > gh or mask.shape[1] > gw:
                continue
            opts.append((ang, rp, mask, off))
        if not opts:
            raise ValueError(f"part {key} does not fit the sheet")
        prepared.append((key, poly, opts))
    prepared.sort(key=lambda t: -t[1].area)
    sheets = []
    remaining = prepared[:]
    while remaining:
        occ = np.zeros((gh, gw), float)
        placed = []
        left = []
        failed = set()
        for key, poly, opts in remaining:
            if shape_of(key) in failed or poly.area > (gw * gh - occ.sum()) * RES * RES:
                left.append((key, poly, opts))
                continue
            best = None
            for (ang, rp, mask, off) in opts:
                mh, mw = mask.shape
                conv = fftconvolve(occ, mask[::-1, ::-1].astype(float), mode="valid")
                free = conv < 0.5
                if not free.any():
                    continue
                iy, ix = np.nonzero(free)
                # bottom-left: lowest y first, then lowest x
                score = iy * (gw + 1) + ix
                kbest = int(np.argmin(score))
                cand = (int(iy[kbest]), int(ix[kbest]))
                sc = cand[0] * (gw + 1) + cand[1]
                if best is None or sc < best[0]:
                    best = (sc, ang, rp, mask, off, cand)
            if best is None:
                failed.add(shape_of(key))
                left.append((key, poly, opts))
                continue
            _, ang, rp, mask, off, (iy, ix) = best
            occ[iy:iy + mask.shape[0], ix:ix + mask.shape[1]] += mask
            dx = margin + ix * RES - off[0]
            dy = margin + iy * RES - off[1]
            placed.append((key, ang, dx, dy))
        if not placed:
            raise RuntimeError("nesting failed")
        sheets.append(placed)
        remaining = left
    return sheets


def tf_of(ang, dx, dy):
    a = math.radians(ang)
    c, s = math.cos(a), math.sin(a)

    def f(p):
        p = np.asarray(p, float)
        return np.stack([c * p[:, 0] - s * p[:, 1] + dx, s * p[:, 0] + c * p[:, 1] + dy], axis=1)
    return f


def write_sheet_dxf(path, placed, parts_by_key, title):
    doc = new_doc()
    msp = doc.modelspace()
    W, H = P.SHEET
    msp.add_lwpolyline([(0, 0), (W, 0), (W, H), (0, H)], close=True, dxfattribs={"layer": "SHEET"})
    for key, ang, dx, dy in placed:
        part = parts_by_key[key]
        add_part(msp, kerf_comp(part.poly), part.engrave, tf_of(ang, dx, dy))
    doc.saveas(path)


def sheet_png(path, placed, parts_by_key, title):
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    W, H = P.SHEET
    fig, ax = plt.subplots(figsize=(9, 6.3), dpi=110)
    ax.add_patch(plt.Rectangle((0, 0), W, H, fill=True, fc="#f3e6cf", ec="k", lw=1))
    colors = {"rib": "#c0392b", "stringer": "#2471a3", "wall": "#7d3c98", "deck": "#b9770e", "key": "#1e8449",
              "test": "#555555", "ramp": "#555555"}
    for key, ang, dx, dy in placed:
        part = parts_by_key[key]
        f = tf_of(ang, dx, dy)
        g = kerf_comp(part.poly)
        ext = f(np.array(g.exterior.coords))
        ax.fill(ext[:, 0], ext[:, 1], fc="white", ec=colors.get(part.kind, "k"), lw=0.8)
        for hole in g.interiors:
            hp = f(np.array(hole.coords))
            ax.fill(hp[:, 0], hp[:, 1], fc="#f3e6cf", ec=colors.get(part.kind, "k"), lw=0.6)
        for l in part.engrave:
            lp = f(np.array(l))
            ax.plot(lp[:, 0], lp[:, 1], color="#1f4e9c", lw=0.5)
        c = f(np.array([part.poly.representative_point().coords[0]]))[0]
    ax.set_xlim(-10, W + 10)
    ax.set_ylim(-10, H + 10)
    ax.set_aspect("equal")
    ax.set_title(title, fontsize=10)
    ax.set_xticks(range(0, int(W) + 1, 100))
    ax.set_yticks(range(0, int(H) + 1, 100))
    ax.grid(alpha=0.25)
    fig.tight_layout()
    fig.savefig(path)
    plt.close(fig)
