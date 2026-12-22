import pickle,numpy as np
from collections import defaultdict
d=pickle.load(open('bfmc.pkl','rb')); V,F,C=d['V'],d['F'],d['comps']
fs=C[6][0]; T=F[fs]; P=V[T]
n=np.cross(P[:,1]-P[:,0],P[:,2]-P[:,0]); nn=np.linalg.norm(n,axis=1)
sel=(np.abs(n[:,2])/nn>0.999)&(np.abs(P[:,:,2].mean(1)-24.74)<0.05)
E=np.r_[T[sel][:,[0,1]],T[sel][:,[1,2]],T[sel][:,[2,0]]]
u,c=np.unique(np.sort(E,1),axis=0,return_counts=True); b=u[c==1]
adj=defaultdict(list)
for a,bb in b: adj[a].append(bb); adj[bb].append(a)
seen=set(); loops=[]
for s in list(adj):
    if s in seen: continue
    loop=[s]; seen.add(s); cur=s; prev=None
    while True:
        nx=[y for y in adj[cur] if y!=prev and y not in seen]
        if not nx: break
        prev,cur=cur,nx[0]; seen.add(cur); loop.append(cur)
    loops.append(V[loop][:,:2])
loops.sort(key=lambda l:-np.ptp(l[:,0])*np.ptp(l[:,1]))
out=loops[0]; print('outer pts',len(out), out.min(0), out.max(0))
pickle.dump(dict(outer=out,inner=loops[1:]),open('plate_outline.pkl','wb'))
# print simplified outer
import math
for x in range(-140,170,10):
    m=np.abs(out[:,0]-x)<3
    if m.any(): print(x, out[m,1].min().round(1), out[m,1].max().round(1))
big=[l for l in loops[1:] if np.ptp(l[:,0])>6 or np.ptp(l[:,1])>6]
for l in big: print('cutout', l.min(0).round(1), l.max(0).round(1))
