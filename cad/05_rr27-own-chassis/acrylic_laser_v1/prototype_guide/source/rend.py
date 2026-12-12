import numpy as np, vtk
from vtk.util.numpy_support import numpy_to_vtk, numpy_to_vtkIdTypeArray
from PIL import Image, ImageDraw, ImageFont
FONT = '/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf'
_cache = {}
def polydata(m):
    k = id(m)
    if k in _cache: return _cache[k]
    pd = vtk.vtkPolyData(); P = vtk.vtkPoints(); P.SetData(numpy_to_vtk(m['V'], deep=True)); pd.SetPoints(P)
    F = m['F']; ca = vtk.vtkCellArray(); ca.ImportLegacyFormat(numpy_to_vtkIdTypeArray(np.hstack([np.full((len(F), 1), 3), F]).ravel(), deep=True)); pd.SetPolys(ca)
    n = vtk.vtkPolyDataNormals(); n.SetInputData(pd); n.SetFeatureAngle(35); n.SplittingOn(); n.Update()
    _cache[k] = n.GetOutput(); return _cache[k]
def render(items, cam, out, labels=(), size=(1800, 1200), title=None, edges=True):
    """items: list of (mesh, offset(3), color, opacity). cam: (pos, focal, viewangle or 'par', parscale)."""
    ren = vtk.vtkRenderer(); ren.SetBackground(1, 1, 1); ren.SetBackground2(0.88, 0.91, 0.95); ren.GradientBackgroundOn()
    ren.SetUseDepthPeeling(1); ren.SetMaximumNumberOfPeels(8); ren.SetOcclusionRatio(0.05)
    for m, off, col, op in items:
        pd = polydata(m)
        mp = vtk.vtkPolyDataMapper(); mp.SetInputData(pd)
        a = vtk.vtkActor(); a.SetMapper(mp); a.SetPosition(*off); p = a.GetProperty(); p.SetColor(*col); p.SetOpacity(op)
        p.SetSpecular(0.3); p.SetSpecularPower(25); p.SetAmbient(0.2); p.SetDiffuse(0.85)
        ren.AddActor(a)
        if edges and m.get('kind') == 'acrylic' and op > 0.3:
            fe = vtk.vtkFeatureEdges(); fe.SetInputData(pd); fe.BoundaryEdgesOn(); fe.FeatureEdgesOn(); fe.SetFeatureAngle(60); fe.ManifoldEdgesOff(); fe.NonManifoldEdgesOff()
            em = vtk.vtkPolyDataMapper(); em.SetInputConnection(fe.GetOutputPort()); em.ScalarVisibilityOff()
            ea = vtk.vtkActor(); ea.SetMapper(em); ea.SetPosition(*off); ea.GetProperty().SetColor(0.05, 0.3, 0.55); ea.GetProperty().SetLineWidth(2); ea.GetProperty().SetOpacity(min(1, op + 0.2))
            ren.AddActor(ea)
    win = vtk.vtkRenderWindow(); win.SetOffScreenRendering(1); win.SetAlphaBitPlanes(1); win.SetMultiSamples(0); win.AddRenderer(ren); win.SetSize(*size)
    l1 = vtk.vtkLight(); l1.SetLightTypeToCameraLight(); l1.SetPosition(0.3, 0.6, 1); l1.SetIntensity(0.9); ren.AddLight(l1)
    l2 = vtk.vtkLight(); l2.SetLightTypeToSceneLight(); l2.SetPosition(-300, -400, 900); l2.SetFocalPoint(0, 0, 0); l2.SetIntensity(0.35); ren.AddLight(l2)
    c = ren.GetActiveCamera(); pos, foc, va = cam[:3]
    c.SetPosition(*pos); c.SetFocalPoint(*foc); c.SetViewUp(*(cam[4] if len(cam) > 4 else (0, 0, 1)))
    if va == 'par': c.SetParallelProjection(1); c.SetParallelScale(cam[3])
    else: c.SetViewAngle(va)
    ren.ResetCameraClippingRange(); win.Render()
    w2i = vtk.vtkWindowToImageFilter(); w2i.SetInput(win); w2i.ReadFrontBufferOff(); w2i.Update()
    from vtk.util.numpy_support import vtk_to_numpy
    im = w2i.GetOutput(); W, H, _ = im.GetDimensions()
    arr = vtk_to_numpy(im.GetPointData().GetScalars()).reshape(H, W, -1)[::-1, :, :3]
    img = Image.fromarray(np.ascontiguousarray(arr)); d = ImageDraw.Draw(img)
    def proj(p):
        ren.SetWorldPoint(p[0], p[1], p[2], 1); ren.WorldToDisplay(); x, y, _ = ren.GetDisplayPoint(); return x, H - y
    f = ImageFont.truetype(FONT, 30)
    for lab in labels:
        txt, p, (dx, dy) = lab[:3]; col = lab[3] if len(lab) > 3 else (20, 30, 60)
        x, y = proj(p); tx, ty = x + dx, y + dy
        d.line([(x, y), (tx, ty)], fill=col, width=3); d.ellipse([x-6, y-6, x+6, y+6], fill=col)
        bb = d.multiline_textbbox((0, 0), txt, font=f, spacing=4); w, h = bb[2]-bb[0], bb[3]-bb[1]
        bx = tx - (w + 20 if dx < 0 else 0); by = ty - h/2 - 8
        d.rounded_rectangle([bx, by, bx + w + 20, by + h + 16], 8, fill=(255, 255, 255), outline=col, width=3)
        d.multiline_text((bx + 10, by + 6), txt, font=f, fill=col, spacing=4)
    if title:
        ft = ImageFont.truetype(FONT, 40); d.text((40, 30), title, font=ft, fill=(20, 30, 60))
    img.save(out); return out
