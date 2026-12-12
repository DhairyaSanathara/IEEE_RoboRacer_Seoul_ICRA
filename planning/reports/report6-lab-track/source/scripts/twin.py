import sys; sys.path.insert(0,'/tmp/r4/R6'); sys.path.insert(0,'/tmp/r4/R6/scripts')
import numpy as np, matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
from matplotlib.colors import LightSource
from rr3d import terrain as T
from rr3d.track import Track, closed_spline
from lay import B3
plt.rcParams.update({'font.family':'Carlito','font.size':9})
T.SURFACES['labfloor']=0.55; T.SURFACES['vinyl']=0.45; T.SURFACES['coir']=0.65
c=closed_spline(np.asarray(B3['pts'],float),0.1)
tr=Track(c,np.full(len(c),0.61),np.full(len(c),0.61),'lab_B3')
F=T.Feature
feats=[F('flat_top',0.5,6.1,0.30),F('surface',6.9,1.9,surface='turf'),
 F('surface',9.3,2.44,surface='gravel'),F('rough',9.3,2.44,0.006),
 F('bank',14.3,2.44,np.radians(10)),F('rough',19.0,2.44,0.015,d_lo=-0.61,d_hi=0.0),
 F('surface',23.2,0.9,surface='vinyl'),F('surface',24.1,0.9,surface='carpet'),F('surface',25.0,1.0,surface='coir')]
t=T.Terrain(tr,feats,'labfloor',bounded=True,res=0.02,margin=0.8,name='lab_B3')
print(tr.length, t.h[t.drivable].max(), t.h[t.drivable].min())
ext=[t.x0,t.x0+t.W*t.res,t.y0,t.y0+t.H*t.res]
fig,axs=plt.subplots(1,2,figsize=(7.4,2.9))
h=np.where(t.drivable,t.h,np.nan); ls=LightSource(azdeg=315,altdeg=35)
rgb=ls.shade(np.nan_to_num(t.h),cmap=plt.cm.cividis,vert_exag=8,blend_mode='soft')
rgb[~t.drivable]=[0.95,0.95,0.95,1]
axs[0].imshow(rgb,origin='lower',extent=ext); 
im=axs[0].imshow(h,origin='lower',extent=ext,cmap='cividis',alpha=0.0,vmin=-0.05,vmax=0.30)
cb=fig.colorbar(plt.cm.ScalarMappable(norm=matplotlib.colors.Normalize(-0.05,0.30),cmap='cividis'),ax=axs[0],fraction=0.035); cb.set_label('height (m)')
axs[0].set_title('Height map (shaded, 8x vertical exaggeration)',loc='left',fontsize=9.5,weight='bold')
mu=np.where(t.drivable,t.maps[6],np.nan)
im2=axs[1].imshow(mu,origin='lower',extent=ext,cmap='YlGnBu',vmin=0.4,vmax=0.95)
cb2=fig.colorbar(im2,ax=axs[1],fraction=0.035); cb2.set_label('grip mu (placeholders until sled test)')
axs[1].set_title('Grip map',loc='left',fontsize=9.5,weight='bold')
for a in axs: a.set_aspect('equal'); a.set_xlabel('m'); a.tick_params(labelsize=7.5)
fig.tight_layout(); fig.savefig('/tmp/r4/R6/build/fig/twin.png',dpi=200)
