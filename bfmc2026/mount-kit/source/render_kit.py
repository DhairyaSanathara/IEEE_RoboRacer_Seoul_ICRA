"""Offscreen renders of the b23 car (coloured GLB) + RR-BF kit. python render_kit.py <car_glb> <kit_out_dir> <png_dir>
Needs VTK with OSMesa/EGL (cloud: apt install libosmesa6 libegl1)."""
import sys, os, glob, numpy as np, trimesh, vtk
from vtk.util.numpy_support import numpy_to_vtk, numpy_to_vtkIdTypeArray

glb, kitdir, outdir = sys.argv[1:4]; os.makedirs(outdir, exist_ok=True)
def poly(m):
    p = vtk.vtkPolyData(); pts = vtk.vtkPoints(); pts.SetData(numpy_to_vtk(np.ascontiguousarray(m.vertices, dtype=np.float64), deep=True)); p.SetPoints(pts)
    f = np.hstack([np.full((len(m.faces), 1), 3), m.faces]).astype(np.int64).ravel()
    ca = vtk.vtkCellArray(); ca.SetCells(len(m.faces), numpy_to_vtkIdTypeArray(f, deep=True)); p.SetPolys(ca)
    n = vtk.vtkPolyDataNormals(); n.SetInputData(p); n.SetFeatureAngle(35); n.Update(); return n.GetOutput()
def actor(m, rgb, op=1.0):
    mp = vtk.vtkPolyDataMapper(); mp.SetInputData(poly(m)); a = vtk.vtkActor(); a.SetMapper(mp)
    pr = a.GetProperty(); pr.SetColor(*rgb); pr.SetOpacity(op); pr.SetSpecular(.25); pr.SetSpecularPower(20); pr.SetAmbient(.18); return a

car_actors = []
sc = trimesh.load(glb)
# GLB is Y-up in metres or mm? read and scale to mm using the STL bounds
for g in sc.dump(concatenate=False):
    try:
        bc = getattr(g.visual.material, 'baseColorFactor', None)
        col = tuple(np.array(bc[:3], float) / (255.0 if np.max(bc[:3]) > 1 else 1.0)) if bc is not None else (.6, .6, .6)
    except Exception:
        col = (.6, .6, .6)
    car_actors.append((g, col))
allv = np.vstack([g.vertices for g, _ in car_actors]); span = allv.max(0) - allv.min(0)
scale = 1000.0 if span.max() < 5 else 1.0
for g, _ in car_actors: g.apply_scale(scale)

KIT_COL = {'RR-BF-01': (.20, .45, .85), 'PP_raspberry': (.10, .55, .25), 'PP_nucleo': (.95, .95, .95), 'PP_bfmc_power': (.10, .35, .15),
           'PP_battery': (.12, .12, .14), 'PP_camera': (.10, .55, .25), 'PP_imu': (.55, .15, .65), 'PP_standoff': (.80, .70, .35)}
kit = []
for f in sorted(glob.glob(os.path.join(kitdir, '*.stl'))):
    n = os.path.basename(f)[:-4]
    if 'loom' in n: continue
    col = next((c for k, c in KIT_COL.items() if n.startswith(k)), (.98, .55, .10))
    kit.append((trimesh.load(f), col, n))

def render(fname, cam_pos, focal=(0, 70, 130), up=(0, 1, 0), size=(1600, 1100), car=True, exploded=0.0, parallel=False, scale_=None):
    r = vtk.vtkRenderer(); r.SetBackground(1, 1, 1); r.SetBackground2(.86, .89, .93); r.GradientBackgroundOn()
    if car:
        for g, c in car_actors: r.AddActor(actor(g, c))
    for m, c, n in kit:
        mm = m.copy()
        if exploded:
            dy = exploded * (2.0 if n.startswith(('PP_rasp', 'PP_nucleo', 'PP_bfmc', 'RR-BF-04', 'PP_camera', 'RR-BF-06', 'RR-BF-07')) else 1.0 if n.startswith('RR-BF-01') else 0.0)
            mm.apply_translation((0, dy, 0))
        r.AddActor(actor(mm, c))
    cam = r.GetActiveCamera(); cam.SetPosition(*cam_pos); cam.SetFocalPoint(*focal); cam.SetViewUp(*up)
    if parallel: cam.ParallelProjectionOn(); cam.SetParallelScale(scale_)
    r.ResetCameraClippingRange()
    l = vtk.vtkLight(); l.SetLightTypeToCameraLight(); l.SetIntensity(.55); r.AddLight(l)
    w = vtk.vtkRenderWindow(); w.SetOffScreenRendering(1); w.AddRenderer(r); w.SetSize(*size); w.SetMultiSamples(8)
    if not parallel: r.ResetCamera(); cam.Zoom(1.25)
    w.Render(); wi = vtk.vtkWindowToImageFilter(); wi.SetInput(w); wi.Update()
    pw = vtk.vtkPNGWriter(); pw.SetFileName(os.path.join(outdir, fname)); pw.SetInputConnection(wi.GetOutputPort()); pw.Write()

render('01_iso_front_left.png', (-420, 330, -330))
render('02_iso_rear_right.png', (420, 330, 600))
render('03_side_left.png', (-900, 120, 130), focal=(0, 120, 130), parallel=True, scale_=190)
render('04_top.png', (0, 900, 130), focal=(0, 0, 130), up=(0, 0, -1), parallel=True, scale_=220)
render('05_front.png', (0, 120, -900), focal=(0, 120, 130), parallel=True, scale_=170)
render('06_exploded.png', (-420, 360, -300), exploded=60.0)
render('07_kit_only.png', (-380, 300, -300), car=False)
print('ok')
