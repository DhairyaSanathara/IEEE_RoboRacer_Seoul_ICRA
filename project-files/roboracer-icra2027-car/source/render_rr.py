"""Fusion-style renders of the RoboRacer car (real BFMC mesh + additions).  python render_rr.py SCENE_PKL COMPS_PKL OUTDIR"""
import sys, os, pickle, numpy as np, vtk
from vtk.util.numpy_support import numpy_to_vtk, numpy_to_vtkIdTypeArray
scene = pickle.load(open(sys.argv[1], "rb")); comps = pickle.load(open(sys.argv[2], "rb")); OUT = sys.argv[3]
os.makedirs(OUT, exist_ok=True)
BV, BF = scene["BV"], scene["BF"]

# colours for identified BFMC components (ids from the connected-component split of Final+Assembly.stl)
PAL = {
    "tyre": ((0.13, 0.13, 0.14), [198, 157, 200, 155]),
    "rim": ((0.72, 0.72, 0.74), [156, 197, 199, 154]),
    "tub": ((0.32, 0.33, 0.36), [227]),
    "printed": ((0.93, 0.93, 0.93), [285, 2310, 228, 233, 2800, 283, 284]),
    "pcb": ((0.12, 0.35, 0.2), [858, 293, 335]),
    "nucleo": ((0.94, 0.94, 0.92), [2508]),
    "sink": ((0.6, 0.62, 0.66), [845, 849, 848]),
    "camera": ((0.15, 0.15, 0.16), [2506]),
    "motor": ((0.78, 0.45, 0.2), [272]),
}
fc = np.tile(np.array([186, 188, 192], np.uint8), (len(BF), 1))
for col, ids in PAL.values():
    for i in ids:
        fc[comps[i][0]] = (np.array(col) * 255).astype(np.uint8)

def poly(V, F, colors=None):
    pd = vtk.vtkPolyData(); P = vtk.vtkPoints(); P.SetData(numpy_to_vtk(np.ascontiguousarray(V, float), deep=True)); pd.SetPoints(P)
    cells = np.hstack([np.full((len(F), 1), 3), F]).ravel().astype(np.int64)
    ca = vtk.vtkCellArray(); ca.ImportLegacyFormat(numpy_to_vtkIdTypeArray(cells, deep=True)); pd.SetPolys(ca)
    if colors is not None:
        a = numpy_to_vtk(colors, deep=True); a.SetName("c"); pd.GetCellData().SetScalars(a)
    return pd

actors = []
def add(pd, color=None, edge=(0.15, 0.15, 0.17), opacity=1.0):
    n = vtk.vtkPolyDataNormals(); n.SetInputData(pd); n.SetFeatureAngle(40); n.SplittingOn(); n.ConsistencyOn(); n.Update()
    m = vtk.vtkPolyDataMapper(); m.SetInputData(n.GetOutput())
    if color is None: m.SetColorModeToDirectScalars(); m.SetScalarModeToUseCellData()
    else: m.ScalarVisibilityOff()
    a = vtk.vtkActor(); a.SetMapper(m); p = a.GetProperty()
    if color is not None: p.SetColor(*color)
    p.SetAmbient(0.22); p.SetDiffuse(0.78); p.SetSpecular(0.3); p.SetSpecularPower(25); p.SetOpacity(opacity)
    actors.append(a)
    fe = vtk.vtkFeatureEdges(); fe.SetInputData(pd); fe.SetFeatureAngle(45); fe.BoundaryEdgesOff(); fe.FeatureEdgesOn()
    fe.ManifoldEdgesOff(); fe.NonManifoldEdgesOff(); fe.ColoringOff(); fe.Update()
    em = vtk.vtkPolyDataMapper(); em.SetInputData(fe.GetOutput()); em.SetResolveCoincidentTopologyToPolygonOffset()
    ea = vtk.vtkActor(); ea.SetMapper(em); ea.GetProperty().SetColor(*edge); ea.GetProperty().SetLineWidth(1.0); ea.GetProperty().LightingOff()
    ea.GetProperty().SetOpacity(0.55)
    actors.append(ea)

if 'keep' in scene: BF, fc = BF[scene['keep']], fc[scene['keep']]   # race car: drop the parts the kit replaces
add(poly(BV, BF, fc))
for n in scene["new"]:
    add(poly(n["V"], n["F"]), color=n["color"], edge=tuple(np.array(n["color"]) * 0.4))

grid = vtk.vtkPolyData(); P = vtk.vtkPoints(); L = vtk.vtkCellArray(); k = 0
for i in range(-300, 301, 25):
    for a, b in (((i, -300, 0), (i, 300, 0)), ((-300, i, 0), (300, i, 0))):
        P.InsertNextPoint(*a); P.InsertNextPoint(*b); L.InsertNextCell(2); L.InsertCellPoint(k); L.InsertCellPoint(k + 1); k += 2
grid.SetPoints(P); grid.SetLines(L)
gm = vtk.vtkPolyDataMapper(); gm.SetInputData(grid); ga = vtk.vtkActor(); ga.SetMapper(gm); ga.GetProperty().SetColor(0.84, 0.86, 0.9); ga.GetProperty().LightingOff()

def render(name, d, up=(0, 0, 1), zoom=1.0, parallel=False, size=(2000, 1400)):
    r = vtk.vtkRenderer(); r.SetBackground(1, 1, 1); r.SetBackground2(0.85, 0.88, 0.93); r.GradientBackgroundOn()
    for a in actors: r.AddActor(a)
    w = vtk.vtkRenderWindow(); w.SetOffScreenRendering(1); w.AddRenderer(r); w.SetSize(*size); w.SetMultiSamples(8)
    lk = vtk.vtkLightKit(); lk.AddLightsToRenderer(r)
    cam = r.GetActiveCamera(); f = np.array([30, 0, 90.0]); dd = np.array(d, float); dd /= np.linalg.norm(dd)
    cam.SetFocalPoint(*f); cam.SetPosition(*(f + dd * 1600)); cam.SetViewUp(*up); cam.SetViewAngle(25)
    if parallel: cam.ParallelProjectionOn()
    r.ResetCamera(); cam.Zoom(zoom); r.AddActor(ga); r.ResetCameraClippingRange(); w.Render()
    g = vtk.vtkWindowToImageFilter(); g.SetInput(w); g.Update()
    pw = vtk.vtkPNGWriter(); pw.SetFileName(os.path.join(OUT, name)); pw.SetInputConnection(g.GetOutputPort()); pw.Write(); print("wrote", name)

render("rr_iso_front_left.png", (0.9, 0.75, 0.6), zoom=1.15)
render("rr_iso_rear_right.png", (-0.85, -0.8, 0.6), zoom=1.15)
render("rr_side_right.png", (0, -1, 0.0001), zoom=1.2, parallel=True)
render("rr_front.png", (1, 0, 0.0001), zoom=1.2, parallel=True)
render("rr_top.png", (0.0001, 0, 1), up=(1, 0, 0), zoom=1.2, parallel=True)
