# Probe: list roboraccer files, insert Slash detailed + rev C into a scratch design, dump trees + bboxes (cm)
import adsk.core, adsk.fusion, json, traceback
app = adsk.core.Application.get()
OUT = r'C:/Users/Dhairya_Sd/Downloads/RR27_FullCar_revD/'
res = {'files': {}, 'trees': {}}
try:
    proj = [p for p in app.data.activeHub.dataProjects if p.name == 'roboraccer'][0]
    files = {}
    for i in range(proj.rootFolder.dataFiles.count):
        d = proj.rootFolder.dataFiles.item(i); files[d.name] = d
        res['files'][d.name] = [d.fileExtension, d.versionNumber]
    doc = app.documents.add(adsk.core.DocumentTypes.FusionDesignDocumentType)
    des = adsk.fusion.Design.cast(app.activeProduct); root = des.rootComponent
    want = [n for n in files if n.startswith('RR27 Traxxas Slash 4x4 VXL detailed') or n.startswith('RR27 final car rev C')]
    for n in want:
        try:
            occ = root.occurrences.addByInsert(files[n], adsk.core.Matrix3D.create(), True)
            def dump(o, depth):
                bb = o.boundingBox
                r = {'name': o.name, 'bb': [round(v, 2) for v in (bb.minPoint.x, bb.minPoint.y, bb.minPoint.z, bb.maxPoint.x, bb.maxPoint.y, bb.maxPoint.z)], 'n': o.childOccurrences.count}
                if depth < 3: r['kids'] = [dump(o.childOccurrences.item(k), depth + 1) for k in range(o.childOccurrences.count)]
                return r
            res['trees'][n] = dump(occ, 0)
        except:
            res['trees'][n] = traceback.format_exc()
except:
    res['err'] = traceback.format_exc()
open(OUT + 'probe.json', 'w').write(json.dumps(res, indent=1))
print('probe done', list(res['trees'].keys()))
