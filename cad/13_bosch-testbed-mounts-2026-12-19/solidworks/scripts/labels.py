"""Letter outlines for the engraved labels, along the car, as closed polygons.  python labels.py"""
import os,numpy as np
from matplotlib.textpath import TextPath
from matplotlib.font_manager import FontProperties
H=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','reference','labels.txt');fp=FontProperties(family='DejaVu Sans',weight='bold');out=[]
for part,txt,x,y,cap in[('RR27-TB-01_main_deck','RR27-TB-01  FRONT >',-20,63.5,2.8),('RR27-TB-03_jetson_tray','TB-03 FRONT >',-61,29,3.2),('RR27-TB-04_power_board_tray','TB-04 FRONT >',25.5,0,3.0),('RR27-TB-05_nucleo_tray','TB-05',93.7,-2.5,2.7),('RR27-TB-09_rear_saddle','TB-09',-122.9,-43,2.4)]:
    p=TextPath((0,0),txt,size=cap/.729,prop=fp);q=[a for a in p.to_polygons(closed_only=True)];A=np.vstack(q);lo,hi=A.min(0),A.max(0);out.append(f'LABEL {part}')
    for a in q:
        a=a[:-1] if np.allclose(a[0],a[-1]) else a;b=[]
        for v in a:                                   # drop points closer than 0.12 mm
            if not b or np.hypot(*(v-b[-1]))>.12:b.append(v)
        if np.hypot(*(b[0]-b[-1]))<.12:b.pop()
        out.append('P '+' '.join(f'{v[0]-(lo[0]+hi[0])/2+x:.3f} {v[1]-(lo[1]+hi[1])/2+y:.3f}' for v in b))
    print(part,txt,'x',round(x-(hi[0]-lo[0])/2,1),round(x+(hi[0]-lo[0])/2,1),'loops',len(q),'lines',sum(len(l.split())//2 for l in out if l[0]=='P'))
open(H,'w').write('\n'.join(out)+'\n')
