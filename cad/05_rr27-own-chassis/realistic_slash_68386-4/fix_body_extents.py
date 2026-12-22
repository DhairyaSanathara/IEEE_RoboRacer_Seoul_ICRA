# Fix: body-shell extrudes used full-length extents (side 15 cm total, front 30 cm total) -> make them +/-15 (width) and +/-30 (length).
import adsk.core, adsk.fusion, traceback
app = adsk.core.Application.get()
OUT = r'C:/Users/Dhairya_Sd/Downloads/RR27_FullCar_revD/'
log = []
try:
    d = [app.documents.item(i) for i in range(app.documents.count) if app.documents.item(i).name.startswith('RR27 Slash 68386-4 - realistic stock look')][0]
    d.activate(); adsk.doEvents()
    des = adsk.fusion.Design.cast(app.activeProduct); root = des.rootComponent
    comp = [root.occurrences.item(i).component for i in range(root.occurrences.count) if root.occurrences.item(i).component.name.startswith('Slash 68386-4 realistic')][0]
    ex = comp.features.extrudeFeatures
    log.append('extrudes %d' % ex.count)
    for i, dist in ((0, 15.0), (1, 30.0)):
        f = ex.item(i); f.timelineObject.rollTo(True)
        f.setSymmetricExtent(adsk.core.ValueInput.createByReal(dist), False, adsk.core.ValueInput.createByReal(0))
    des.timeline.moveToEnd()
    for i in range(des.timeline.count):
        t = des.timeline.item(i)
        if t.healthState != adsk.fusion.FeatureHealthStates.HealthyFeatureHealthState: log.append('unhealthy %s %s' % (t.name, t.errorOrWarningMessage))
    b = [comp.bRepBodies.item(i) for i in range(comp.bRepBodies.count) if comp.bRepBodies.item(i).name.startswith('Body shell')]
    for x in b:
        bb = x.boundingBox; log.append('body %s %.2f %.2f %.2f %.2f %.2f %.2f' % (x.name, bb.minPoint.x, bb.minPoint.y, bb.minPoint.z, bb.maxPoint.x, bb.maxPoint.y, bb.maxPoint.z))
    d.save('v3: body width/length extents fixed')
    log.append('saved')
except:
    log.append(traceback.format_exc())
    try: des.timeline.moveToEnd()
    except: pass
open(OUT + 'fix_log.txt', 'w').write('\n'.join(log))
exec(open(OUT + 'snap_check.py').read())
