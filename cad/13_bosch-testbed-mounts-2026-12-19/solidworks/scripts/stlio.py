import numpy as np,glob,sys,os
from scipy.sparse import coo_matrix
from scipy.sparse.csgraph import connected_components
def load(f):
    d=np.fromfile(f,dtype=np.dtype([('n','<f4',3),('v','<f4',(3,3)),('a','<u2')]),offset=84); return d['v'].astype(float)
def comps(t):
    q=np.round(t.reshape(-1,3),3); u,i=np.unique(q,axis=0,return_inverse=True); i=i.reshape(-1,3)
    g=coo_matrix((np.ones(2*len(i)),(np.r_[i[:,0],i[:,1]],np.r_[i[:,1],i[:,2]])),shape=(len(u),)*2)
    n,l=connected_components(g,False); return n,l[i[:,0]]
def vol(t): return np.einsum('ij,ij->i',t[:,0],np.cross(t[:,1],t[:,2])).sum()/6
if __name__=='__main__':
    for f in sorted(glob.glob(sys.argv[1])):
        t=load(f); n,l=comps(t); print(os.path.basename(f)[:34],'shells',n,'' if n==1 else [(round(vol(t[l==k])/1000,3),np.round(t[l==k].reshape(-1,3).min(0),1).tolist(),np.round(t[l==k].reshape(-1,3).max(0),1).tolist()) for k in range(n)])
