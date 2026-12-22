# RR27 aluminium copy of Slash 4x4 tub 6822 - v1. Run in Fusion: Text Commands (Python) -> exec(open(r"C:/Users/Dhairya_Sd/Downloads/RR27_AluTub_v1/RR27_AluTub_v1_fusion.py").read())
import adsk.core, adsk.fusion, math
D = {"thickness": 4.0, "outline": [[3.969, -50.315], [2.626, -49.331], [1.515, -48.09], [0.686, -46.646], [0.173, -45.061], [0.0, -43.405], [0.0, 43.405], [0.173, 45.061], [0.686, 46.646], [1.515, 48.09], [2.626, 49.331], [3.969, 50.315], [70.132, 88.91], [71.404, 89.509], [72.762, 89.876], [74.163, 90.0], [294.686, 90.0], [296.247, 89.846], [297.748, 89.391], [299.131, 88.652], [300.343, 87.657], [307.657, 80.343], [308.652, 79.131], [309.391, 77.748], [309.846, 76.247], [310.0, 74.686], [310.0, -74.686], [309.846, -76.247], [309.391, -77.748], [308.652, -79.131], [307.657, -80.343], [300.343, -87.657], [299.131, -88.652], [297.748, -89.391], [296.247, -89.846], [294.686, -90.0], [74.163, -90.0], [72.762, -89.876], [71.404, -89.509], [70.132, -88.91]], "holes": [{"x": 10, "y": 28, "d": 3.5, "what": "front bulkhead / diff housing 6881 (countersink, from bottom)"}, {"x": 10, "y": -28, "d": 3.5, "what": "front bulkhead / diff housing 6881 (countersink, from bottom)"}, {"x": 30, "y": 38, "d": 3.5, "what": "front bulkhead / diff housing 6881 (countersink, from bottom)"}, {"x": 30, "y": -38, "d": 3.5, "what": "front bulkhead / diff housing 6881 (countersink, from bottom)"}, {"x": 300, "y": 28, "d": 3.5, "what": "rear bulkhead / diff housing 6880 (countersink, from bottom)"}, {"x": 300, "y": -28, "d": 3.5, "what": "rear bulkhead / diff housing 6880 (countersink, from bottom)"}, {"x": 280, "y": 38, "d": 3.5, "what": "rear bulkhead / diff housing 6880 (countersink, from bottom)"}, {"x": 280, "y": -38, "d": 3.5, "what": "rear bulkhead / diff housing 6880 (countersink, from bottom)"}, {"x": 95, "y": 82, "d": 3.2, "what": "nerf bar 5823 (2575 3x6 BCS)"}, {"x": 95, "y": -82, "d": 3.2, "what": "nerf bar 5823 (2575 3x6 BCS)"}, {"x": 265, "y": 82, "d": 3.2, "what": "nerf bar 5823 (2575 3x6 BCS)"}, {"x": 265, "y": -82, "d": 3.2, "what": "nerf bar 5823 (2575 3x6 BCS)"}, {"x": 80, "y": -60, "d": 3.2, "what": "battery hold-down 5827 post"}, {"x": 272, "y": -60, "d": 3.2, "what": "battery hold-down 5827 post"}, {"x": 150, "y": 52, "d": 3.2, "what": "ESC 3355R (2579 3x15 BCS)"}, {"x": 196, "y": 52, "d": 3.2, "what": "ESC 3355R (2579 3x15 BCS)"}, {"x": 40, "y": -55, "d": 3.2, "what": "receiver box 3924 (2577 3x10 BCS)"}, {"x": 40, "y": -75, "d": 3.2, "what": "receiver box 3924 (2577 3x10 BCS)"}, {"x": 62, "y": -75, "d": 3.2, "what": "receiver box 3924 (2577 3x10 BCS)"}, {"x": 60, "y": 40, "d": 3.2, "what": "servo 2075 mount bracket"}, {"x": 60, "y": 62, "d": 3.2, "what": "servo 2075 mount bracket"}, {"x": 108, "y": 40, "d": 3.2, "what": "servo 2075 mount bracket"}, {"x": 108, "y": 62, "d": 3.2, "what": "servo 2075 mount bracket"}, {"x": 70, "y": 6, "d": 3.2, "what": "centre driveshaft cover 6841 (2575 3x6 BCS)"}, {"x": 246, "y": 6, "d": 3.2, "what": "centre driveshaft cover 6841 (2575 3x6 BCS)"}], "slots": [{"x0": 95, "x1": 250, "y": -60, "w": 10, "what": "battery strap / lightening slot under battery"}, {"x0": 110, "x1": 220, "y": 0, "w": 14, "what": "centre driveshaft clearance"}], "cuts": [{"x": 245, "y": 52, "d": 44, "what": "spur gear / motor clearance (rear left)"}]}
app = adsk.core.Application.get()
doc = app.documents.add(adsk.core.DocumentTypes.FusionDesignDocumentType)
des = adsk.fusion.Design.cast(app.activeProduct)
des.designType = adsk.fusion.DesignTypes.ParametricDesignType
root = des.rootComponent
occ = root.occurrences.addNewComponent(adsk.core.Matrix3D.create())
comp = occ.component; comp.name = 'RR27 aluminium tub (Slash 4x4 6822 copy) v1'
sk = comp.sketches.add(comp.xYConstructionPlane); sk.name = 'Plate outline + holes (plan, X rearward from front tip, Y left)'
P = lambda x, y: adsk.core.Point3D.create(x / 10.0, y / 10.0, 0)
L = sk.sketchCurves.sketchLines
pts = D['outline']
for i in range(len(pts)):
    a = pts[i]; b = pts[(i + 1) % len(pts)]
    L.addByTwoPoints(P(*a), P(*b))
C = sk.sketchCurves.sketchCircles
for h in D['holes']: C.addByCenterRadius(P(h['x'], h['y']), h['d'] / 20.0)
for c in D['cuts']: C.addByCenterRadius(P(c['x'], c['y']), c['d'] / 20.0)
for s in D['slots']:
    r = s['w'] / 2.0; y = s['y']
    L.addByTwoPoints(P(s['x0'], y - r), P(s['x1'], y - r)); L.addByTwoPoints(P(s['x0'], y + r), P(s['x1'], y + r))
    A = sk.sketchCurves.sketchArcs
    A.addByCenterStartSweep(P(s['x1'], y), P(s['x1'], y - r), math.pi)
    A.addByCenterStartSweep(P(s['x0'], y), P(s['x0'], y + r), math.pi)
prof = max((sk.profiles.item(i) for i in range(sk.profiles.count)), key=lambda p: p.areaProperties().area)
ext = comp.features.extrudeFeatures.addSimple(prof, adsk.core.ValueInput.createByReal(D['thickness'] / 10.0), adsk.fusion.FeatureOperations.NewBodyFeatureOperation)
ext.bodies.item(0).name = 'Plate 6061-T6 %g mm' % D['thickness']
app.activeViewport.fit()
print('RR27 tub v1 built: holes', len(D['holes']), 'profiles', sk.profiles.count)
