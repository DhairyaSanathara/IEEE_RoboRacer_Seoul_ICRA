import glob, os, sys, numpy as np, trimesh, matplotlib
matplotlib.use("Agg"); import matplotlib.pyplot as plt
from mpl_toolkits.mplot3d.art3d import Poly3DCollection
OUT=sys.argv[1]
def draw(ax, m, color, alpha=1.0):
    v=m.vertices[m.faces]; n=m.face_normals
    light=np.clip(n@np.array([0.4,-0.5,0.8])/np.linalg.norm([0.4,-0.5,0.8]),0,1)*0.7+0.3
    c=np.array(matplotlib.colors.to_rgb(color))[None,:]*light[:,None]
    pc=Poly3DCollection(v,facecolors=np.c_[c,np.full(len(c),alpha)],edgecolors='none'); ax.add_collection3d(pc)
def setlim(ax, b):
    c=b.mean(0); r=(b[1]-b[0]).max()/2
    ax.set_xlim(c[0]-r,c[0]+r); ax.set_ylim(c[1]-r,c[1]+r); ax.set_zlim(c[2]-r,c[2]+r); ax.set_box_aspect((1,1,1))
files=sorted(glob.glob(f"{OUT}/stl/*.stl"))
cols=4; rows=int(np.ceil(len(files)/cols))
fig=plt.figure(figsize=(cols*4,rows*3.6))
for i,f in enumerate(files):
    m=trimesh.load(f); ax=fig.add_subplot(rows,cols,i+1,projection='3d'); draw(ax,m,'#e8731a')
    setlim(ax,m.bounds); ax.view_init(28,-55); ax.set_axis_off()
    e=m.extents; ax.set_title(f"{os.path.basename(f)[:-4]}\n{e[0]:.0f} x {e[1]:.0f} x {e[2]:.0f} mm",fontsize=8)
plt.tight_layout(); plt.savefig(f"{OUT}/preview_parts.png",dpi=110)
# assembly view from STEP-less: deck + parts
import cadquery as cq
fig=plt.figure(figsize=(12,8)); ax=fig.add_subplot(111,projection='3d')
deck=cq.importers.importStep(f"{OUT}/step/P01_deck_one_piece_lasercut.step"); cq.exporters.export(deck,"/tmp/claude-0/-home-user/d8bfd2d0-0769-53c8-982e-56805a17ef26/scratchpad/deck_tmp.stl")
allb=[]
md=trimesh.load("/tmp/claude-0/-home-user/d8bfd2d0-0769-53c8-982e-56805a17ef26/scratchpad/deck_tmp.stl"); draw(ax,md,'#333333'); allb.append(md.bounds)
for f in files:
    n=os.path.basename(f)
    if n.startswith(("P01","P12","P13","P02")): continue
    m=trimesh.load(f); draw(ax,m,'#e8731a'); allb.append(m.bounds)
# stand-ins
def box(c,s,col):
    b=trimesh.creation.box(extents=s); b.apply_translation(c); draw(ax,b,col,0.9)
box((140,0,6+35),(50,50,70),'#222244'); box((50,0,10+16.5),(79,100,33),'#1a7f3a'); box((-104,0,3+8),(70,42,16),'#2050c0')
box((140+17,0,6+70+4+7+12.5),(25,90,25),'#999999'); box((-18,40,13),(40,62,20),'#a02020')
for x,y in [(-90,40),(-90,-40),(100,40),(100,-40)]: box((x,y,-5-22.5),(5.5,5.5,45),'#bbbbbb')
b=np.vstack(allb); setlim(ax,np.array([b.min(0),b.max(0)])); ax.view_init(24,-130); ax.set_axis_off()
ax.set_title("Upper deck assembly (orange = printed, grey/green/blue = bought parts)",fontsize=10)
plt.tight_layout(); plt.savefig(f"{OUT}/preview_assembly.png",dpi=120)
