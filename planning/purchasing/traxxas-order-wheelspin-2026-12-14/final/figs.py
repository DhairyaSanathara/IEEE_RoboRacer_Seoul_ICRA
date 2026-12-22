import matplotlib; matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch, Rectangle, Wedge, Circle
import numpy as np
NAVY='#1F3864'; O='fig/'
def box(ax,x,y,w,h,t,fc='#e8f0fa',ec=NAVY,fs=8,bold=False):
    ax.add_patch(FancyBboxPatch((x,y),w,h,boxstyle='round,pad=0.02,rounding_size=0.05',fc=fc,ec=ec,lw=1.1))
    ax.text(x+w/2,y+h/2,t,ha='center',va='center',fontsize=fs,weight='bold' if bold else 'normal')
def arr(ax,x1,y1,x2,y2,c='k',lw=1.5,t=None,fs=7,ls='-',off=0.0):
    ax.annotate('',xy=(x2,y2),xytext=(x1,y1),arrowprops=dict(arrowstyle='->',color=c,lw=lw,ls=ls,shrinkA=2,shrinkB=2))
    if t: ax.text((x1+x2)/2,(y1+y2)/2+off,t,fontsize=fs,color=c,ha='center',va='center',bbox=dict(fc='white',ec='none',pad=0.6))
def save(f,n): f.savefig(O+n,dpi=140,bbox_inches='tight'); plt.close(f)
def car_outline(ax):
    ax.add_patch(Rectangle((0,-148),568,296,fc='#f6f6f6',ec='#999',ls='--',lw=1))
    ax.add_patch(Rectangle((568,-110),50,220,fc='#ffd27f',ec='#b07a00'))
    ax.text(593,0,'EVA bumper 50 mm',ha='center',va='center',fontsize=7,rotation=90)
    for x in (95,475):
        for y in (-125,125): ax.add_patch(Rectangle((x-55,y-22),110,44,fc='#3a3a3a',ec='k'))
    ax.text(95,-170,'REAR axle',ha='center',fontsize=7.5); ax.text(475,-170,'FRONT axle (steering)',ha='center',fontsize=7.5)
    ax.annotate('',xy=(690,0),xytext=(630,0),arrowprops=dict(arrowstyle='->',lw=2)); ax.text(660,12,'forward',fontsize=7.5,ha='center')
# ---- 1a chassis level
f,ax=plt.subplots(figsize=(11,6)); ax.set_xlim(-20,700); ax.set_ylim(-190,190); ax.set_aspect('equal'); ax.axis('off')
ax.set_title('Figure 1a. Chassis level, top view (schematic, mm). Drive side = red, compute side = blue',fontsize=11,weight='bold',color=NAVY)
car_outline(ax)
ax.add_patch(Rectangle((150,-10),300,20,fc='#9fb6d6',ec='#557')); ax.text(300,-22,'centre driveshaft TRX6855',ha='center',fontsize=7)
ax.add_patch(Rectangle((372,-16),22,32,fc='#e7c27d',ec='k')); ax.text(383,26,'S1 collar + hall',ha='center',fontsize=7)
box(ax,175,35,55,50,'spur 54T\n+ S2 hall',fc='#cfcfcf',fs=6.5)
box(ax,175,90,55,40,'Velineon\n3500',fc='#f8c9c9',fs=6.5)
box(ax,240,-115,190,60,'DRIVE PACK 3S 5200 mAh\n(battery bay, strap)',fc='#f8c9c9',fs=7.5)
box(ax,245,35,110,60,'VESC 6.7 PRO\nanti-spark switch',fc='#f8c9c9',fs=7)
box(ax,365,35,60,45,'UBEC 5 V\n+ 5 A fuse',fc='#f8c9c9',fs=6.5)
box(ax,445,-55,55,110,'steering\nservo\n2075',fc='#ddd',fs=7)
box(ax,20,-60,60,120,'rear\ndiff',fc='#ddd',fs=7); box(ax,515,-45,45,90,'front\ndiff',fc='#ddd',fs=7)
ax.text(0,-188,'Positions follow the stock Slash layout (battery in the centre bay, motor/spur at the rear right). Measure on the real car before printing brackets.',fontsize=7,color='#555')
save(f,'f1a_chassis.png')
# ---- 1b deck level
f,ax=plt.subplots(figsize=(11,6)); ax.set_xlim(-20,700); ax.set_ylim(-190,190); ax.set_aspect('equal'); ax.axis('off')
ax.set_title('Figure 1b. Deck level (laser-cut acrylic deck on standoffs), top view',fontsize=11,weight='bold',color=NAVY)
car_outline(ax)
ax.add_patch(Rectangle((60,-100),440,200,fc='#eef3fb',ec=NAVY,lw=1.2)); ax.text(65,88,'acrylic deck',fontsize=7,color=NAVY)
box(ax,80,-90,120,75,'COMPUTE PACK\n3S 2500 (JST)\n+ 5 A fuse',fc='#d6e6fb',fs=7)
box(ax,80,5,120,85,'SIGNATURE BOX\n12 x 12 cm\n(rule: 10-30 cm high)\nBosch board inside',fc='#fff3c4',fs=7)
box(ax,215,-90,135,95,'JETSON NANO\n+ 40 mm fan',fc='#d6e6fb',fs=8,bold=True)
box(ax,215,15,95,75,'STM32\nNucleo-F401RE',fc='#d6e6fb',fs=7)
box(ax,320,15,70,75,'FS-iA10B\nreceiver\n+ RC relay',fc='#e5e5e5',fs=6.5)
box(ax,365,-90,90,60,'BNO085\n(spare IMU)',fc='#e5e5e5',fs=6.5)
box(ax,465,-45,40,90,'mast\nfoot',fc='#d6e6fb',fs=6.5)
ax.add_patch(Wedge((505,0),150,-43.5,43.5,fc='#2e7d32',alpha=0.12)); ax.text(560,60,'D435i #1 depth FOV 87°',fontsize=7,color='#2e7d32')
box(ax,490,-30,30,60,'D435i\n#1',fc='#c8e6c9',fs=6)
box(ax,10,-25,40,50,'URM37\nrear',fc='#e5e5e5',fs=6)
ax.add_patch(Wedge((10,0),90,165,195,fc='#888',alpha=0.15))
box(ax,420,105,95,30,'status LED (top)',fc='#e8f5e9',fs=6.5)
ax.text(0,-188,'D435i #2: team decision 13 Dec = one front camera until gate V4; #2 is the spare / later rear camera. Compute pack and all boards are strapped or screwed to the deck.',fontsize=7,color='#555')
save(f,'f1b_deck.png')
# ---- 1c side view
f,ax=plt.subplots(figsize=(11,4.2)); ax.set_xlim(-20,700); ax.set_ylim(-10,430); ax.set_aspect('equal'); ax.axis('off')
ax.set_title('Figure 1c. Side view with the rule limits',fontsize=11,weight='bold',color=NAVY)
ax.plot([-20,700],[400,400],'r--',lw=1); ax.text(0,405,'height limit 400 mm',color='r',fontsize=7.5)
ax.add_patch(Rectangle((80,100),120,200,fc='none',ec='#b8860b',lw=0)); 
ax.fill_between([80,200],100,300,color='#fff3c4',alpha=0.6); ax.text(140,200,'signature box\nzone 100-300 mm\nabove ground',ha='center',fontsize=7)
for x in (95,475): ax.add_patch(Circle((x,55),55,fc='#3a3a3a'))
ax.add_patch(Rectangle((20,40),548,40,fc='#ccc',ec='k')); ax.text(300,55,'Slash chassis + suspension',ha='center',fontsize=7)
ax.add_patch(Rectangle((60,95),440,6,fc=NAVY)); ax.text(300,108,'acrylic deck',fontsize=7,ha='center',color=NAVY)
ax.add_patch(Rectangle((215,101),135,30,fc='#d6e6fb',ec='k')); ax.text(282,116,'Jetson',fontsize=7,ha='center')
ax.add_patch(Rectangle((480,101),12,140,fc='#888')); ax.add_patch(Rectangle((470,240),35,25,fc='#c8e6c9',ec='k')); ax.text(530,250,'D435i #1 (~250 mm)',fontsize=7)
ax.add_patch(Rectangle((568,30),50,60,fc='#ffd27f',ec='#b07a00')); ax.text(593,95,'bumper',fontsize=7,ha='center')
ax.plot([0,618],[-5,-5],'k',lw=0.8); ax.text(300,-2,'length ~618 mm (limit 511-625)',fontsize=7,ha='center',va='bottom')
ax.text(-15,330,'Camera height and box height are design targets: MEASURE.',fontsize=7,color='#555')
save(f,'f1c_side.png')
# ---- 2 power tree
f,ax=plt.subplots(figsize=(11,6.5)); ax.set_xlim(0,11); ax.set_ylim(0,7); ax.axis('off')
ax.set_title('Figure 2. Power tree: two isolated batteries, one common ground point',fontsize=11,weight='bold',color=NAVY)
box(ax,0.2,5.2,2.2,1.1,'DRIVE PACK\nBonka 3S 5200 45C\n57.7 Wh, XT60',fc='#f8c9c9',fs=8,bold=True)
box(ax,0.2,1.2,2.2,1.1,'COMPUTE PACK\nPro-Range 3S 2500 3C\n27.8 Wh, JST-BEC',fc='#d6e6fb',fs=8,bold=True)
box(ax,3.1,5.5,2.4,0.9,'VESC anti-spark switch\n(300 A) + kill relay loop',fc='#f8c9c9',fs=7.5)
box(ax,6.0,5.5,2.0,0.9,'VESC 6.7 PRO\n60 A cont, limit ~85-90 A',fc='#f8c9c9',fs=7.5)
box(ax,8.6,5.5,2.1,0.9,'Velineon 3500\nmotor',fc='#f8c9c9',fs=8)
box(ax,3.1,4.0,2.4,0.8,'5 A blade fuse',fc='#fff3c4',fs=7.5); box(ax,6.0,4.0,2.0,0.8,'UBEC 5 V / 7 A',fc='#f8c9c9',fs=7.5); box(ax,8.6,4.0,2.1,0.8,'steering servo 2075',fc='#ddd',fs=7.5)
box(ax,3.1,1.4,2.4,0.8,'XT60/JST lead\n+ 5 A blade fuse',fc='#fff3c4',fs=7.5)
box(ax,6.0,1.2,2.0,1.2,'Bosch BFMC\npower board\n(VERIFY 3S input,\n5 V current)',fc='#d6e6fb',fs=7.5)
box(ax,8.6,2.3,2.1,0.6,'Jetson Nano 5 V, 10 W',fc='#d6e6fb',fs=7.5); box(ax,8.6,1.5,2.1,0.6,'STM32 + sensors 5 V/3.3 V',fc='#d6e6fb',fs=7.5); box(ax,8.6,0.7,2.1,0.6,'2 x D435i via Jetson USB',fc='#d6e6fb',fs=7.5)
arr(ax,2.4,5.9,3.1,5.95,'#c00',t='12 AWG'); arr(ax,5.5,5.95,6.0,5.95,'#c00'); arr(ax,8.0,5.95,8.6,5.95,'#c00',t='3 phases\n12 AWG',off=0.35)
arr(ax,1.3,5.2,3.1,4.4,'#c00',t='18-20 AWG'); arr(ax,5.5,4.4,6.0,4.4,'#c00'); arr(ax,8.0,4.4,8.6,4.4,'#c00')
arr(ax,2.4,1.75,3.1,1.8,NAVY,t='17 AWG'); arr(ax,5.5,1.8,6.0,1.8,NAVY)
for y in (2.6,1.8,1.0): arr(ax,8.0,1.8,8.6,y,NAVY)
ax.plot([0.5,10.5],[3.35,3.35],color='#555',lw=1,ls=':'); ax.text(5.5,3.45,'ONE common ground point (star) so the servo/VESC signals share a reference; no other path between the two sides',ha='center',fontsize=7.5,color='#333')
ax.text(0.2,0.15,'Why two packs: motor current surges (tens of amps) sag the drive pack voltage; on a shared pack that dip can reset the Jetson. Separate packs remove that coupling.',fontsize=7.5,color='#333')
save(f,'f2_power.png')
# ---- 3 data flow
f,ax=plt.subplots(figsize=(11,6.5)); ax.set_xlim(0,11); ax.set_ylim(0,7); ax.axis('off')
ax.set_title('Figure 3. Data flow: heavy data goes straight to the Jetson, the STM32 only does real-time I/O',fontsize=11,weight='bold',color=NAVY)
box(ax,4.2,3.0,2.6,1.6,'JETSON NANO\nperception, VIO,\nplanning, control\n(ROS 2)',fc='#d6e6fb',fs=9,bold=True)
box(ax,0.2,5.6,2.4,0.9,'D435i #1 (front)\ndepth + RGB + IMU',fc='#c8e6c9',fs=7.5); box(ax,0.2,4.4,2.4,0.9,'D435i #2 (spare/rear)',fc='#c8e6c9',fs=7.5)
box(ax,0.2,3.1,2.4,0.9,'VESC: rpm, current,\nvoltage (USB)',fc='#f8c9c9',fs=7.5)
box(ax,0.2,1.6,2.4,0.9,'512 GB microSD\n(OS + logs)',fc='#eee',fs=7.5)
arr(ax,2.6,6.05,4.2,4.4,'#2e7d32',t='USB 3: ~0.35 Gb/s',off=0.15); arr(ax,2.6,4.85,4.2,4.0,'#2e7d32',t='USB 3'); arr(ax,2.6,3.55,4.2,3.5,'#c00',t='USB'); arr(ax,4.2,3.2,2.6,2.05,'#555',t='UHS-I ~ up to 90 MB/s')
box(ax,8.0,2.2,2.8,1.5,'STM32 F401RE\n100 Hz loop,\n100 ms watchdog',fc='#d6e6fb',fs=8.5,bold=True)
arr(ax,6.8,3.4,8.0,3.4,NAVY,t='steer/throttle cmd',off=0.2); arr(ax,8.0,2.6,6.8,3.1,NAVY,t='32 B @100 Hz',off=-0.25)
for i,(t,c) in enumerate([('hall S1 (front shaft)','#e7c27d'),('hall S2 (spur gear)','#e7c27d'),('2 x voltage sensor','#fde2e2'),('URM37 rear range','#eee'),('FS-iA10B receiver','#eee')]):
    y=6.5-i*0.5; box(ax,7.2,y,2.0,0.4,t,fc=c,fs=6.8); arr(ax,9.2,y+0.2,9.6,3.7,'#555',lw=0.8)
box(ax,8.0,0.5,1.3,0.8,'servo PWM',fc='#ddd',fs=7.5); box(ax,9.5,0.5,1.3,0.8,'VESC cmd\n+ LED',fc='#ddd',fs=7.5)
arr(ax,8.9,2.2,8.65,1.3,'#333'); arr(ax,9.9,2.2,10.15,1.3,'#333')
ax.text(0.2,0.2,'STM32 link load: 32 bytes x 100 Hz = 3.2 kB/s = 25.6 kbit/s, about 3% of a 921,600 baud serial link. Two D435i at 848x480 depth + 640x480 colour, 30 fps: about 0.7 Gb/s of the Nano USB 3 hub (5 Gb/s shared).',fontsize=7.3)
save(f,'f3_data.png')
# ---- 4 kill chain
f,ax=plt.subplots(figsize=(11,5.2)); ax.set_xlim(0,11); ax.set_ylim(0,5.4); ax.axis('off')
ax.set_title('Figure 4. Kill chain: three independent ways to stop the car',fontsize=11,weight='bold',color=NAVY)
box(ax,0.2,3.9,2.4,0.9,'Marshal / team\nflips FS-i6X switch',fc='#fff3c4',fs=8)
box(ax,3.2,3.9,2.4,0.9,'Layer 1: STM32 reads\nthe channel, commands\nzero current to VESC',fc='#d6e6fb',fs=7.5)
box(ax,3.2,2.4,2.4,0.9,'Layer 2: Jetson silent\n> 100 ms -> STM32\nwatchdog = neutral',fc='#d6e6fb',fs=7.5)
box(ax,3.2,0.9,2.4,0.9,'Layer 3: RC relay opens\nthe VESC anti-spark\nswitch loop',fc='#f8c9c9',fs=7.5)
box(ax,6.6,2.4,1.9,0.9,'VESC output off\nmotor coasts/brakes',fc='#f8c9c9',fs=7.5); box(ax,9.0,2.4,1.8,0.9,'CAR STOPPED\nLED red',fc='#ffcdd2',fs=8,bold=True)
arr(ax,2.6,4.35,3.2,4.35); arr(ax,1.4,3.9,3.2,1.35,ls='--',t='same switch,\nseparate receiver output',fs=6.5)
for y in (4.35,2.85): arr(ax,5.6,y,6.6,2.85)
arr(ax,5.6,1.35,6.6,2.7,'#c00'); arr(ax,8.5,2.85,9.0,2.85)
ax.text(0.2,0.2,'Layer 3 works even if both computers hang. Test all three before every session (checklist in section 11).',fontsize=7.5)
save(f,'f4_kill.png')
# ---- 5 torque vs current
f,ax=plt.subplots(figsize=(8,4.2)); I=np.linspace(0,120,200); Kt=60/(2*np.pi*3500)
ax.plot(I,Kt*I,lw=2,label='Velineon 3500: T = Kt x I, Kt = 0.00273 N·m/A')
ax.axhline(0.237,color='orange',ls='--',label='rule 0.237 N·m'); ax.axhline(0.237*1.1,color='r',ls='--',label='rule +10% = 0.261 N·m')
for i,c in ((86.9,'orange'),(95.6,'r')): ax.axvline(i,color=c,lw=0.8,ls=':')
ax.axvspan(80,90,color='g',alpha=0.15,label='planned VESC limit 80-90 A')
ax.set_xlabel('motor current (A)'); ax.set_ylabel('torque (N·m)'); ax.set_title('Figure 5. Torque rule vs motor current (ideal Kt from Kv)',color=NAVY,weight='bold'); ax.legend(fontsize=7.5); ax.grid(alpha=0.3)
save(f,'f5_torque.png')
# ---- 6 charging gantt
f,ax=plt.subplots(figsize=(9,3.4))
jobs=[('Ch A','Drive 1',0,80),('Ch B','Drive 2',0,80),('Ch A','Drive 3',80,160),('Ch B','Drive 4',80,160),('Ch A','Compute 1',160,220),('Ch B','Compute 2',160,220)]
for ch,n,s,e in jobs:
    y=1 if ch=='Ch A' else 0; ax.barh(y,e-s,left=s,color='#f8c9c9' if 'Drive' in n else '#d6e6fb',ec='k'); ax.text((s+e)/2,y,n,ha='center',va='center',fontsize=8)
ax.set_yticks([0,1]); ax.set_yticklabels(['T100 channel B','T100 channel A']); ax.set_xlabel('minutes (ESTIMATE: 50 W per channel, packs from ~20%)')
ax.set_title('Figure 6. One SkyRC T100 charges all 6 packs in about 3.7 h',color=NAVY,weight='bold'); ax.grid(axis='x',alpha=0.3)
save(f,'f6_charge.png')
# ---- 7 spares failure map
f,ax=plt.subplots(figsize=(11,5.6)); ax.set_xlim(0,11); ax.set_ylim(0,6); ax.axis('off')
ax.set_title('Figure 7. Failure tree: what breaks, and which spare fixes it',fontsize=11,weight='bold',color=NAVY)
box(ax,0.2,2.6,1.8,0.9,'Wall hit /\nroll-over',fc='#ffcdd2',fs=9,bold=True)
groups=[(5.1,'Front corner','arms 3655X, caster 6832, steering 6837,\npins 6834, camber 3643, link 7438, servo saver 6845X'),
        (4.1,'Rear corner','arms 3655X, carriers 1952, camber 3644,\nhubs 1654, axle pins 2754, stub axle 6753'),
        (3.1,'Towers / bulkheads','6838, 6839, 7429, 7430X'),
        (2.1,'Body / shocks','latches 6966/6967, rod ends 5525/5469,\nrebuild 7463, oil 5034'),
        (1.1,'Driveline (wear)','spur 3956R, pinions 3944X/3945X, diff gears 6882X,\ngaskets 5381, CV kit 6757, pins 9059X, stub axle 6754, shaft 6855, bearings 5116'),
        (0.1,'Electrical','servo gears 2072X, spare Velineon 3351R, fuses, XT60 plugs, 12 AWG wire')]
for y,h,t in groups:
    box(ax,2.8,y,2.0,0.75,h,fc='#e8f0fa',fs=8); box(ax,5.2,y,5.6,0.75,t,fc='#fafafa',fs=7.2); arr(ax,2.0,3.05,2.8,y+0.37,'#888',lw=1); arr(ax,4.8,y+0.37,5.2,y+0.37,'#888',lw=1)
save(f,'f7_spares.png')
# ---- 8 budget
import json,sys
sys.path.insert(0,'.')
from data5 import *
t=totals()
f,ax=plt.subplots(figsize=(9,3.2))
cats={}
for r in UK: cats['UK: '+r['g']]=cats.get('UK: '+r['g'],0)+r['q']*r['p']/1.2*GBP
cats['VESC (Flipsky)']=t['fl_inr']
for x in IN: cats['India: '+x['g']]=cats.get('India: '+x['g'],0)+x['q']*x['p']
items=sorted(cats.items(),key=lambda a:-a[1])
ax.barh([k for k,_ in items][::-1],[v for _,v in items][::-1],color=NAVY)
for i,(k,v) in enumerate(items[::-1]): ax.text(v+500,i,f'₹{v:,.0f}',va='center',fontsize=7.5)
ax.set_title('Figure 8. Where the ₹2,00,000 net goes',color=NAVY,weight='bold'); ax.tick_params(labelsize=7.5); ax.set_xlim(0,max(cats.values())*1.18)
save(f,'f8_budget.png')
# ---- 9 tyre decision
f,ax=plt.subplots(figsize=(11,4.2)); ax.set_xlim(0,11); ax.set_ylim(0,4.4); ax.axis('off')
ax.set_title('Figure 9. Choosing race tyres from a measured friction coefficient',fontsize=11,weight='bold',color=NAVY)
box(ax,0.2,1.7,2.2,1.0,'Tilt test on the\nreal track surface:\nμ = tan(slip angle)',fc='#fff3c4',fs=8)
box(ax,3.2,3.1,2.4,0.8,'μ low (dusty, smooth)',fs=8); box(ax,3.2,1.8,2.4,0.8,'μ medium',fs=8); box(ax,3.2,0.5,2.4,0.8,'μ high (grippy, ramps)',fs=8)
box(ax,6.4,3.1,4.4,0.8,'Uphill (F) for traction, keep Groove (E) for tests',fs=7.5); box(ax,6.4,1.8,4.4,0.8,'Maglev: practice set C, NEW set D for the race',fs=7.5); box(ax,6.4,0.5,4.4,0.8,'Groove (E) or stock BFG (A/B) to avoid roll-over',fs=7.5)
for y in (3.5,2.2,0.9): arr(ax,2.4,2.2,3.2,y); arr(ax,5.6,y,6.4,y)
save(f,'f9_tyres.png')
print('ok')
