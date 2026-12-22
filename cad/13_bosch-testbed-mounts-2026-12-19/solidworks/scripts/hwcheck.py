"""Screws, nuts, inserts (as cylinders, at their SolidWorks positions) against the full Bosch car mesh.  python hwcheck.py KEPT_NPZ"""
import sys,os,re,json,numpy as np
H=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..');z=np.load(sys.argv[1]);T,L=z['tri'].astype(float),z['lab']
gone={6,25,263,151,152,113,114,121,122,123,127,128,257,258,259,260,261,262,266,267}   # native plates (tested in SolidWorks) and removed screws
def shape(f):  # list of (radius, low, high) along the part axis
    if f.startswith('HW_insert'): return []
    m=re.match(r'HW_(M3|M25|M2)x(\d+)_(SHCS|CSK)',f)
    if m:
        d,hd,hh={'M3':(1.5,2.75,3),'M25':(1.25,2.25,2.5),'M2':(1,1.9,2)}[m[1]]
        return [(d,-int(m[2]),0)]+([(hd,0,hh)] if m[3]=='SHCS' else [(2.2,-1.7,0)])
    return {'HW_nut_M3':[(2.75,0,2.4)],'HW_nyloc_M3':[(2.75,0,4)],'HW_washer_M3':[(3.5,0,.5)],'HW_quarter20_tripod':[(5.5,0,3)],'HW_sleeve_32x5x4':[(2.5,0,4)]}.get(f,[])
lo,hi=T.min(1),T.max(1);rng=np.random.default_rng(0);n=hit=0;near=[];res=[]
for l in open(H+'/reference/layout_dump.txt'):
    w=l.split()
    if not w[1].startswith('HW_'): continue
    a=np.array(w[-12:],float);R=a[:9].reshape(3,3);t=a[9:]*1000;n+=1;c=t[[2,0,1]];s=((lo<c+36)&(hi>c-36)).all(1)&~np.isin(L,list(gone));q,ql=T[s],L[s]
    if not len(q): continue
    k=np.clip((np.linalg.norm(np.cross(q[:,1]-q[:,0],q[:,2]-q[:,0]),axis=1)*4).astype(int),3,3000);i=np.repeat(np.arange(len(q)),k);r=rng.random((len(i),2));f=r.sum(1)>1;r[f]=1-r[f]
    P=np.r_[q.reshape(-1,3),q[i,0]+r[:,:1]*(q[i,1]-q[i,0])+r[:,1:]*(q[i,2]-q[i,0])];pl=np.r_[np.repeat(ql,3),ql[i]];u=(P[:,[1,2,0]]-t)@R.T;rad=np.hypot(u[:,0],u[:,2]);best=(99,None)
    for rr,y0,y1 in shape(w[1]):
        d=np.maximum(rad-rr,np.maximum(y0-u[:,1],u[:,1]-y1));j=d.argmin()
        if d[j]<best[0]: best=(float(d[j]),int(pl[j]),P[j].round(1).tolist())
    if best[0]<1: res.append((round(best[0],2),w[0],w[1],c.round(1).tolist(),best[1],best[2] if len(best)>2 else None))
for r in sorted(res,key=lambda r:r[0]): print(r,T[L==r[4]].min((0,1)).round(1).tolist(),T[L==r[4]].max((0,1)).round(1).tolist())
json.dump(res,open(H+'/reference/hw_clash.json','w'));print(n,'screws, nuts and inserts tested,',len(res),'closer than 1 mm to a kept Bosch part')
