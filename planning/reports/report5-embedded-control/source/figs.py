import matplotlib; matplotlib.use('Agg')
import matplotlib.pyplot as plt, numpy as np
from matplotlib.patches import FancyBboxPatch, FancyArrowPatch
NAVY='#17304d'; TEAL='#1a7f8e'; ORANGE='#c8761a'; GREY='#8a96a3'; RED='#b23a3a'; LT='#dcedf1'; GREEN='#2c7a4b'; LO='#fdf3dc'; LR='#f6dede'
plt.rcParams.update({'font.family':'Carlito','font.size':10,'axes.edgecolor':'#555','axes.titleweight':'bold','axes.titlesize':11,'axes.spines.top':False,'axes.spines.right':False})
out='/tmp/r4/R5/build/fig/'

def box(ax,x,y,w,h,txt,fc=LT,ec=NAVY,fs=8.5,bold=False,tc='#111'):
    ax.add_patch(FancyBboxPatch((x,y),w,h,boxstyle='round,pad=0.02,rounding_size=0.08',fc=fc,ec=ec,lw=1.2))
    ax.text(x+w/2,y+h/2,txt,ha='center',va='center',fontsize=fs,fontweight='bold' if bold else 'normal',color=tc,linespacing=1.15)
def arr(ax,x1,y1,x2,y2,c=NAVY,lab=None,fs=7.2,lw=1.3,ls='-',both=False,off=(0,0),rot=0):
    ax.add_patch(FancyArrowPatch((x1,y1),(x2,y2),arrowstyle='<|-|>' if both else '-|>',mutation_scale=9,color=c,lw=lw,ls=ls,shrinkA=2,shrinkB=2))
    if lab: ax.text((x1+x2)/2+off[0],(y1+y2)/2+off[1],lab,fontsize=fs,color=c,ha='center',va='center',rotation=rot,bbox=dict(fc='white',ec='none',pad=0.6,alpha=0.9))
def canvas(w,h,xl,yl):
    fig,ax=plt.subplots(figsize=(w,h)); ax.set_xlim(0,xl); ax.set_ylim(0,yl); ax.axis('off'); return fig,ax

# ---------- F1 as-is firmware architecture
fig,ax=canvas(7.4,4.6,14,9)
ax.text(0.1,8.7,'Jetson (Brain repo)',fontsize=9.5,fontweight='bold',color=NAVY)
box(ax,0.1,6.9,3.0,1.5,'trajectory_controller\n/control/command_raw\n20 Hz (Reliable)',fs=7.8)
box(ax,3.5,6.9,3.0,1.5,'safety_supervisor\n50 Hz republish, stale 0.2 s\nthrottle <=0.35, brake <=0.5',fs=7.8)
box(ax,6.9,6.9,3.1,1.5,'micro_ros_agent (Docker)\nserial /dev/ttyACM0 460800\nremap imu_raw->_hardware',fs=7.8,fc=LO,ec=ORANGE)
box(ax,10.4,6.9,3.4,1.5,'imu_driver -> EKF\nwatchdog (trajectory 0.5 s)\nstate machine',fs=7.8)
arr(ax,3.1,7.65,3.5,7.65); arr(ax,6.5,7.65,6.9,7.65); arr(ax,10.4,7.65,10.0,7.65)
ax.plot([0,14],[6.5,6.5],c=GREY,lw=0.8,ls='--'); ax.text(7,6.3,'USB (ST-LINK V2-1 virtual COM)  <->  USART2 PA2/PA3, XRCE-DDS serial framing',ha='center',fontsize=7.8,color=ORANGE)
arr(ax,9.75,6.9,9.75,5.35,c=ORANGE,both=True)
ax.text(0.1,5.85,'STM32F401RE (Embedded repo): ONE application task, prio Normal, 12 KiB stack',fontsize=9.5,fontweight='bold',color=NAVY)
steps=['executor\nspin_some(0)','re-sync clock\nevery 1000 iter.','INTN flag or\nPB4 low?','BNO085_GetData\nI2C polled\n100 ms timeout','build Imu msg\nrcl_publish\n(blocking TX)','deadman\n500 ms ->\nTIM2 CCR','osDelay(1)']
for i,s in enumerate(steps):
    x=0.15+i*1.98
    box(ax,x,3.9,1.78,1.45,s,fs=7.0,fc='white')
    if i<6: arr(ax,x+1.78,4.62,x+1.98,4.62)
ax.annotate('',xy=(1.0,3.9),xytext=(12.9,3.9),arrowprops=dict(arrowstyle='-|>',color=NAVY,lw=1,connectionstyle='arc3,rad=-0.12'))
ax.text(6.6,2.55,'loop ~1 kHz; worst case ~220 ms when I2C times out (docs/architecture/task_graph.md)',ha='center',fontsize=7.6,color=RED)
box(ax,0.1,0.6,2.6,1.6,'EXTI4 ISR (PB4 INTN)\nsets bno085_int_flag\nprio 5',fs=7.6,fc=LO,ec=ORANGE)
box(ax,2.9,0.6,2.7,1.6,'USART2 RX ISR\n1 byte/IRQ -> 2 KiB ring\nerror cb re-arms',fs=7.6,fc=LO,ec=ORANGE)
box(ax,5.8,0.6,2.5,1.6,'Faults -> NVIC reset\nError_Handler/assert\n-> HANG (PWM holds)',fs=7.6,fc=LR,ec=RED)
box(ax,8.5,0.6,2.5,1.6,'IWDG coded but\nDISABLED\n(main.c:135-140)',fs=7.6,fc=LR,ec=RED)
box(ax,11.2,0.6,2.7,1.6,'TIM2 50 Hz, 1 us\nPA0 servo / PA1 ESC\nQuicRun Fusion SE',fs=7.6)
ax.text(0.15,2.35,'ISR flag -> step 3;  RX ring -> step 1',fontsize=7.2,color=ORANGE); arr(ax,12.6,3.9,12.6,2.2,lw=0.9)
fig.tight_layout(); fig.savefig(out+'f1_asis.png',dpi=220); plt.close()

# ---------- F2 target signal / bus diagram
fig,ax=canvas(7.4,5.6,14,11)
box(ax,0.2,8.6,3.6,2.1,'Jetson Orin Nano Super\nautonomy, VIO, planning,\nlayer-1 software stop',fs=8.3,fc=LT)
box(ax,5.2,8.9,3.6,1.8,'RealSense D435i\nstereo + RGB + BMI055 IMU\n(IMU used for VIO)',fs=8.3)
box(ax,0.2,4.6,3.6,2.6,'STM32 Nucleo-F401RE\nsafety gate + mode manager\nRC read, deadman, limits\nencoder + BNO085 + ADC',fs=8.3,fc='#e6eef5')
box(ax,5.2,4.6,3.2,2.6,'VESC 6 MkVI\ncurrent limit = torque cap\nFOC, telemetry, LVC',fs=8.3,fc=LO,ec=ORANGE)
box(ax,10.0,8.9,3.7,1.8,'FlySky FS-iA6B\n(FS-i6X transmitter)',fs=8.3)
box(ax,10.0,4.9,3.7,2.0,'RC e-stop switch\n(drive battery line)',fs=8.3,fc=LR,ec=RED)
box(ax,5.2,1.0,3.2,1.8,'Velineon 3500\n(sensorless)',fs=8.3)
box(ax,10.0,1.0,3.7,1.8,'3S 5000 mAh\ndrive pack',fs=8.3,fc=LO,ec=ORANGE)
box(ax,0.6,1.0,3.2,1.8,'2S pack -> Powerboard\n18 V / 5 V AUX / 6 V servo',fs=8.0,fc=LO,ec=ORANGE)
box(ax,0.6,3.0,1.5,1.1,'BNO085',fs=8)
box(ax,2.3,3.0,1.5,1.1,'Hall\nencoder(s)',fs=8)
box(ax,4.15,7.5,0.9,0.6,'servo',fs=7.5)
arr(ax,5.2,9.8,3.8,9.8,lab='USB 3',off=(0,0.3))
arr(ax,2.0,8.6,2.0,7.2,both=True,lab='USB-serial 460800\ncmd 50-100 Hz / status 50 Hz',fs=6.9)
arr(ax,3.8,5.9,5.2,5.9,both=True,lab='UART 115200\n(stage 2)',off=(0,0.45),fs=6.9)
arr(ax,3.8,5.0,5.2,5.0,lab='PPM 50 Hz\n(stage 1)',off=(0,-0.45),fs=6.9)
arr(ax,10.0,8.95,3.8,6.95,c=RED,lab='iBUS 115200, ~7 ms frames',off=(2.0,0.15),fs=6.9)
arr(ax,11.85,8.9,11.85,6.9,c=RED,lab='PWM CH6 (no computer\nin this path)',off=(0.0,0.0),fs=6.9)
arr(ax,11.85,2.8,11.85,4.9,c=ORANGE,lw=2,lab='B+ (XT60)',fs=6.9)
arr(ax,10.0,5.9,8.4,5.9,c=ORANGE,lw=2,lab='switched B+',off=(0,0.3),fs=6.9)
arr(ax,6.8,4.6,6.8,2.8,c=ORANGE,lw=2,lab='3 phases',fs=6.9)
arr(ax,1.35,4.1,1.35,4.6,fs=6.4); arr(ax,3.05,4.1,3.05,4.6,fs=6.4)
ax.text(1.35,4.33,'I2C+INT',fontsize=6.3,color=NAVY,ha='center',bbox=dict(fc='white',ec='none',pad=0.3))
ax.text(3.05,4.33,'timer IC',fontsize=6.3,color=NAVY,ha='center',bbox=dict(fc='white',ec='none',pad=0.3))
arr(ax,3.8,6.9,4.3,7.5); ax.text(4.1,8.25,'PWM 50 Hz',fontsize=6.6,color=NAVY)
ax.plot([0.35,0.35],[2.0,4.6],c=ORANGE,lw=1.5); ax.plot([0.35,0.6],[2.0,2.0],c=ORANGE,lw=1.5); ax.text(0.42,3.6,'5 V',fontsize=6.4,color=ORANGE,rotation=90)
ax.text(7,10.85,'Data (navy)  ·  safety / RC (red)  ·  power (orange)',ha='center',fontsize=8,color='#444')
fig.tight_layout(); fig.savefig(out+'f2_bus.png',dpi=220); plt.close()

# ---------- F3 mode state machine
fig,ax=canvas(7.4,3.5,14,7.4)
S={'BOOT':(0.3,5.6),'SAFE':(4.0,5.6),'MANUAL':(8.0,5.6),'AUTO':(8.0,2.4),'ESTOP':(4.0,2.4),'FAULT':(0.3,2.4)}
cols={'BOOT':LT,'SAFE':'#e6eef5','MANUAL':'#e3f1e6','AUTO':'#e3f1e6','ESTOP':LR,'FAULT':LR}
desc={'BOOT':'outputs neutral\nself-test','SAFE':'neutral + brake\nwaiting for arm','MANUAL':'RC drives via STM32\nlimits applied','AUTO':'Jetson drives\nRC can override','ESTOP':'brake, latched\nre-arm by switch cycle','FAULT':'brake, latched\nreset cause logged'}
for k,(x,y) in S.items(): box(ax,x,y,2.8,1.5,k+'\n'+desc[k],fc=cols[k],fs=7.8)
ax.text(11.4,6.7,'Override from AUTO:\nsteer or throttle stick\nbeyond 15 % -> MANUAL',fontsize=7.3,color=NAVY,va='top')
arr(ax,3.1,6.35,4.0,6.35,lab='self-test OK',off=(0,0.3),fs=6.8)
arr(ax,6.8,6.6,8.0,6.6,lab='SWA=ARM, sticks centred',off=(0,0.3),fs=6.8)
arr(ax,8.0,6.0,6.8,6.0,lab='SWA=SAFE',off=(0,-0.3),fs=6.8)
arr(ax,9.6,5.6,9.6,3.9,lab='SWC=AUTO +\nJetson heartbeat OK',off=(1.3,0),fs=6.8)
arr(ax,9.0,3.9,9.0,5.6,lab='override /\nSWC=MAN',off=(-1.0,0),fs=6.8)
arr(ax,8.0,3.0,6.8,3.0,c=RED,lab='kill SWD, RC lost, deadman, Jetson /estop\n(from AUTO or MANUAL)',off=(0,-0.95),fs=6.6)
arr(ax,5.4,3.9,5.4,5.6,c=GREEN,lab='kill released +\nSWA cycled',off=(1.0,0),fs=6.6)
arr(ax,4.0,3.15,3.1,3.15,c=RED,lab='IWDG reset,\nsensor/VESC fault',off=(0,-0.95),fs=6.6)
arr(ax,1.7,3.9,1.7,5.6,c=GREY,lab='MCU reset',off=(0.7,0),fs=6.6,ls='--')
ax.text(0.3,0.35,'In every state the hardware e-stop (layer 3) can remove drive power; steering power stays on so the car can be steered while it stops.',fontsize=7.6,color=RED)
fig.tight_layout(); fig.savefig(out+'f3_modes.png',dpi=220); plt.close()

# ---------- F4 torque vs current
fig,ax=plt.subplots(figsize=(7.2,3.5))
I=np.linspace(0,130,300)
ax.plot(I,9.549/3500*I,c=NAVY,lw=2,label='Velineon 3500, Kt = 9.549/KV (DC-link / trapezoidal convention)')
ax.plot(I,8.27/3500*I,c=NAVY,lw=1.6,ls='--',label='Velineon 3500, Kt = 8.27/KV (FOC peak-phase current, = rule figure)')
ax.plot(I,8.27/3300*I,c=GREY,lw=1.2,ls=':',label='3300 KV sensored option, 8.27/KV')
ax.axhline(0.2607,c=TEAL,lw=1.6); ax.text(1,0.268,'cap 0.237 N·m + 10 % = 0.2607 N·m',color=TEAL,fontsize=8.5)
for x,l,c in [(65,'Velineon 65 A cont.',GREY),(80,'VESC 80 A cont.',GREY),(100,'Velineon 100 A burst',GREY),(120,'VESC 120 A burst',GREY)]:
    ax.axvline(x,c=c,lw=0.7,ls='--'); ax.text(x+0.8,0.015,l,rotation=90,fontsize=7.2,color='#666',va='bottom')
ax.axvline(90,c=ORANGE,lw=1.8); ax.text(129,0.385,'proposed limit 90 A -> 0.213 / 0.246 N·m',color=ORANGE,fontsize=8,ha='right')
ax.plot([95.6],[0.2607],'o',c=NAVY); ax.annotate('95.6 A (strict convention)',(95.6,0.2607),(99,0.19),fontsize=7.8,arrowprops=dict(arrowstyle='->',color=NAVY))
ax.plot([110.3],[0.2607],'o',c=NAVY,mfc='white'); ax.annotate('110 A (rule convention)',(110.3,0.2607),(108,0.31),fontsize=7.8,arrowprops=dict(arrowstyle='->',color=NAVY))
ax.set_xlim(0,130); ax.set_ylim(0,0.40); ax.set_xlabel('VESC motor current limit (A)'); ax.set_ylabel('shaft torque (N·m)')
ax.legend(fontsize=7.4,frameon=False,loc='upper left'); ax.set_title('What the VESC motor-current limit means for the torque rule')
fig.tight_layout(); fig.savefig(out+'f4_torque.png',dpi=220); plt.close()

# ---------- F5 encoder resolution
r=0.0545; C=2*np.pi*r; kcs=2.85
v=np.logspace(-1.3,1.15,200)
fig,(a1,a2)=plt.subplots(1,2,figsize=(7.4,3.0))
for edges,lab,c,ls in [(64*kcs,'centre shaft, 32-pole ring, 2 halls (64 edges/rev)',NAVY,'-'),(32*kcs,'centre shaft, 1 hall (32 edges/rev)',TEAL,'--'),(16,'rear wheel, 8 magnets, 1 hall (16 edges/rev)',ORANGE,'-')]:
    f=edges*v/C; a1.loglog(v,f,c=c,ls=ls,label=lab); a2.loglog(v,1000/f,c=c,ls=ls)
a1.axhline(100,c=GREY,lw=0.7,ls=':'); a1.text(0.06,115,'100 edges/s',fontsize=7,color='#666')
a1.set_xlabel('vehicle speed (m/s)'); a1.set_ylabel('edges per second'); a1.set_title('Edge rate')
a2.axhline(10,c=RED,lw=0.8,ls='--'); a2.text(0.06,11.5,'10 ms control period',fontsize=7,color=RED)
a2.set_xlabel('vehicle speed (m/s)'); a2.set_ylabel('time between edges (ms)'); a2.set_title('Edge period')
a1.legend(fontsize=6.6,frameon=False,loc='upper left')
fig.tight_layout(); fig.savefig(out+'f5_encoder.png',dpi=220); plt.close()

# ---------- F6 kill-chain layers
fig,ax=canvas(7.4,3.2,14,7)
box(ax,0.2,5.0,4.2,1.7,'LAYER 1  Software stop (Jetson)\nsupervisor/estop topic -> zero cmd\n+ brake request',fc=LT,fs=8)
box(ax,4.9,5.0,4.2,1.7,'LAYER 2  STM32 gate\ndeadman 100 ms · RC kill (iBUS)\nRC failsafe · override -> brake',fc='#e6eef5',fs=8)
box(ax,9.6,5.0,4.2,1.7,'LAYER 3  Hardware cut\nRX CH6 -> RC switch -> drive B+\nno software in path',fc=LR,ec=RED,fs=8)
box(ax,0.2,2.6,4.2,1.7,'Covers: planner/perception\nfaults, geofence, ROS nodes\nNot: Jetson freeze, ROS crash',fs=7.6,fc='white')
box(ax,4.9,2.6,4.2,1.7,'Covers: Jetson/ROS/USB loss,\noperator kill, RC loss\nNot: STM32 hang without IWDG',fs=7.6,fc='white')
box(ax,9.6,2.6,4.2,1.7,'Covers: STM32 + Jetson + VESC\ncommand faults, runaway\nWeak point: shared receiver,\nso no-pulse must mean OFF',fs=7.6,fc='white')
for x in (2.3,7.0,11.7): arr(ax,x,5.0,x,4.3,c=GREY)
box(ax,0.2,0.4,13.6,1.4,'VESC own protection under all layers: motor/battery current limits, LVC, over-temperature, UART/PPM timeout -> brake current.\nIWDG on STM32 converts a hang into a reset; during reset the VESC timeout and the RC failsafe still stop the car.',fs=7.6,fc=LO,ec=ORANGE)
fig.tight_layout(); fig.savefig(out+'f6_kill.png',dpi=220); plt.close()

# ---------- F7 latency budget
fig,ax=plt.subplots(figsize=(7.2,2.6))
rows=[('Kill via RC (layer 2)',[('TX->RX radio',7),('iBUS frame',7),('STM32 detect',2),('UART to VESC',1),('VESC brake ramp',5)]),
      ('Deadman (layer 2)',[('timeout',100),('STM32 loop',1),('UART to VESC',1),('VESC brake',5)]),
      ('Steering cmd (AUTO)',[('ctrl tick',10),('USB-serial + agent',4),('STM32 loop',1),('50 Hz PWM frame',20),('servo 0.15 s/60°, 10°',25)]),
      ('Throttle cmd (AUTO)',[('ctrl tick',10),('USB-serial + agent',4),('STM32 loop',1),('UART to VESC',1),('VESC current loop',1)])]
pal=[NAVY,TEAL,ORANGE,GREY,'#7d6b9e']
for i,(n,segs) in enumerate(rows):
    x=0
    for j,(l,d) in enumerate(segs):
        ax.barh(i,d,left=x,color=pal[j],edgecolor='white');
        if d>=10: ax.text(x+d/2,i,l,ha='center',va='center',fontsize=6.3,color='white')
        x+=d
    ax.text(x+2,i,f'~{x} ms',va='center',fontsize=8)
ax.set_yticks(range(len(rows))); ax.set_yticklabels([r[0] for r in rows],fontsize=8.5); ax.invert_yaxis()
ax.axvline(100,c=RED,lw=0.8,ls='--'); ax.text(101,-0.45,'100 ms kill target',fontsize=7,color=RED)
ax.set_xlabel('ms (planning estimates, measure on bench - R7)'); ax.set_xlim(0,135)
ax.set_title('Latency budget per path (estimates)')
fig.tight_layout(); fig.savefig(out+'f7_latency.png',dpi=220); plt.close()

# ---------- F8 power tree
fig,ax=canvas(7.4,3.8,14,7.4)
box(ax,0.2,5.2,2.6,1.6,'3S 5000 mAh\nhardcase\n11.1 V (12.6 max)',fc=LO,ec=ORANGE,fs=8)
box(ax,3.6,5.2,2.6,1.6,'RC e-stop switch\n+ manual isolator\n(layer 3)',fc=LR,ec=RED,fs=8)
box(ax,7.0,5.2,2.6,1.6,'VESC 6 MkVI\nbattery limit ~60 A\nLVC 3.4 V/cell',fc=LO,ec=ORANGE,fs=8)
box(ax,10.6,5.2,3.1,1.6,'Velineon 3500\nmotor limit 90 A\n(provisional)',fs=8)
arr(ax,2.8,6.0,3.6,6.0,c=ORANGE,lw=2,lab='XT60 12 AWG',off=(0,0.35)); arr(ax,6.2,6.0,7.0,6.0,c=ORANGE,lw=2); arr(ax,9.6,6.0,10.6,6.0,c=ORANGE,lw=2,lab='3 x 12 AWG',off=(0,0.35))
box(ax,0.2,1.6,2.6,1.6,'2S 5000 mAh\ncompute pack\n7.4 V (8.4 max)',fc=LO,ec=ORANGE,fs=8)
box(ax,3.6,1.6,3.0,1.6,'BFMC Powerboard v0.2\nUVLO 7.0 V / 7.35 V\nfused input',fc=LT,fs=8)
arr(ax,2.8,2.4,3.6,2.4,c=ORANGE,lw=2)
outs=[('18 V boost -> Jetson DC jack\n15-25 W',3.6),('5 V AUX1 -> Nucleo E5V\n+ RX + encoder (<1 A)',2.4),('6 V servo rail -> steering\n(stall peaks, 5 A limit)',1.2),('5 V AUX2 -> fan / spare',0.0)]
for t,y in outs:
    box(ax,8.0,y+0.05,4.4,1.0,t,fs=7.4,fc='white'); arr(ax,6.6,2.4,8.0,y+0.55,c=ORANGE,lw=1)
ax.plot([1.5,1.5],[5.2,3.2],c='#555',lw=1,ls=':'); ax.text(1.6,4.2,'single-point\nground tie\n(signal GND)',fontsize=7,color='#555')
ax.text(12.6,3.1,'Jetson USB 3 ->\nD435i (~3.5 W)',fontsize=7.2,color=NAVY)
fig.tight_layout(); fig.savefig(out+'f8_power.png',dpi=220); plt.close()
print('ok')
