import matplotlib; matplotlib.use('Agg')
import matplotlib.pyplot as plt, numpy as np, datetime as dt, math
from matplotlib.patches import Polygon, FancyBboxPatch
from scipy.stats import binom, fisher_exact
from statsmodels.stats.power import TTestIndPower
NAVY='#17304d'; TEAL='#1a7f8e'; ORANGE='#c8761a'; GREY='#8a96a3'; RED='#b23a3a'; LT='#dcedf1'
plt.rcParams.update({'font.family':'Carlito','font.size':10,'axes.edgecolor':'#555','axes.titleweight':'bold','axes.titlesize':11,'axes.spines.top':False,'axes.spines.right':False})
out='/tmp/r4/R7/build/fig/'
# 1 pyramid
fig,ax=plt.subplots(figsize=(7.4,4.3)); ax.axis('off')
levels=[('L0  Host unit tests','C++ gtest, pytest, firmware logic on host with HAL mocks','every commit, < 5 min, CI',NAVY),
('L1  SIL','sim2d + sim3d gate suites, rosbag replay, camera-model SIL (R4)','every PR (smoke), nightly (full)','#2b5277'),
('L2  HIL bench','STM32 + VESC + servo + RC + e-stop on the bench, wheels off ground','every firmware change, weekly',TEAL),
('L3  Car1 mule','power, kill chain, encoder, VIO, latency on flat floor (until 1 Feb)','V1 evidence','#57a7b3'),
('L4  Config A / B','stock Slash then plate chassis, R6 lab track + six environments','V1b, V3, V4 evidence',ORANGE),
('L5  Race sim','5-min heats, head-to-head, inspection mock, pit drills','V5, V6 evidence',RED)]
n=len(levels); H=0.8
for i,(t,d,f,c) in enumerate(levels):
    y=i*H; w0=1-(i/n)*0.6; w1=1-((i+1)/n)*0.6
    ax.add_patch(Polygon([[-w0,y],[w0,y],[w1,y+H],[-w1,y+H]],closed=True,fc=c,ec='white',lw=2))
    ax.text(0,y+H*0.5,t,ha='center',va='center',color='white',fontsize=9.5,fontweight='bold')
    ax.text(1.08,y+H*0.62,d,ha='left',va='center',fontsize=8.3)
    ax.text(1.08,y+H*0.28,f,ha='left',va='center',fontsize=8,color=GREY,style='italic')
ax.annotate('',xy=(-1.12,n*H),xytext=(-1.12,0),arrowprops=dict(arrowstyle='->',color='#555'))
ax.text(-1.17,n*H/2,'cost, time and risk per test rise; number of runs falls',rotation=90,ha='right',va='center',fontsize=8.3,color='#555')
ax.set_xlim(-1.35,3.0); ax.set_ylim(-0.1,n*H+0.1)
ax.set_title('R7 test pyramid: most defects must die at L0-L2, before they reach the car')
fig.tight_layout(); fig.savefig(out+'pyramid.png',dpi=220); plt.close()
# 2 sample size
def power(p1,p2,n,alpha=0.05):
    pa=binom.pmf(np.arange(n+1),n,p1); pb=binom.pmf(np.arange(n+1),n,p2); pw=0
    for x in range(n+1):
        if pa[x]<1e-10: continue
        for y in range(n+1):
            if pb[y]<1e-10: continue
            if fisher_exact([[y,n-y],[x,n-x]],alternative='greater')[1]<alpha: pw+=pa[x]*pb[y]
    return pw
def nreq(p1,p2):
    lo=4
    for n in range(lo,160):
        if power(p1,p2,n)>=0.8: return n
    return np.nan
fig,(a1,a2)=plt.subplots(1,2,figsize=(7.4,3.3))
for pA,c in [(0.6,ORANGE),(0.7,NAVY),(0.8,TEAL)]:
    pBs=np.arange(pA+0.1,1.001,0.05); ns=[nreq(pA,pb) for pb in pBs]
    a1.plot(pBs,ns,'o-',c=c,lw=1.8,ms=4,label=f'Config A completes {int(pA*100)} %')
a1.axhline(10,c=RED,ls='--',lw=1); a1.text(0.74,8.3,'10 runs per arm (too few)',color=RED,fontsize=8)
a1.set_yscale('log'); a1.set_yticks([5,10,20,50,100]); a1.set_yticklabels(['5','10','20','50','100'])
a1.set_xlabel('true completion rate of Config B'); a1.set_ylabel('runs needed per configuration'); a1.legend(fontsize=7.5,frameon=False,loc='upper right')
a1.set_title('Completion rate (Fisher, one-sided)',fontsize=10)
an=TTestIndPower(); d=np.linspace(0.3,2.0,60)
nt=[an.solve_power(effect_size=x,alpha=0.05,power=0.8) for x in d]
a2.plot(d,nt,c=NAVY,lw=2,label='t-test')
a2.plot(d,np.array(nt)/0.864,c=TEAL,lw=2,ls='--',label='Mann-Whitney (median)')
for x,lab in [(0.5,'0.2 s gain, sd 0.4 s'),(1.0,'0.4 s gain, sd 0.4 s')]:
    y=an.solve_power(effect_size=x,alpha=0.05,power=0.8)/0.864; a2.plot([x],[y],'o',c=ORANGE); a2.annotate(f'{lab}: {math.ceil(y)} laps',(x,y),(x+0.15,y*1.6),fontsize=7.8,arrowprops=dict(arrowstyle='->',color=ORANGE))
a2.set_yscale('log'); a2.set_yticks([5,10,20,50,100]); a2.set_yticklabels(['5','10','20','50','100'])
a2.set_xlabel('effect size = lap-time gain / lap sd'); a2.set_ylabel('clean laps needed per configuration'); a2.legend(fontsize=7.5,frameon=False)
a2.set_title('Lap time (two-sided)',fontsize=10)
fig.suptitle('Repeats needed for 80 % power at alpha = 0.05',fontweight='bold',fontsize=11)
fig.tight_layout(); fig.savefig(out+'samplesize.png',dpi=220); plt.close()
# 3 gate timeline
D=dt.date
camp=[('Host unit tests + CI bring-up',D(2026,12,14),D(2027,1,10),NAVY),
('HIL bench: STM32 + VESC + RC + e-stop',D(2026,12,26),D(2027,1,25),NAVY),
('Car1: power, kill chain, encoder, VIO, latency',D(2026,12,20),D(2027,1,31),RED),
('Phase 1 sheet: measure stock Slash',D(2027,1,2),D(2027,1,15),ORANGE),
('Config A: electronics on stock Slash, autonomy',D(2027,1,15),D(2027,1,31),ORANGE),
('Config A baseline runs on six environments',D(2027,1,31),D(2027,2,14),ORANGE),
('Config B: build, weigh, CoG, kill chain',D(2027,2,14),D(2027,2,25),TEAL),
('Config B runs, frozen controller then retuned',D(2027,2,25),D(2027,3,10),TEAL),
('Registration video + inspection mock',D(2027,3,1),D(2027,3,15),GREY),
('Progressive torture tests (dummy mass first)',D(2027,3,10),D(2027,4,15),NAVY),
('Endurance, race simulation, pit drills',D(2027,4,1),D(2027,4,30),RED),
('Release freeze; regression only',D(2027,5,1),D(2027,5,20),GREY)]
fig,ax=plt.subplots(figsize=(7.4,4.2))
for i,(nm,s,e,c) in enumerate(camp):
    ax.barh(len(camp)-1-i,(e-s).days,left=matplotlib.dates.date2num(s),color=c,height=0.62)
ax.set_yticks(range(len(camp))); ax.set_yticklabels([t[0] for t in camp][::-1],fontsize=8.2)
for d0,lab in [(D(2026,12,20),'V0'),(D(2027,1,15),'V1'),(D(2027,1,31),'V1b'),(D(2027,2,5),'V2'),(D(2027,2,20),'V3'),(D(2027,3,10),'V4'),(D(2027,3,15),'V5'),(D(2027,4,30),'V6'),(D(2027,5,24),'Seoul')]:
    x=matplotlib.dates.date2num(d0); ax.axvline(x,c='#555',lw=0.7,ls=':')
    ax.text(x+(2.5 if lab=='V2' else (-2.5 if lab=='V1b' else 0)),len(camp)-0.25,lab,fontsize=7.6,ha=('left' if lab=='V2' else ('right' if lab=='V1b' else 'center')),va='bottom',color=NAVY,fontweight='bold')
ax.xaxis_date(); ax.xaxis.set_major_formatter(matplotlib.dates.DateFormatter('%d %b'))
ax.set_ylim(-0.6,len(camp)+0.6)
ax.set_title('Test campaigns against the canon gates',pad=16)
fig.tight_layout(); fig.savefig(out+'timeline.png',dpi=220); plt.close()
# 4 kill chain timing
fig,ax=plt.subplots(figsize=(7.4,2.6))
rows=[('Layer 1: Jetson software stop',[(0,'detect',30,'#57a7b3'),(30,'ROS -> micro-ROS',20,TEAL),(50,'STM32 -> VESC brake',20,NAVY)],100),
('Layer 2: STM32 RC override / deadman',[(0,'RC frame',22,'#57a7b3'),(22,'STM32 logic',3,TEAL),(25,'VESC brake',15,NAVY)],50),
('Layer 2b: Jetson heartbeat lost',[(0,'heartbeat timeout (target 150 ms)',150,'#e0a35c'),(150,'',20,NAVY)],200),
('Layer 3: hardware RC cut of drive power',[(0,'RC frame',22,'#57a7b3'),(22,'switch opens',10,RED)],100)]
for i,(nm,segs,lim) in enumerate(rows):
    y=len(rows)-1-i
    for s,l,w,c in segs:
        ax.barh(y,w,left=s,color=c,height=0.5,edgecolor='white')
        if w>60: ax.text(s+w/2,y,l,ha='center',va='center',fontsize=7.2,color='white')
    ax.plot([lim,lim],[y-0.32,y+0.32],c=RED,lw=2); ax.text(lim+3,y,f'pass <= {lim} ms',va='center',fontsize=7.6,color=RED)
ax.set_yticks(range(len(rows))); ax.set_yticklabels([r[0] for r in rows][::-1],fontsize=8.2)
from matplotlib.patches import Patch
ax.legend(handles=[Patch(color='#57a7b3',label='detect / RC frame'),Patch(color=TEAL,label='link + MCU logic'),Patch(color=NAVY,label='VESC brake to zero current'),Patch(color=RED,label='power switch opens')],fontsize=7,frameon=False,loc='upper right',ncol=1)
ax.set_xlim(0,250); ax.set_xlabel('time from trigger to zero drive torque (ms), budget values to be measured')
ax.set_title('Kill-chain latency budget and pass limits (bars are budgets, not measurements)')
fig.tight_layout(); fig.savefig(out+'killchain.png',dpi=220); plt.close()
print('ok')
