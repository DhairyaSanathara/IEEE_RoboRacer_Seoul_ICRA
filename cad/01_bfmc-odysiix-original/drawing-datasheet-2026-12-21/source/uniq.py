import pickle,numpy as np,trimesh
V=np.load('/tmp/ds/V.npy');F=np.load('/tmp/ds/F.npy')
m=trimesh.Trimesh(V,F,process=False)
# component labels via face adjacency
from scipy.sparse.csgraph import connected_components
from scipy.sparse import coo_matrix
n=len(V)
e=np.vstack([F[:,[0,1]],F[:,[1,2]],F[:,[2,0]]])
g=coo_matrix((np.ones(len(e)),(e[:,0],e[:,1])),shape=(n,n))
nc,lab=connected_components(g,directed=False)
flab=lab[F[:,0]]
order=np.argsort(flab,kind='stable'); fl=flab[order]
starts=np.r_[0,np.flatnonzero(np.diff(fl))+1]; ends=np.r_[starts[1:],len(fl)]
comps=[]
for s,t in zip(starts,ends):
    fi=order[s:t]; vi=np.unique(F[fi])
    lo=V[vi].min(0); hi=V[vi].max(0)
    comps.append(dict(faces=fi,lo=lo,hi=hi,nf=len(fi)))
print(len(comps))
pickle.dump(comps,open('/tmp/ds/comps.pkl','wb'))
big=[c for c in comps if (c['hi']-c['lo']).max()>18]
sig={}
for c in big:
    ext=np.sort(c['hi']-c['lo']); key=(tuple(np.round(ext).astype(int)),c['nf'])
    sig.setdefault(key,[]).append(c)
print(len(big),len(sig))
groups=sorted(sig.values(),key=lambda g:-np.prod(np.maximum(g[0]['hi']-g[0]['lo'],1)))
pickle.dump(groups,open('/tmp/ds/groups.pkl','wb'))
for i,g in enumerate(groups[:90]):
    c=g[0]; print(i,len(g),c['nf'],np.round(c['hi']-c['lo'],1),np.round((c['hi']+c['lo'])/2,0))
