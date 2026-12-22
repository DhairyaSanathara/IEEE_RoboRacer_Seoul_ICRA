"""Cuts the real Jetson Orin Nano kit and the Waveshare UPS Power Module C out of the team's Final+Assembly.stl.  Part origin = middle of the four 86 x 58 holes, at the underside."""
import numpy as np,struct,os,json
z=np.load('orig/car.npz');T=z['tri'].astype(float);L=z['lab'];U=z['used'];A=z['box'];N=len(A);I=np.arange(N)
box=lambda a,b:(A[:,1:4]>=np.array(a)-.1).all(1)&(A[:,4:]<=np.array(b)+.1).all(1)&~U
ups=box((-73,-49,77),(31,34,110.5));jet=box((-73,-50,110.6),(31,46,151))
for i in(1901,217,1022):ups[i]=True
def near(p):   # pieces of the tower screws that held the UPS
    c=(A[:,1:3]+A[:,4:6])/2;return np.hypot(*(c-p).T)<.6
fac=A[:,0];scr=ups&np.isin(fac,(7550,3228,8482))
for i in np.flatnonzero(ups&~scr):
    d=A[i,4:]-A[i,1:4]
    pass
print('tower screws left out',scr.sum());ups&=~scr
other=~U&~ups&~jet&~scr&(A[:,3]>76)&(A[:,1]>-80)&(A[:,4]<40);print('unassigned near the stack',[(i,A[i,1:].round(1).tolist()) for i in np.flatnonzero(other)])
hs=jet&(A[:,3]>125)&(A[:,1]>-49)&(A[:,4]<17.5)&(A[:,2]>-38)&(A[:,5]<9);hs[[467,788,804]]=True
ports=jet&~hs&((A[:,6]>127.5)|((A[:,5]>42.5)&(A[:,6]>120)))&(A[:,2]>15);ports[126]=False;ports[131]=False
base=I==126
G={'JETSON_OrinNano_base':base,'JETSON_OrinNano_heatsink_fan':hs,'JETSON_OrinNano_ports':ports,'JETSON_OrinNano_board':jet&~hs&~ports&~base,
'UPS_ModuleC_board':ups&(I==127),'UPS_ModuleC_cells':np.isin(I,(325,344,345)),'UPS_ModuleC_holder':I==177}
G['UPS_ModuleC_components']=ups&~G['UPS_ModuleC_board']&~G['UPS_ModuleC_cells']&~G['UPS_ModuleC_holder']
O={'J':np.array([-17.58,-4.1,A[126,3]]),'U':np.array([-18.75,-14.44,A[127,3]])};print('origins',O)
os.makedirs('realparts',exist_ok=True);rep={};tot=0
for n,m in G.items():
    out=[];full=0
    for i in np.flatnonzero(m):
        t=T[L==i]-O[n[0]];full+=len(t)
        if len(t)>400:
            size=np.ptp(t.reshape(-1,3),axis=0).max();g=.12 if len(t)<3000 else .2 if len(t)<12000 else .3
            lo=t.reshape(-1,3).min(0);q=np.round((t-lo)/g).astype(np.int64);k=q.reshape(-1,3)
            u,v=np.unique(k,axis=0,return_inverse=True);v=v.ravel();c=np.stack([np.bincount(v,t.reshape(-1,3)[:,a])/np.bincount(v) for a in range(3)],1);f=v.reshape(-1,3)
            f=f[(f[:,0]!=f[:,1])&(f[:,1]!=f[:,2])&(f[:,2]!=f[:,0])];s=np.sort(f,1);_,ix=np.unique(s,axis=0,return_index=True);t2=c[f[np.sort(ix)]]
            assert np.abs(np.r_[t2.reshape(-1,3).min(0)-lo,t2.reshape(-1,3).max(0)-t.reshape(-1,3).max(0)]).max()<.3;t=t2
        out.append(t)
    t=np.concatenate(out);ar=np.linalg.norm(np.cross(t[:,1]-t[:,0],t[:,2]-t[:,0]),axis=1);t=t[ar>1e-7];tot+=len(t);v=t.reshape(-1,3);rep[n]=[v.min(0).round(3).tolist(),v.max(0).round(3).tolist(),len(t)]
    s=t[:,:,[1,2,0]];no=np.cross(s[:,1]-s[:,0],s[:,2]-s[:,0]);no/=np.linalg.norm(no,axis=1)[:,None];r=np.zeros(len(s),[('n','<f4',3),('v','<f4',(3,3)),('a','<u2')]);r['n']=no;r['v']=s;open(f'realparts/{n}.stl','wb').write(b'\0'*80+struct.pack('<I',len(s))+r.tobytes());np.save(f'realparts/{n}.npy',t.astype('f4'))
    print(n,'pieces',m.sum(),'facets',full,'->',len(t),rep[n][0],rep[n][1])
print(tot);json.dump(rep,open('realparts/boxes.json','w'))
