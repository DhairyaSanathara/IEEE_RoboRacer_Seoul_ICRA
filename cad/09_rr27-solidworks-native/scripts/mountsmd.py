import sys,csv
root=sys.argv[1]; rows=[l.rstrip('\n').split('|') for l in open(root+'/mounts.csv',encoding='utf-8-sig')]
# screws and inserts per printed part, pieces per car
S={'M-03':('2 thumb M3, 4x M2.5x6','4x M2.5'),'M-04':('shares the 4 fan screws','-'),'M-05':('2 thumb M3, 3x M3x10','3x M3'),'M-06':('2x M3x25 through the bar, 4x M2x6','-'),'M-07b':('bonded','-'),
'M-08':('2 thumb M3 into the posts','M3 in every grid hole used (14 now)'),'M-09a':('2 thumb M3, shared with the bridge','-'),'M-10a':('2 thumb M3, shared','-'),'M-11a':('2 thumb M3, shared','-'),'M-12a':('2 thumb M3, shared','-'),'M-13a':('2 thumb M3, shared','-'),
'M-14':('2 thumb M3, 4x M3x8','4x M3'),'M-15':('2x M3x10, 4x M3x6','2x M3'),'M-16':('2x M3x8','-'),'M-17a':('bonded to the tub','-'),'M-17b':('2x M2.5x12 per pair','-'),'M-18a':('2 thumb M3','2x M3 in the tub'),'M-18b':('2x M3x8 self-tapping','-'),'M-19':('2 thumb M3','2x M3 in the tub'),
'M-21':('2 thumb M3','-'),'M-22':('1x M3x10','-'),'M-23':('2 thumb M3','-'),'M-24':('4x M3x12','-'),'M-25a':('1x M3x8','1x M3'),'M-25b':('1x M3x8','1x M3'),'M-26d':('2x M3x30 through the bar, 2x M3x8 camera','-'),'M-27b':('shares the 2 bracket screws','-'),'M-02':('-','3x M3 nut, epoxied')}
Q={'M-02':9,'M-07b':4,'M-12a':2,'M-12b':2,'M-17b':2,'M-20a':2,'M-22':2,'M-25a':2,'M-25b':2}
rho={'PETG':1.27,'TPU 95A':1.21}
out=[];tot=0;tmin=0;np=0
for n,mat,ori,inf,m,v,desc,st in rows:
    k=n[5:].split('_')[0]; q=Q.get(k,1); v=float(v)
    if mat in rho:
        g=v*rho[mat]*(1 if '100 %' in inf else .82); t=max(8,round(v*5.2/5)*5); tot+=g*q; tmin+=t*q; np+=q
        s,i=S.get(k,('-','-')); out.append(f'| {n} | {desc} | {q} | {mat} | {ori} | {inf} | {g:.0f} | {t} min | {s} | {i} |')
oth=[f'| {n} | {desc} | {mat.replace("Not printed: ","").replace("Bought: ","")} | {float(m):.0f} |' for n,mat,ori,inf,m,v,desc,st in rows if mat not in rho]
open(root+'/MOUNTS.md','w',encoding='utf-8').write(f'''# RR27 mounts (standard RR27-MS1)

Every module sits on its own tray. Trays sit on one common hole grid, 20 mm pitch, origin on the car centreline at mid wheelbase.
Two thumb screws per module, all from above, no tool. Two steel dowels (3 x 8) put the tray back in the same place.
Files: `print/*.stl` and `print/*.3mf`, native parts in `parts/`.

Print time and mass are estimates (0.2 mm layers, 0.4 mm nozzle). Use your slicer for the real numbers.
All printed parts together: {np} pieces, about {tot:.0f} g, about {tmin/60:.0f} hours.

## Printed parts

Walls: 4 perimeters or more as listed. Inserts: M3 brass, hole 4.0 mm, 5.7 long. Max torque into PETG 0.4 N·m. Z arrow on the drawing = print direction.

| Part | What it holds | Pcs | Material | Print orientation | Perimeters, infill | Mass each (g) | Time each | Screws | Inserts |
|---|---|---|---|---|---|---|---|---|---|
'''+'\n'.join(out)+'''

## Mount parts that are not printed

| Part | What it is | Material | Mass (g) |
|---|---|---|---|
'''+'\n'.join(oth)+'''

## BFMC 2026 mounts against RR27

Measured from the BFMC 2026 Inventor files.

| BFMC 2026 | Problem | RR27 |
|---|---|---|
| Final Mount v5: one tower, 109 x 83 x 143 mm, 7 bodies | Boards stacked: the top one must come off to reach the lower one | One tray per module, side by side, each comes off alone |
| STM32 and PDB supports: loose 20 and 25 mm tubes | Tubes fall out, long screws, hard to line up | Bosses are part of the tray, board stays on its tray |
| IMU support: cup with nut pockets | Hidden nuts turn and drop | Brass inserts, rigid on the camera bar |
| Holes of 2, 2.4, 3.3, 4, 5 and 6 mm | Many screw sizes and tools | M3 thumb screws everywhere, M2.5 only for the Jetson board |
| Battery holder: frame with two thin hanging tabs | Tabs break, pack is slow to change | Clamp with 2 thumb screws, hard end stop, soft pads |
| Case holders with rows of 1.5 mm pin holes | Small body clips get lost | 4 magnets, body lifts off |
| Every part made for one position | New board means a new mount | Common grid, trays can move |

## Taking things out

| Job | What to undo |
|---|---|
| Body | lift off, 4 magnets |
| Drive pack | 2 thumb screws, XT60 |
| Jetson | 2 thumb screws, its own plugs |
| Nucleo | 2 thumb screws, its own plugs |
| Front camera and IMU | 2 thumb screws, 2 plugs; dowels keep the position |
| Rear camera | 2 screws from outside the box, 1 plug; dowels keep the position |
| Signature box | 2 thumb screws, rear camera plug, URM37 plug |
| Power shelf with all modules | box off, 2 thumb screws, main plugs |
| FSESC | box and shelf off, 2 thumb screws |

Not tested on the real car: battery swap time, magnet strength, hold at 60 to 90 g upside down, camera mast vibration.
''')
print(np,round(tot),round(tmin/60,1))
