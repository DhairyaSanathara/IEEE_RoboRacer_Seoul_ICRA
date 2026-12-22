import matplotlib; matplotlib.use('Agg')
import matplotlib.pyplot as plt, numpy as np
from matplotlib.patches import Rectangle
import datetime as dt
NAVY='#17304d'; TEAL='#1a7f8e'; ORANGE='#c8761a'; GREY='#8a96a3'; RED='#b23a3a'; LT='#dcedf1'
plt.rcParams.update({'font.family':'Carlito','font.size':10,'axes.edgecolor':'#555','axes.titleweight':'bold','axes.titlesize':11,'axes.spines.top':False,'axes.spines.right':False})
out='/tmp/r4/R3/build/fig/'
# 1 envelope
fig,ax=plt.subplots(figsize=(7.2,3.6))
ax.add_patch(Rectangle((-312.4,-162.8),624.8,325.6,fc=LT,ec=TEAL,lw=1.2,label='Rule band: max 625 x 326 mm'))
ax.add_patch(Rectangle((-255.6,-133.2),511.2,266.4,fc='white',ec=TEAL,lw=1.2,ls='--',label='Rule band: min 511 x 266 mm'))
cars=[('Car1 Reely Deathwatcher EVO RTR 420 x 195',420,195,RED),('Car1 BFMC CAD (STL) 349 x 194',349,194,ORANGE),('Slash 4x4 VXL 568 x 296',568,296,NAVY),('RR27 rev D 598 x 298 (incl. foam)',598,298,TEAL)]
for n,l,w,c in cars:
    ax.add_patch(Rectangle((-l/2,-w/2),l,w,fill=False,ec=c,lw=1.8,label=n))
ax.set_xlim(-340,340);ax.set_ylim(-180,180);ax.set_aspect('equal');ax.set_xlabel('length (mm)');ax.set_ylabel('width (mm)')
ax.legend(loc='center left',bbox_to_anchor=(1.01,0.5),fontsize=8.5,frameon=False)
ax.set_title('Top-view footprint vs the 3.2026-draft size band')
fig.tight_layout();fig.savefig(out+'envelope.png',dpi=220);plt.close()
# 2 torque vs current
fig,ax=plt.subplots(figsize=(7,3.4))
I=np.linspace(0,130,200)
for kv,c,lab in [(1800,RED,'QuicRun Fusion SE 1800 KV (Car1)'),(3300,ORANGE,'3300 KV class'),(3500,NAVY,'Velineon 3500')]:
    ax.plot(I,9.549/kv*I,c=c,lw=2,label=lab+' (ideal Kt = 9.549/KV)')
    ax.plot(I,8.3/kv*I,c=c,lw=1,ls=':')
ax.axhline(0.2607,c=TEAL,lw=1.5); ax.text(2,0.272,'Cap 0.237 N·m +10% = 0.2607 N·m',color=TEAL,fontsize=9)
ax.axvline(40,c=GREY,lw=0.8,ls='--');ax.text(41,0.03,'Fusion SE 40 A cont.',fontsize=8,color=GREY)
ax.axvline(120,c=GREY,lw=0.8,ls='--');ax.text(121,0.03,'120 A peak',fontsize=8,color=GREY)
ax.axvline(65,c=NAVY,lw=0.8,ls='--');ax.text(66,0.55,'Velineon 65 A const.',fontsize=8,color=NAVY)
ax.axvline(80,c=TEAL,lw=0.8,ls='--');ax.text(81,0.49,'VESC 6 80 A cont.',fontsize=8,color=TEAL)
ax.plot([49.1],[0.2607],'o',c=RED);ax.annotate('1800 KV hits cap at ~49 A',(49.1,0.2607),(60,0.42),fontsize=8.5,arrowprops=dict(arrowstyle='->',color=RED))
ax.plot([95.5],[0.2607],'o',c=NAVY);ax.annotate('3500 KV hits cap at ~96 A',(95.5,0.2607),(98,0.12),fontsize=8.5,arrowprops=dict(arrowstyle='->',color=NAVY))
ax.set_xlabel('phase current (A)');ax.set_ylabel('shaft torque (N·m)');ax.set_ylim(0,0.7);ax.set_xlim(0,130)
ax.legend(fontsize=8,frameon=False,loc='upper left');ax.set_title('Motor torque vs current (dotted = the 8.3/KV convention the rule figure implies)')
fig.tight_layout();fig.savefig(out+'torque.png',dpi=220);plt.close()
# 3 rollover
fig,ax=plt.subplots(figsize=(7,3.2))
h=np.linspace(40,140,100)
for t,c,lab in [(150.5,RED,'Car1 track ~150 mm (BFMC CAD)'),(281,ORANGE,'Fiesta track 281 mm'),(296,NAVY,'Slash / RR27 track 296 mm')]:
    ax.plot(h,t/(2*h),c=c,lw=2,label=lab)
ax.axhspan(0.4,0.6,color=LT,alpha=0.9);ax.text(126,0.47,'turf μ 0.4–0.6',fontsize=8,color=TEAL)
ax.axhspan(0.9,1.1,color='#f3e6d0',alpha=0.8);ax.text(118,0.97,'carpet/foam μ ~1.0',fontsize=8,color=ORANGE)
for hh,lab in [(70,'rev D est. 70 mm'),(81,'Research3 est. 81 mm')]:
    ax.axvline(hh,c=GREY,ls='--',lw=0.8);ax.text(hh+1,2.9,lab,fontsize=8,rotation=90,va='top',color=GREY)
ax.set_xlabel('CoG height h (mm)');ax.set_ylabel('static rollover threshold (g) = t / 2h');ax.set_ylim(0,3.2)
ax.legend(fontsize=8.5,frameon=False);ax.set_title('Rollover threshold vs CoG height: a tyre that grips harder than t/2h rolls the car')
fig.tight_layout();fig.savefig(out+'rollover.png',dpi=220);plt.close()
# 4 mass budget
cats=['Structure (plates, deck, mounts)','Drivetrain + suspension + steering','Wheels / tyres','Motor + ESC + servo','Batteries','Compute + cooling','Cameras + mounts','Power board, MCU, kill RX, IMU, encoders','Bumper + signature box','Wiring + fasteners']
r3=[513,1350,500,0,425,340,172,464,115,320]  # research3 tinkering (drivetrain incl motor in 920)
revd=[350,1300,450,450,500,250,150,150,150,0]
rec=[450,1300,520,330,560,300,200,220,160,310]
fig,ax=plt.subplots(figsize=(7.2,3.6))
cols=['#17304d','#2b5277','#1a7f8e','#57a7b3','#c8761a','#e0a35c','#7d6b9e','#a99cc4','#8a96a3','#c5ccd3']
for i,(lab,data) in enumerate([('Research3 tinkering\n(4.20 kg)',r3),('RR27 HPC-plan budget\n(3.75 kg)',revd),('Report 3 planning\nbudget (4.35 kg)',rec)]):
    b=0
    for j,v in enumerate(data):
        ax.barh(i,v,left=b,color=cols[j],label=cats[j] if i==0 else None,edgecolor='white',lw=0.5);b+=v
    ax.text(b+40,i,f'{b/1000:.2f} kg',va='center',fontsize=9)
ax.axvline(5000,c=RED,lw=1.5);ax.text(4960,2.45,'rule 5.0 kg',color=RED,fontsize=8.5,ha='right')
ax.axvline(4500,c=ORANGE,lw=1,ls='--');ax.text(4480,2.45,'4.5 kg',color=ORANGE,fontsize=8,ha='right')
ax.set_yticks([0,1,2]);ax.set_yticklabels(['Research3 tinkering\n(4.20 kg)','RR27 HPC-plan budget\n(3.75 kg)','Report 3 planning\nbudget'],fontsize=9)
ax.set_xlim(0,5300);ax.set_xlabel('mass (g)');ax.legend(fontsize=7.5,frameon=False,loc='upper center',bbox_to_anchor=(0.5,-0.18),ncol=3)
ax.set_title('Three mass budgets side by side (motor sits inside drivetrain in the Research3 table)')
fig.tight_layout();fig.savefig(out+'mass.png',dpi=220);plt.close()
# 5 speed vs ratio
fig,ax=plt.subplots(figsize=(7,3.2))
R=np.linspace(6,26,200); d=0.110
for kv,V,c,lab in [(3500,11.1,NAVY,'Velineon 3500 on 3S'),(3500,14.8,'#2b5277','Velineon 3500 on 4S'),(1800,7.4,RED,'Fusion SE 1800 on 2S'),(1800,11.1,ORANGE,'Fusion SE 1800 on 3S')]:
    ax.plot(R,0.8*kv*V/R*np.pi*d/60,c=c,lw=2,label=lab)
ax.axhspan(6,10,color=LT);ax.text(22,8.2,'useful 1/10 off-road\ntop speed 6–10 m/s',fontsize=8,color=TEAL)
ax.axvline(11.82,c=GREY,ls='--',lw=0.8);ax.text(12,23,'Slash stock 11.82:1',fontsize=8,color=GREY)
ax.set_xlabel('overall gear ratio (motor rev per wheel rev)');ax.set_ylabel('top speed (m/s)');ax.set_ylim(0,26)
ax.legend(fontsize=8.5,frameon=False);ax.set_title('Top speed vs gearing (80% of no-load rpm, 110 mm tyre; VERIFY tyre diameter)')
fig.tight_layout();fig.savefig(out+'speed.png',dpi=220);plt.close()
# 6 gantt (Rev 1.1: phases + canon gates)
from matplotlib.patches import Patch
D=dt.date
tasks=[('Car1: power, kill-chain, encoder tests',D(2026,12,13),D(2027,1,15),RED,None),
('Car1: VIO, sysID, controller on flat floor',D(2026,12,20),D(2027,2,1),RED,None),
('Order PO-01, 03-07 (V0); VESC on organiser reply',D(2026,12,14),D(2027,1,10),GREY,None),
('Phase 1: measure stock Slash (sheet)',D(2026,12,28),D(2027,1,15),NAVY,None),
('Phase 1: electronics on stock Slash, Config A laps',D(2027,1,16),D(2027,1,31),NAVY,None),
('Phase 2: rev E CAD, acrylic fit, FEA, drawings',D(2027,1,5),D(2027,2,5),TEAL,None),
('Phase 2: plates cut, Config B rolling chassis',D(2027,2,5),D(2027,2,20),TEAL,None),
('Phase 3: A/B comparison on validation track',D(2027,2,20),D(2027,3,10),ORANGE,None),
('Registration video + priced hardware list',D(2027,3,1),D(2027,3,15),GREY,None),
('Phase 4: optimise, torture tests, spares kit',D(2027,3,10),D(2027,4,30),'#2b5277',None),
('Second car (only if V4 approves)',D(2027,3,15),D(2027,4,30),'white','////'),
('Endurance, packing, battery shipping',D(2027,5,1),D(2027,5,20),GREY,None)]
fig,ax=plt.subplots(figsize=(7.4,4.0))
n=len(tasks)
for i,(nm,s0,e,c,h) in enumerate(tasks):
    ax.barh(n-1-i,(e-s0).days,left=matplotlib.dates.date2num(s0),color=c,height=0.6,hatch=h,edgecolor=GREY if h else c)
ax.set_yticks(range(n));ax.set_yticklabels([t[0] for t in tasks][::-1],fontsize=8.3)
gates=[(D(2026,12,20),'V0'),(D(2027,1,15),'V1'),(D(2027,1,31),'V1b'),(D(2027,2,5),'V2'),(D(2027,2,20),'V3'),(D(2027,3,10),'V4'),(D(2027,3,15),'V5'),(D(2027,4,30),'V6')]
for d0,lab in gates:
    x=matplotlib.dates.date2num(d0);ax.axvline(x,c=NAVY,lw=0.8,ls='--')
    ax.text(x+(2.5 if lab=='V2' else (-2.5 if lab=='V1b' else 0)),n-0.25,lab,fontsize=7.5,ha='center',va='bottom',color=NAVY,fontweight='bold',rotation=0)
for d0,lab in [(D(2027,4,18),'reg.\ncloses'),(D(2027,5,24),'Seoul\n24-28 May')]:
    x=matplotlib.dates.date2num(d0);ax.axvline(x,c='#555',lw=0.7,ls=':')
    ax.text(x,n+0.55,lab,fontsize=7.2,ha='center',va='bottom')
ax.xaxis_date();ax.xaxis.set_major_formatter(matplotlib.dates.DateFormatter('%d %b'))
ax.set_ylim(-0.6,n+1.6);fig.autofmt_xdate(rotation=0)
ax.legend(handles=[Patch(color=RED,label='Car1 mule'),Patch(color=NAVY,label='Phase 1 (Config A)'),Patch(color=TEAL,label='Phase 2 (Config B)'),Patch(color=ORANGE,label='Phase 3'),Patch(color='#2b5277',label='Phase 4')],fontsize=7.3,frameon=False,loc='lower left',ncol=1)
ax.set_title('Vehicle programme by phase, with gates V0–V6 (dashed)',pad=6)
fig.tight_layout();fig.savefig(out+'gantt.png',dpi=220);plt.close()
# 7 five-zone layout (top view schematic)
fig,ax=plt.subplots(figsize=(7.4,2.0))
ax.set_xlim(-5,620);ax.set_ylim(-40,215);ax.axis('off')
zones=[(0,70,'#e9c79a','1  Soft\nbumper\n≥50 mm,\nreplaceable'),
(70,165,'#cfe3ea','2  Front camera mast\n+ IMU reference\n(rigid, calibrated)'),
(165,330,'#b9d3dd','3  Battery bay\nadjustable rail\nlowest, central'),
(330,440,'#d7dde3','4  Motor + VESC\nlow, near\ndrive pack'),
(440,600,'#e3e0ee','5  Jetson + powerboard\nprotected enclosure,\nremovable upper deck')]
for x0,x1,c,t in zones:
    ax.add_patch(Rectangle((x0,30),x1-x0,130,fc=c,ec='#555',lw=0.8))
    ax.text((x0+x1)/2,95,t,ha='center',va='center',fontsize=7.8)
for xw in (110,500):
    for yw in (8,182):
        ax.add_patch(Rectangle((xw-38,yw-10),76,20,fc='#333',ec='none'))
ax.text(110,-30,'front suspension (Slash)',ha='center',fontsize=7.5,color='#555')
ax.text(500,-30,'rear suspension (Slash) + signature box above',ha='center',fontsize=7.5,color='#555')
ax.annotate('',xy=(0,205),xytext=(70,205),arrowprops=dict(arrowstyle='->',color=NAVY))
ax.text(75,205,'FRONT',va='center',fontsize=7.5,color=NAVY,fontweight='bold')
ax.text(600,205,'6061-T6 bottom plate, CF upper deck',ha='right',va='center',fontsize=7.5,color=NAVY)
fig.tight_layout();fig.savefig(out+'zones.png',dpi=220);plt.close()
print('ok')
