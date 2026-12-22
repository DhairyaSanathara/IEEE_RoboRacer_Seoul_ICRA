import pickle,numpy as np,matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
d=pickle.load(open('bfmc.pkl','rb')); V,F,C=d['V'],d['F'],d['comps']
rm=set([119,126,127,131,177,465,788,804,2300,2345,2356,2724,2286,2288,1641,7,8])
L=np.array([c[1] for c in C]); H=np.array([c[2] for c in C]); cen=(L+H)/2
def inside(i,j): return np.all(L[i]>=L[j]-1)&np.all(H[i]<=H[j]+1)
keep=[]
for i in range(len(C)):
    if i in rm: continue
    if cen[i][2]>72 and i not in (2771,31): continue
    if any(inside(i,j) for j in (1641,119,177,127)): continue
    keep.append(i)
pickle.dump(keep,open('keep.pkl','wb'))
xs=np.arange(-150,205,2.5); ys=np.arange(-102,102,2.5)
hm=np.full((len(ys),len(xs)),np.nan)
for i in keep:
    T=V[F[C[i][0]]]; P=T.reshape(-1,3)
    ix=np.clip(((P[:,0]+150)/2.5).astype(int),0,len(xs)-1); iy=np.clip(((P[:,1]+102)/2.5).astype(int),0,len(ys)-1)
    np.fmax.at(hm,(iy,ix),P[:,2]) if False else None
    for a,b,z in zip(iy,ix,P[:,2]):
        pass
# vectorised
allP=np.concatenate([V[np.unique(F[C[i][0]])] for i in keep])
ix=np.clip(((allP[:,0]+150)/2.5).astype(int),0,len(xs)-1); iy=np.clip(((allP[:,1]+102)/2.5).astype(int),0,len(ys)-1)
hm=np.zeros((len(ys),len(xs))); np.maximum.at(hm,(iy,ix),allP[:,2])
np.save('hm.npy',hm)
fig,ax=plt.subplots(figsize=(18,10))
im=ax.imshow(hm,origin='lower',extent=[-150,205,-102,102],cmap='turbo',vmin=0,vmax=110); plt.colorbar(im)
ax.set_xticks(range(-150,206,10)); ax.set_yticks(range(-100,101,10)); ax.grid(True,lw=0.3); ax.tick_params(labelsize=6)
plt.savefig('hm.png',dpi=80)
print(len(keep))
