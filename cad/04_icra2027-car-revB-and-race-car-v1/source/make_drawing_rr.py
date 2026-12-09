"""
General-arrangement drawing (DXF) of the RoboRacer car made from the REAL geometry
(BFMC Final Assembly mesh + additions): visible edges with hidden-line removal by z-buffer,
dimensions, rule notes, balloons for every new part, title block.

    python make_drawing_rr.py SCENE_PKL OUT_DXF
"""
import sys, pickle, math, datetime, numpy as np, vtk, ezdxf
from ezdxf.enums import TextEntityAlignment
from vtk.util.numpy_support import numpy_to_vtk, numpy_to_vtkIdTypeArray, vtk_to_numpy

scene = pickle.load(open(sys.argv[1], "rb")); OUT = sys.argv[2]
groups = [("BFMC", scene["BV"], scene["BF"])] + [(n["type"], n["V"], n["F"]) for n in scene["new"]]
allV = np.vstack([g[1] for g in groups]); LO, HI = allV.min(0), allV.max(0)

def poly(V, F):
    pd = vtk.vtkPolyData(); P = vtk.vtkPoints(); P.SetData(numpy_to_vtk(np.ascontiguousarray(V, float), deep=True)); pd.SetPoints(P)
    cells = np.hstack([np.full((len(F), 1), 3), F]).ravel().astype(np.int64)
    ca = vtk.vtkCellArray(); ca.ImportLegacyFormat(numpy_to_vtkIdTypeArray(cells, deep=True)); pd.SetPolys(ca); return pd

# feature + silhouette candidate edges per group (feature angle 30 deg, plus boundary)
edges = []
polys = []
for name, V, F in groups:
    pd = poly(V, F); polys.append(pd)
    cl = vtk.vtkCleanPolyData(); cl.SetInputData(pd); cl.SetTolerance(0.0); cl.Update()
    fe = vtk.vtkFeatureEdges(); fe.SetInputData(cl.GetOutput()); fe.SetFeatureAngle(30); fe.BoundaryEdgesOn()
    fe.FeatureEdgesOn(); fe.ManifoldEdgesOff(); fe.NonManifoldEdgesOn(); fe.ColoringOff(); fe.Update()
    o = fe.GetOutput(); pts = vtk_to_numpy(o.GetPoints().GetData()) if o.GetNumberOfPoints() else np.zeros((0, 3))
    ln = vtk_to_numpy(o.GetLines().GetData()).reshape(-1, 3)[:, 1:] if o.GetNumberOfLines() else np.zeros((0, 2), int)
    edges.append((name, pts, ln, cl.GetOutput()))
print("feature edges", sum(len(e[2]) for e in edges))

def silhouette_edges(pd, d):
    """edges between a front-facing and a back-facing triangle for view direction d (towards viewer)."""
    n = vtk.vtkPolyDataNormals(); n.SetInputData(pd); n.ComputeCellNormalsOn(); n.ComputePointNormalsOff(); n.SplittingOff(); n.ConsistencyOff(); n.AutoOrientNormalsOff(); n.Update()
    o = n.GetOutput(); N = vtk_to_numpy(o.GetCellData().GetNormals())
    tri = vtk_to_numpy(o.GetPolys().GetData()).reshape(-1, 4)[:, 1:]
    P = vtk_to_numpy(o.GetPoints().GetData())
    face = (N @ np.array(d)) > 0
    e = np.vstack([tri[:, [0, 1]], tri[:, [1, 2]], tri[:, [2, 0]]]); f = np.tile(face, 3)
    es = np.sort(e, 1); key = es[:, 0].astype(np.int64) * (len(P) + 1) + es[:, 1]
    order = np.argsort(key); k2 = key[order]; f2 = f[order]
    same = k2[1:] == k2[:-1]; diff = f2[1:] != f2[:-1]
    sel = order[1:][same & diff]
    return P, es[sel]

# renderer for depth
ren = vtk.vtkRenderer(); win = vtk.vtkRenderWindow(); win.SetOffScreenRendering(1); win.AddRenderer(ren)
for pd in polys:
    m = vtk.vtkPolyDataMapper(); m.SetInputData(pd); a = vtk.vtkActor(); a.SetMapper(m); ren.AddActor(a)
RES = 6000

def project(view_dir, up):
    d = np.array(view_dir, float); d /= np.linalg.norm(d); up = np.array(up, float)
    right = np.cross(up, d); right /= np.linalg.norm(right); up = np.cross(d, right)
    fc = (LO + HI) / 2; S = np.linalg.norm(HI - LO) / 2 * 1.02; dist = 2000.0
    cam = ren.GetActiveCamera(); cam.ParallelProjectionOn(); cam.SetFocalPoint(*fc); cam.SetPosition(*(fc + d * dist)); cam.SetViewUp(*up)
    cam.SetParallelScale(S); near, far = dist - S * 1.2, dist + S * 1.2; cam.SetClippingRange(near, far)
    win.SetSize(RES, RES); win.Render()
    zf = vtk.vtkWindowToImageFilter(); zf.SetInput(win); zf.SetInputBufferTypeToZBuffer(); zf.ReadFrontBufferOff(); zf.Update()
    Z = vtk_to_numpy(zf.GetOutput().GetPointData().GetScalars()).reshape(RES, RES)
    Zd = near + Z * (far - near)
    def uvz(p):
        q = p - fc
        u = q @ right; v = q @ up; depth = dist - q @ d
        px = RES / 2 + u * (RES / 2) / S; py = RES / 2 + v * (RES / 2) / S
        return u, v, depth, px, py
    def visible(p, tol=0.8):
        u, v, depth, px, py = uvz(p)
        ix = np.clip(np.round(px).astype(int), 1, RES - 2); iy = np.clip(np.round(py).astype(int), 1, RES - 2)
        zmin = np.minimum.reduce([Zd[iy, ix], Zd[iy + 1, ix], Zd[iy - 1, ix], Zd[iy, ix + 1], Zd[iy, ix - 1]])
        return depth <= zmin + tol
    segs = []
    for (name, pts, ln, cpd) in edges:
        Ps, Es = silhouette_edges(cpd, d)
        for P, L in ((pts, ln), (Ps, Es)):
            if len(L) == 0: continue
            a, b = P[L[:, 0]], P[L[:, 1]]
            vis = visible(a * 0.5 + b * 0.5) & (visible(a * 0.85 + b * 0.15) | visible(a * 0.15 + b * 0.85))
            a, b = a[vis], b[vis]
            ua, va = (a - fc) @ right, (a - fc) @ up; ub, vb = (b - fc) @ right, (b - fc) @ up
            keep = np.hypot(ua - ub, va - vb) > 0.05
            segs.append((name, np.c_[ua[keep], va[keep], ub[keep], vb[keep]]))
    return segs, (lambda p: (((np.array(p) - fc) @ right), ((np.array(p) - fc) @ up)))

doc = ezdxf.new("R2018", setup=True); doc.units = ezdxf.units.MM; msp = doc.modelspace()
for name, col, lt in (("BFMC_ORIGINAL", 7, "CONTINUOUS"), ("ROBORACER_NEW", 1, "CONTINUOUS"), ("DIM", 4, "CONTINUOUS"),
                      ("NOTES", 7, "CONTINUOUS"), ("RULE", 6, "DASHED"), ("BALLOON", 1, "CONTINUOUS"), ("FRAME", 7, "CONTINUOUS"), ("CENTER", 3, "CENTER")):
    doc.layers.add(name, color=col, linetype=lt)
ds = doc.dimstyles.get("EZDXF")
for k, v in (("dimtxt", 5), ("dimasz", 4), ("dimlfac", 1.0), ("dimdec", 0), ("dimexo", 2), ("dimexe", 2), ("dimgap", 1.5)):
    ds.dxf.set(k, v)
doc.header["$LTSCALE"] = 3

L, W, Hh = HI - LO
VIEWS = {
    "SIDE VIEW (RIGHT)": ((0, -1, 0), (0, 0, 1), (0.0, 0.0)),
    "TOP VIEW": ((0, 0, 1), (0, 1, 0), None),
    "FRONT VIEW": ((1, 0, 0), (0, 0, 1), None),
    "ISOMETRIC": ((1, 1, 0.8), (0, 0, 1), None),
}
# third-angle layout: top above side, front right of side, iso top-right
GAP = 110
place = {"SIDE VIEW (RIGHT)": (0, 0), "TOP VIEW": (0, Hh / 2 + W / 2 + GAP + 20), "FRONT VIEW": (L / 2 + W / 2 + GAP, 0),
         "ISOMETRIC": (L / 2 + W / 2 + GAP + 60, Hh / 2 + W / 2 + GAP + 40)}
projs = {}
for title, (vd, up, _) in VIEWS.items():
    segs, P = project(vd, up); projs[title] = P
    ox, oy = place[title]
    cx, cy = P((LO + HI) / 2)
    n = 0
    for name, S in segs:
        layer = "BFMC_ORIGINAL" if name == "BFMC" else "ROBORACER_NEW"
        for u1, v1, u2, v2 in S:
            msp.add_line((ox + u1 - cx, oy + v1 - cy), (ox + u2 - cx, oy + v2 - cy), dxfattribs={"layer": layer})
        n += len(S)
    ymin = min(P(np.array([x, y, z]))[1] for x in (LO[0], HI[0]) for y in (LO[1], HI[1]) for z in (LO[2], HI[2])) - cy
    msp.add_text(title, height=6, dxfattribs={"layer": "NOTES"}).set_placement((ox, oy + ymin - 28), align=TextEntityAlignment.TOP_CENTER)
    print(title, n, "visible segments")

def at(view, p):
    P = projs[view]; ox, oy = place[view]; cx, cy = P((LO + HI) / 2); u, v = P(np.array(p, float)); return (ox + u - cx, oy + v - cy)
def dim(p1, p2, base, angle=0):
    d = msp.add_linear_dim(base=base, p1=p1, p2=p2, angle=angle, dimstyle="EZDXF", dxfattribs={"layer": "DIM"}); d.render()

S_ = "SIDE VIEW (RIGHT)"; T_ = "TOP VIEW"; F_ = "FRONT VIEW"
WB = 231.4; TR = 150.5; AX = 31.9
g0 = at(S_, (LO[0], 0, 0))[1]
dim(at(S_, (LO[0], 0, 0)), at(S_, (HI[0], 0, 0)), (0, g0 - 22))
dim(at(S_, (-WB / 2, 0, AX)), at(S_, (WB / 2, 0, AX)), (0, g0 - 12))
xr = at(S_, (HI[0], 0, 0))[0]
dim(at(S_, (HI[0], 0, 0)), at(S_, (HI[0], 0, HI[2])), (xr + 22, 0), angle=90)
dim(at(S_, (HI[0], 0, 0)), at(S_, (HI[0], 0, 24.74)), (xr + 10, 0), angle=90)
msp.add_line(at(S_, (LO[0] - 15, 0, 0)), at(S_, (HI[0] + 15, 0, 0)), dxfattribs={"layer": "CENTER"})
yt = at(T_, (HI[0], LO[1], 0))[0]
dim(at(T_, (HI[0], LO[1], 0)), at(T_, (HI[0], HI[1], 0)), (yt + 24, 0), angle=90)
dim(at(T_, (WB / 2, -TR / 2, 0)), at(T_, (WB / 2, TR / 2, 0)), (yt + 12, 0), angle=90)
gf = at(F_, (0, LO[1], 0))[1]
dim(at(F_, (0, -TR / 2, 0)), at(F_, (0, TR / 2, 0)), (0, gf - 12))
dim(at(F_, (0, LO[1], 0)), at(F_, (0, HI[1], 0)), (0, gf - 22))

# balloons for the new parts (side view)
seen = {}
for n in scene["new"]:
    t = n["type"][:3]
    if t in seen or t == "N09": continue
    seen[t] = n
items = sorted(seen.items(), key=lambda kv: ((kv[1]["V"].min(0) + kv[1]["V"].max(0)) / 2)[0])
for k, (t, n) in enumerate(items):
    c = (n["V"].min(0) + n["V"].max(0)) / 2
    tip = at(S_, c)
    bx = at(S_, (LO[0] + 10 + k * ((L - 20) / max(1, len(items) - 1)), 0, HI[2] + 22))
    msp.add_line(tip, (bx[0], bx[1] - 6), dxfattribs={"layer": "BALLOON"})
    msp.add_circle(bx, 6, dxfattribs={"layer": "BALLOON"})
    msp.add_text(t, height=3.6, dxfattribs={"layer": "BALLOON"}).set_placement(bx, align=TextEntityAlignment.MIDDLE_CENTER)

# notes block
NX = place["ISOMETRIC"][0] + 250; NY = place["TOP VIEW"][1] + 120
lines = [
    "ROBORACER ICRA 2027 (SEOUL)  -  TEAM ODYSIIX",
    "Base: BFMC 2026 Final Assembly (team's own CAD) - every BFMC part unchanged (layer BFMC_ORIGINAL, white).",
    "Only RoboRacer additions are new (layer ROBORACER_NEW, red):",
    "N01  ZED X Mini stereo camera (organisers' 1/10 off-road car sensor) - 3D visual SLAM",
    "N02  ZED bracket, PETG, 4x M3 into BFMC camera holder top, 8 deg nose-down",
    "N03  Front soft bumper, EVA foam 50 mm, glued to BFMC sponge holder + 2 cable ties  (rule: soft >= 5 cm)",
    "N04  Rear bumper mount, PETG, 2x ISO 10642 M3x10 into chassis tub rear (drill 3.2)",
    "N05  Rear soft bumper, EVA foam 32 mm (rule: rear bumper at least as high as front)",
    "N06  E-stop plate, PETG, over the 2 rear body posts, held by body clips",
    "N07  22 mm latching mushroom e-stop in motor power line;  N08 wireless e-stop receiver (rule: remote kill)",
    "",
    "RULE STATUS (ICRA 2027 vehicle rules unpublished on 30 Nov 2026)",
    "Organisers' own 1/10 off-road RoboRacer car (autoware_off-road_sim): WB 240, track 219, 343 x 270 mm.",
    f"This car: WB 231, track 150.5, {L:.0f} x {W:.0f} x {Hh:.0f} mm - same class, narrower track.",
    "Old flat-track size bands (454-654 long, 238-341 wide) NOT met; they were for Traxxas 2D races. VERIFY.",
    "LiDAR signature box / transmitter spot (2D-race rules) not fitted; add if 2027 rules keep them.",
    "",
    "Units mm. Third-angle projection. Car frame: ground, mid-wheelbase, X fwd, Y left, Z up.",
    "Fusion frame of the team model: X = x - 59.7 ; Y = z - 17.43 ; Z = 260.45 - y.",
    f"Generated {datetime.date.today().isoformat()} by make_drawing_rr.py from the real meshes.",
]
for i, t in enumerate(lines):
    msp.add_text(t, height=5.5 if i else 8, dxfattribs={"layer": "NOTES"}).set_placement((NX, NY - i * 9.5))
x0 = place["SIDE VIEW (RIGHT)"][0] - L / 2 - 60; y0 = -Hh / 2 - 95
x1 = NX + 600; y1 = place["TOP VIEW"][1] + W / 2 + 90
msp.add_lwpolyline([(x0, y0), (x1, y0), (x1, y1), (x0, y1)], close=True, dxfattribs={"layer": "FRAME", "const_width": 1.2})
tb = [(x1 - 300, y0), (x1, y0), (x1, y0 + 60), (x1 - 300, y0 + 60)]
msp.add_lwpolyline(tb, close=True, dxfattribs={"layer": "FRAME"})
for i, t in enumerate(["ODYSIIX  -  ROBORACER ICRA 2027 CAR", "GENERAL ARRANGEMENT   rev B (real geometry)",
                       "Units mm   Scale 1:1 model space   Sheet 1/1", "Base CAD: BFMC 2026 Final Assembly (Odysiix)"]):
    msp.add_text(t, height=8 if i == 0 else 5.5, dxfattribs={"layer": "NOTES"}).set_placement((x1 - 292, y0 + 46 - i * 12))
doc.saveas(OUT)
print("saved", OUT)
