import matplotlib; matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch
fig,ax=plt.subplots(figsize=(16,9),dpi=130); ax.set_xlim(0,160); ax.set_ylim(0,90); ax.axis('off')
def box(x,y,w,h,title,body,fc):
    ax.add_patch(FancyBboxPatch((x,y),w,h,boxstyle='round,pad=0.6',fc=fc,ec='#333',lw=1.4))
    ax.text(x+w/2,y+h-2.5,title,ha='center',va='top',fontsize=12.5,weight='bold')
    ax.text(x+w/2,y+h-7,body,ha='center',va='top',fontsize=10.2,linespacing=1.35)
def arr(x1,y1,x2,y2,lab='',c='#333',dx=0,dy=1.6):
    ax.annotate('',xy=(x2,y2),xytext=(x1,y1),arrowprops=dict(arrowstyle='-|>',lw=2.2,color=c,mutation_scale=18))
    if lab: ax.text((x1+x2)/2+dx,(y1+y2)/2+dy,lab,ha='center',fontsize=9.5,color=c,style='italic')
ax.text(80,87,'Wheel-speed sensing: how the information flows',ha='center',fontsize=18,weight='bold')
ax.text(80,83,'Physical sensing (left) -> STM32 measures pulses -> Jetson fuses and decides -> STM32 drives the car',ha='center',fontsize=11,color='#555')
# row 1 sensing
box(2,56,28,22,'1  Magnets on shafts','S1: 4 magnets in a collar\non the front centre shaft\nS2: magnets in the spur gear\nS1: 4 pulses per shaft turn','#fde2e2')
box(36,56,28,22,'2  Hall switches','DRV5032 (x2), 3.3 V\nOutput goes LOW when\na magnet passes\n= clean square wave','#e3f4e3')
box(70,56,36,22,'3  STM32 F401RE','Timer input capture on 2 pins\nmeasures time between pulses\n-> shaft rpm -> m/s\n(x diff ratio, x tyre circumference)\nupdates every 10 ms (100 Hz)','#e3ecfb')
box(112,56,46,22,'4  Jetson (ROS 2)','Serial/USB packet in: t, S1, S2\nNode publishes /wheel_speed\nEKF (robot_localization) fuses:\nwheel speed + BNO085 IMU\n+ D435 visual odometry -> /odom','#fff3d6')
arr(30,67,36,67,'field',dy=4.5)
arr(64,67,70,67,'pulses',dy=4.5)
arr(106,67,112,67,'UART',dy=4.5)
# row 2 decisions
box(112,22,46,24,'5  Planner + controller','Knows true speed and position\nSpeed PID holds target m/s\nSlip check: S1 vs S2 and vs\nIMU -> cut throttle if wheels spin\n(traction control)','#fff3d6')
box(64,22,40,24,'6  STM32 PWM out','Receives throttle + steering\nfrom Jetson (50 Hz)\nGenerates servo and ESC PWM\nWatchdog: no message for 100 ms\n-> neutral throttle (failsafe)','#e3ecfb')
box(10,22,46,24,'7  Car moves','VXL-3s ESC -> Velineon motor\n-> centre diff -> shafts -> wheels\nServo -> steering\nShafts turn the magnets again\n-> back to step 1 (closed loop)','#eeeeee')
arr(135,56,135,46,'/odom, speed',dx=7,dy=0)
arr(112,34,104,34,'cmd',dy=1.6)
arr(64,34,56,34,'PWM',dy=1.6)
ax.annotate('',xy=(16,56),xytext=(16,46),arrowprops=dict(arrowstyle='-|>',lw=2.2,color='#888',ls='--',mutation_scale=18))
ax.text(18,51,'loop',fontsize=9.5,color='#888',style='italic')
# formula strip
ax.add_patch(FancyBboxPatch((2,2),156,13,boxstyle='round,pad=0.6',fc='#fafafa',ec='#999'))
ax.text(5,12,'Maths the STM32 does',fontsize=11.5,weight='bold',va='top')
ax.text(5,7.8,'shaft rev/s = pulses per second / 4      wheel rev/s = shaft rev/s / diff ratio (~2.85, check on the car)      speed m/s = wheel rev/s x pi x tyre diameter\n'
 'Calibrate once: push the car exactly 10 m, count pulses, store "metres per pulse". Rear shaft speed = 2 x S2 - S1 (centre diff).',fontsize=10,va='top',linespacing=1.5)
plt.savefig('/mnt/project-files/traxxas-order-wheelspin-2026-12-14/encoder/RoboRacer_wheel_speed_information_flow.png',bbox_inches='tight')
