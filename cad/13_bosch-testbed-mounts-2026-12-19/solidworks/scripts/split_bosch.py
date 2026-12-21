"""Splits the one-piece Bosch reference mesh into named parts: reference/split/*.stl (SolidWorks axes, mm, same origin).  Every facet goes to exactly one part."""
import os,sys,struct,numpy as np
from scipy.sparse import coo_matrix;from scipy.sparse.csgraph import connected_components
H=os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)),'..'));O=H+'/reference/split';DT=np.dtype([('n','<f4',3),('v','<f4',(3,3)),('c','<u2')])
b=open(H+'/reference/BOSCH_kept_parts_sw_axes.stl','rb').read();n=int.from_bytes(b[80:84],'little');raw=np.frombuffer(b[84:],dtype=DT,count=n);a=raw['v'][:,:,[2,0,1]]
u,i=np.unique(np.round(a.reshape(-1,3),3),axis=0,return_inverse=True);i=i.reshape(-1,3)
k,l=connected_components(coo_matrix((np.ones(2*n),(np.r_[i[:,0],i[:,1]],np.r_[i[:,1],i[:,2]])),shape=(len(u),)*2),directed=False);t=l[i[:,0]]
G={}
def put(name,q):G.setdefault(name,[]).append(q)
for q in range(k):
    p=a[t==q].reshape(-1,3);lo,hi=p.min(0),p.max(0);x,y,z=(lo+hi)/2;s=hi-lo;f=len(p)//3
    e='front' if x>0 else 'rear';c=e+('_left' if y>0 else '_right');ax,ay=abs(x),abs(y);end=ax>90
    if f==32488:put('tyre_'+c,q)
    elif f in(9950,10154):put('rim_'+c,q)
    elif f==312:put('wheel_nut_'+c,q)
    elif f==8356:put('M3_screws',q)
    elif f==25980:put('motor',q)
    elif f==5004:put('steering_servo',q)
    elif f==3220:put('battery',q)
    elif f==560:put('battery_top_plate',q)
    elif f==904:put('battery_bracket_'+e,q)
    elif f==1476:put('lower_arm_'+c,q)
    elif f==1444:put('half_shaft_'+c,q)
    elif f==2344:put('centre_driveshaft',q)
    elif f in(5284,6112) and ax>105:put('upper_link_'+c,q)
    elif f==5284:put('tie_rod_'+c.split('_')[1],q)
    elif ax>125 and 20<ay<45.5 and s[1]<40:put('shock_'+c,q)
    elif ay>56 and ax>90:put('hub_and_upright_'+c,q)
    elif f==828 and ax>105:put('suspension_pins_'+e,q)
    elif ax>105 and ay<16:put('differential_'+e,q) if not f in(1274,1652) else put('gearbox_plates_'+e,q)
    elif 80<x<101 and ay<56 and abs(y-.3)>3:put('steering_linkage',q)
    elif f==546:put('steering_linkage',q)
    elif ax>84 and ay<10 and f!=1674:put('centre_shaft_bearings_and_gear_'+e,q)
    elif f==1674 and ax<90:put('motor_bulkhead',q)
    elif x<0 and f==864:put('small_screws_and_clips',q)
    else:put('small_screws_and_clips',q)
assert sum(map(len,G.values()))==k;os.makedirs(O,exist_ok=True)
for f in os.listdir(O):os.remove(O+'/'+f)
T=0
for m,qs in sorted(G.items()):
    r=raw[np.isin(t,qs)];T+=len(r);open(f'{O}/BOSCH_{m}.stl','wb').write(b'\0'*80+struct.pack('<I',len(r))+r.tobytes());v=r['v'][:,:,[2,0,1]].reshape(-1,3);print('%-44s pieces %3d facets %6d  centre %s size %s  ids %s'%(m,len(qs),len(r),np.round((v.min(0)+v.max(0))/2),np.round(v.max(0)-v.min(0)),qs[:14]))
assert T==n;print(len(G),'parts, all',n,'facets used once')
first={};[first.setdefault(q,j) for j,q in enumerate(t.tolist())]   # pieces in the order they appear in the STL = order of the bodies in SolidWorks
of={q:m for m,qs in G.items() for q in qs};cnt=np.bincount(t)
open(H+'/reference/bodies.txt','w').write('\n'.join('%d %s'%(cnt[q],of[q]) for q in sorted(first,key=first.get))+'\n')
