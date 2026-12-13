# RR27 full car rev E: Traxxas Slash 4x4 VXL 68386-4 on aluminium tub v3, real maker electronics, race kit.
# New Fusion project "RR27 Full Car (Slash 68386-4)". Run: exec(open(r'C:/Users/Dhairya_Sd/Downloads/RR27_FullCar_revD/build_revE.py').read())
import adsk.core, adsk.fusion, json, traceback
app = adsk.core.Application.get()
OUT = r'C:/Users/Dhairya_Sd/Downloads/RR27_FullCar_revD/'
log = []
def L(*a): log.append(' '.join(str(x) for x in a))
try:
    hub = app.data.activeHub
    src = [p for p in hub.dataProjects if p.name == 'roboraccer'][0]
    files = {src.rootFolder.dataFiles.item(i).name: src.rootFolder.dataFiles.item(i) for i in range(src.rootFolder.dataFiles.count)}
    PN = 'RR27 Full Car (Slash 68386-4)'
    proj = [p for p in hub.dataProjects if p.name == PN]
    proj = proj[0] if proj else hub.dataProjects.add(PN)
    L('project', proj.name)
    doc = app.documents.add(adsk.core.DocumentTypes.FusionDesignDocumentType)
    des = adsk.fusion.Design.cast(app.activeProduct); des.designType = adsk.fusion.DesignTypes.ParametricDesignType
    root = des.rootComponent
    M = adsk.core.Matrix3D.create()
    car = root.occurrences.addByInsert(files['RR27 final car rev D - real maker models'], M, False)
    L('inserted rev D', car.name)
    # remove our own plate chassis parts that the Traxxas tub copy replaces (stock Traxxas mounts are used instead)
    DROP = ['[CP01]', '[CP03]', '[CP05a]', '[CP05b]', '[CP06]', '[CP07a]', '[CP07b]']
    def walk(o, f):
        f(o)
        for i in range(o.childOccurrences.count): walk(o.childOccurrences.item(i), f)
    kill = []
    walk(car, lambda o: kill.append(o) if any(d in o.name for d in DROP) else None)
    for o in kill:
        L('removed', o.name)
        try: o.deleteMe()
        except Exception as e: L('  delete failed', e)
    # aluminium tub v3 in car frame: v3 X=0 front tip, X rearward -> rotate 180 deg about Z, front tip at x=+14.6 cm, floor bottom z=2.2 cm
    T = adsk.core.Matrix3D.create()
    T.setWithArray([-1, 0, 0, 14.6, 0, -1, 0, 0, 0, 0, 1, 2.2, 0, 0, 0, 1])
    tub = root.occurrences.addByInsert(files['RR27 aluminium tub v3 - flat drop-in plate for Slash 4x4 (6822)'], T, False)
    L('inserted tub v3', tub.name)
    des.activateRootComponent()
    bb = root.boundingBox
    L('bbox cm', [round(v, 2) for v in (bb.minPoint.x, bb.minPoint.y, bb.minPoint.z, bb.maxPoint.x, bb.maxPoint.y, bb.maxPoint.z)])
    try:
        pp = root.getPhysicalProperties(adsk.fusion.CalculationAccuracy.LowCalculationAccuracy)
        L('mass kg', round(pp.mass, 3), 'CG cm', [round(pp.centerOfMass.x, 2), round(pp.centerOfMass.y, 2), round(pp.centerOfMass.z, 2)])
    except Exception as e: L('mass failed', e)
    v = app.activeViewport
    for nm, ori in (('iso', adsk.core.ViewOrientations.IsoTopRightViewOrientation), ('top', adsk.core.ViewOrientations.TopViewOrientation), ('side', adsk.core.ViewOrientations.LeftViewOrientation), ('front', adsk.core.ViewOrientations.FrontViewOrientation)):
        cam = v.camera; cam.viewOrientation = ori; cam.isFitView = True; v.camera = cam; v.refresh(); adsk.doEvents()
        v.saveAsImageFile(OUT + 'RR27_fullcar_revE_' + nm + '.png', 1800, 1100)
    doc.saveAs('RR27 full car rev E - Slash 68386-4 on aluminium tub v3', proj.rootFolder, 'Stock Traxxas running gear on the aluminium copy of tub 6822 + real maker electronics + RR27 race kit', '')
    L('saved')
except:
    L(traceback.format_exc())
open(OUT + 'build_revE_log.txt', 'w').write('\n'.join(log))
print('rev E:', log[-1][:200])
