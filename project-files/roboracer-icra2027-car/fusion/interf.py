import adsk.core, adsk.fusion, ctypes as C, time
app=adsk.core.Application.get(); des=adsk.fusion.Design.cast(app.activeProduct); root=des.rootComponent
kitocc=[o for o in root.occurrences if o.component.name.startswith('RoboRacer race kit')][0]
ents=adsk.core.ObjectCollection.create(); kit=set()
for o in kitocc.allOccurrences if hasattr(kitocc,'allOccurrences') else []:
    pass
def leaves(o):
    if o.childOccurrences.count==0: return [o]
    r=[]
    for c in o.childOccurrences: r+=leaves(c)
    return r
for o in leaves(kitocc): ents.add(o); kit.add(o.fullPathName)
big=('P3766','UPS-Power','IMU BNO','NUCLEO','18650')
for o in root.occurrences:
    if o.component.name.startswith('RoboRacer race kit') or not o.isLightBulbOn: continue
    if o.component.name.startswith('Suspension'):
        for l in leaves(o):
            if l.isLightBulbOn and not l.component.name.startswith('MV28055'): ents.add(l)
    else: ents.add(o)
t=time.time()
ii=des.createInterferenceInput(ents); ii.areCoincidentFacesIncluded=False
res=des.analyzeInterference(ii)
out=['entities %d, time %.0fs, results %d'%(ents.count,time.time()-t,res.count)]
for r in res:
    a=r.entityOne.fullPathName; b=r.entityTwo.fullPathName
    if a in kit or b in kit:
        try: v=r.interferenceBody.volume*1000
        except: v=-1
        out.append('%s  <->  %s  | %.1f mm3'%(a[-70:],b[-70:],v))
txt='\n'.join(out)
u=C.windll.user32; k=C.windll.kernel32
k.GlobalAlloc.restype=C.c_void_p; k.GlobalAlloc.argtypes=[C.c_uint,C.c_size_t]
k.GlobalLock.restype=C.c_void_p; k.GlobalLock.argtypes=[C.c_void_p]; k.GlobalUnlock.argtypes=[C.c_void_p]
u.SetClipboardData.argtypes=[C.c_uint,C.c_void_p]; u.SetClipboardData.restype=C.c_void_p
d=txt.encode('utf-16-le')+b'\x00\x00'; h=k.GlobalAlloc(0x0042,len(d)); q=k.GlobalLock(h); C.memmove(q,d,len(d)); k.GlobalUnlock(h)
u.OpenClipboard(0); u.EmptyClipboard(); u.SetClipboardData(13,h); u.CloseClipboard()
print(out[0])
