# turns the STL files into print orientation, checks them, writes STL + 3MF + PRINT_LIST.md + MOUNTS.md
import sys,os,struct,zipfile,numpy as np
root=sys.argv[1]; src=root+'/print_raw'; 
# STL axes: X = car left, Y = car up, Z = car forward. up = which way faces the ceiling on the printer
UP={'+Z':[[1,0,0],[0,0,-1],[0,1,0]],'-Z':[[1,0,0],[0,0,1],[0,-1,0]],'+X':[[1,0,0],[0,1,0],[0,0,1]],'+Y':[[0,0,-1],[0,1,0],[1,0,0]]}
N='no'; now='1_print_now'; me='2_measure_first'; wait='3_wait'
# part: up, pieces, group, orientation, walls, infill, supports, screws, inserts, why / what to measure
P={
'33_jetson_tray':('+Z',1,now,'flat, bosses up',5,40,N,'4x M2.5x6, 2 thumb screws M3x12, 2 dowels 3x8','4x M2.5',''),
'35_nucleo_tray':('+Z',1,now,'flat, bosses up',5,40,N,'3x M3x10 (the hole by the pin header: M2.5), 2 thumb screws, 2 dowels','2x M3, 1x M2.5',''),
'38_power_shelf':('-Z',1,now,'upside down, bosses up',5,50,N,'2 thumb screws into the posts','M3: 1 per module hole used, 16 for all modules',''),
'34_fan_guard':('+Z',1,now,'flat',4,100,N,'the 4 fan screws','-',''),
'36_imu_rigid_mount':('+Z',1,now,'flat, bosses up',6,100,N,'2x M3x25 through the carbon bar, 4x M2.5x6','4x M2.5 (hole 3.4)',''),
'26d_d435i_clamp':('+X',1,now,'flat',6,100,N,'2x M3x30 into the bar, 2x M3x8 into the camera','-',''),
'39a_receiver_tray':('+Z',1,me,'flat',4,60,N,'2 thumb screws, shared with the bridge','-','receiver 47 x 26.2 x 15 mm'),
'39b_receiver_bridge':('+Y',1,me,'on its side',4,100,N,'-','-','receiver'),
'40a_ubec_tray':('+Z',1,me,'flat',4,60,N,'2 thumb screws, shared with the bridge','-','UBEC 43 x 17 x 8 mm'),
'40b_ubec_bridge':('+Y',1,me,'on its side',4,100,N,'-','-','UBEC'),
'41a_kill_relay_tray':('+Z',1,me,'flat',4,60,N,'2 thumb screws, shared with the bridge','-','kill relay 38 x 16 x 17 mm'),
'41b_kill_relay_bridge':('+Y',1,me,'on its side',4,100,N,'-','-','kill relay'),
'42a_fuse_tray':('+Z',2,me,'flat',4,60,N,'2 thumb screws each, shared with the bridge','-','fuse holder 25 x 9 x 17 mm'),
'42b_fuse_bridge':('+Y',2,me,'on its side',4,100,N,'-','-','fuse holder'),
'13a_voltage_sensor_tray':('+Z',1,me,'flat',4,60,N,'2 thumb screws, shared with the bridge','-','voltage sensor 28 x 14 x 11 mm'),
'13b_voltage_sensor_bridge':('+Y',1,me,'on its side',4,100,N,'-','-','voltage sensor'),
'12_power_board_tray':('+Y',1,now,'on its back plate, bosses up',5,50,N,'2 thumb screws M3x12, 3x M2x6','3x M2 (hole 3.2)',''),
'15_urm37_bracket':('+X',1,me,'flat, bosses up',4,50,N,'2x M3x10, 4x M3x6','2x M3','URM37: sensor centres 26 mm apart, board holes 45 x 16 mm'),
'16_status_led_bezel':('-Z',1,me,'top face down',4,100,N,'2x M3x8','-','LED board 32 x 32 mm'),
'27b_rear_camera_visor':('+X*',1,wait,'flat back down',4,60,N,'the 2 bracket screws','-','print together with the signature box'),
'37b_fsesc_corner_guide':('+Z',4,wait,'flat',4,100,N,'glued to the aluminium plate','-','FSESC case 100 x 92 x 22.5 mm'),
'17a_hall_bracket':('+Z',1,wait,'standing, with brim',5,100,N,'glued to the tub','-','where the centre shaft runs in the tub'),
'17b_magnet_collar_half':('+Z',2,wait,'split face down',4,100,N,'2x M2.5x12 per pair','-','centre shaft diameter (8.0 assumed)'),
'18a_drive_pack_clamp':('+X',1,wait,'on its side',5,60,'yes','2 thumb screws','2x M3 in added blocks on the tub','battery bay of the tub, and the pack (138 x 46 x 37 mm)'),
'18b_battery_end_stop':('+Y',1,wait,'on its side',6,100,N,'2x M3x8','-','battery bay wall of the tub'),
'19_compute_pack_clamp':('+X',1,wait,'on its side',5,60,'yes','2 thumb screws','2x M3 in added blocks on the tub','battery bay, and the pack (105 x 34 x 24 mm)'),
'20a_top_pad':('+Z',2,wait,'flat',3,100,N,'glued','-','goes with the battery clamps'),
'20b_end_pad_drive':('+X',1,wait,'flat',3,100,N,'glued','-','goes with the battery clamps'),
'20c_end_pad_compute':('+X',1,wait,'flat',3,100,N,'glued','-','goes with the battery clamps'),
'24_bumper_carrier':('-X',1,wait,'web down, flanges up',6,100,N,'4x M3x12','-','bolt holes of the Traxxas front bumper and skid plate'),
'25a_body_post_front':('+Y',2,wait,'on its side',5,60,N,'1x M3x8','1x M3','thickness of the front shock tower (5 mm assumed)'),
'25b_body_post_rear':('+Y',2,wait,'on its side',5,60,N,'1x M3x8','1x M3','thickness of the rear shock tower (5 mm assumed)')}
UP['-X']=[[-1,0,0],[0,1,0],[0,0,-1]]; UP['+X*']=UP['-X']   # visor and carrier stand on the face that looks back / inside
UP['+X']=[[1,0,0],[0,1,0],[0,0,1]]
def rd(f):
    b=open(f,'rb').read(); n=struct.unpack('<I',b[80:84])[0]; a=np.frombuffer(b,dtype=np.dtype([('n','<f4',3),('v','<f4',(3,3)),('a','<u2')]),count=n,offset=84); return a['v'].astype(float)
def wr(f,v):
    n=np.cross(v[:,1]-v[:,0],v[:,2]-v[:,0]); l=np.linalg.norm(n,axis=1,keepdims=True); l[l==0]=1; a=np.zeros(len(v),dtype=np.dtype([('n','<f4',3),('v','<f4',(3,3)),('a','<u2')])); a['n']=n/l; a['v']=v; open(f,'wb').write(b'RR27 mount, mm'.ljust(80,b' ')+struct.pack('<I',len(v))+a.tobytes())
def w3(f,v,name):
    u,i=np.unique(np.round(v.reshape(-1,3),5),axis=0,return_inverse=True); t=i.reshape(-1,3); t=t[(t[:,0]!=t[:,1])&(t[:,1]!=t[:,2])&(t[:,0]!=t[:,2])]
    x='<?xml version="1.0" encoding="UTF-8"?><model unit="millimeter" xml:lang="en-US" xmlns="http://schemas.microsoft.com/3dmanufacturing/core/2015/02"><resources><object id="1" type="model" name="'+name+'"><mesh><vertices>'+''.join('<vertex x="%.5f" y="%.5f" z="%.5f"/>'%tuple(p) for p in u)+'</vertices><triangles>'+''.join('<triangle v1="%d" v2="%d" v3="%d"/>'%tuple(p) for p in t)+'</triangles></mesh></object></resources><build><item objectid="1"/></build></model>'
    z=zipfile.ZipFile(f,'w',zipfile.ZIP_DEFLATED); z.writestr('[Content_Types].xml','<?xml version="1.0" encoding="UTF-8"?><Types xmlns="http://schemas.openxmlformats.org/package/2006/content-types"><Default Extension="rels" ContentType="application/vnd.openxmlformats-package.relationships+xml"/><Default Extension="model" ContentType="application/vnd.ms-package.3dmanufacturing-3dmodel+xml"/></Types>'); z.writestr('_rels/.rels','<?xml version="1.0" encoding="UTF-8"?><Relationships xmlns="http://schemas.openxmlformats.org/package/2006/relationships"><Relationship Target="/3D/3dmodel.model" Id="rel0" Type="http://schemas.microsoft.com/3dmanufacturing/2013/01/3dmodel"/></Relationships>'); z.writestr('3D/3dmodel.model',x); z.close()
    e=np.sort(np.concatenate([t[:,[0,1]],t[:,[1,2]],t[:,[2,0]]]),axis=1); _,c=np.unique(e,axis=0,return_counts=True); return int((c!=2).sum())
info={l.split('|')[0][7:]:l.rstrip('\n').split('|') for l in open(root+'/mounts.csv',encoding='utf-8-sig')}
out=root+'/print'; res={}; bad=0
for k,(up,q,g,ori,wl,inf,sup,scr,ins,why) in P.items():
    r=info.get(k)
    if not r: print('MISSING',k); bad+=1; continue
    M=np.array(UP[up],float); assert abs(np.linalg.det(M)-1)<1e-9,up
    v=rd(f'{src}/RR27-M-{k}.stl')@M.T; lo=v.reshape(-1,3).min(0); hi=v.reshape(-1,3).max(0); v=v-[(lo[0]+hi[0])/2,(lo[1]+hi[1])/2,lo[2]]; sz=hi-lo
    vol=np.einsum('ij,ij->i',v[:,0],np.cross(v[:,1],v[:,2])).sum()/6000; tri=v; nz=np.cross(v[:,1]-v[:,0],v[:,2]-v[:,0]); bed=(np.abs(v[:,:,2]).max(1)<0.02); area=np.linalg.norm(nz[bed],axis=1).sum()/2
    mat=r[1]; rho=1.21 if 'TPU' in mat else 1.27; m=vol*rho*(1 if inf==100 else .5+.5*inf/100+.12); t=max(6,round((4+m*3.0*(1.6 if 'TPU' in mat else 1))/5)*5)
    d=f'{out}/{g}'; os.makedirs(d,exist_ok=True); fn=f'RR27-M-{k}_{"TPU" if "TPU" in mat else "PETG"}_x{q}'; wr(f'{d}/{fn}.stl',v); op=w3(f'{d}/{fn}.3mf',v,fn)
    ok=abs(vol-float(r[5]))<0.02*float(r[5])+0.02; print(f'{k:28s} {sz[0]:6.1f} {sz[1]:6.1f} {sz[2]:6.1f} vol {vol:6.2f} cad {r[5]} bed {area:6.0f} mm2 open edges {op} {"" if ok and op==0 and area>30 else "CHECK"}'); bad+=not(ok and op==0 and area>30)
    res[k]=(q,g,mat,sz,ori,wl,inf,sup,scr,ins,why,m,t,r[6])
def tab(g,last):
    s='| Part | What it is | Material | Pieces | Size (mm) | On the bed | Walls | Infill | Supports | Screws | Inserts | Each |'+(f' {last} |' if last else '')+'\n|'+'---|'*(12+bool(last))+'\n'
    for k,(q,gg,mat,sz,ori,wl,inf,sup,scr,ins,why,m,t,desc) in res.items():
        if gg==g: s+=f'| RR27-M-{k.split("_")[0]} | {desc.split(". ")[0].split(", 2 thumb")[0]} | {mat} | {q} | {sz[0]:.0f} x {sz[1]:.0f} x {sz[2]:.0f} | {ori} | {wl} | {inf} % | {sup} | {scr} | {ins} | {m:.0f} g, {t} min |'+(f' {why} |' if last else '')+'\n'
    return s
def tot(g): return sum(x[0]*x[11] for x in res.values() if x[1]==g),sum(x[0]*x[12] for x in res.values() if x[1]==g)/60
T={g:tot(g) for g in(now,me,wait)}
open(root+'/print/PRINT_LIST.md','w',encoding='utf-8').write(f'''# RR27 print list v2

Printer: 0.4 mm nozzle, 0.2 mm layers. PETG 240/80 C, TPU 95A 225/50 C, slow. Every file is already turned the right way, flat side on the bed. Masses and times are rough.

## From print pack v1 (`cad/11_rr27-print-pack-v1`)

| Part | Use in this car |
|---|---|
| M-08a, M-08b nut rails | yes, 4 short and 2 long |
| M-09 thumb knobs | yes, or buy knurled M3 thumb screws |
| M-06 cable clip, M-07 antenna holder | yes |
| M-05 XT60 double holder | yes, 1 is placed at the front of the deck |
| M-01 Jetson tray | **no**, the board sits where the camera mast stands. Use M-33 |
| M-02, M-03, M-04 receiver, UBEC, relay trays | **no**, the three together are too big for the shelf in the box |

## 1. Print now (`1_print_now`), about {T[now][0]:.0f} g, {T[now][1]:.0f} hours

These only depend on boards with a maker model or on our own parts. Print M-34 first: it is small and shows if your holes come out right.

{tab(now,'')}
## 2. Measure first, then print (`2_measure_first`), about {T[me][0]:.0f} g, {T[me][1]:.0f} hours

The sizes come from listings. Measure your part. If it is within 0.3 mm, print. If not, send me the size.

{tab(me,'Made for')}
## 3. Wait (`3_wait`), about {T[wait][0]:.0f} g, {T[wait][1]:.0f} hours

These touch the real Slash chassis, which we have not measured.

{tab(wait,'Measure or wait for')}
## Never print these

| Part | Why |
|---|---|
| M-26b, M-26c camera mast and bar | carbon tube 20 x 20 x 2 |
| M-26a, M-26e mast foot and clamp block | aluminium 6061 |
| M-27a rear camera bracket | aluminium 6061 |
| M-37a FSESC plate | aluminium 6061, 2 mm: the case gets 60 to 85 C |
| M-31 deck | carbon plate, 3 mm |
''')
def all_(): return tab(now,'').rstrip('\n')+'\n'+'\n'.join(x for g in(me,wait) for x in tab(g,'').split('\n')[2:] if x)
oth=[r for r in info.values() if 'PETG'!=r[1] and 'TPU' not in r[1]]
open(root+'/MOUNTS.md','w',encoding='utf-8').write(f'''# RR27 mounts (standard RR27-MS1)

Every module sits on its own tray. The deck and the shelf have one hole grid, 20 mm pitch. Two thumb screws per module, all from above, no tool. On the deck, two steel dowels (3 x 8) bring the tray back to the same place.
Which parts to print now: `print/PRINT_LIST.md`.

## Printed mounts

M3 inserts: brass, hole 4.0 mm, 5.7 long. Max 0.4 N m into PETG.

{all_()}
From print pack v1: M-05 XT60 holder, M-06 cable clips, M-07 antenna holder, M-08a and M-08b nut rails, M-09 thumb knobs.

## Mounts that are not printed

| Part | What it is | Material | Mass |
|---|---|---|---|
'''+'\n'.join(f'| {r[0][:11].rstrip("_")} | {r[6]} | {r[1].replace("Not printed: ","").replace("Bought: ","")} | {float(r[4]):.0f} g |' for r in oth)+'''

## BFMC 2026 mounts against RR27

Measured from the BFMC 2026 Inventor files.

| BFMC 2026 | Problem | RR27 |
|---|---|---|
| Final Mount v5: one tower, 109 x 83 x 143 mm | boards are stacked, the top one must come off first | one tray per module, side by side |
| STM32 and power board supports: loose 20 and 25 mm tubes | they fall out, long screws, hard to line up | the bosses are part of the tray |
| IMU support: cup with nut pockets | hidden nuts turn and drop | screws from above, fixed to the camera bar |
| Holes of 2, 2.4, 3.3, 4, 5 and 6 mm | many screws and tools | M3 thumb screws. M2 and M2.5 only on the small boards |
| Battery holder: frame with two thin hanging tabs | tabs can break, slow to change | clamp with 2 thumb screws, end stop, soft pads |
| Case holders with rows of 1.5 mm pin holes | small clips | 4 magnets, the body lifts off |
| Every part fits one place only | a new board needs a new mount | common grid |

## Taking things out

| Job | What to undo |
|---|---|
| Body | 4 magnets, lift |
| Drive pack | body off, 2 thumb screws, XT60 plug |
| Jetson or Nucleo | body off, 2 thumb screws, its own plugs |
| Front camera with IMU | body off, 2 thumb screws, 2 plugs. Dowels keep the position |
| Rear camera | 2 screws from outside the box, 1 plug. Dowels keep the position |
| Signature box | 2 thumb screws, rear camera plug, URM37 plug |
| Shelf with all its modules | box off, 2 thumb screws, main plugs |
| FSESC | box and shelf off, 2 thumb screws |

Not tested yet: battery swap time, magnet strength, hold upside down at 60 to 90 g, camera mast vibration.
''')
print('bad',bad,{k:(round(a),round(b,1)) for k,(a,b) in T.items()}); print('not in table',[k for k,r in info.items() if k not in P and r[1] in('PETG','TPU 95A')])
