import adsk.core, adsk.fusion, ctypes as C
app=adsk.core.Application.get(); d=adsk.fusion.Design.cast(app.activeProduct); r=d.rootComponent
def car(p): return (p.x*10+59.7, 260.45-p.z*10, p.y*10+17.432829)
out=['design='+d.parentDocument.name]
for o in r.allOccurrences:
    if o.childOccurrences.count: continue
    b=o.boundingBox; a=car(b.minPoint); c=car(b.maxPoint)
    lo=[min(a[i],c[i]) for i in range(3)]; hi=[max(a[i],c[i]) for i in range(3)]
    out.append('%s|%d|%d|%.1f,%.1f,%.1f|%.1f,%.1f,%.1f' % (o.fullPathName, o.isReferencedComponent, o.isLightBulbOn, *lo, *hi))
txt='\n'.join(out)
u=C.windll.user32; k=C.windll.kernel32
k.GlobalAlloc.restype=C.c_void_p; k.GlobalAlloc.argtypes=[C.c_uint,C.c_size_t]
k.GlobalLock.restype=C.c_void_p; k.GlobalLock.argtypes=[C.c_void_p]; k.GlobalUnlock.argtypes=[C.c_void_p]
u.SetClipboardData.argtypes=[C.c_uint,C.c_void_p]; u.SetClipboardData.restype=C.c_void_p
data=txt.encode('utf-16-le')+b'\x00\x00'
h=k.GlobalAlloc(0x0042,len(data)); p=k.GlobalLock(h); C.memmove(p,data,len(data)); k.GlobalUnlock(h)
u.OpenClipboard(0); u.EmptyClipboard(); u.SetClipboardData(13,h); u.CloseClipboard()
print('copied',len(out))
