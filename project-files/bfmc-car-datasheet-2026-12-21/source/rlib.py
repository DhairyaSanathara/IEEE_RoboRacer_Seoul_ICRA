import vtk, numpy as np
from vtk.util import numpy_support as ns

def to_poly(v,f):
    pts=vtk.vtkPoints(); pts.SetData(ns.numpy_to_vtk(np.ascontiguousarray(v,dtype=np.float64),deep=1))
    cells=np.hstack([np.full((len(f),1),3,np.int64),f.astype(np.int64)]).ravel()
    ca=vtk.vtkCellArray(); ca.SetCells(len(f),ns.numpy_to_vtkIdTypeArray(cells,deep=1))
    p=vtk.vtkPolyData(); p.SetPoints(pts); p.SetPolys(ca); return p

# views: name -> (direction camera looks FROM (unit), up vector, horizontal axis index sign, vertical axis)
VIEWS={
 'front':((1,0,0),(0,0,1)),   # camera at +X looking back, sees front face; screen right = -Y
 'rear':((-1,0,0),(0,0,1)),
 'left':((0,1,0),(0,0,1)),    # screen right = -X ... careful
 'right':((0,-1,0),(0,0,1)),  # screen right = +X (front to the right)
 'top':((0,0,1),(1,0,0)),     # front up the page
 'top_side':((0,0,1),(0,1,0)),# front to the right? (screen right = +X when up=+Y)
 'iso':((1,-1,0.8),(0,0,1)),
 'iso_rear':((-1,1,0.9),(0,0,1)),
}
def screen_axes(frm,up):
    d=-np.array(frm,float); d/=np.linalg.norm(d)
    u=np.array(up,float); r=np.cross(d,u); r/=np.linalg.norm(r); u=np.cross(r,d)
    return r,u

def render(polys, view, ppm=4.0, lines=True, shaded=False, pad=8, size=None, center=None, extent=None, colors=None, edge_w=1.2, feat=32):
    """polys: list of vtkPolyData. returns (rgb uint8 image, (hmin,hmax,vmin,vmax) in mm screen coords)"""
    frm,up=VIEWS[view] if isinstance(view,str) else view
    r,u=screen_axes(frm,up)
    allp=np.vstack([ns.vtk_to_numpy(p.GetPoints().GetData()) for p in polys])
    h=allp@r; v=allp@u
    if extent is None: extent=(h.min()-pad,h.max()+pad,v.min()-pad,v.max()+pad)
    W=int((extent[1]-extent[0])*ppm); H=int((extent[3]-extent[2])*ppm)
    ren=vtk.vtkRenderer(); ren.SetBackground(1,1,1)
    win=vtk.vtkRenderWindow(); win.SetOffScreenRendering(1); win.AddRenderer(ren); win.SetSize(W,H); win.SetMultiSamples(4)
    vtk.vtkMapper.SetResolveCoincidentTopologyToPolygonOffset()
    vtk.vtkMapper.SetResolveCoincidentTopologyPolygonOffsetParameters(1.5,4)
    for i,p in enumerate(polys):
        m=vtk.vtkPolyDataMapper(); m.SetInputData(p); m.ScalarVisibilityOff()
        a=vtk.vtkActor(); a.SetMapper(m); pr=a.GetProperty()
        if shaded:
            c=colors[i] if colors else (0.78,0.80,0.84)
            pr.SetColor(*c); pr.SetAmbient(0.35); pr.SetDiffuse(0.7); pr.SetSpecular(0.1)
            pr.SetInterpolationToFlat()
        else:
            pr.SetColor(1,1,1); pr.SetAmbient(1); pr.SetDiffuse(0); pr.SetLighting(False)
        ren.AddActor(a)
        if lines:
            fe=vtk.vtkFeatureEdges(); fe.SetInputData(p); fe.SetFeatureAngle(feat); fe.BoundaryEdgesOn(); fe.FeatureEdgesOn(); fe.ManifoldEdgesOff(); fe.NonManifoldEdgesOff(); fe.ColoringOff()
            em=vtk.vtkPolyDataMapper(); em.SetInputConnection(fe.GetOutputPort()); em.ScalarVisibilityOff()
            ea=vtk.vtkActor(); ea.SetMapper(em); ea.GetProperty().SetColor(0.05,0.05,0.08); ea.GetProperty().SetLineWidth(edge_w); ea.GetProperty().SetLighting(False)
            ren.AddActor(ea)
            sil=vtk.vtkPolyDataSilhouette(); sil.SetInputData(p); sil.SetCamera(ren.GetActiveCamera()); sil.SetEnableFeatureAngle(0); sil.BorderEdgesOn()
            sm=vtk.vtkPolyDataMapper(); sm.SetInputConnection(sil.GetOutputPort()); sm.ScalarVisibilityOff()
            sa=vtk.vtkActor(); sa.SetMapper(sm); sa.GetProperty().SetColor(0.05,0.05,0.08); sa.GetProperty().SetLineWidth(edge_w*1.3); sa.GetProperty().SetLighting(False)
            ren.AddActor(sa)
    cam=ren.GetActiveCamera(); cam.ParallelProjectionOn()
    ch=(extent[0]+extent[1])/2; cv=(extent[2]+extent[3])/2
    d=-np.array(frm,float); d/=np.linalg.norm(d)
    depthc=(allp@d).mean()
    fp=ch*r+cv*u+depthc*d
    cam.SetFocalPoint(*fp); cam.SetPosition(*(fp-d*3000)); cam.SetViewUp(*u)
    cam.SetParallelScale(H/ppm/2); cam.SetClippingRange(1,8000)
    if shaded:
        ren.RemoveAllLights(); L=vtk.vtkLight(); L.SetLightTypeToCameraLight(); L.SetPosition(0.4,0.6,1); L.SetIntensity(1.0); ren.AddLight(L)
    win.Render()
    w2i=vtk.vtkWindowToImageFilter(); w2i.SetInput(win); w2i.ReadFrontBufferOff(); w2i.Update()
    img=w2i.GetOutput(); dims=img.GetDimensions()
    arr=ns.vtk_to_numpy(img.GetPointData().GetScalars()).reshape(dims[1],dims[0],-1)[::-1,:,:3].copy()
    win.Finalize()
    return arr, extent, (r,u)
