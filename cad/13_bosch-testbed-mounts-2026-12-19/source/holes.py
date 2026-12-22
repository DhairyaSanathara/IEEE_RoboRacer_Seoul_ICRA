import pickle,sys,numpy as np
from collections import defaultdict
d=pickle.load(open('bfmc.pkl','rb')); V,F,C=d['V'],d['F'],d['comps']
def holes(cid, zlev=None, tol=0.15, axis=2, maxd=12):
    fs=C[cid][0]; T=F[fs]; P=V[T]
    n=np.cross(P[:,1]-P[:,0],P[:,2]-P[:,0]); nn=np.linalg.norm(n,axis=1)+1e-12
    flat=np.abs(n[:,axis])/nn>0.999
    lv=np.round(P[:,:,axis].mean(1),2)
    out={}
    levels=[zlev] if zlev is not None else sorted(set(lv[flat]))
    for z in levels:
        sel=flat&(np.abs(lv-z)<tol)
        if sel.sum()<3: continue
        E=np.r_[T[sel][:,[0,1]],T[sel][:,[1,2]],T[sel][:,[2,0]]]
        Es=np.sort(E,1); u,c=np.unique(Es,axis=0,return_counts=True); b=u[c==1]
        adj=defaultdict(list)
        for a,bb in b: adj[a].append(bb); adj[bb].append(a)
        seen=set(); res=[]
        for s in list(adj):
            if s in seen: continue
            loop=[s]; seen.add(s); stack=[s]
            while stack:
                x=stack.pop()
                for y in adj[x]:
                    if y not in seen: seen.add(y); loop.append(y); stack.append(y)
            pts=V[loop]; o=[k for k in range(3) if k!=axis]
            c=pts[:,o].mean(0); r=np.linalg.norm(pts[:,o]-c,axis=1)
            if len(loop)>=6 and r.std()<0.08*r.mean() and 2*r.mean()<maxd:
                res.append((round(c[0],2),round(c[1],2),round(2*r.mean(),2)))
        if res: out[z]=sorted(set(res))
    return out
if __name__=='__main__':
    cid=int(sys.argv[1]); ax=int(sys.argv[2]) if len(sys.argv)>2 else 2
    for z,r in holes(cid,axis=ax).items(): print('level',z,len(r)); [print('   ',h) for h in r]
