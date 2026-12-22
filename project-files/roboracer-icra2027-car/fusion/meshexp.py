import adsk.core, adsk.fusion, ctypes as C
app=adsk.core.Application.get(); des=adsk.fusion.Design.cast(app.activeProduct); root=des.rootComponent
kitocc=[o for o in root.occurrences if o.component.name.startswith('RoboRacer race kit')][0]
out=[]
def walk(o):
    for c in o.childOccurrences: walk(c)
    n=o.component.name
    if o.childOccurrences.count==0:
        pr = n[0] in 'MF'
        for i in range(o.bRepBodies.count):
            b=o.bRepBodies.item(i)
            mc=b.meshManager.createMeshCalculator(); mc.setQuality(adsk.fusion.TriangleMeshQualityOptions.HighQualityTriangleMesh if pr else adsk.fusion.TriangleMeshQualityOptions.NormalQualityTriangleMesh)
            m=mc.calculate(); co=m.nodeCoordinatesAsDouble; ix=m.nodeIndices
            out.append('#'+n)
            out.append(' '.join('%.3f'%(v*10) for v in co))
            out.append(' '.join(str(v) for v in ix))
walk(kitocc)
txt='\n'.join(out)
u=C.windll.user32; k=C.windll.kernel32
k.GlobalAlloc.restype=C.c_void_p; k.GlobalAlloc.argtypes=[C.c_uint,C.c_size_t]
k.GlobalLock.restype=C.c_void_p; k.GlobalLock.argtypes=[C.c_void_p]; k.GlobalUnlock.argtypes=[C.c_void_p]
u.SetClipboardData.argtypes=[C.c_uint,C.c_void_p]; u.SetClipboardData.restype=C.c_void_p
d=txt.encode('utf-16-le')+b'\x00\x00'; h=k.GlobalAlloc(0x0042,len(d)); q=k.GlobalLock(h); C.memmove(q,d,len(d)); k.GlobalUnlock(h)
u.OpenClipboard(0); u.EmptyClipboard(); u.SetClipboardData(13,h); u.CloseClipboard()
print('mesh export chars', len(txt), 'parts', len(out)//3)
