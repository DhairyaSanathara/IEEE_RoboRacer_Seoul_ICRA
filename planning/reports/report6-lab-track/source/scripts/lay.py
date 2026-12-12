import sys; sys.path.insert(0,'/tmp/r4/R6/pr2')
import numpy as np
from geom import build, pose_at
def stadium(x0,y0,x1,y1,R,ds=0.25):
    pts=[]
    segs=[((x0+R,y0),(x1-R,y0)),None,((x1,y0+R),(x1,y1-R)),None,((x1-R,y1),(x0+R,y1)),None,((x0,y1-R),(x0,y0+R)),None]
    cs=[(x1-R,y0+R,-90),(x1-R,y1-R,0),(x0+R,y1-R,90),(x0+R,y0+R,180)]
    out=[]
    for i,(a,b) in enumerate([segs[0],segs[2],segs[4],segs[6]]):
        a=np.array(a);b=np.array(b);n=max(int(np.linalg.norm(b-a)/ds),1)
        for t in np.linspace(0,1,n,endpoint=False): out.append(tuple(a+(b-a)*t))
        cx,cy,a0=cs[i]
        for th in np.linspace(a0,a0+90,8,endpoint=False):
            out.append((cx+R*np.cos(np.radians(th)),cy+R*np.sin(np.radians(th))))
    return out
B3=dict(name="Layout B3", room=(12.0,8.0), width=1.22, pts=stadium(1.25,1.2,10.75,6.8,1.25))
if __name__=='__main__':
    r=build(B3); print(r['L'],r['Rmin'],r['ok_room'])
