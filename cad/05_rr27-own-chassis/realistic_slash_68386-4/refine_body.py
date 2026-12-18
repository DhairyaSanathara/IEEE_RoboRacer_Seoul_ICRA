# Refine the realistic Slash 68386-4 look: open bed + side windows cut into the body shell (from the Traxxas side spec photo),
# then orthographic renders with body on and body off. Runs on the open designs saved by realistic_slash.py.
import adsk.core, adsk.fusion, traceback
app = adsk.core.Application.get()
OUT = r'C:/Users/Dhairya_Sd/Downloads/RR27_FullCar_revD/'
log = []
def L(*a): log.append(' '.join(str(x) for x in a))
P3 = adsk.core.Point3D.create; V3 = adsk.core.Vector3D.create
try: TB = adsk.fusion.TemporaryBRepManager.get()
except: TB = adsk.fusion.TemporaryBRepManager.get()
sx, sz, x0, g = 0.070, 0.0605, 755, 497
def X(px): return -(px - x0) * sx
def Z(py): return (g - py) * sz
def boxtb(x1, x2, y1, y2, z1, z2):
    c = P3((x1 + x2) / 2, (y1 + y2) / 2, (z1 + z2) / 2)
    return TB.createBox(adsk.core.OrientedBoundingBox3D.create(c, V3(1, 0, 0), V3(0, 1, 0), abs(x2 - x1), abs(y2 - y1), abs(z2 - z1)))

def snap(nm, des):
    v = app.activeViewport
    for tag, ori in (('iso', adsk.core.ViewOrientations.IsoTopRightViewOrientation), ('side', adsk.core.ViewOrientations.FrontViewOrientation),
                     ('front', adsk.core.ViewOrientations.RightViewOrientation), ('top', adsk.core.ViewOrientations.TopViewOrientation)):
        cam = v.camera; cam.viewOrientation = ori
        cam.cameraType = adsk.core.CameraTypes.PerspectiveCameraType if tag == 'iso' else adsk.core.CameraTypes.OrthographicCameraType
        v.camera = cam; v.refresh(); adsk.doEvents(); v.fit(); v.refresh(); adsk.doEvents()
        v.saveAsImageFile(OUT + nm + '_' + tag + '.png', 1800, 1100)

def find_doc(name):
    for i in range(app.documents.count):
        d = app.documents.item(i)
        if d.name.startswith(name): return d
    return None

try:
    d = find_doc('RR27 Slash 68386-4 - realistic stock look')
    L('doc', d.name if d else None)
    d.activate(); adsk.doEvents()
    des = adsk.fusion.Design.cast(app.activeProduct); root = des.rootComponent
    comp = [root.occurrences.item(i).component for i in range(root.occurrences.count) if root.occurrences.item(i).component.name.startswith('Slash 68386-4 realistic')][0]
    body = [comp.bRepBodies.item(i) for i in range(comp.bRepBodies.count) if comp.bRepBodies.item(i).name.startswith('Body shell')][0]
    bf = comp.features.baseFeatures.add(); bf.startEdit()
    cutters = [boxtb(X(915), X(1110), -11.8, 11.8, Z(265), Z(120)),          # open bed behind the cab
               boxtb(X(722), X(850), -20, 20, Z(285), Z(205)),           # side windows (cab)
               boxtb(X(860), X(905), -20, 20, Z(285), Z(210))]           # rear quarter window
    tools = adsk.core.ObjectCollection.create()
    for k, c in enumerate(cutters):
        b = comp.bRepBodies.add(c, bf); b.name = 'cutter %d' % k; tools.add(b)
    bf.finishEdit()
    tools2 = adsk.core.ObjectCollection.create()
    for i in range(comp.bRepBodies.count):
        if comp.bRepBodies.item(i).name.startswith('cutter'): tools2.add(comp.bRepBodies.item(i))
    body = [comp.bRepBodies.item(i) for i in range(comp.bRepBodies.count) if comp.bRepBodies.item(i).name.startswith('Body shell')][0]
    ci = comp.features.combineFeatures.createInput(body, tools2); ci.operation = adsk.fusion.FeatureOperations.CutFeatureOperation; ci.isKeepToolBodies = False
    comp.features.combineFeatures.add(ci); L('cuts done')
    des.activateRootComponent()
    snap('RR27_slash_realistic_stock', des)
    body = [comp.bRepBodies.item(i) for i in range(comp.bRepBodies.count) if comp.bRepBodies.item(i).name.startswith('Body shell')][0]
    body.isLightBulbOn = False
    snap('RR27_slash_realistic_bodyoff', des)
    body.isLightBulbOn = True
    d.save('v2: open bed and cab windows cut in body; body on/off renders'); L('saved stock v2')
    d2 = find_doc('RR27 full car rev F')
    if d2:
        d2.activate(); adsk.doEvents(); snap('RR27_fullcar_revF', adsk.fusion.Design.cast(app.activeProduct)); L('rev F renders')
except:
    L(traceback.format_exc())
open(OUT + 'refine_log.txt', 'w').write('\n'.join(log))
