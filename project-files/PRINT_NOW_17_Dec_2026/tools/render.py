import sys,vtk
def render(stl,png,views=((1,-1,1.2),(1,1,-1.2)),size=(700,500)):
    imgs=[]
    for i,v in enumerate(views):
        r=vtk.vtkSTLReader(); r.SetFileName(stl); r.Update()
        mp=vtk.vtkPolyDataMapper(); mp.SetInputConnection(r.GetOutputPort())
        a=vtk.vtkActor(); a.SetMapper(mp); a.GetProperty().SetColor(0.95,0.55,0.15)
        ren=vtk.vtkRenderer(); ren.AddActor(a); ren.SetBackground(1,1,1)
        w=vtk.vtkRenderWindow(); w.SetOffScreenRendering(1); w.AddRenderer(ren); w.SetSize(*size)
        c=ren.GetActiveCamera(); c.SetPosition(*[x*300 for x in v]); c.SetFocalPoint(0,0,0); c.SetViewUp(0,0,1); ren.ResetCamera()
        w.Render(); f=vtk.vtkWindowToImageFilter(); f.SetInput(w); f.Update()
        p=vtk.vtkPNGWriter(); p.SetFileName(png.replace('.png',f'_{i}.png')); p.SetInputConnection(f.GetOutputPort()); p.Write()
if __name__=='__main__':
    render(sys.argv[1],sys.argv[2])
