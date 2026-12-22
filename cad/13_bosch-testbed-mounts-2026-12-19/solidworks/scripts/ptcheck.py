"""Point-by-point: is each point solid in both files?  python ptcheck.py REPO_CAD13_DIR [ids]   (volume and box alone cannot see a misplaced hole)"""
import sys,os,glob,json,numpy as np
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from stlio import load
def inside(t,P):
    a,b,d=t[:,0],t[:,1],t[:,2];den=(b[:,1]-d[:,1])*(a[:,0]-d[:,0])+(d[:,0]-b[:,0])*(a[:,1]-d[:,1]);k=abs(den)>1e-12;a,b,d,den=a[k],b[k],d[k],den[k];o=np.zeros(len(P),bool)
    for s in range(0,len(P),300):
        p=P[s:s+300];X=p[:,None,0]-d[None,:,0];Y=p[:,None,1]-d[None,:,1];u=((b[:,1]-d[:,1])*X+(d[:,0]-b[:,0])*Y)/den;v=((d[:,1]-a[:,1])*X+(a[:,0]-d[:,0])*Y)/den
        z=u*a[:,2]+v*b[:,2]+(1-u-v)*d[:,2];o[s:s+300]=((u>=0)&(v>=0)&(u+v<=1)&(z>p[:,None,2])).sum(1)%2==1
    return o
if __name__=='__main__':
    H=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..');C=sys.argv[1];want=sys.argv[2:];rng=np.random.default_rng(1);out={}
    for m in json.load(open(C+'/parts.json'))['meta']:
        if not m['print_file'] or (want and m['id'] not in want): continue
        a=load(H+'/PRINT_NOW/'+m['print_file']).astype(float);b=load(glob.glob(C+'/PRINT_NOW*/'+m['print_file'])[0]).astype(float)
        lo=np.minimum(a.min((0,1)),b.min((0,1)));hi=np.maximum(a.max((0,1)),b.max((0,1)));P=lo+(hi-lo)*rng.random((20000,3));ia,ib=inside(a,P),inside(b,P);cell=np.prod(hi-lo)/len(P)/1000
        P2=P[ia!=ib];w=ia[ia!=ib];out[m['id']]=[round((ia&~ib).sum()*cell,3),round((ib&~ia).sum()*cell,3)]
        print(f"{m['id']:13s} only in mine {out[m['id']][0]:6.3f} cm3, only in cloud {out[m['id']][1]:6.3f} cm3",flush=True)
    json.dump(out,open(H+'/reference/ptcheck.json','w'))
