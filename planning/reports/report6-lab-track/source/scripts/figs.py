import sys; sys.path.insert(0,'/tmp/r4/R6/scripts'); sys.path.insert(0,'/tmp/r4/R6')
import matplotlib; matplotlib.use('Agg')
import matplotlib.pyplot as plt, numpy as np, datetime as dt
from matplotlib.patches import Rectangle, Polygon as MP, Circle, FancyBboxPatch, FancyArrowPatch
from lay import B3, build, pose_at
NAVY='#17304d'; TEAL='#1a7f8e'; ORANGE='#c8761a'; GREY='#8a96a3'; RED='#b23a3a'; LT='#dcedf1'; GREEN='#2c7a4b'; BROWN='#a0785a'; PURP='#6d5a9e'
plt.rcParams.update({'font.family':'Carlito','font.size':10,'axes.edgecolor':'#555','axes.titleweight':'bold','axes.titlesize':11,'axes.spines.top':False,'axes.spines.right':False})
out='/tmp/r4/R6/build/fig/'
r=build(B3); L=r['L']; w=B3['width']
def rect_along(ax,s0,ln,dlo,dhi,fc,label=None,hatch=None,alpha=0.9,txt=None):
    p,d=pose_at(r,s0/L); n=np.array([-d[1],d[0]])
    c=[p+n*dlo,p+d*ln+n*dlo,p+d*ln+n*dhi,p+n*dhi]
    ax.add_patch(MP(c,closed=True,fc=fc,ec='k',lw=0.6,alpha=alpha,hatch=hatch,label=label))
    if txt:
        m=p+d*ln/2+n*(dlo+dhi)/2; ax.text(*m,txt,ha='center',va='center',fontsize=8,weight='bold',color='white' if fc in (NAVY,PURP,BROWN,RED) else 'k')
def base(ax,title):
    W,H=B3['room']; drive=r['drive']
    ax.add_patch(Rectangle((0,0),W,H,fc='#f6f6f6',ec='#333',lw=2))
    ax.add_patch(MP(np.array(drive.exterior.coords),closed=True,fc='#d5dde3',ec='none'))
    for ring in drive.interiors: ax.add_patch(MP(np.array(ring.coords),closed=True,fc='#f6f6f6',ec='none'))
    wall=drive.buffer(0.055)
    ax.plot(*wall.exterior.xy,color='#f2b400',lw=3)
    for ring in drive.interiors:
        from shapely.geometry import Polygon
        ir=Polygon(ring).buffer(-0.055); ax.plot(*ir.exterior.xy,color='#f2b400',lw=3)
    xy=r['xy']; ax.plot(*np.vstack([xy,xy[:1]]).T,ls=(0,(5,4)),color='#455a64',lw=0.8)
    ax.set_xlim(-0.2,W+0.2); ax.set_ylim(-0.2,H+0.2); ax.set_aspect('equal'); ax.set_xticks(range(0,13)); ax.set_yticks(range(0,9)); ax.grid(lw=0.25,color='#ccc')
    ax.set_title(title,loc='left'); ax.set_xlabel('m'); ax.set_ylabel('m')
# ---------- Fig A: race-loop mode
fig,ax=plt.subplots(figsize=(7.4,5.4)); base(ax,'Layout B3, race-loop mode (12 x 8 m room, 1.22 m lane, 28.1 m lap)')
rect_along(ax,0.5,6.1,-0.61,0.61,NAVY,txt='M6/S1/S4 hill-bridge 6.1 m')
rect_along(ax,9.3,2.44,-0.61,0.61,BROWN,txt='M2 gravel')
rect_along(ax,14.3,2.44,-0.61,0.61,PURP,txt='M5 x-slope')
rect_along(ax,17.2,1.5,-0.61,0.61,'#ffffff',txt='S3 cones')
rect_along(ax,19.0,2.44,-0.61,0.0,'#7b7f86',txt='M3 rocks')
rect_along(ax,6.9,1.9,-0.61,0.61,GREEN,alpha=0.55,txt='turf')
rect_along(ax,23.2,0.9,-0.61,0.61,'#c9a227',alpha=0.7,txt='vinyl')
rect_along(ax,24.1,0.9,-0.61,0.61,'#d98c5f',alpha=0.8,txt='carpet')
rect_along(ax,25.0,1.0,-0.61,0.61,'#8b6b4a',alpha=0.8,txt='coir')
ax.text(0.05,4.6,'S2',fontsize=8,weight='bold')
# infield items
ax.add_patch(Rectangle((2.6,3.3),2.44,0.9,fc=RED,ec='k',lw=0.6)); ax.text(3.82,3.75,'M4 ramp 0-30 deg',ha='center',va='center',color='white',fontsize=8,weight='bold')
ax.add_patch(Rectangle((2.3,3.3),0.3,0.9,fc='#e7b0b0',ec='k',lw=0.5)); ax.add_patch(Rectangle((5.04,3.2),0.5,1.1,fc='#ffe0a0',ec='k',lw=0.5)); ax.text(5.29,3.75,'foam',rotation=90,ha='center',va='center',fontsize=7)
ax.add_patch(Circle((8.0,4.0),1.0,fill=False,ec=TEAL,lw=1.2,ls='--')); ax.text(8.0,4.0,'M1 skidpad\nR 1.0 m',ha='center',va='center',fontsize=8,color=TEAL)
ax.add_patch(Rectangle((5.9,2.2),0.8,0.6,fc='#cfd8dc',ec='k',lw=0.5)); ax.text(6.3,2.5,'tilt\ntable',ha='center',va='center',fontsize=7)
ax.add_patch(Rectangle((5.9,5.0),1.0,0.6,fc='#cfd8dc',ec='k',lw=0.5)); ax.text(6.4,5.3,'friction\npad',ha='center',va='center',fontsize=7)
# gates
for s,lab in [(22.7,'G0 start/finish'),(8.6,'G1'),(13.4,'G2')]:
    p,d=pose_at(r,s/L); n=np.array([-d[1],d[0]]); a=p+n*0.68; b=p-n*0.68
    ax.plot(*np.array([a,b]).T,color=RED,lw=2.2); ax.text(*(a+n*0.15),lab,fontsize=8,color=RED,ha='center',weight='bold')
# overhead camera footprints
for (cx,cy,lab) in [(4.3,2.0,'C1'),(8.4,2.0,'C2'),(9.9,4.4,'C3'),(4.4,6.0,'C4')]:
    ax.add_patch(Rectangle((cx-2.0,cy-1.5),4.0,3.0,fill=False,ec=ORANGE,lw=1,ls=':')); ax.text(cx-1.9,cy+1.25,lab,color=ORANGE,fontsize=8,weight='bold')
# reference points and wall tags
for i,(x,y) in enumerate([(0.3,0.3),(6,0.3),(11.7,0.3),(11.7,7.7),(6,7.7),(0.3,7.7),(3.0,2.6),(9.0,5.4)]):
    ax.plot(x,y,marker='+',ms=9,mew=1.8,color=NAVY); ax.text(x+0.12,y+0.1,f'P{i+1}',fontsize=7,color=NAVY)
for (x,y) in [(2.0,0.35),(7.5,0.35),(11.65,3.0),(11.65,5.5),(8.5,7.65),(3.5,7.65),(0.35,5.0),(0.35,2.5),(6.0,1.85),(6.0,6.15)]:
    ax.add_patch(Rectangle((x-0.12,y-0.06),0.24,0.12,fc='k',ec='k')); 
ax.plot([],[],'s',color='k',label='AprilTag board (wall / infield)'); ax.plot([],[],'+',color=NAVY,mew=1.8,label='surveyed reference point P1-P8')
ax.plot([],[],color=RED,lw=2,label='IR timing gate'); ax.plot([],[],color=ORANGE,ls=':',label='overhead camera footprint (3.2 m)')
ax.legend(loc='upper center',bbox_to_anchor=(0.5,-0.1),ncol=2,fontsize=8,frameon=False)
fig.tight_layout(); fig.savefig(out+'layout_loop.png',dpi=200); plt.close()
# ---------- Fig B: validation-bay mode
fig,ax=plt.subplots(figsize=(7.4,5.0))
W,H=12,8; ax.add_patch(Rectangle((0,0),W,H,fc='#f6f6f6',ec='#333',lw=2))
def mod(x,y,l,h,fc,t,tc='white'):
    ax.add_patch(Rectangle((x,y),l,h,fc=fc,ec='k',lw=0.7)); ax.text(x+l/2,y+h/2,t,ha='center',va='center',fontsize=8,color=tc,weight='bold')
# lane 1: flat + M1 + gravel
mod(0.5,6.3,1.5,1.22,'#e0e0e0','run-up',tc='k'); mod(2.0,6.3,4.88,1.22,'#d98c5f','M1 high-grip strip 4.9 m'); mod(6.88,6.3,2.44,1.22,BROWN,'M2a gravel flat'); mod(9.32,6.3,2.44,1.22,BROWN,'M2b gravel')
# lane 2: hill/descent
mod(0.5,4.2,1.5,1.22,'#e0e0e0','run-up',tc='k'); mod(2.0,4.2,2.44,1.22,NAVY,'M6 up / S1 crest'); mod(4.44,4.2,1.22,1.22,'#2b5277','top'); mod(5.66,4.2,2.44,1.22,NAVY,'M6 uneven descent'); mod(8.1,4.2,2.0,1.22,'#e0e0e0','run-out + foam',tc='k')
# lane 3: rocks, cross slope, ramp
mod(0.5,2.1,1.0,1.22,'#e0e0e0','run-up',tc='k'); mod(1.5,2.1,2.44,1.22,'#7b7f86','M3 rock garden'); mod(4.6,2.1,2.44,1.22,PURP,'M5 cross-slope'); mod(7.7,2.1,0.3,1.22,'#e7b0b0','',tc='k'); mod(8.0,2.1,2.44,1.22,RED,'M4 ramp 0-30 deg'); mod(10.44,2.1,0.6,1.22,'#ffe0a0','foam',tc='k')
ax.add_patch(Rectangle((0.5,0.3),3.0,1.3,fc='#cfd8dc',ec='k',lw=0.6)); ax.text(2.0,0.95,'operator desk, laptop,\nbase station, charging',ha='center',va='center',fontsize=8)
ax.add_patch(Rectangle((4.0,0.3),2.0,1.3,fc='#cfd8dc',ec='k',lw=0.6)); ax.text(5.0,0.95,'tilt table +\nfriction sled',ha='center',va='center',fontsize=8)
ax.add_patch(Rectangle((6.5,0.3),5.0,1.3,fc='#eee',ec='k',lw=0.6,ls='--')); ax.text(9.0,0.95,'storage rack (modules on edge), gravel bags, wall strips',ha='center',va='center',fontsize=8)
for y in (5.75,3.65): ax.plot([0.2,11.8],[y,y],color='#f2b400',lw=2.5)
for (cx,cy,l) in [(4.3,6.9,'C1'),(5.0,4.8,'C2'),(6.2,2.7,'C3'),(9.6,2.7,'C4')]:
    ax.add_patch(Rectangle((cx-2.0,cy-1.0),4.0,2.0,fill=False,ec=ORANGE,lw=1,ls=':')); ax.text(cx-1.9,cy+0.75,l,color=ORANGE,fontsize=8,weight='bold')
for x,y in [(2.0,6.3),(6.88,6.3),(9.32,6.3),(2.0,4.2),(8.1,4.2),(1.5,2.1),(4.1,2.1),(4.6,2.1),(7.04,2.1)]:
    ax.plot([x,x],[y,y+1.22],color=RED,lw=2)
ax.set_xlim(-0.2,12.2); ax.set_ylim(-0.2,8.2); ax.set_aspect('equal'); ax.set_xticks(range(0,13)); ax.set_yticks(range(0,9)); ax.grid(lw=0.25,color='#ccc')
ax.set_title('Same room, validation-bay mode: the six environments as straight test lanes',loc='left'); ax.set_xlabel('m')
fig.tight_layout(); fig.savefig(out+'layout_bay.png',dpi=200); plt.close()
# ---------- Fig C: cross-sections
fig,axs=plt.subplots(3,2,figsize=(7.4,8.6)); axs=axs.ravel()
def ground(ax,x0,x1): ax.plot([x0,x1],[0,0],color='k',lw=1.5)
ax=axs[0]; ground(ax,-0.1,2.55)
ax.add_patch(Rectangle((0,0),2.44,0.012,fc='#c8a165',ec='k')); ax.add_patch(Rectangle((0,0.012),0.045,0.045,fc='#a07040',ec='k')); ax.add_patch(Rectangle((2.395,0.012),0.045,0.045,fc='#a07040',ec='k'))
xs=np.linspace(0.05,2.39,300); ax.fill_between(xs,0.012,0.042+0.002*np.sin(xs*60),color=BROWN,alpha=0.8)
ax.annotate('screed board notched to 30 mm',(1.2,0.045),(0.7,0.10),fontsize=7.5,arrowprops=dict(arrowstyle='->'))
ax.set_title('M2 gravel tray (2 off), 30 mm deep',loc='left',fontsize=9.5); ax.set_ylim(-0.02,0.18)
ax.text(0,0.15,'12 mm ply base, 2x1 in. battens on edge (45 mm);\n6-12 mm aggregate, ~140 kg per tray; tarp under',fontsize=7.5)
ax=axs[1]; ground(ax,-0.1,2.55); ax.add_patch(Rectangle((0,0),2.44,0.018,fc='#c8a165',ec='k'))
for x in np.arange(0.1,2.44,0.1): ax.plot([x,x],[0,0.018],color='#555',lw=0.5)
for x,h in [(0.3,0.02),(0.6,0.04),(0.9,0.03),(1.2,0.06),(1.5,0.04),(1.8,0.05),(2.1,0.03)]:
    ax.add_patch(MP([(x-0.05,0.018),(x-0.03,0.018+h),(x+0.03,0.018+h),(x+0.05,0.018)],fc='#7b7f86',ec='k'))
ax.set_title('M3 rock garden, M8 T-nut grid 100 mm',loc='left',fontsize=9.5); ax.set_ylim(-0.02,0.18)
ax.text(0,0.15,'18 mm ply; bolt-on blocks 20/30/40/50/60 mm;\nlayout cards RG-1 to RG-3 fix every position',fontsize=7.5)
ax=axs[2]; ground(ax,-0.3,2.6)
for th,c in [(10,'#e7b0b0'),(20,'#d07070'),(30,RED)]:
    t=np.radians(th); ax.plot([0,2.44*np.cos(t)],[0,2.44*np.sin(t)],color=c,lw=3); ax.text(2.44*np.cos(t)+0.05,2.44*np.sin(t),f'{th} deg: rise {2.44*np.sin(t):.2f} m',fontsize=7.5,va='center')
ax.plot([1.6,1.6],[0,0.92],color='#555',lw=1.5,ls='--')
ax.text(-0.3,-0.3,'hinge + 300 mm radiused toe at x = 0; A-frame legs (dashed)\nwith pin holes every 2.5 deg',fontsize=7.5)
ax.set_title('M4 inclined ramp, 2.44 x 1.22 m, 0-30 deg',loc='left',fontsize=9.5); ax.set_ylim(-0.45,1.4); ax.set_xlim(-0.4,3.6); ax.set_aspect('equal')
ax=axs[3]; ground(ax,-0.2,1.5)
for th,c in [(10,'#c8b8e8'),(20,'#9a86c8'),(30,PURP)]:
    t=np.radians(th); ax.plot([0,1.22*np.cos(t)],[0,1.22*np.sin(t)],color=c,lw=3); ax.text(1.22*np.cos(t)+0.04,1.22*np.sin(t),f'{th} deg',fontsize=7.5,va='center')
ax.add_patch(Rectangle((0.03,0.0),0.04,0.03,fc='k'))
ax.text(-0.2,0.85,'car drives along the 2.44 m length (into the page);\n20 mm trip strip on the low edge for tripped roll',fontsize=7.5)
ax.set_title('M5 cross-slope (section across), 0-30 deg',loc='left',fontsize=9.5); ax.set_ylim(-0.1,1.05); ax.set_xlim(-0.25,1.9); ax.set_aspect('equal')
ax=axs[4]; ground(ax,-0.2,6.3)
for h,c,ls in [(0.15,'#9fb6cc','-'),(0.30,NAVY,'-'),(0.43,'#2b5277','--')]:
    ax.plot([0,2.44,3.66,6.1],[0,h,h,0],color=c,lw=2,ls=ls,label=f'top {h:.2f} m: ramps {np.degrees(np.arctan(h/2.44)):.1f} deg')
for x in np.arange(3.9,6.0,0.3):
    hh=0.30*(6.1-x)/2.44; ax.add_patch(Circle((x,hh),0.025,fc=ORANGE,ec='k',lw=0.4))
ax.text(3.9,0.5,'bolt-on bump strips\n20-40 mm (descent)',fontsize=7.5); ax.text(0.0,0.5,'smooth face:\ncrest / landing (S1)',fontsize=7.5)
ax.legend(fontsize=7,frameon=False,loc='upper left',ncol=1)
ax.set_title('M6 hill / bridge (side view), 6.1 m',loc='left',fontsize=9.5); ax.set_ylim(-0.03,0.85)
ax=axs[5]; ground(ax,-0.1,4.2)
segs=[(0,1.0,'#d98c5f','carpet'),(1.0,2.0,'#8b6b4a','coir'),(2.0,3.0,BROWN,'gravel'),(3.0,4.0,'#c9a227','vinyl')]
for a_,b_,c,t in segs: ax.add_patch(Rectangle((a_,0),b_-a_,0.012 if t!='gravel' else 0.045,fc=c,ec='k',lw=0.5)); ax.text((a_+b_)/2,0.06,t,ha='center',fontsize=7.5)
for x in (1.0,2.0,3.0): ax.add_patch(MP([(x-0.15,0),(x,0.012),(x+0.15,0)],fc='#555',ec='none'))
ax.text(0,0.095,'feathered 150 mm edges keep steps <= 7 mm (ICRA 2026);\ngravel tray gets 1:6 entry wedges',fontsize=7.5)
ax.set_title('S2 surface-transition strip, 4 x 1.2 m',loc='left',fontsize=9.5); ax.set_ylim(-0.02,0.13)
for a in axs: a.set_xlabel('m (vertical scale exaggerated unless equal axes)',fontsize=7.5); a.tick_params(labelsize=7.5)
fig.tight_layout(h_pad=1.0); fig.savefig(out+'sections.png',dpi=200); plt.close()
# ---------- Fig D: physics envelopes
fig,axs=plt.subplots(1,2,figsize=(7.4,3.2))
ax=axs[0]; mu=np.linspace(0.2,1.1,100)
ax.plot(mu,np.degrees(np.arctan(mu)),color=NAVY,lw=2,label='4WD ideal: tan(theta) = mu')
ax.plot(mu,np.degrees(np.arctan(0.55*mu)),color=ORANGE,lw=2,ls='--',label='2WD, 55% on driven axle')
for m,lab in [(0.5,'gravel ~0.5'),(0.6,'turf ~0.6'),(0.9,'carpet ~0.9')]:
    ax.axvline(m,color=GREY,lw=0.7,ls=':'); ax.text(m+0.01,3,lab,rotation=90,fontsize=7.5,color=GREY)
ax.axhspan(0,30,color=LT,alpha=0.5); ax.text(0.22,31,'M4 range 0-30 deg',fontsize=8,color=TEAL)
ax.set_xlabel('surface friction mu (VERIFY with sled test)'); ax.set_ylabel('max climbable angle (deg)'); ax.set_ylim(0,50); ax.legend(fontsize=7.5,frameon=False,loc='upper left'); ax.set_title('Climb limit vs grip',loc='left')
ax=axs[1]; h=np.linspace(15,80,100); Lw=324
ax.plot(h,np.degrees(2*np.arctan(2*h/Lw)),color=NAVY,lw=2,label='crest break-over, wheelbase 324 mm')
for ov,c in [(100,TEAL),(150,ORANGE)]:
    ax.plot(h,np.degrees(np.arctan(h/ov)),color=c,lw=1.5,ls='--',label=f'approach, bumper {ov} mm ahead of tyre')
for a,lab in [(7.1,'M6 0.30 m'),(10.2,'M6 0.43 m'),(20,'M4 20 deg')]:
    ax.axhline(a,color=GREY,lw=0.7,ls=':'); ax.text(16,a+0.6,lab,fontsize=7.5,color=GREY)
ax.set_xlabel('clearance or bumper lower edge (mm), VERIFY'); ax.set_ylabel('max angle change (deg)'); ax.set_ylim(0,45); ax.legend(fontsize=7,frameon=False,loc='upper left'); ax.set_title('Slash geometry vs module angles',loc='left')
fig.tight_layout(); fig.savefig(out+'physics.png',dpi=200); plt.close()
# ---------- Fig E: instrumentation diagram
fig,ax=plt.subplots(figsize=(7.4,4.3)); ax.axis('off'); ax.set_xlim(0,100); ax.set_ylim(0,60)
def box(x,y,w,h,t,fc=LT,ec=NAVY,fs=8):
    ax.add_patch(FancyBboxPatch((x,y),w,h,boxstyle='round,pad=0.4',fc=fc,ec=ec,lw=1)); ax.text(x+w/2,y+h/2,t,ha='center',va='center',fontsize=fs)
def arr(a,b,c=NAVY,ls='-'):
    ax.add_patch(FancyArrowPatch(a,b,arrowstyle='-|>',mutation_scale=9,color=c,lw=1,ls=ls))
box(2,45,24,12,'CAR (Jetson Orin Nano)\nD435i RGB-D + IMU, BNO085,\nencoders, VESC telemetry\nrosbag2 (MCAP) on NVMe',fc='#fdf3dc',ec=ORANGE)
box(2,25,24,11,'Track fiducials\nAprilTag boards at\nsurveyed poses (lab only)',fc='#eef3e8',ec=GREEN)
box(2,4,24,11,'Reference survey\nP1-P8, module poses,\nas-built height grid',fc='#eef3e8',ec=GREEN)
box(38,34,24,9,'Overhead cameras C1-C4\nglobal shutter, tag on car roof',fc=LT)
box(38,23,24,8,'Timing gates G0-G2\nIR beam + ESP32 (ESP-NOW)',fc=LT)
box(38,12,24,8,'Fixtures: inclinometer, friction\nsled, lux meter, tilt table',fc=LT)
box(38,2,24,7,'Lighting: blackout + LED floods',fc=LT)
box(74,30,24,22,'LAB PC / base station\nchrony time server\nAprilTag tracker node\ngate node, run logger\nFoxglove / PlotJuggler',fc='#e3e8f0')
box(74,3,24,20,'Run archive\nbag + sidecar YAML\n(commit, config, mu,\nlux, module settings)\n-> metrics script -> R7',fc='#e3e8f0')
arr((26.5,53),(73.5,48),ORANGE); ax.text(50,53.5,'Wi-Fi: chrony sync, live topics; bag copied after run',fontsize=7,color=ORANGE,ha='center')
arr((62.5,38.5),(73.5,40)); arr((62.5,27),(73.5,36)); arr((62.5,16),(73.5,32),ls='--')
arr((86,29.5),(86,23.5))
arr((14,36.5),(14,44.5),GREEN); ax.text(15,39.5,'car camera sees tags:\nVIO drift check',fontsize=7,color=GREEN)
arr((14,15.5),(14,24.5),GREEN); ax.text(15,18.5,'tag and module poses\nin one track frame',fontsize=7,color=GREEN)
arr((26.5,9),(37.5,36),GREEN,ls='--'); ax.text(27,27.5,'camera\nextrinsics\nfrom P1-P8',fontsize=7,color=GREEN)
ax.text(50,58.5,'One clock (lab PC) and one frame (surveyed track frame) for every measurement',fontsize=7.5,ha='center',style='italic')
fig.tight_layout(); fig.savefig(out+'instr.png',dpi=200); plt.close()
# ---------- Fig F: gantt
tasks=[('Room confirmed, survey points P1-P8, floor mu',dt.date(2026,12,14),dt.date(2026,12,24),GREEN),
('Race loop walls (B3), S2 flat patches, G0 phone timing',dt.date(2026,12,21),dt.date(2027,1,10),GREEN),
('Overhead camera v0 + AprilTag tracker, rosbag naming',dt.date(2027,1,2),dt.date(2027,1,14),TEAL),
('Car1 flat-floor runs (no 3D modules)',dt.date(2027,1,5),dt.date(2027,1,31),RED),
('M1, M6 at 0.15 m, ESP32 gates G0-G2, blackout',dt.date(2027,1,10),dt.date(2027,1,28),NAVY),
('Stock Slash Config A low-speed laps (V1b)',dt.date(2027,1,20),dt.date(2027,1,31),RED),
('M2, M3, M4, M5 built; M6 bump strips',dt.date(2027,1,25),dt.date(2027,2,15),NAVY),
('Characterise modules: mu, angles, as-built twin',dt.date(2027,2,10),dt.date(2027,2,20),TEAL),
('TRACK FREEZE for A/B (R7 procedures)',dt.date(2027,2,21),dt.date(2027,3,9),ORANGE),
('Registration video set-up (V5)',dt.date(2027,3,10),dt.date(2027,3,15),GREY),
('Scenario upgrades: 0.43 m bridge, H2H width, open borders',dt.date(2027,3,16),dt.date(2027,4,15),NAVY),
('Re-layout to organiser track once published (Apr 20 orientation)',dt.date(2027,4,20),dt.date(2027,4,30),PURP),
('Endurance and torture sessions (R3/R7)',dt.date(2027,4,1),dt.date(2027,4,30),RED)]
fig,ax=plt.subplots(figsize=(7.4,3.9))
for i,(t,a,b,c) in enumerate(tasks):
    ax.barh(i,(b-a).days,left=matplotlib.dates.date2num(a),color=c,height=0.6)
ax.set_yticks(range(len(tasks))); ax.set_yticklabels([t[0] for t in tasks],fontsize=7.5); ax.invert_yaxis()
for d,lab in [(dt.date(2026,12,20),'V0'),(dt.date(2027,1,15),'V1'),(dt.date(2027,1,31),'V1b'),(dt.date(2027,2,5),'V2'),(dt.date(2027,2,20),'V3'),(dt.date(2027,3,10),'V4'),(dt.date(2027,3,15),'V5'),(dt.date(2027,4,30),'V6')]:
    x=matplotlib.dates.date2num(d); ax.axvline(x,color=GREY,lw=0.7,ls='--'); ax.text(x,-1.0,lab,fontsize=7.5,ha='center',color=NAVY,weight='bold')
ax.xaxis_date(); ax.xaxis.set_major_formatter(matplotlib.dates.DateFormatter('%d %b')); ax.tick_params(axis='x',labelsize=7.5)
ax.set_ylim(len(tasks)-0.4,-1.5)
fig.tight_layout(); fig.savefig(out+'gantt.png',dpi=200); plt.close()
print('ok')
