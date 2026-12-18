import adsk.core as c
a = c.Application.get(); v = a.activeViewport; cam = v.camera
cam.viewOrientation = c.ViewOrientations.TopViewOrientation; cam.isFitView = True; v.camera = cam; v.refresh()
v.saveAsImageFile(r'C:/Users/Dhairya_Sd/Downloads/RR27_AluTub_v1/RR27_AluTub_v1_fusion_top.png', 1600, 1000)
p = [x for x in a.data.activeHub.dataProjects if x.name == 'roboraccer']
if p:
    a.activeDocument.saveAs('RR27 aluminium tub (Slash 4x4 6822 copy) v1', p[0].rootFolder, 'Traced from Traxxas 68386-4 chassis drawing, 310x180 mm, 6061-T6 4 mm', '')
    print('saved to roboraccer')
else:
    print('project roboraccer not found:', [x.name for x in a.data.activeHub.dataProjects])
