import matplotlib; matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import Circle, FancyBboxPatch
from PIL import Image
im=Image.open('/mnt/user-data/uploads/40e2519f-traxx.webp')
fig,ax=plt.subplots(figsize=(14,9.5),dpi=130)
ax.imshow(im,extent=(0,550,550,0)); fig.subplots_adjust(0,0,1,1)
ax.set_xlim(-300,860); ax.set_ylim(560,-20); ax.axis('off')
R='#d62728'; G='#2ca02c'; O='#ff7f0e'
ax.text(280,-5,'Slash 4x4 Ultimate (top view): where the wheel-speed sensors go',ha='center',fontsize=16,weight='bold')
ax.text(60,120,'FRONT',fontsize=12,weight='bold',color='#555',ha='center')
ax.text(500,115,'REAR',fontsize=12,weight='bold',color='#555',ha='center')
# S1 on front centre shaft
x1,y=225,272
ax.add_patch(FancyBboxPatch((x1-9,y-11),18,22,boxstyle='round,pad=1',fc=R,ec='k',lw=1.2,alpha=.9))
ax.add_patch(FancyBboxPatch((x1-7,y+14),14,9,boxstyle='round,pad=0.5',fc=G,ec='k',lw=1.2))
ax.annotate('S1  magnet collar on the long blue\ncentre driveshaft (4 magnets),\nin the front third of the shaft,\nclear of the steering servo',
 xy=(x1,y-12),xytext=(-290,80),fontsize=11,color=R,weight='bold',
 arrowprops=dict(arrowstyle='->',color=R,lw=2),bbox=dict(fc='white',ec=R))
ax.annotate('Hall switch DRV5032 on a printed\nbracket screwed to the tub floor,\n2-3 mm below the collar',
 xy=(x1,y+22),xytext=(-290,440),fontsize=11,color=G,weight='bold',
 arrowprops=dict(arrowstyle='->',color=G,lw=2),bbox=dict(fc='white',ec=G))
# S2 on spur gear
x2=385
ax.add_patch(Circle((x2,y),17,fill=False,ec=O,lw=3))
for dy in (-12,12):
    ax.add_patch(Circle((x2+4,y+dy),3.5,fc=R,ec='k'))
ax.add_patch(FancyBboxPatch((x2+20,y-5),10,10,boxstyle='round,pad=0.5',fc=G,ec='k',lw=1.2))
ax.annotate('S2  2-4 magnets glued into the face\nof the spur gear (centre diff case).\nHall switch on the gear cover / motor plate.\nThe rear centre shaft is only ~2 cm long:\nno room for a collar there.',
 xy=(x2+12,y+14),xytext=(560,440),fontsize=11,color=O,weight='bold',
 arrowprops=dict(arrowstyle='->',color=O,lw=2),bbox=dict(fc='white',ec=O))
ax.annotate('Motor (Velineon 3500, sensorless)\nsits beside the spur gear.\nIt cannot report speed.',
 xy=(345,235),xytext=(575,40),fontsize=10.5,color='#444',
 arrowprops=dict(arrowstyle='->',color='#444',lw=1.5),bbox=dict(fc='#f3f3f3',ec='#888'))
ax.text(575,195,'What each one tells you',fontsize=12,weight='bold')
ax.text(575,315,'S1 = front axle speed\nS2 = centre diff (spur) speed\nRear = 2 x S2 - S1\nS1 only is enough for speed;\nS1 + S2 shows front/rear wheelspin.',fontsize=11,
 bbox=dict(fc='#fffbe6',ec='#caa'))
ax.text(280,545,'Photo: Traxxas product image, annotated. Positions are approximate: confirm with the real car on the bench.',ha='center',fontsize=9,color='#666',style='italic')
plt.savefig('/mnt/project-files/traxxas-order-wheelspin-2026-12-14/encoder/RoboRacer_sensor_positions_on_chassis.png',bbox_inches='tight')
