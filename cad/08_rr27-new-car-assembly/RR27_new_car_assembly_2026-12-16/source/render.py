"""Render meshes.pkl with VTK (offscreen). python render.py OUTDIR [views...]"""
import sys, pickle, numpy as np, vtk
from vtk.util.numpy_support import numpy_to_vtk, numpy_to_vtkIdTypeArray
out = sys.argv[1]; meshes = pickle.load(open(out + '/meshes.pkl', 'rb'))
hide = set(a[5:] for a in sys.argv[2:] if a.startswith('hide='))
def actor(m):
    V = np.asarray(m['V'], float); F = np.asarray(m['F'], np.int64)
    pd = vtk.vtkPolyData(); P = vtk.vtkPoints(); P.SetData(numpy_to_vtk(V, deep=True)); pd.SetPoints(P)
    ca = vtk.vtkCellArray(); ca.ImportLegacyFormat(numpy_to_vtkIdTypeArray(np.hstack([np.full((len(F), 1), 3), F]).ravel(), deep=True)); pd.SetPolys(ca)
    n = vtk.vtkPolyDataNormals(); n.SetInputData(pd); n.SetFeatureAngle(35); n.SplittingOn(); n.Update()
    mp = vtk.vtkPolyDataMapper(); mp.SetInputData(n.GetOutput())
    a = vtk.vtkActor(); a.SetMapper(mp); p = a.GetProperty(); p.SetColor(*m['color'])
    p.SetSpecular(0.35); p.SetSpecularPower(30); p.SetAmbient(0.18); p.SetDiffuse(0.85)
    if m['grp'] == 'reserved': p.SetOpacity(0.35)
    return a
ren = vtk.vtkRenderer(); ren.SetBackground(1, 1, 1); ren.SetBackground2(0.86, 0.89, 0.93); ren.GradientBackgroundOn()
for m in meshes:
    if m['grp'] in hide or m['key'] in hide: continue
    ren.AddActor(actor(m))
win = vtk.vtkRenderWindow(); win.AddRenderer(ren); win.SetSize(1800, 1200)
try: win.SetMultiSamples(8)
except Exception: pass
light = vtk.vtkLight(); light.SetLightTypeToCameraLight(); light.SetPosition(0.3, 0.6, 1); ren.AddLight(light)
VIEWS = {'iso': ((900, 700, 600), (0, 0, 90), 0), 'iso_rear': ((-900, -700, 600), (0, 0, 90), 0), 'side': ((0, 1500, 120), (0, 0, 120), 1),
         'top': ((0, 0, 1500), (0, 0, 0), 1), 'front': ((1500, 0, 120), (0, 0, 120), 1),
         'front_corner': ((420, 330, 230), (160, 80, 60), 0), 'rear_corner': ((-420, -330, 230), (-160, -80, 60), 0),
         'trans': ((-250, -250, 260), (-100, -10, 50), 0), 'under': ((500, 400, -500), (0, 0, 40), 0), 'iso_hi': ((800, 650, 750), (0, 0, 150), 0), 'deck': ((350, 260, 330), (40, 0, 110), 0)}
sel = [a for a in sys.argv[2:] if not a.startswith('hide=')] or list(VIEWS)
tag = '_'.join(sorted(hide)).replace(' ', '')[:30]
for name in sel:
    pos, foc, par = VIEWS[name]
    cam = ren.GetActiveCamera(); cam.SetPosition(*pos); cam.SetFocalPoint(*foc)
    cam.SetViewUp(0, 1, 0) if name == 'top' else cam.SetViewUp(0, 0, 1)
    cam.SetParallelProjection(par); ren.ResetCamera() if par else None
    if not par: cam.SetViewAngle(30); ren.ResetCameraClippingRange()
    if name in ('front_corner', 'rear_corner', 'trans', 'deck'): cam.SetPosition(*pos); cam.SetFocalPoint(*foc); ren.ResetCameraClippingRange()
    elif not par: ren.ResetCamera(); cam.Zoom(1.35)
    else: cam.Zoom(1.15)
    win.Render()
    w2i = vtk.vtkWindowToImageFilter(); w2i.SetInput(win); w2i.Update()
    wr = vtk.vtkPNGWriter(); wr.SetFileName('%s/%s%s.png' % (out, name, ('_' + tag) if tag else '')); wr.SetInputConnection(w2i.GetOutputPort()); wr.Write()
print('ok')
