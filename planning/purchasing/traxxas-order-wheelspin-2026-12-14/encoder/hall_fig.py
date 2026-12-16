import matplotlib; matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import Rectangle, Circle, FancyBboxPatch
fig,ax=plt.subplots(figsize=(12,6.2),dpi=110); ax.set_xlim(0,12); ax.set_ylim(0,6.2); ax.axis('off')
ax.text(6,5.95,"How one wheel-speed sensor (S1) is built and wired",ha='center',fontsize=15,weight='bold',color='#1F3864')
# shaft + collar (side view)
ax.add_patch(Rectangle((0.3,2.75),4.2,0.5,color='#9fb6d6')); ax.text(3.1,3.35,"Front centre driveshaft (TRX6855)",fontsize=9)
ax.add_patch(Rectangle((1.6,2.3),1.4,1.4,color='#e7c27d',ec='k')); ax.text(3.1,2.45,"Printed PETG collar\n(clamped on shaft)",fontsize=8.5)
for y in (3.55,):
    ax.add_patch(Rectangle((2.05,y),0.5,0.18,color='#c0392b')); ax.text(0.3,3.95,"magnet 6x2 mm\n(4 around collar)",fontsize=8.5,color='#c0392b')
# gap + sensor
ax.annotate("",xy=(2.3,3.75),xytext=(2.3,4.15),arrowprops=dict(arrowstyle='<->'))
ax.text(3.1,3.9,"2-3 mm gap",fontsize=8.5)
ax.add_patch(Rectangle((1.95,4.15),0.7,0.35,color='#333')); ax.text(2.3,4.32,"SS451A",ha='center',va='center',color='w',fontsize=7.5)
ax.add_patch(Rectangle((1.75,4.5),1.1,0.25,color='#8e8e8e')); ax.text(2.3,4.9,"printed bracket screwed to the tub floor",ha='center',fontsize=8)
# legs
for i,(x,lab,c) in enumerate([(2.07,'1  +3.3 V','#d62728'),(2.3,'2  GND','k'),(2.53,'3  OUT','#2ca02c')]):
    ax.plot([x,x,4.9],[4.15,4.0-0.0,0],alpha=0)  # placeholder
# wires to STM32
ys=[4.35,4.05,3.75]
for (lab,c,y) in zip(['pin 1  supply','pin 2  ground','pin 3  output'],['#d62728','k','#2ca02c'],ys):
    ax.plot([2.65,6.9],[4.3,y+0.0],color=c,lw=2.2)
ax.add_patch(FancyBboxPatch((6.9,3.3),2.2,1.4,boxstyle='round,pad=0.05',fc='#e8f0fa',ec='#1F3864'))
ax.text(8.0,4.5,"STM32 Nucleo-F401RE",ha='center',weight='bold',fontsize=9.5)
ax.text(7.0,4.2,"pin 1  ->  3.3 V",fontsize=8.5,color='#d62728'); ax.text(7.0,3.9,"pin 2  ->  GND",fontsize=8.5); ax.text(7.0,3.45,"pin 3  ->  timer input\n(internal pull-up ON)",fontsize=8.5,color='#2ca02c')
ax.annotate("",xy=(10.4,4.05),xytext=(9.15,4.05),arrowprops=dict(arrowstyle='->',lw=2))
ax.text(9.2,4.2,"USB, 100 Hz",fontsize=8.5)
ax.add_patch(FancyBboxPatch((10.45,3.6),1.4,0.9,boxstyle='round,pad=0.05',fc='#eef7ea',ec='#2e7d32')); ax.text(11.15,4.05,"Jetson\nspeed, slip",ha='center',va='center',fontsize=9)
# signal
ax.text(0.3,1.65,"What the STM32 sees on pin 3:",fontsize=10,weight='bold')
xs=[0.3];ys2=[1.2]
import numpy as np
x=0.3
for k in range(8):
    xs+= [x+0.55,x+0.55,x+0.75,x+0.75]; ys2+=[1.2,0.7,0.7,1.2]; x+=0.75
ax.plot(xs,ys2,color='#2ca02c',lw=2); ax.text(x+0.1,1.15,"3.3 V (no magnet)",fontsize=8.5); ax.text(x+0.1,0.65,"0 V each time a magnet passes",fontsize=8.5)
ax.text(0.3,0.25,"Speed: shaft rev/s = 1 / (4 x time between pulses).  4 magnets per turn.  S2 is the same sensor facing magnets glued in the spur gear.",fontsize=9)
ax.text(7.0,2.75,"Why SS451A:\n- always on (the DRV5032 only checks 5-20 times/s and misses pulses)\n- runs on 3.3 V, no level shifting\n- 3 through-hole legs: solder wires on, no PCB\n- either magnet pole works, so magnets can't go in wrong",fontsize=8.8,va='top',bbox=dict(fc='#fff8e6',ec='#e0b252'))
fig.savefig('/mnt/project-files/traxxas-order-wheelspin-2026-12-14/encoder/RoboRacer_hall_sensor_SS451A_wiring.png',bbox_inches='tight')
