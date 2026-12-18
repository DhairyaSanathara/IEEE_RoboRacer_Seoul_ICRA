"""Our own parametric STEP models: standard parts (ISO dimensions) and datasheet envelopes.
Units mm. Each function returns a cadquery Workplane."""
import math, cadquery as cq
def hexprism(af,h):
    return cq.Workplane('XY').polygon(6, af/math.cos(math.pi/6)).extrude(h)
def shcs(d,L):  # ISO 4762
    dk,k,s={2.5:(4.5,2.5,2.0),3:(5.5,3.0,2.5),4:(7.0,4.0,3.0)}[d]
    head=cq.Workplane('XY').circle(dk/2).extrude(k).faces('>Z').workplane().polygon(6,s/math.cos(math.pi/6)).cutBlind(-k*0.6)
    return head.union(cq.Workplane('XY').circle(d/2).extrude(-L))
def bhcs(d,L):  # ISO 7380
    dk,k,s={3:(5.7,1.65,2.0)}[d]
    head=cq.Workplane('XZ').moveTo(0,0).lineTo(dk/2,0).lineTo(dk/2,0.35).threePointArc((dk*0.32,k*0.85),(s*0.6,k)).lineTo(0,k).close().revolve(360,(0,0,0),(0,1,0))
    head=head.faces('>Z').workplane().polygon(6,s/math.cos(math.pi/6)).cutBlind(-k*0.6)
    return head.union(cq.Workplane('XY').circle(d/2).extrude(-L))
def csk(d,L):  # ISO 10642, length incl. head
    dk,k,s={3:(6.72,1.86,2.0)}[d]
    head=cq.Workplane('XZ').polyline([(0,0),(d/2,0),(dk/2,k),(0,k)]).close().revolve(360,(0,0,0),(0,1,0))
    head=head.faces('>Z').workplane().polygon(6,s/math.cos(math.pi/6)).cutBlind(-k*0.7)
    return head.translate((0,0,-k)).union(cq.Workplane('XY').workplane(offset=-k).circle(d/2).extrude(-(L-k)))
def hexnut(d):  # ISO 4032
    s,m={2.5:(5.0,2.0),3:(5.5,2.4),4:(7.0,3.2)}[d]
    return hexprism(s,m).faces('>Z').workplane().hole(d)
def nyloc(d):  # ISO 10511
    s,h,m={3:(5.5,4.0,2.4),4:(7.0,5.0,2.9)}[d]
    return hexprism(s,m).union(cq.Workplane('XY').workplane(offset=m).circle(s*0.47).extrude(h-m)).faces('>Z').workplane().hole(d)
def washer(d):  # ISO 7089
    d1,d2,h={2.5:(2.7,5.0,0.5),3:(3.2,7.0,0.5),4:(4.3,9.0,0.8)}[d]
    return cq.Workplane('XY').circle(d2/2).circle(d1/2).extrude(h)
def flange_nut_m4():
    return hexprism(7.0,5.0).union(cq.Workplane('XY').circle(4.6).extrude(1.2)).faces('>Z').workplane().hole(4.0)
def standoff(L,af=5.5,male=6.0):
    return hexprism(af,L).faces('>Z').workplane().hole(2.5,L*0.8).union(cq.Workplane('XY').circle(1.5).extrude(-male))
def insert(d=3):
    od,l={3:(4.6,5.7),2.5:(4.0,4.0)}[d]
    return cq.Workplane('XY').circle(od/2).circle(d/2).extrude(l)
def bearing(idd,od,w):
    r=cq.Workplane('XY').circle(od/2).circle(idd/2).extrude(w)
    return r
def magnet(d=6,h=2): return cq.Workplane('XY').circle(d/2).extrude(h)
def box(L,W,H): return cq.Workplane('XY').box(L,W,H).translate((0,0,H/2)).edges('|Z').fillet(min(1.0,min(L,W)/10))
def servo(L,W,H,ear_L,ear_t,ear_z,shaft_off,top_H):
    b=cq.Workplane('XY').box(L,W,H).translate((0,0,H/2))
    e=cq.Workplane('XY').box(ear_L,W,ear_t).translate((0,0,ear_z))
    e=e.faces('>Z').workplane().pushPoints([(-(ear_L/2-3.5),-5),(-(ear_L/2-3.5),5),((ear_L/2-3.5),-5),((ear_L/2-3.5),5)]).hole(4.5)
    s=cq.Workplane('XY').workplane(offset=H).center(L/2-shaft_off,0).circle(3).extrude(top_H-H)
    return b.union(e).union(s)
def motor(D,L,shaft_d,shaft_L,holes_pcd,hole_d):
    c=cq.Workplane('XY').circle(D/2).extrude(L)
    c=c.faces('<Z').workplane().pushPoints([(holes_pcd/2,0),(-holes_pcd/2,0)]).hole(hole_d,6)
    return c.union(cq.Workplane('XY').circle(shaft_d/2).extrude(-shaft_L))
def fan(S,T,pitch):
    f=cq.Workplane('XY').box(S,S,T).translate((0,0,T/2)).faces('>Z').workplane().hole(S*0.9)
    f=f.union(cq.Workplane('XY').circle(S*0.2).extrude(T))
    return f.faces('>Z').workplane().rect(pitch,pitch,forConstruction=True).vertices().hole(3.2)
def urm37(L,W,t,tr_d,tr_h,pitch):
    b=cq.Workplane('XY').box(L,W,t).translate((0,0,t/2))
    return b.union(cq.Workplane('XY').workplane(offset=t).pushPoints([(-pitch/2,0),(pitch/2,0)]).circle(tr_d/2).extrude(tr_h))
def from_key(key):
    k=key[4:]
    if k.startswith('shcs_'): _,d,L=k.split('_'); return shcs(float(d) if '.' in d else int(d),int(L))
    if k.startswith('bhcs_'): _,d,L=k.split('_'); return bhcs(int(d),int(L))
    if k.startswith('csk_'): _,d,L=k.split('_'); return csk(int(d),int(L))
    if k.startswith('nyloc_'): return nyloc(int(k.split('_')[1]))
    if k.startswith('hexnut_'): v=k.split('_')[1]; return hexnut(float(v) if '.' in v else int(v))
    if k.startswith('washer_'): v=k.split('_')[1]; return washer(float(v) if '.' in v else int(v))
    if k=='flange_nut_m4': return flange_nut_m4()
    if k.startswith('standoff_'): return standoff(int(k.split('_')[1]))
    if k.startswith('insert_'): return insert(int(k.split('_')[1]))
    if k.startswith('bearing_'): a,b,c=k.split('_')[1].split('x'); return bearing(float(a),float(b),float(c))
    if k.startswith('magnet_'): return magnet(6,2)
    raise KeyError(key)
GEN={'box':box,'servo':servo,'motor':motor,'fan':fan,'urm37':urm37}
