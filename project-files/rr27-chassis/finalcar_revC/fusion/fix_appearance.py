# Make every RR27 part look solid: rebuild the 'RR rrggbb' appearances from an opaque base, apply to all bodies, save.
import adsk.core, adsk.fusion, os, json
app = adsk.core.Application.get(); des = adsk.fusion.Design.cast(app.activeProduct); root = des.rootComponent
LOG = os.path.join(os.path.expanduser('~'), 'Downloads', 'RR27_FullCar', 'appearance_log.txt'); log = []
libs = [l for l in app.materialLibraries if 'Appearance' in l.name] or [app.materialLibraries.item(0)]
lib = libs[0]
names = [lib.appearances.item(i).name for i in range(lib.appearances.count)]
pref = ['Plastic - Matte (Black)', 'Plastic - Matte (White)', 'Plastic - Glossy (Black)', 'Paint - Enamel Glossy (Black)', 'Powder Coat (Black)']
base = None
for n in pref:
    if n in names: base = lib.appearances.itemByName(n); break
if base is None:
    for n in names:
        l = n.lower()
        if ('plastic' in l or 'paint' in l or 'powder' in l) and not any(w in l for w in ('glass', 'transl', 'clear', 'transp', 'tint', 'frost')):
            base = lib.appearances.itemByName(n); break
log.append('base = %s' % (base.name if base else None))
log.append('base props: ' + json.dumps([(p.id, p.name, p.objectType.split('::')[-1]) for p in base.appearanceProperties]))
cache = {}
def solid(old):
    key = old.name.replace('RR ', 'RRS ')
    if key in cache: return cache[key]
    h = old.name[3:9]
    try: r, g, b = int(h[0:2], 16), int(h[2:4], 16), int(h[4:6], 16)
    except Exception: return None
    a = des.appearances.itemByName(key) or des.appearances.addByCopy(base, key)
    for p in a.appearanceProperties:
        idn = (p.id + ' ' + p.name).lower()
        if p.objectType == adsk.core.ColorProperty.classType() and ('albedo' in idn or idn.strip().endswith('color')) and 'transp' not in idn and 'lumin' not in idn:
            try: p.value = adsk.core.Color.create(r, g, b, 255)
            except Exception: pass
        if 'transparency' in idn and p.objectType == adsk.core.FloatProperty.classType():
            try: p.value = 0.0
            except Exception: pass
    cache[key] = a; return a
n = 0; seen = set()
for occ in [None] + list(root.allOccurrences):
    c = root if occ is None else occ.component
    if c.id in seen: continue
    seen.add(c.id)
    for i in range(c.bRepBodies.count):
        bd = c.bRepBodies.item(i)
        try:
            if bd.appearance and bd.appearance.name.startswith('RR '):
                a = solid(bd.appearance)
                if a: bd.appearance = a; n += 1
            try: bd.opacity = 1.0
            except Exception: pass
        except Exception as e: log.append('err %s' % str(e)[:80])
    if len(seen) % 20 == 0: adsk.doEvents()
log.append('bodies recoloured %d, appearances %d' % (n, len(cache)))
try: app.activeDocument.save('Solid (opaque) appearances'); log.append('saved')
except Exception as e: log.append('save failed ' + str(e)[:80])
open(LOG, 'w').write('\n'.join(log)); print('\n'.join(log[-3:]))
