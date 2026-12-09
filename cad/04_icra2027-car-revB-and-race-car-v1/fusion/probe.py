import adsk.core, adsk.fusion
app=adsk.core.Application.get(); d=adsk.fusion.Design.cast(app.activeProduct); r=d.rootComponent
def car(p): return (p.x*10+59.7, 260.45-p.z*10, p.y*10+17.432829)
out=[]
for o in r.allOccurrences:
    n=o.component.name.lower()
    if o.childOccurrences.count==0 and any(k in n for k in ('tyre','tire','wheel','rim','batt','holder','limiter','hub','hex')):
        b=o.boundingBox; a=car(b.minPoint); c=car(b.maxPoint)
        lo=[min(a[i],c[i]) for i in range(3)]; hi=[max(a[i],c[i]) for i in range(3)]
        out.append('%s | %s | %d,%d,%d .. %d,%d,%d' % (o.fullPathName[-60:], o.isReferencedComponent, *lo, *hi))
print('\n'.join(out))
