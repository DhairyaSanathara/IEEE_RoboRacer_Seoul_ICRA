# RR27 aluminium tub v3 - flat drop-in plate replacing Traxxas Slash 4x4 tub 6822 (Fusion master).
# Run: Text Commands (Py) -> exec(open(r"C:/Users/Dhairya_Sd/Downloads/RR27_AluTub_v3/RR27_AluTub_v3_fusion.py").read())
import adsk.core, adsk.fusion, math, os
D = {"standoffs": [{"x": 60, "y": 40, "d": 8, "h": 12, "what": "servo mount post"}, {"x": 60, "y": 62, "d": 8, "h": 12, "what": "servo mount post"}, {"x": 108, "y": 40, "d": 8, "h": 12, "what": "servo mount post"}, {"x": 108, "y": 62, "d": 8, "h": 12, "what": "servo mount post"}, {"x": 80, "y": -60, "d": 8, "h": 20, "what": "battery hold-down 5827 post"}, {"x": 272, "y": -60, "d": 8, "h": 20, "what": "battery hold-down 5827 post"}, {"x": 40, "y": -22, "d": 7, "h": 6, "what": "receiver box 3924 post"}, {"x": 40, "y": -50, "d": 7, "h": 6, "what": "receiver box 3924 post"}, {"x": 60, "y": -50, "d": 7, "h": 6, "what": "receiver box 3924 post"}, {"x": 150, "y": 52, "d": 7, "h": 4, "what": "ESC pad"}, {"x": 196, "y": 52, "d": 7, "h": 4, "what": "ESC pad"}], "thickness": 4.0, "outline": [[4.322, -48.237], [3.096, -47.454], [2.032, -46.46], [1.165, -45.291], [0.525, -43.984], [0.132, -42.582], [0.0, -41.133], [0.0, 41.133], [0.132, 42.582], [0.525, 43.984], [1.165, 45.291], [2.032, 46.46], [3.096, 47.454], [4.322, 48.237], [83.27, 89.105], [85.055, 89.773], [86.948, 90.0], [284.29, 90.0], [286.013, 89.812], [287.656, 89.257], [289.14, 88.362], [290.397, 87.168], [308.107, 66.237], [308.916, 65.091], [309.512, 63.821], [309.877, 62.467], [310.0, 61.07], [310.0, -61.07], [309.877, -62.467], [309.512, -63.821], [308.916, -65.091], [308.107, -66.237], [290.397, -87.168], [289.14, -88.362], [287.656, -89.257], [286.013, -89.812], [284.29, -90.0], [86.948, -90.0], [85.055, -89.773], [83.27, -89.105]], "holes": [{"x": 10, "y": 28, "d": 3.5, "what": "front bulkhead / diff housing 6881 (countersink, from bottom)"}, {"x": 10, "y": -28, "d": 3.5, "what": "front bulkhead / diff housing 6881 (countersink, from bottom)"}, {"x": 30, "y": 38, "d": 3.5, "what": "front bulkhead / diff housing 6881 (countersink, from bottom)"}, {"x": 30, "y": -38, "d": 3.5, "what": "front bulkhead / diff housing 6881 (countersink, from bottom)"}, {"x": 300, "y": 28, "d": 3.5, "what": "rear bulkhead / diff housing 6880 (countersink, from bottom)"}, {"x": 300, "y": -28, "d": 3.5, "what": "rear bulkhead / diff housing 6880 (countersink, from bottom)"}, {"x": 280, "y": 38, "d": 3.5, "what": "rear bulkhead / diff housing 6880 (countersink, from bottom)"}, {"x": 280, "y": -38, "d": 3.5, "what": "rear bulkhead / diff housing 6880 (countersink, from bottom)"}, {"x": 110, "y": 82, "d": 3.2, "what": "nerf bar 5823 (2575 3x6 BCS)"}, {"x": 110, "y": -82, "d": 3.2, "what": "nerf bar 5823 (2575 3x6 BCS)"}, {"x": 255, "y": 82, "d": 3.2, "what": "nerf bar 5823 (2575 3x6 BCS)"}, {"x": 255, "y": -82, "d": 3.2, "what": "nerf bar 5823 (2575 3x6 BCS)"}, {"x": 80, "y": -60, "d": 3.2, "what": "battery hold-down 5827 post"}, {"x": 272, "y": -60, "d": 3.2, "what": "battery hold-down 5827 post"}, {"x": 150, "y": 52, "d": 3.2, "what": "ESC 3355R (2579 3x15 BCS)"}, {"x": 196, "y": 52, "d": 3.2, "what": "ESC 3355R (2579 3x15 BCS)"}, {"x": 40, "y": -22, "d": 3.2, "what": "receiver box 3924 (2577 3x10 BCS)"}, {"x": 40, "y": -50, "d": 3.2, "what": "receiver box 3924 (2577 3x10 BCS)"}, {"x": 60, "y": -50, "d": 3.2, "what": "receiver box 3924 (2577 3x10 BCS)"}, {"x": 60, "y": 40, "d": 3.2, "what": "servo 2075 mount bracket"}, {"x": 60, "y": 62, "d": 3.2, "what": "servo 2075 mount bracket"}, {"x": 108, "y": 40, "d": 3.2, "what": "servo 2075 mount bracket"}, {"x": 108, "y": 62, "d": 3.2, "what": "servo 2075 mount bracket"}, {"x": 70, "y": 6, "d": 3.2, "what": "centre driveshaft cover 6841 (2575 3x6 BCS)"}, {"x": 246, "y": 6, "d": 3.2, "what": "centre driveshaft cover 6841 (2575 3x6 BCS)"}, {"x": 228, "y": 30, "d": 3.2, "what": "motor mount / slipper (centre transmission) - VERIFY pattern"}, {"x": 262, "y": 30, "d": 3.2, "what": "motor mount / slipper (centre transmission) - VERIFY pattern"}, {"x": 228, "y": 74, "d": 3.2, "what": "motor mount / slipper (centre transmission) - VERIFY pattern"}, {"x": 262, "y": 74, "d": 3.2, "what": "motor mount / slipper (centre transmission) - VERIFY pattern"}], "slots": [{"x0": 95, "x1": 250, "y": -60, "w": 10, "what": "battery strap / lightening slot under battery"}, {"x0": 110, "x1": 220, "y": 0, "w": 14, "what": "centre driveshaft clearance"}], "cuts": [{"x": 245, "y": 52, "d": 44, "what": "spur gear / motor clearance (rear left)"}]}
OUT = r"C:/Users/Dhairya_Sd/Downloads/RR27_AluTub_v3"
NAME = "RR27 aluminium tub v3 - flat drop-in plate for Slash 4x4 (6822)"
app = adsk.core.Application.get()
doc = app.documents.add(adsk.core.DocumentTypes.FusionDesignDocumentType)
des = adsk.fusion.Design.cast(app.activeProduct)
des.designType = adsk.fusion.DesignTypes.ParametricDesignType
root = des.rootComponent
VI = adsk.core.ValueInput
P = lambda x, y: adsk.core.Point3D.create(x / 10.0, y / 10.0, 0)
NEW = adsk.fusion.FeatureOperations.NewBodyFeatureOperation
# 1) plate
pc = root.occurrences.addNewComponent(adsk.core.Matrix3D.create()).component
pc.name = "CP-T01 bottom plate 6061-T6 4 mm (replaces 6822 tub)"
sk = pc.sketches.add(pc.xYConstructionPlane); sk.name = "PLATE_DXF (X from front tip rearward, Y + = car left)"
L = sk.sketchCurves.sketchLines; C = sk.sketchCurves.sketchCircles; A = sk.sketchCurves.sketchArcs
pts = D["outline"]
for i in range(len(pts)):
    L.addByTwoPoints(P(*pts[i]), P(*pts[(i + 1) % len(pts)]))
for h in D["holes"]: C.addByCenterRadius(P(h["x"], h["y"]), h["d"] / 20.0)
for c in D["cuts"]: C.addByCenterRadius(P(c["x"], c["y"]), c["d"] / 20.0)
for s in D["slots"]:
    r = s["w"] / 2.0; y = s["y"]
    L.addByTwoPoints(P(s["x0"], y - r), P(s["x1"], y - r)); L.addByTwoPoints(P(s["x0"], y + r), P(s["x1"], y + r))
    A.addByCenterStartSweep(P(s["x1"], y), P(s["x1"], y - r), math.pi)
    A.addByCenterStartSweep(P(s["x0"], y), P(s["x0"], y + r), math.pi)
prof = max((sk.profiles.item(i) for i in range(sk.profiles.count)), key=lambda p: p.areaProperties().area)
e = pc.features.extrudeFeatures.addSimple(prof, VI.createByReal(D["thickness"] / 10.0), NEW)
e.bodies.item(0).name = "Plate 6061-T6 4 mm"
# 2) aluminium standoffs replacing moulded lugs
sc = root.occurrences.addNewComponent(adsk.core.Matrix3D.create()).component
sc.name = "CP-T02 aluminium standoffs (replace moulded lugs, heights VERIFY)"
pi = sc.constructionPlanes.createInput(); pi.setByOffset(sc.xYConstructionPlane, VI.createByReal(D["thickness"] / 10.0))
top = sc.constructionPlanes.add(pi); top.name = "plate top"
n = 0
for so in D["standoffs"]:
    s2 = sc.sketches.add(top)
    s2.sketchCurves.sketchCircles.addByCenterRadius(P(so["x"], so["y"]), so["d"] / 20.0)
    s2.sketchCurves.sketchCircles.addByCenterRadius(P(so["x"], so["y"]), 0.125)
    pr = max((s2.profiles.item(i) for i in range(s2.profiles.count)), key=lambda p: p.areaProperties().area)
    b = sc.features.extrudeFeatures.addSimple(pr, VI.createByReal(so["h"] / 10.0), NEW).bodies.item(0)
    n += 1; b.name = "%s %d (d%g x %g mm, M3 tap)" % (so["what"], n, so["d"], so["h"])
des.activateRootComponent()
os.makedirs(OUT, exist_ok=True)
sk.saveAsDXF(OUT + "/RR27_AluTub_v3_FROM_FUSION.dxf")
v = app.activeViewport; cam = v.camera
cam.viewOrientation = adsk.core.ViewOrientations.TopViewOrientation; cam.isFitView = True; v.camera = cam; v.refresh()
v.saveAsImageFile(OUT + "/RR27_AluTub_v3_fusion_top.png", 1600, 1000)
cam = v.camera; cam.viewOrientation = adsk.core.ViewOrientations.IsoTopRightViewOrientation; cam.isFitView = True; v.camera = cam; v.refresh()
v.saveAsImageFile(OUT + "/RR27_AluTub_v3_fusion_iso.png", 1600, 1000)
p = [x for x in app.data.activeHub.dataProjects if x.name == "roboraccer"]
if p:
    app.activeDocument.saveAs(NAME, p[0].rootFolder, "Flat 6061 plate copying 6822 footprint + Traxxas hole pattern, standoffs for moulded lugs", "")
    print("RR27 v3 built + saved to roboraccer: holes", len(D["holes"]), "standoffs", n)
else:
    print("built, project roboraccer not found")
