"""Nearest gap between the real Jetson + UPS stack (and the URM37 on its new holder) and every other part.  python upsclash.py LAYOUT REALPARTS KEPT"""
import sys,os,numpy as np
from scipy.spatial import cKDTree
from stlio import load
H='..';rng=np.random.default_rng(0)
def samp(t,d=6):
    a=np.linalg.norm(np.cross(t[:,1]-t[:,0],t[:,2]-t[:,0]),axis=1)/2;k=np.ceil(a*d).astype(int);i=np.repeat(np.arange(len(t)),k);r=rng.random((len(i),2));f=r.sum(1)>1;r[f]=1-r[f]
    return np.r_[t.reshape(-1,3),t[i,0]+r[:,:1]*(t[i,1]-t[i,0])+r[:,1:]*(t[i,2]-t[i,0])]
O={}
for l in open(sys.argv[1]):
    w=l.split();f=w[1].replace('\\','/').split('/')[-1]
    if w[0] in('h70','h72','h74','h76') or f[:3] in('Jet','JET','UPS') or 'TB-08' in f or 'TB-15' in f or f=='EL_URM37' or 'standoff_M25' in f:continue
    a=np.array(w[-12:],float);s=('RR27-TB-14-10' if a[11]>0 else 'RR27-TB-14-05') if 'TB-14' in f else f
    p=next((q for q in(f'{H}/reference/stl_sw/{s}.STL',f'{H}/reference/stl_parts/{s}.STL') if os.path.exists(q)),None)
    if p:O[w[0]+' '+f]=((load(p)@a[:9].reshape(3,3)+a[9:]*1000)[:,:,[2,0,1]])
z=np.load(sys.argv[3]);O['BOSCH car (kept parts)']=z['tri'].astype(float)
S={}
for n in os.listdir(sys.argv[2]):
    if n.endswith('.npy'):S[n[:-4]]=np.load(sys.argv[2]+'/'+n).astype(float)*[-1,-1,1]+[-61,0,125.4 if n[0]=='J' else 113.8]
def cyl(x,y,z0,z1,r):
    a=np.linspace(0,2*np.pi,24,False);c=np.c_[x+r*np.cos(a),y+r*np.sin(a)];P=[np.c_[c,np.full(24,z)] for z in(z0,z1)];b=np.roll(np.arange(24),-1);return np.r_[np.stack([P[0],P[0][b],P[1]],1),np.stack([P[1],P[1][b],P[0][b]],1)]
for x in(-104,-18):
    for y in(-29,29):S['screw M2.5 tray']=np.r_[S.get('screw M2.5 tray',np.zeros((0,3,3))),cyl(x,y,88.5,91,2.25)];S['screw M2.5 jetson']=np.r_[S.get('screw M2.5 jetson',np.zeros((0,3,3))),cyl(x,y,131.9,134.4,2.25),cyl(x,y,119.9,131.9,1.25)]
for x,y in((-11.5,22.25),(-11.5,-29),(-104.5,22.25),(-104.5,-21.75)):S['screw M3 ups']=np.r_[S.get('screw M3 ups',np.zeros((0,3,3))),cyl(x,y,120.4,123.4,2.75),cyl(x,y,108.4,120.4,1.5)]
for k in('RR27-TB-16_ups_frame','RR27-TB-17_jetson_frame','RR27-TB-15_urm37_holder'):S[k]=load(f'{H}/reference/stl_sw/{k}.STL')[:,:,[2,0,1]]
S['URM37 sensor']=load(H+'/reference/stl_parts/EL_URM37.STL')[:,:,[2,0,1]]*[-1,-1,1]+[183.6,.5,94.5]
P={k:samp(v) for k,v in O.items()};T={k:cKDTree(p) for k,p in P.items()};B={k:(p.min(0),p.max(0)) for k,p in P.items()}
for k,v in S.items():
    p=samp(v);r=[]
    for o in O:
        if (p.min(0)>B[o][1]+6).any() or (p.max(0)<B[o][0]-6).any():continue
        d,_=T[o].query(p,distance_upper_bound=6);j=d.argmin()
        if d[j]<4:r.append((round(float(d[j]),2),o,p[j].round(1).tolist()))
    print(k,p.min(0).round(1),p.max(0).round(1));[print('    ',q) for q in sorted(r)[:7]]
print('inside the stack:');N=list(S);Q={k:samp(S[k]) for k in N}
for i,a in enumerate(N):
    for b in N[i+1:]:
        if a.split('_')[0]==b.split('_')[0] and a[0] in 'JU':continue
        d,_=cKDTree(Q[a]).query(Q[b]);j=d.argmin()
        if d[j]<3:print('   ',a,b,round(float(d[j]),2),Q[b][j].round(1))
