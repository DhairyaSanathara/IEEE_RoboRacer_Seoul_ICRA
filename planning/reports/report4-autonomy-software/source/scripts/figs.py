import matplotlib; matplotlib.use('Agg')
import matplotlib.pyplot as plt, numpy as np
from matplotlib.patches import FancyBboxPatch, FancyArrowPatch, Rectangle, Circle
NAVY='#17304d'; TEAL='#1a7f8e'; ORANGE='#c8761a'; GREY='#8a96a3'; RED='#b23a3a'; LT='#dcedf1'; GREEN='#2c7a4b'; PURP='#6b5b95'
plt.rcParams.update({'font.family':'Carlito','font.size':10,'axes.edgecolor':'#555','axes.titleweight':'bold','axes.titlesize':11,'axes.spines.top':False,'axes.spines.right':False})
out='/tmp/r4/R4/fig/'

def box(ax,x,y,w,h,t,fc=LT,ec=NAVY,fs=8.2,tc='#111',bold=False,lw=1.0,ls='-'):
    ax.add_patch(FancyBboxPatch((x,y),w,h,boxstyle='round,pad=0.008,rounding_size=0.012',fc=fc,ec=ec,lw=lw,ls=ls))
    ax.text(x+w/2,y+h/2,t,ha='center',va='center',fontsize=fs,color=tc,fontweight='bold' if bold else 'normal',linespacing=1.15)
def arr(ax,x1,y1,x2,y2,c='#444',lw=1.0,ls='-',cs='arc3,rad=0'):
    ax.add_patch(FancyArrowPatch((x1,y1),(x2,y2),arrowstyle='-|>',mutation_scale=9,color=c,lw=lw,ls=ls,connectionstyle=cs,shrinkA=1,shrinkB=1))
def flag(ax,x,y,n):
    ax.add_patch(Circle((x,y),0.013,fc=RED,ec='white',lw=0.6,zorder=5)); ax.text(x,y,str(n),ha='center',va='center',color='white',fontsize=6.5,fontweight='bold',zorder=6)
def lane(ax,y,h,t,c):
    ax.add_patch(Rectangle((0.0,y),1.0,h,fc=c,ec='none',alpha=0.18)); ax.text(0.006,y+h-0.012,t,fontsize=7.5,color=NAVY,fontweight='bold',va='top')

# ---------- F1 BFMC as built ----------
fig,ax=plt.subplots(figsize=(7.4,6.4)); ax.set_xlim(0,1); ax.set_ylim(0,1); ax.axis('off')
lane(ax,0.86,0.13,'DRIVERS (Docker, host network)','#8a96a3')
lane(ax,0.62,0.235,'PERCEPTION','#1a7f8e')
lane(ax,0.40,0.21,'FUSION + PLANNING','#c8761a')
lane(ax,0.20,0.19,'CONTROL + SAFETY','#b23a3a')
lane(ax,0.0,0.19,'EMBEDDED (STM32F401, micro-ROS UART 460 800 Bd)','#6b5b95')
box(ax,0.36,0.885,0.25,0.07,'realsense2_camera\nRGB 1280x720 @15, depth 848x480 @15\nalign_depth off, IMU unused',fs=7)
box(ax,0.04,0.885,0.25,0.07,'micro_ros_agent\n/microros/imu_raw -> _hardware',fs=7.3)
box(ax,0.66,0.885,0.3,0.07,'imu_driver_node\n/imu/data_filtered (BNO085 quaternion)',fs=7.3)
# perception
box(ax,0.03,0.765,0.2,0.07,'image_preprocessor\nCUDA resize+Lab L,\nCLAHE, Sobel, thr 140',fs=6.9,fc='white')
box(ax,0.26,0.765,0.19,0.07,'lane_geometry\nsliding window +\nquadratic fit (pixels)',fs=6.9,fc='white')
box(ax,0.48,0.765,0.2,0.07,'free_space\ndepth->grid 2x3 m,\nflat-ground filter, 10 Hz',fs=6.9,fc='white')
box(ax,0.71,0.765,0.27,0.07,'object_detection (TensorRT\nYOLOv8n FP16, 13 classes, 8 Hz)\n+ depth median -> 3D',fs=6.9,fc='white')
box(ax,0.71,0.655,0.27,0.075,'object_tracker\nByteTrack + Kalman\n/perception/tracked_objects',fs=6.9,fc='white')
ax.text(0.03,0.70,'perception_container\n(component_container_mt,\nintra-process)',fontsize=6.6,color=TEAL,style='italic')
ax.add_patch(Rectangle((0.02,0.755),0.675,0.09,fill=False,ec=TEAL,ls='--',lw=0.8))
# fusion/planning
box(ax,0.03,0.505,0.19,0.07,'ekf_localization\n[x,y,yaw,bias]; speed=0\nwithout loc. server',fs=6.8,fc='white')
box(ax,0.03,0.415,0.19,0.07,'drift_estimator +\nvehicle_state + tf2',fs=6.8,fc='white')
box(ax,0.25,0.505,0.21,0.07,'mission_semantics (10 Hz)\nGraphML 420-node mission,\nregions, speed limits',fs=6.8,fc='white')
box(ax,0.25,0.415,0.21,0.07,'behavior_planner FSM (5 Hz)\n14 manoeuvres, detection\nhysteresis, overtake offset',fs=6.8,fc='white')
box(ax,0.49,0.505,0.22,0.07,'local_path_planner (20 Hz)\nlane poly -> 40 pts / 2 m,\na_lat cap, obstacle clip',fs=6.8,fc='white')
box(ax,0.49,0.415,0.22,0.07,'trajectory_generator (20 Hz)\nfwd/bwd accel passes,\ntime-parameterise',fs=6.8,fc='white')
box(ax,0.74,0.46,0.24,0.08,'global_path_planner (A*)\ndisable_pub=True\nv2x_bridge (UDP 5007)',fs=6.8,fc='#eeeeee',ec=GREY)
# control
box(ax,0.03,0.235,0.3,0.12,'trajectory_controller (20 Hz)\nGauss-Newton NMPC, N=10, dt=0.05 s\nkinematic bicycle, LLT solve,\nsteering only; throttle = f(target v)',fs=6.9,fc='white')
box(ax,0.37,0.27,0.24,0.085,'safety_supervisor (50 Hz)\nclamp thr<=0.35, brake<=0.5,\nready + e-stop gates',fs=6.8,fc='white')
box(ax,0.65,0.27,0.33,0.085,'emergency_stop (5 Hz) + watchdog (10 Hz)\n+ system_state_machine (2 Hz)\nnav2 lifecycle manager',fs=6.8,fc='white')
box(ax,0.65,0.215,0.33,0.04,'UI: bfmc_ui, rosbridge :9090, HTTP :8080',fs=6.6,fc='#eeeeee',ec=GREY)
# embedded
box(ax,0.06,0.04,0.4,0.1,'STM32: 1 kHz loop, BNO085 ~100 Hz,\nTIM2 50 Hz PWM servo + ESC,\n500 ms command-silence deadman -> 1500 us',fs=7)
box(ax,0.55,0.04,0.38,0.1,'Actuators: steering servo (PA0),\nQuicRun ESC (PA1); ultrasonic (unused)',fs=7)
# arrows
arr(ax,0.42,0.885,0.13,0.835); arr(ax,0.23,0.8,0.26,0.8); arr(ax,0.5,0.885,0.58,0.835); arr(ax,0.56,0.885,0.84,0.835); arr(ax,0.17,0.955,0.8,0.955,cs='arc3,rad=-0.12',c=GREY)
arr(ax,0.845,0.765,0.845,0.73); arr(ax,0.81,0.885,0.12,0.575,cs='arc3,rad=0.25',c=GREY)
arr(ax,0.355,0.765,0.6,0.575,cs='arc3,rad=-0.1'); arr(ax,0.75,0.655,0.6,0.575,cs='arc3,rad=0.1')
arr(ax,0.6,0.505,0.6,0.485); arr(ax,0.355,0.505,0.355,0.485); arr(ax,0.46,0.45,0.49,0.535)
arr(ax,0.55,0.415,0.25,0.355); arr(ax,0.33,0.31,0.37,0.31); arr(ax,0.65,0.31,0.61,0.31)
arr(ax,0.49,0.27,0.3,0.14,c=PURP,lw=1.4); arr(ax,0.46,0.09,0.55,0.09)
ax.plot([0.06,0.012,0.012],[0.09,0.09,0.92],c=PURP,ls='--',lw=1); arr(ax,0.012,0.92,0.04,0.92,c=PURP,ls='--')
ax.text(0.43,0.195,'/control/command',fontsize=6.6,color=PURP)
# flags
for (x,y,n) in [(0.455,0.835,1),(0.98,0.835,2),(0.22,0.575,3),(0.33,0.355,4),(0.98,0.355,5),(0.71,0.485,6),(0.61,0.955,7),(0.46,0.14,8)]: flag(ax,x,y,n)
fig.tight_layout(pad=0.2); fig.savefig(out+'bfmc_arch.png',dpi=220); plt.close()

# ---------- F2 target architecture ----------
fig,ax=plt.subplots(figsize=(7.4,5.6)); ax.set_xlim(0,1); ax.set_ylim(0,1); ax.axis('off')
cols={'keep':'#d7ebdc','change':'#fbe9cf','new':LT}
lane(ax,0.84,0.15,'SENSORS / DRIVERS','#8a96a3'); lane(ax,0.6,0.23,'PERCEPTION + ESTIMATION','#1a7f8e')
lane(ax,0.37,0.22,'PLANNING','#c8761a'); lane(ax,0.18,0.18,'CONTROL + SUPERVISION','#b23a3a'); lane(ax,0.0,0.17,'EMBEDDED (Report 5)','#6b5b95')
box(ax,0.03,0.87,0.22,0.08,'D435i: IR stereo 848x480\n@60-90 + IMU 200/250 Hz\n+ RGB 640x480 @30',fs=6.9,fc=cols['change'])
box(ax,0.28,0.87,0.2,0.08,'2nd camera (rear)\nonly after V4',fs=6.9,fc=cols['new'],ls='--')
box(ax,0.51,0.87,0.22,0.08,'micro-ROS: BNO085, hall\nencoder, VESC eRPM/I/V,\nRC + e-stop state',fs=6.9,fc=cols['change'])
box(ax,0.76,0.87,0.21,0.08,'time sync + extrinsics\n(Kalibr, one URDF)',fs=6.9,fc=cols['new'])
box(ax,0.03,0.72,0.2,0.09,'cuVSLAM stereo-inertial\n(Isaac ROS 3.2)\nmap lap -> localise',fs=6.9,fc=cols['new'])
box(ax,0.26,0.72,0.2,0.09,'robot_localization EKF\nVIO + wheel + IMU,\nslip/airborne gating',fs=6.9,fc=cols['new'])
box(ax,0.49,0.72,0.22,0.09,'terrain grid 2.5D\n(depth -> height, slope,\nroughness, class)',fs=6.9,fc=cols['new'])
box(ax,0.74,0.72,0.23,0.09,'opponents: YOLO11n/v8n TRT\n(car class) + depth +\ntracker (BFMC tracker kept)',fs=6.9,fc=cols['keep'])
box(ax,0.03,0.625,0.43,0.06,'track boundary: depth wall/edge fit + light seg. net (gated by experiment E1)',fs=6.8,fc=cols['new'])
box(ax,0.49,0.625,0.48,0.06,'surface class: colour/texture classifier on ground patches (E2)',fs=6.8,fc=cols['new'])
box(ax,0.03,0.47,0.27,0.09,'offline: map lap -> 3D track\nmodel, min-curvature line\n(rr3d/plan.py port)',fs=6.9,fc=cols['new'])
box(ax,0.33,0.47,0.3,0.09,'speed profile: friction circle,\nslope, crest lift-off, landing,\nlive grip scale (Scenario E)',fs=6.9,fc=cols['new'])
box(ax,0.66,0.47,0.31,0.09,'race behaviour: follow / pass /\nyield / defend; Frenet lateral\noffset (BFMC FSM pattern)',fs=6.9,fc=cols['change'])
box(ax,0.33,0.39,0.3,0.055,'local trajectory (vehicle frame, stamped)',fs=6.8,fc=cols['change'])
box(ax,0.03,0.2,0.28,0.12,'tracker: MAP / pure pursuit\n(V1b) -> NMPC v2 (V4+)\nwith speed loop on\nmeasured wheel speed',fs=6.9,fc=cols['change'])
box(ax,0.34,0.2,0.27,0.12,'command arbiter\n(BFMC supervisor, fixed)\nsingle e-stop owner,\nbrake on stop',fs=6.9,fc=cols['keep'])
box(ax,0.64,0.2,0.33,0.12,'race supervisor FSM:\nBOOT, CHECK, MAP, RACE,\nDEGRADED, RECOVER, SAFE_STOP\nhealth monitor + rosbag2',fs=6.9,fc=cols['change'])
box(ax,0.06,0.03,0.4,0.1,'STM32: deadman, RC override, brake\non silence; VESC current limit',fs=7,fc=cols['keep'])
box(ax,0.55,0.03,0.4,0.1,'VESC 6 MkVI (torque cap) + servo;\nhardware RC e-stop cuts drive power',fs=7,fc=cols['change'])
for a in [(0.14,0.87,0.13,0.81),(0.62,0.87,0.36,0.81),(0.23,0.765,0.26,0.765),(0.14,0.87,0.6,0.81),(0.14,0.87,0.85,0.81),
          (0.36,0.72,0.48,0.56),(0.6,0.72,0.48,0.56),(0.85,0.72,0.81,0.56),(0.16,0.47,0.33,0.515),(0.48,0.47,0.48,0.445),(0.81,0.47,0.6,0.445),
          (0.42,0.39,0.17,0.32),(0.31,0.26,0.34,0.26),(0.64,0.26,0.61,0.26),(0.47,0.2,0.26,0.13),(0.46,0.08,0.55,0.08)]:
    arr(ax,*a)
for i,(k,l) in enumerate([('keep','keep from BFMC'),('change','BFMC, changed'),('new','new for ICRA')]):
    ax.add_patch(Rectangle((0.62+i*0.13,0.005),0.02,0.015,fc=cols[k],ec=NAVY,lw=0.5)); ax.text(0.645+i*0.13,0.012,l,fontsize=6.8,va='center')
fig.tight_layout(pad=0.2); fig.savefig(out+'target_arch.png',dpi=220); plt.close()

# ---------- F3 compute budget ----------
fig,(a1,a2)=plt.subplots(1,2,figsize=(7.4,2.6),gridspec_kw={'width_ratios':[1.15,1]})
items=[('cuVSLAM stereo-inertial',4.5,TEAL),('Depth -> terrain grid',4.0,'#57a7b3'),('Opponent detector YOLO n FP16',6.0,NAVY),('Boundary seg. net (if E1 passes)',7.0,'#2b5277'),('Image conv./resize',2.0,GREY),('Margin (thermal, spikes)',9.8,'#e8ecef')]
b=0
for n,v,c in items:
    a1.barh(0,v,left=b,color=c,edgecolor='white'); 
    if v>3: a1.text(b+v/2,0,f'{v:.0f}',ha='center',va='center',color='white' if c not in ('#e8ecef',) else '#333',fontsize=8.5)
    b+=v
a1.axvline(33.3,c=RED,lw=1.4); a1.text(33.0,-0.3,'33 ms\n= 30 Hz',color=RED,ha='right',fontsize=7.5)
a1.set_xlim(0,36); a1.set_yticks([]); a1.set_xlabel('GPU time per 30 Hz frame (ms), planning estimate'); a1.set_title('GPU (1024-core Ampere, no DLA)')
a1.legend([plt.Rectangle((0,0),1,1,fc=c) for _,_,c in items],[n for n,_,_ in items],fontsize=6.8,frameon=False,loc='upper center',bbox_to_anchor=(0.5,-0.32),ncol=2)
cores=['Core 0','Core 1','Core 2','Core 3','Core 4','Core 5']
use=[('drivers: RealSense +\nmicro-ROS agent',[0.7,0.0,0,0,0,0]),('estimation: VIO front\n+ EKF',[0,0.6,0.2,0,0,0]),('planning + control\n(isolated, SCHED_FIFO)',[0,0,0,0.0,0,0.45]),('perception CPU parts\n(post-proc, grid)',[0,0,0.4,0.6,0,0]),('logging rosbag2\n+ UI + OS',[0.1,0,0,0,0.6,0.1])]
cc=[GREY,TEAL,RED,NAVY,ORANGE]
left=np.zeros(6)
for (n,u),c in zip(use,cc):
    a2.bar(range(6),u,bottom=left,color=c,label=n,edgecolor='white'); left+=np.array(u)
a2.axhline(0.8,c=RED,ls='--',lw=1); a2.text(5.4,0.82,'80% cap',color=RED,fontsize=7.5,ha='right')
a2.set_xticks(range(6)); a2.set_xticklabels(cores,fontsize=7.5); a2.set_ylim(0,1.05); a2.set_ylabel('planned load')
a2.set_title('CPU (6x A78AE @ 1.7 GHz)'); a2.legend(fontsize=6.3,frameon=False,loc='upper center',bbox_to_anchor=(0.5,-0.14),ncol=3)
fig.tight_layout(); fig.savefig(out+'compute.png',dpi=220); plt.close()

# ---------- F4 latency ----------
fig,ax=plt.subplots(figsize=(7.4,2.45))
stg=['exposure +\nreadout','USB +\ndriver','perception','planner\nwait+run','traj. gen\nwait+run','controller\nwait+run','supervisor\n+ micro-ROS','PWM frame\n(50 Hz)']
bf=[8,25,10,30,25,30,15,10]; tg=[5,15,12,0,0,8,6,5]
cols8=[GREY,'#b0b8c1',TEAL,ORANGE,'#e0a35c',RED,PURP,NAVY]
for row,vals,lab in [(1,bf,'BFMC as built (est.)'),(0,tg,'ICRA target')]:
    l=0
    for v,c,s in zip(vals,cols8,stg):
        if v>0:
            ax.barh(row,v,left=l,color=c,edgecolor='white'); 
            if v>=8: ax.text(l+v/2,row,str(v),ha='center',va='center',color='white',fontsize=8)
        l+=v
    ax.text(l+2,row,f'{l} ms',va='center',fontsize=9,fontweight='bold')
ax.set_yticks([0,1]); ax.set_yticklabels(['ICRA target\n(event-driven chain)','BFMC as built\n(timer chain, mean)'],fontsize=8.5)
ax.set_xlim(0,185); ax.set_xlabel('camera photon to PWM edge (ms); INFERRED from rates in race_day.launch.py, not measured')
ax.legend([plt.Rectangle((0,0),1,1,fc=c) for c in cols8],[s.replace('\n',' ') for s in stg],fontsize=6.8,frameon=False,ncol=4,loc='upper center',bbox_to_anchor=(0.5,-0.33))
fig.tight_layout(); fig.savefig(out+'latency.png',dpi=220); plt.close()

# ---------- F5 speed limits ----------
fig,(a1,a2)=plt.subplots(1,2,figsize=(7.4,3.0))
k=np.linspace(0.05,1.5,300); g=9.81
for mu,c,l in [(1.0,NAVY,'carpet/foam mu 1.0'),(0.6,TEAL,'turf/concrete mu 0.6'),(0.35,ORANGE,'loose gravel mu 0.35')]:
    a1.plot(1/k,np.sqrt(mu*g/k),c=c,lw=2,label=l)
a1.plot(1/k,np.sqrt(0.6*g*np.cos(np.radians(10))/k)*0+np.sqrt((0.6*np.cos(np.radians(10))-np.sin(np.radians(10))*0)*g/k)*np.sqrt(1-0.0),c=TEAL,lw=0)
a1.set_xlim(0.7,8); a1.set_ylim(0,9); a1.set_xlabel('corner radius R (m)'); a1.set_ylabel('v max (m/s)'); a1.set_title('Lateral limit v = sqrt(mu g R)')
a1.axhline(5.0,c=GREY,ls=':',lw=1); a1.text(7.9,5.15,'~5 m/s planning cap',fontsize=7.5,ha='right',color=GREY); a1.legend(fontsize=7.5,frameon=False,loc='upper left')
R=np.linspace(0.3,3,200)
a2.plot(R,np.sqrt(g*R),c=RED,lw=2,label='crest lift-off v = sqrt(g R_crest)')
th=np.radians(np.linspace(0,25,6))
for mu,c in [(0.6,TEAL),(0.35,ORANGE)]:
    pass
a2.set_xlabel('crest radius of curvature (m)'); a2.set_ylabel('v (m/s)'); a2.set_title('Vertical limit over a crest'); a2.set_ylim(0,6)
a2.axhline(3.0,c=GREY,ls=':'); a2.text(0.32,3.1,'R = 0.9 m crest: 3.0 m/s',fontsize=7.5,ha='left',color=GREY)
ins=a2.inset_axes([0.58,0.1,0.4,0.31])
s=np.linspace(0,25,50); 
for mu,c in [(0.6,TEAL),(0.35,ORANGE)]:
    ins.plot(s,np.maximum(0,mu*np.cos(np.radians(s))-np.sin(np.radians(s)))*g,c=c,lw=1.5)
ins.set_title('uphill accel. cap (m/s²) vs slope (deg)',fontsize=6.5); ins.tick_params(labelsize=6)
a2.legend(fontsize=7.5,frameon=False,loc='upper left')
fig.tight_layout(); fig.savefig(out+'speedlimits.png',dpi=220); plt.close()

# ---------- F6 terrain-aware speed (Scenario E formalised) ----------
fig,ax=plt.subplots(figsize=(7.4,2.9)); ax.set_xlim(0,1); ax.set_ylim(0,1); ax.axis('off')
B=[(0.01,0.6,'Depth + RGB\n(front D435i)'),(0.01,0.15,'Wheel speed (hall),\nVESC eRPM/current,\nIMU, VIO velocity')]
for x,y,t in B: box(ax,x,y,0.15,0.27,t,fs=7.3)
box(ax,0.21,0.6,0.17,0.27,'Look-ahead terrain:\nheight, slope, roughness,\nsurface class + conf.',fs=7.1,fc='white')
box(ax,0.21,0.15,0.17,0.27,'Under-wheel grip:\nslip ratio, lat. residual\n(ay meas vs v·r)',fs=7.1,fc='white')
box(ax,0.43,0.38,0.17,0.3,'Grip map mu(s)\nprior per class,\nBayesian update\nfrom slip evidence',fs=7.2,fc='#fbe9cf')
box(ax,0.65,0.38,0.15,0.3,'Speed profile\nre-solve each 0.1 s\nfriction circle +\nslope + crest',fs=7.2,fc='white')
box(ax,0.84,0.38,0.15,0.3,'Tracker / MPC\n+ traction limit\n(VESC current)',fs=7.2,fc='white')
for a in [(0.16,0.735,0.21,0.735),(0.16,0.285,0.21,0.285),(0.38,0.735,0.43,0.6),(0.38,0.285,0.43,0.46),(0.6,0.53,0.65,0.53),(0.8,0.53,0.84,0.53)]: arr(ax,*a)
arr(ax,0.915,0.38,0.3,0.15,cs='arc3,rad=-0.12',c=GREY,ls='--'); ax.text(0.62,0.115,'measured response closes the loop (did the car slip at the planned speed?)',fontsize=7.3,color=GREY,ha='center')
ax.text(0.515,0.93,'Prior: look-ahead class sets mu before the car reaches the surface; evidence: slip corrects it within ~0.5 s',fontsize=7.6,ha='center',color=NAVY)
fig.tight_layout(pad=0.2); fig.savefig(out+'terrain_speed.png',dpi=220); plt.close()

# ---------- F7 supervisor FSM ----------
fig,ax=plt.subplots(figsize=(7.4,3.3)); ax.set_xlim(0,1); ax.set_ylim(0,1); ax.axis('off')
S={'BOOT':(0.02,0.62),'PRECHECK':(0.18,0.62),'MAP_LAP':(0.36,0.78),'RACE':(0.58,0.62),'DEGRADED':(0.58,0.22),'RECOVER':(0.36,0.22),'SAFE_STOP':(0.82,0.42)}
desc={'BOOT':'nodes up,\nparams loaded','PRECHECK':'sensor rates, calib\nhash, VIO init,\nRC armed','MAP_LAP':'slow lap, record\nmap + line','RACE':'raceline, full\nspeed profile','DEGRADED':'VIO weak: odom\n+ reactive corridor,\n<=50% speed','RECOVER':'stuck / off-line:\nreverse 0.5 m,\nre-localise','SAFE_STOP':'brake to 0,\nhold, log reason'}
for k,(x,y) in S.items():
    c={'SAFE_STOP':'#f4d6d6','RACE':'#d7ebdc','DEGRADED':'#fbe9cf'}.get(k,LT)
    box(ax,x,y,0.15,0.17,k+'\n'+desc[k],fs=6.8,fc=c)
def A(a,b,t,cs='arc3,rad=0',dx=0,dy=0):
    (x1,y1),(x2,y2)=S[a],S[b]; arr(ax,x1+0.075,y1+0.085,x2+0.075,y2+0.085,cs=cs)
    ax.text((x1+x2)/2+0.075+dx,(y1+y2)/2+0.085+dy,t,fontsize=6.3,color=NAVY,ha='center')
arr(ax,0.17,0.705,0.18,0.705); arr(ax,0.33,0.75,0.36,0.82); ax.text(0.345,0.79,'map\nneeded',fontsize=6.3,color=NAVY,ha='right')
arr(ax,0.51,0.86,0.6,0.79); ax.text(0.57,0.86,'map OK',fontsize=6.3,color=NAVY)
arr(ax,0.33,0.68,0.58,0.68); ax.text(0.45,0.65,'map loaded',fontsize=6.3,color=NAVY)
arr(ax,0.64,0.62,0.64,0.39); ax.text(0.645,0.5,'VIO conf < thr\nor track loss',fontsize=6.3,color=NAVY)
arr(ax,0.68,0.39,0.68,0.62); ax.text(0.69,0.42,'re-localised\n2 s stable',fontsize=6.3,color=NAVY,ha='left')
arr(ax,0.58,0.3,0.51,0.3); ax.text(0.545,0.32,'stuck',fontsize=6.3,color=NAVY,ha='center')
arr(ax,0.51,0.26,0.58,0.26); ax.text(0.545,0.235,'free',fontsize=6.3,color=NAVY,ha='center')
arr(ax,0.73,0.7,0.82,0.55); arr(ax,0.73,0.3,0.82,0.45); arr(ax,0.43,0.22,0.86,0.42,cs='arc3,rad=0.35')
ax.text(0.86,0.66,'any: e-stop, rollover,\nstale cmd, thermal,\nRC takeover',fontsize=6.4,color=RED)
ax.text(0.02,0.05,'Every transition is logged with reason and timestamp; SAFE_STOP is latching and needs an operator reset.\nThe STM32 deadman and the hardware RC e-stop act independently of this FSM (Report 5).',fontsize=7,color='#444')
fig.tight_layout(pad=0.2); fig.savefig(out+'supervisor.png',dpi=220); plt.close()

# ---------- F8 roadmap ----------
import datetime as dt
fig,ax=plt.subplots(figsize=(7.4,3.4))
D=lambda s: dt.date(*map(int,s.split('-')))
rows=[('Repo + CI + bag pipeline','2026-12-14','2027-01-10',NAVY),('Brain port: P0 fixes, Car1 laps','2026-12-20','2027-01-15',RED),('Encoder + VESC telemetry in EKF','2027-01-05','2027-01-31',ORANGE),
('VIO bring-up (cuVSLAM) + Kalibr','2027-01-05','2027-02-15',TEAL),('Stock Slash autonomous (Config A)','2027-01-16','2027-01-31',RED),
('Perception study E1-E4','2027-01-20','2027-03-01',TEAL),('3D map lap + raceline + speed profile','2027-02-01','2027-03-05',ORANGE),
('Supervisor FSM + fallbacks','2027-02-01','2027-03-05',RED),('A/B runs, same controller','2027-02-20','2027-03-10',GREY),('Opponent handling + NMPC v2','2027-03-05','2027-04-15',NAVY),
('Registration video','2027-03-05','2027-03-15',PURP),('Freeze, torture + regression','2027-04-10','2027-04-30',GREY),('Reliability freeze + travel','2027-05-01','2027-05-23',GREY)]
for i,(n,a,b,c) in enumerate(rows[::-1]):
    ax.barh(i,(D(b)-D(a)).days,left=D(a),color=c,height=0.6)
for g,d in [('V0','2026-12-20'),('V1','2027-01-15'),('V1b','2027-01-31'),('V2','2027-02-05'),('V3','2027-02-20'),('V4','2027-03-10'),('V5','2027-03-15'),('V6','2027-04-30')]:
    ax.axvline(D(d),c=RED,lw=0.7,ls='--'); ax.text(D(d),len(rows)-0.3,g,color=RED,fontsize=7.5,ha='center')
ax.set_yticks(range(len(rows))); ax.set_yticklabels([r[0] for r in rows[::-1]],fontsize=7.4); ax.tick_params(axis='y',length=0); ax.set_xlim(D('2026-12-10'),D('2027-05-25'))
import matplotlib.dates as mdates
ax.xaxis.set_major_locator(mdates.MonthLocator()); ax.xaxis.set_major_formatter(mdates.DateFormatter('%b'))
ax.spines['left'].set_visible(False); ax.set_ylim(-0.6,len(rows)+0.2)
fig.tight_layout(); fig.savefig(out+'roadmap.png',dpi=220); plt.close()
print('ok')
