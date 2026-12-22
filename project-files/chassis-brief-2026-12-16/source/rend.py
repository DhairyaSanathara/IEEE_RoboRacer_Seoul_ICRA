import sys, pickle, json, numpy as np, vtk
from vtk.util.numpy_support import numpy_to_vtk, numpy_to_vtkIdTypeArray
meshes = pickle.load(open(sys.argv[1], 'rb')); out = sys.argv[2]
W, H = 1800, 1100
def actor(m):
    V = np.asarray(m['V'], float); F = np.asarray(m['F'], np.int64)
    pd = vtk.vtkPolyData(); P = vtk.vtkPoints(); P.SetData(numpy_to_vtk(V, deep=True)); pd.SetPoints(P)
    ca = vtk.vtkCellArray(); ca.ImportLegacyFormat(numpy_to_vtkIdTypeArray(np.hstack([np.full((len(F), 1), 3), F]).ravel(), deep=True)); pd.SetPolys(ca)
    n = vtk.vtkPolyDataNormals(); n.SetInputData(pd); n.SetFeatureAngle(35); n.SplittingOn(); n.Update()
    mp = vtk.vtkPolyDataMapper(); mp.SetInputData(n.GetOutput())
    a = vtk.vtkActor(); a.SetMapper(mp); p = a.GetProperty(); p.SetColor(*m['color'])
    p.SetSpecular(0.3); p.SetSpecularPower(30); p.SetAmbient(0.22); p.SetDiffuse(0.85)
    return a
ren = vtk.vtkRenderer(); ren.SetBackground(1, 1, 1)
for m in meshes:
    if m['grp'] == 'reserved': continue
    ren.AddActor(actor(m))
win = vtk.vtkRenderWindow(); win.SetOffScreenRendering(1); win.AddRenderer(ren); win.SetSize(W, H)
light = vtk.vtkLight(); light.SetLightTypeToCameraLight(); light.SetPosition(0.3, 0.6, 1); ren.AddLight(light)
S = 360.0
fc = {'side': (15, 0, 155), 'top': (15, 0, 0), 'front': (0, 0, 155)}
V = {'side': ((15, -2000, 155), (0, 0, 1), 1), 'top': ((15, 0, 2000), (0, 1, 0), 1), 'front': ((2000, 0, 155), (0, 0, 1), 1),
     'iso': ((950, 750, 650), (0, 0, 1), 0), 'iso_rear': ((-900, -750, 600), (0, 0, 1), 0)}
for name, (pos, up, par) in V.items():
    cam = ren.GetActiveCamera(); cam.SetPosition(*pos); cam.SetViewUp(*up)
    cam.SetFocalPoint(*(fc.get(name, (20, 0, 120)))); cam.SetParallelProjection(par)
    if par: cam.SetParallelScale(S)
    else: cam.SetViewAngle(30); ren.ResetCamera(); cam.Zoom(1.2)
    ren.ResetCameraClippingRange(); win.Render()
    w2i = vtk.vtkWindowToImageFilter(); w2i.SetInput(win); w2i.Update()
    wr = vtk.vtkPNGWriter(); wr.SetFileName('%s/%s.png' % (out, name)); wr.SetInputConnection(w2i.GetOutputPort()); wr.Write()
json.dump(dict(W=W, H=H, S=S, fc=fc), open(out + '/views.json', 'w'))
print('ok')
