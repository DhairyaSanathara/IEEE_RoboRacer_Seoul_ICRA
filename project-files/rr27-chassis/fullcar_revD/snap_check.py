# Orthographic renders with explicit cameras + bounding-box dump, for the open realistic Slash / rev F designs.
import adsk.core, adsk.fusion, traceback
app = adsk.core.Application.get()
OUT = r'C:/Users/Dhairya_Sd/Downloads/RR27_FullCar_revD/'
log = []
def L(*a): log.append(' '.join(str(x) for x in a))
P3 = adsk.core.Point3D.create; V3 = adsk.core.Vector3D.create
def bb(b): return [round(v, 2) for v in (b.minPoint.x, b.minPoint.y, b.minPoint.z, b.maxPoint.x, b.maxPoint.y, b.maxPoint.z)]
VIEWS = {'iso': ((140, -110, 95), (0, 0, 1), False), 'side': ((0, -300, 9), (0, 0, 1), True),
         'front': ((300, 0, 9), (0, 0, 1), True), 'top': ((0, 0, 300), (1, 0, 0), True), 'rear34': ((-140, 110, 80), (0, 0, 1), False)}
def snap(nm):
    v = app.activeViewport
    for tag, (eye, up, ortho) in VIEWS.items():
        cam = v.camera
        cam.cameraType = adsk.core.CameraTypes.OrthographicCameraType if ortho else adsk.core.CameraTypes.PerspectiveCameraType
        cam.target = P3(0, 0, 9); cam.eye = P3(*eye); cam.upVector = V3(*up); cam.isFitView = True
        v.camera = cam; adsk.doEvents(); v.refresh()
        v.saveAsImageFile(OUT + nm + '_' + tag + '.png', 1800, 1100)
def dump(root):
    for i in range(root.occurrences.count):
        o = root.occurrences.item(i); L(o.name, bb(o.boundingBox))
        for j in range(o.childOccurrences.count):
            c = o.childOccurrences.item(j); L('   ', c.name, c.isLightBulbOn, bb(c.boundingBox))
        for j in range(o.bRepBodies.count):
            b = o.bRepBodies.item(j); L('   body', b.name, bb(b.boundingBox))
try:
    for pre, nm in (('RR27 Slash 68386-4 - realistic stock look', 'RR27_slash_realistic_stock'), ('RR27 full car rev F', 'RR27_fullcar_revF')):
        d = [app.documents.item(i) for i in range(app.documents.count) if app.documents.item(i).name.startswith(pre)][0]
        d.activate(); adsk.doEvents()
        root = adsk.fusion.Design.cast(app.activeProduct).rootComponent
        L('==', d.name); dump(root); snap(nm)
        if 'stock' in nm:
            comp = [root.occurrences.item(i) for i in range(root.occurrences.count) if root.occurrences.item(i).component.name.startswith('Slash 68386-4 realistic')][0].component
            bd = [comp.bRepBodies.item(i) for i in range(comp.bRepBodies.count) if comp.bRepBodies.item(i).name.startswith('Body shell')][0]
            bd.isLightBulbOn = False; snap('RR27_slash_realistic_bodyoff'); bd.isLightBulbOn = True
except:
    L(traceback.format_exc())
open(OUT + 'snap_log.txt', 'w').write('\n'.join(log))
