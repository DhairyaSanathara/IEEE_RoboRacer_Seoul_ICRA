import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Rectangle, Circle, FancyBboxPatch
fig,(ax,bx)=plt.subplots(1,2,figsize=(16,8.5),gridspec_kw={'width_ratios':[1.55,1]})
# ---- top view
ax.set_title("Slash 4x4 Ultimate - top view (schematic, not to scale)\nWhere the 2 wheel-speed sensors go",fontsize=13,weight="bold")
ax.add_patch(FancyBboxPatch((-120,-260),240,520,boxstyle="round,pad=6",fc="#f2f2f2",ec="#555",lw=1.5))
for x in (-150,150):
    for y in (-200,200):
        ax.add_patch(Rectangle((x-22,y-50),44,100,fc="#333",ec="k"))
ax.text(0,275,"FRONT",ha="center",fontsize=12,weight="bold")
ax.text(0,-285,"REAR",ha="center",fontsize=12,weight="bold")
for y,n in ((200,"Front diff"),(-200,"Rear diff")):
    ax.add_patch(Rectangle((-30,y-22),60,44,fc="#9ecae1",ec="k")); ax.text(0,y,n,ha="center",va="center",fontsize=9)
    ax.plot([-128,-30],[y,y],c="#666",lw=3); ax.plot([30,128],[y,y],c="#666",lw=3)
ax.add_patch(Rectangle((-30,-25),60,50,fc="#9ecae1",ec="k")); ax.text(0,0,"Centre diff\n+ spur gear",ha="center",va="center",fontsize=8.5)
ax.add_patch(Circle((62,-5),20,fc="#fdae6b",ec="k")); ax.text(62,-5,"Motor\n3500",ha="center",va="center",fontsize=7.5)
ax.text(105,-40,"Velineon 3500 is sensorless\nand the ESC gives no rpm out:\nmotor speed can't be read",fontsize=8,color="#b30000")
ax.plot([0,0],[25,178],c="#444",lw=5); ax.plot([0,0],[-25,-178],c="#444",lw=5)
ax.text(8,150,"front centre driveshaft",fontsize=8); ax.text(8,-150,"rear centre driveshaft",fontsize=8)
ax.add_patch(Rectangle((-115,-60),60,120,fc="#c7e9c0",ec="k",alpha=.8)); ax.text(-85,0,"Battery\n3S",ha="center",fontsize=8)
for y,lab in ((95,"S1  FRONT sensor"),(-95,"S2  REAR sensor")):
    ax.add_patch(Rectangle((-9,y-8),18,16,fc="#e6550d",ec="k",zorder=5))
    ax.add_patch(Rectangle((-26,y-6),12,12,fc="#3182bd",ec="k",zorder=5))
    ax.annotate(lab+"\n(magnet collar on shaft +\nDRV5032 hall switch on bracket)",(-20,y),(22,y+12 if y>0 else y-30),fontsize=8.5,weight="bold",color="#a63603",arrowprops=dict(arrowstyle="->",color="#a63603"))
ax.text(-200,-298,"Orange = magnet collar (4 x 6x2 mm magnets)   Blue = hall sensor on printed bracket",fontsize=8)
ax.set_xlim(-200,200); ax.set_ylim(-300,300); ax.set_aspect("equal"); ax.axis("off")
# ---- detail
bx.set_title("Detail: one sensor (side and end view)",fontsize=12,weight="bold")
bx.plot([-90,90],[60,60],c="#444",lw=10); bx.text(-90,72,"centre driveshaft",fontsize=8)
bx.add_patch(Rectangle((-15,45),30,30,fc="#fdae6b",ec="k")); bx.text(0,82,"printed PETG collar\n(clamped, 4 magnets)",ha="center",fontsize=8)
bx.add_patch(Rectangle((-6,22),12,13,fc="#3182bd",ec="k")); bx.text(10,26,"DRV5032 hall switch\n2-3 mm air gap",fontsize=8)
bx.add_patch(Rectangle((-25,5),50,15,fc="#bbb",ec="k")); bx.text(30,9,"printed bracket screwed\nto chassis tub",fontsize=8)
c=( -45,-60)
bx.add_patch(Circle(c,30,fc="#fdae6b",ec="k")); bx.add_patch(Circle(c,8,fc="#444"))
import math
for k in range(4):
    a=k*math.pi/2; bx.add_patch(Circle((c[0]+22*math.cos(a),c[1]+22*math.sin(a)),5,fc="#d62728",ec="k"))
bx.add_patch(Rectangle((c[0]-6,c[1]-48),12,10,fc="#3182bd",ec="k"))
bx.text(c[0]+38,c[1]-5,"End view: 4 magnets, 90 deg apart\n-> 4 pulses per shaft turn\n(any pole triggers DRV5032)",fontsize=8)
bx.text(-95,-135,"Wiring: VCC 3.3 V, GND, OUT -> STM32 timer/EXTI pin (one per sensor)\n"
 "Speed = pulses/s / 4 x (1/diff ratio) x wheel circumference\n"
 "Calibrate: push car 10 m straight, count pulses.\n"
 "Shaft spins ~3x wheel speed: lock magnets with CA glue + heat shrink.",fontsize=8.5,va="top")
bx.set_xlim(-100,110); bx.set_ylim(-190,110); bx.set_aspect("equal"); bx.axis("off")
plt.tight_layout(); plt.savefig("RoboRacer_wheel_speed_sensor_layout.png",dpi=130)
