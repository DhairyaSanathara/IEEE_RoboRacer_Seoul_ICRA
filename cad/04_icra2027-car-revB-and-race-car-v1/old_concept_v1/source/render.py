"""Render the assembly (Fusion-style shaded + edges) with VTK offscreen.  python render.py OUTDIR"""
import os, sys, math
import numpy as np, vtk
from vtk.util.numpy_support import numpy_to_vtk, numpy_to_vtkIdTypeArray
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import build_roboracer as B

OUT = sys.argv[1] if len(sys.argv) > 1 else B.OUT

def polydata(shape):
    sh = B.solid_of(shape)
    v, t = sh.tessellate(0.15, 0.25)
    pts = np.array([(p.x, p.y, p.z) for p in v], dtype=float)
    tri = np.array(t, dtype=np.int64)
    pd = vtk.vtkPolyData(); P = vtk.vtkPoints(); P.SetData(numpy_to_vtk(pts, deep=True)); pd.SetPoints(P)
    cells = np.hstack([np.full((len(tri), 1), 3), tri]).ravel()
    ca = vtk.vtkCellArray(); ca.ImportLegacyFormat(numpy_to_vtkIdTypeArray(cells, deep=True)); pd.SetPolys(ca)
    clean = vtk.vtkCleanPolyData(); clean.SetInputData(pd); clean.Update()
    return clean.GetOutput()

actors = []
for p in B.parts:
    pd = polydata(p["shape"])
    n = vtk.vtkPolyDataNormals(); n.SetInputData(pd); n.SetFeatureAngle(35); n.SplittingOn(); n.Update()
    m = vtk.vtkPolyDataMapper(); m.SetInputData(n.GetOutput())
    a = vtk.vtkActor(); a.SetMapper(m)
    pr = a.GetProperty(); pr.SetColor(*p["color"]); pr.SetOpacity(p["alpha"])
    pr.SetAmbient(0.25); pr.SetDiffuse(0.75); pr.SetSpecular(0.25); pr.SetSpecularPower(20)
    actors.append(a)
    fe = vtk.vtkFeatureEdges(); fe.SetInputData(pd); fe.SetFeatureAngle(40)
    fe.BoundaryEdgesOn(); fe.FeatureEdgesOn(); fe.ManifoldEdgesOff(); fe.NonManifoldEdgesOff(); fe.ColoringOff(); fe.Update()
    em = vtk.vtkPolyDataMapper(); em.SetInputData(fe.GetOutput())
    em.SetResolveCoincidentTopologyToPolygonOffset()
    ea = vtk.vtkActor(); ea.SetMapper(em)
    c = np.array(p["color"]) * 0.35
    ea.GetProperty().SetColor(*c); ea.GetProperty().SetLineWidth(1.3); ea.GetProperty().LightingOff()
    actors.append(ea)

# ground grid
grid = vtk.vtkPolyData(); P = vtk.vtkPoints(); L = vtk.vtkCellArray(); k = 0
for i in range(-400, 401, 50):
    for a, b in (((i, -400, 0), (i, 400, 0)), ((-400, i, 0), (400, i, 0))):
        P.InsertNextPoint(*a); P.InsertNextPoint(*b); L.InsertNextCell(2); L.InsertCellPoint(k); L.InsertCellPoint(k + 1); k += 2
grid.SetPoints(P); grid.SetLines(L)
gm = vtk.vtkPolyDataMapper(); gm.SetInputData(grid); ga = vtk.vtkActor(); ga.SetMapper(gm)
ga.GetProperty().SetColor(0.82, 0.84, 0.88); ga.GetProperty().LightingOff()

def render(name, direction, elev_up=(0, 0, 1), size=(1600, 1200), zoom=1.0, parallel=False):
    r = vtk.vtkRenderer()
    r.SetBackground(1, 1, 1); r.SetBackground2(0.86, 0.89, 0.93); r.GradientBackgroundOn()
    for a in actors: r.AddActor(a)
    w = vtk.vtkRenderWindow(); w.SetOffScreenRendering(1); w.AddRenderer(r); w.SetSize(*size); w.SetMultiSamples(8)
    cam = r.GetActiveCamera()
    focal = np.array([0, 0, 160.0])
    d = np.array(direction, float); d /= np.linalg.norm(d)
    cam.SetFocalPoint(*focal); cam.SetPosition(*(focal + d * 1500)); cam.SetViewUp(*elev_up)
    cam.SetViewAngle(30)
    if parallel: cam.ParallelProjectionOn()
    r.ResetCamera(); cam.Zoom(zoom); r.AddActor(ga); r.ResetCameraClippingRange()
    w.Render()
    f = vtk.vtkWindowToImageFilter(); f.SetInput(w); f.Update()
    pw = vtk.vtkPNGWriter(); pw.SetFileName(os.path.join(OUT, name)); pw.SetInputConnection(f.GetOutputPort()); pw.Write()
    print("wrote", name)

os.makedirs(OUT, exist_ok=True)
render("render_iso_front_right.png", (0.32, -1.0, 0.42), zoom=1.0)     # same angle as the team screenshot
render("render_iso_rear_left.png", (-0.7, 0.75, 0.5), zoom=1.0)
render("render_side_right.png", (0, -1, 0.0001), zoom=1.05, parallel=True)
render("render_front.png", (1, 0, 0.0001), zoom=1.05, parallel=True)
render("render_top.png", (0.0001, 0, 1), elev_up=(1, 0, 0), zoom=1.05, parallel=True)
