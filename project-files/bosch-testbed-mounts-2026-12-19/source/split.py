import trimesh, numpy as np, pickle, scipy.sparse as sp
from scipy.sparse.csgraph import connected_components
bf = trimesh.load('/mnt/project-files/Final+Assembly.stl', process=False)
X0, Z0 = -59.7, 260.45
Y0 = float(bf.vertices[:,1].min())
V = np.c_[bf.vertices[:,0]-X0, -(bf.vertices[:,2]-Z0), bf.vertices[:,1]-Y0]
# merge verts
r = np.round(V*1000).astype(np.int64)
u, inv = np.unique(r, axis=0, return_inverse=True)
F = inv.reshape(-1)[bf.faces] if inv.ndim>1 else inv[bf.faces]
nv = len(u)
e = np.r_[F[:,[0,1]], F[:,[1,2]]]
g = sp.coo_matrix((np.ones(len(e)), (e[:,0], e[:,1])), shape=(nv,nv))
n, lab = connected_components(g, directed=False)
fl = lab[F[:,0]]
UV = u/1000.0
comps=[]
order = np.argsort(fl, kind='stable'); bounds = np.searchsorted(fl[order], np.arange(n+1))
for i in range(n):
    fs = order[bounds[i]:bounds[i+1]]
    vs = UV[np.unique(F[fs])]
    comps.append((fs, vs.min(0), vs.max(0), len(fs)))
pickle.dump(dict(V=UV, F=F, comps=comps), open('bfmc.pkl','wb'))
print(n, 'components', len(F), 'faces')
print('overall', UV.min(0), UV.max(0))
