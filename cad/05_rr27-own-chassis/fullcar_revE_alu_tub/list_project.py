import adsk.core, adsk.fusion, json
app = adsk.core.Application.get()
out = {}
for p in app.data.activeHub.dataProjects:
    if p.name != 'roboraccer': continue
    def walk(f, pre):
        for i in range(f.dataFiles.count):
            d = f.dataFiles.item(i); out[pre + d.name] = [d.fileExtension, d.versionNumber, d.id]
        for i in range(f.dataFolders.count):
            s = f.dataFolders.item(i); walk(s, pre + s.name + '/')
    walk(p.rootFolder, '')
open(r'C:/Users/Dhairya_Sd/Downloads/RR27_FullCar_revD/project_list.json', 'w').write(json.dumps(out, indent=1))
print('listed', len(out))
