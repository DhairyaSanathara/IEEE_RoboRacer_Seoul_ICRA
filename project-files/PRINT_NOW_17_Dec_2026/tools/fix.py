# 17 Dec strength-recheck fixes applied to the laptop's STLs (mesh booleans, manifold3d)
import trimesh, numpy as np
from trimesh.creation import box, cylinder
SRC='/home/user/repo/cad/12_PRINT_NOW_17_Dec_2026/'; OUT='/home/user/fix/out/'
import os; os.makedirs(OUT,exist_ok=True)
def B(x0,x1,y0,y1,z0,z1):
    b=box(extents=[x1-x0,y1-y0,z1-z0]); b.apply_translation([(x0+x1)/2,(y0+y1)/2,(z0+z1)/2]); return b
def C(x,y,r,z0,z1,s=64):
    c=cylinder(radius=r,height=z1-z0,sections=s); c.apply_translation([x,y,(z0+z1)/2]); return c
U=lambda *m: trimesh.boolean.union(list(m),engine='manifold')
D=lambda a,*m: trimesh.boolean.difference([a]+list(m),engine='manifold')
def prism_yz(pts,x0,x1):
    # polygon in (y,z) extruded along x
    from shapely.geometry import Polygon
    p=trimesh.creation.extrude_polygon(Polygon(pts),x1-x0)   # in XY, extruded +Z
    T=np.array([[0,0,1,x0],[1,0,0,0],[0,1,0,0],[0,0,0,1]])  # (u,v,w)->(x=w+x0,y=u,z=v)
    p.apply_transform(T); return p
res={}
# ---- M-38 box shelf: 2.4 x 8 rim all round + one cross rib each way, on the boss side
m=trimesh.load(SRC+'RR27-M-38_Box-shelf_PETG_x1.stl'); v0=m.volume
H=8.0; o=59.5; w=2.4
rim=D(B(-o,o,-o,o,0,H),B(-o+w,o-w,-o+w,o-w,-1,H+1))
ribx=B(-o+1,o-1,-1.2,1.2,0,H)            # along x at y=0
riby=B(-1.2,1.2,-o+1,o-1,0,H)            # along y at x=0
riby=D(riby,B(-2,2,22.5,37.5,-1,H+1))    # gap at the cable slot (y 24-36)
add=U(rim,ribx,riby)
# keep clear of the 4 corner pillars (Ø7 posts under the shelf) and the corner screw holes
for x in (-54,54):
    for y in (-50,50): add=D(add,C(x,y,4.2,-1,H+1))
new=U(m,add)
for x in (-54,54):
    for y in (-50,50): new=D(new,C(x,y,1.7,-1,H+1))
new.export(OUT+'RR27-M-38b_Box-shelf-ribbed_PETG_x1.stl'); res['M-38b']=(v0,new.volume,new.bounds)
# ---- M-12 power board tray: side cheeks = channel section, full foot height at the root
m=trimesh.load(SRC+'RR27-M-12_Power-board-tray_PETG_x1.stl'); v0=m.volume
prof=[(-42,0),(-42,19.6),(-30,19.6),(-12,8.0),(42,8.0),(42,0)]
parts=[m]
for s in (1,-1):
    xa,xb=(40.5,43.0) if s>0 else (-43.0,-40.5)
    parts.append(prism_yz(prof,xa,xb))
    pa,pb=(39.3,43.0) if s>0 else (-43.0,-39.3)
    parts.append(B(pa,pb,-41.5,41.5,0,2.6))          # base strip tying cheek to plate edge
    parts.append(B(pa,pb,-42,-38.6,0,19.6))          # tie cheek to foot
new=U(*parts)
# re-open the 4 foot screw holes in case a tie block touched them (they run along y at z~9)
new.export(OUT+'RR27-M-12b_Power-board-tray-stiffened_PETG_x1.stl'); res['M-12b']=(v0,new.volume,new.bounds)
# ---- M-35 Nucleo tray: M3 insert bosses OD 7.6 -> 8.0
m=trimesh.load(SRC+'RR27-M-35_Nucleo-F401RE-tray_PETG_x1.stl'); v0=m.volume
new=m
for (x,y) in [(-23.13,13.32),(9.89,-38.75)]:
    new=U(new,C(x,y,4.0,1.0,11.5))
    new=D(new,C(x,y,2.0,4.5,12))   # Ø4.0 insert hole, same depth as before (7 mm from top)
new.export(OUT+'RR27-M-35b_Nucleo-F401RE-tray_PETG_x1.stl'); res['M-35b']=(v0,new.volume,new.bounds)
# ---- M-26d camera clamp: bar holes Ø3.4 -> Ø5.1 for 3.2 x 5 x 4 metal sleeves
m=trimesh.load(SRC+'RR27-M-26d_Front-camera-clamp_PETG_x1.stl'); v0=m.volume
new=D(m,C(-22.5,6,2.55,-1,5),C(22.5,6,2.55,-1,5))
new.export(OUT+'RR27-M-26e_Front-camera-clamp-sleeved_PETG_x1.stl'); res['M-26e']=(v0,new.volume,new.bounds)
for k,(a,b,bb) in res.items(): print(k,'vol',round(a/1000,2),'->',round(b/1000,2),'cm3  (+%.1f g PETG)'%((b-a)/1000*1.27),'bounds',bb.round(1).tolist())
