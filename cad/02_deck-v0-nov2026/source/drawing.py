import csv, sys, ezdxf, matplotlib
matplotlib.use("Agg"); import matplotlib.pyplot as plt
from matplotlib.patches import Rectangle, FancyBboxPatch
from ezdxf.addons.drawing import RenderContext, Frontend
from ezdxf.addons.drawing.matplotlib import MatplotlibBackend
OUT=sys.argv[1]
fig,ax=plt.subplots(figsize=(16,9))
doc=ezdxf.readfile(f"{OUT}/dxf/P01_deck_one_piece_lasercut.dxf")
import numpy as np
from matplotlib.patches import Circle, Arc
for e in doc.modelspace():
    t=e.dxftype()
    if t=="LINE": ax.plot([e.dxf.start.x,e.dxf.end.x],[e.dxf.start.y,e.dxf.end.y],"k",lw=1.2)
    elif t=="CIRCLE": ax.add_patch(Circle((e.dxf.center.x,e.dxf.center.y),e.dxf.radius,fill=False,ec="k",lw=1))
    elif t=="ARC": ax.add_patch(Arc((e.dxf.center.x,e.dxf.center.y),2*e.dxf.radius,2*e.dxf.radius,theta1=e.dxf.start_angle,theta2=e.dxf.end_angle,ec="k",lw=1.2))
fp=[("LiDAR UST-10LX\n(on P03 mast)",140,0,50,50,"#334"),("Jetson Orin carrier\n(under P05 = transmitter spot 80x120)",50,0,79,100,"#1a7f3a"),
    ("Signature box 124x124\n(P09/P10/P11)",-104,0,124,124,"#e8731a"),("VESC 6 (P06)",-104,0,70,42,"#2050c0"),
    ("12 V buck-boost\n(P07)",-18,40,46,68,"#a02020"),("Switch panel\n(P08)",-24,-71,36,4,"#555")]
for n,x,y,w,h,c in fp:
    ax.add_patch(Rectangle((x-w/2,y-h/2),w,h,fill=False,ec=c,lw=1.6,ls="--"))
    ax.text(x,y+h/2+3,n,ha="center",va="bottom",fontsize=8,color=c)
for r in csv.DictReader(open(f"{OUT}/deck_holes.csv")):
    x,y=float(r["x_mm_deck"]),float(r["y_mm_deck"])
    ax.annotate(f"({x:g},{y:g})",(x,y),xytext=(3,-9),textcoords="offset points",fontsize=6,color="#900")
ax.annotate("",xy=(185,0),xytext=(150,0)); ax.arrow(175,-95,25,0,head_width=4,color="k"); ax.text(203,-95,"FRONT (+X)",va="center")
ax.text(-170,-100,"Deck frame: origin = deck centre, +X forward, +Y left. All holes 3.4 mm (M3) unless slot. Deck 340 x 160 mm, corner R12.\n"
        "Deck centre sits 162 mm ahead of the rear axle (half the 324 mm wheelbase). Chassis standoff slots: 20 mm long, measure and set.",fontsize=8,va="top")
ax.set_aspect("equal"); ax.set_xlim(-185,230); ax.set_ylim(-110,95); ax.axis("off")
ax.set_title("RoboRacer upper deck: top view, hole coordinates (mm)")
plt.tight_layout(); plt.savefig(f"{OUT}/deck_drawing_top_view.png",dpi=150); plt.savefig(f"{OUT}/deck_drawing_top_view.pdf")
