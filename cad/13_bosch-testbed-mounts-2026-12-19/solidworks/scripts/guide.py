"""One source for the assembly guide: writes reference/guide.txt (for the drawing) and HOW_TO_ASSEMBLE.md, with the screws per step counted from the assembly."""
import os,re,collections
H=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..')
N={'HW_insert_M3':'M3 heat-set insert','HW_insert_M25':'M2.5 heat-set insert','HW_insert_M2':'M2 heat-set insert','HW_M25x6_SHCS':'M2.5x6 socket screw','HW_M25x8_SHCS':'M2.5x8 socket screw','HW_M2x6_SHCS':'M2x6 socket screw','HW_nut_M3':'M3 nut','HW_nyloc_M3':'M3 nyloc nut','HW_washer_M3':'M3 washer','HW_quarter20_tripod':'1/4-20 x 1/4 in screw','HW_sleeve_32x5x4':'sleeve 3.2 x 5 x 4','JETSON_OrinNano_base':'Jetson Orin Nano kit (base)','JETSON_OrinNano_board':'Jetson board','JETSON_OrinNano_ports':'Jetson ports','JETSON_OrinNano_heatsink_fan':'Jetson heatsink and fan','UPS_ModuleC_board':'Jetson UPS Power Module C','UPS_ModuleC_cells':'UPS battery cells (3)','UPS_ModuleC_holder':'UPS cell holder','UPS_ModuleC_components':'UPS electronics','HW_M25x12_SHCS':'M2.5x12 socket screw','EL_bosch_power_board':'Bosch power board','Nucleo_F401RE':'Nucleo','D435i_A':'D435i camera','EL_URM37':'URM37','BNO085_Adafruit_4754':'BNO085 IMU board'}
def nm(f):
    if f in N:return N[f]
    m=re.match(r'HW_M3x(\d+)_(\w+)',f)
    if m:return f'M3x{m[1]} '+('socket screw' if m[2]=='SHCS' else 'countersunk screw')
    m=re.match(r'RR27-(TB-\w+?)_(.*)',f);return m[1]+' '+m[2].replace('_',' ')
S=[(1,'Legs on the bottom plate',['Drill the 2 new holes first, with the jig TB-J1. Countersink them from below.','Put each leg on its hole, wide foot down. TB-02a goes at the rear, TB-02b at the front.','Screw an M3x8 countersunk up through the plate into each leg.']),
(2,'IMU on the spine',['Do this before the battery goes in: the left nut has only 0.2 mm of room beside the battery.','Bolt TB-06 to the spine: 2 M3x8 countersunk from above, M3 nuts under the spine. No longer screws, they hit the motor.','Put the IMU board on top with 4 M2.5x6. The arrow points to the front.']),
(3,'Deck',['Turn the deck over. Press 10 M3 nuts into the hexagon pockets underneath: 8 for the trays, 2 for the small plate. Do it now, you cannot reach them later. A small drop of glue on the edge keeps them in.','Set TB-01 on the legs and on the spine. FRONT points forward.','Rear: 2 M3x30 into the threaded holes of the motor bulkhead. Front: 2 M3x25 with nyloc nuts under the spine.','Right side: 1 M3x8 into each leg. Put in all 6 screws loosely first, then tighten them.']),
(4,'Nucleo over the steering',['Keep the 2 Bosch 20 mm standoffs on the arrow plate. Put the spacer TB-05s on the free third hole.','Fix TB-05 with 2 M3x8 into the standoffs, and 1 M3x30 through the spacer with a nyloc nut below.','Put the Nucleo on top with 3 M2.5x6. Do not use M3 here, the head hits the pin header.']),
(5,'Jetson, UPS, power board and small plate',['On the table: screw the UPS frame TB-16 on the Jetson tray TB-03 with 4 M2.5x6. Posts up, the post that stands a little inside goes to the rear right.','Switch the UPS OFF. Set it on the 4 posts, cells down, switch and sockets to the right. Use its 4 outer holes, the ones that held it under the old tower.','Set the Jetson frame TB-17 on top, 4 M3x12 down through the UPS board into TB-16. The long slot in the frame goes over the spring contacts of the UPS.','Jetson on top, ports to the right. Its black plastic base has 4 screw posts: open them to 2.7 mm, then 4 M2.5x12 go down through board and base into TB-17.','Plug the power cable from the UPS to the Jetson in the same way as on the car today.','Power board on TB-04 with 3 M2x6.','Put the trays on the deck: 4 M3x12 each, into the nuts in the deck.','Small plate TB-13 on the left beside the Jetson: 2 M3x12. Receiver and relay go here with zip ties.']),
(6,'Nose and ultrasonic sensor',['Take the 2 front body posts and the 2 bumper screws out first.','Set TB-07 on the bumper holder. 2 M3x30 countersunk go down through everything, with a washer and nyloc nut under the plate.','2 M3x12 go into the small holes of the bumper holder.','Leave the cap TB-08 off. Screw the holder TB-15 on the same 2 inserts with 2 M2.5x8.','Push the URM37 on the 4 pegs from the front, its 9 pins at the top and pointing back. 2 thin cable ties around the board and the bar. Plug in the wires from behind.']),
(7,'Rear saddle',['Take the 2 rear body posts off first.','Push TB-09 down onto the rear shock tower.','2 M3x20 from behind, nyloc nuts in front.']),
(8,'Camera posts',['First drop 4 M3 nuts into the pockets inside each socket. They cannot go in later.','Long post TB-10a goes in front, short post TB-10b at the rear.','Clamp each post with 4 M3x6 from the sides. Tighten only until the post does not move.']),
(9,'Cameras',['Drop 2 M3 nuts into the pockets inside each carriage TB-11, then slide it onto the post. Middle of the carriage at 150 mm above the ground.','Bolt wedge and cradle to the carriage BEFORE the camera. Front: 10 deg wedge, lower 2 M3x10, upper 2 M3x16. Rear: 5 deg wedge, lower 2 M3x10, upper 2 M3x12.','Set the camera in the cradle: 1/4-20 screw from below, and 2 M3x8 with sleeves from behind.','Set the height, then tighten the 2 M3x6 on the carriage.'])]
C=collections.defaultdict(collections.Counter);I={l.split('|')[1].strip():int(l.split('|')[0]) for l in open(H+'/reference/stages.txt')}
for c,s in I.items():C[s][re.sub(r'-\d+$','',c)]+=1
key=lambda f:(f.startswith('HW_'),'insert' in f,f)
L=[];M=[]
for s,t,x in S:
    hw=', '.join(f'{n}x {nm(f)}' for f,n in sorted(C[s].items(),key=lambda q:key(q[0])) if f.startswith('HW_') and 'insert' not in f)
    pt=', '.join(f'{n}x {nm(f)}' if n>1 else nm(f) for f,n in sorted(C[s].items(),key=lambda q:key(q[0])) if not f.startswith('HW_'))
    ins=', '.join(f'{n}x {nm(f)}' for f,n in sorted(C[s].items()) if 'insert' in f)
    L.append(f'{s}|{t}|Parts: {pt}|Screws and nuts: {hw}|Inserts already pressed in: {ins or "none"}|'+'|'.join(f'{i+1}. {v}' for i,v in enumerate(x)))
    M.append(f'## Step {s}: {t}\n\n![Step {s}](renders/step_{s}.png)\n\n| | |\n|---|---|\n| Parts | {pt} |\n| Screws and nuts | {hw} |\n| Inserts, already pressed in | {ins or "none"} |\n\n'+'\n'.join(f'{i+1}. {v}' for i,v in enumerate(x))+'\n')
SH={'HW_insert_M3':'M3 insert','HW_insert_M25':'M2.5 insert','HW_insert_M2':'M2 insert','BOSCH_bottom_plate':'Bosch bottom plate','BOSCH_upper_deck':'Bosch spine','BOSCH_standoff_M3x20':'Bosch standoff 20','BOSCH_rear_shock_tower':'Bosch shock tower','BOSCH_bumper_holder':'Bosch bumper holder','HW_sleeve_32x5x4':'sleeve','HW_quarter20_tripod':'1/4-20 screw'}
F=sorted({re.sub(r'-\d+$','',c) for c in I})
open(H+'/reference/names.txt','w').write('\n'.join(f+'|'+(SH.get(f) or nm(f).replace(' socket screw',' socket').replace(' countersunk screw',' countersunk')) for f in F)+'\n')
open(H+'/reference/guide.txt','w',encoding='utf-8').write('\n'.join(L)+'\n')
open(H+'/HOW_TO_ASSEMBLE.md','w',encoding='utf-8').write('''# How to put the mounts on the Bosch car

The same steps with part numbers are in `drawings/RR27-TB_ASSEMBLY_GUIDE.pdf`. All pictures show the parts pulled apart, in the order you fit them.

![All parts pulled apart](renders/exploded_01_iso.png)

**See it move in SolidWorks:** open `BFMC2026_FULL_CAR_ONE_ASSEMBLY.SLDASM`, go to the ConfigurationManager tab, open Default, right-click the exploded view and choose Animate collapse. The parts come together in the order of this guide.

## Before you start

1. Print only TB-15, TB-16 and TB-17. Keep all parts you have printed, TB-08 is the only one you do not need.
2. Take these off the Bosch car: the printed tower with the old camera arm (take the Jetson and its UPS off it first, both go back on), the 2 front and 2 rear body posts, the old IMU tray, the power board mount on the side, and the Nucleo plate.
3. Keep the 2 standoffs, 20 mm, on the front arrow plate. Keep all screws.
4. Take the battery out.
5. Press in the 36 heat-set inserts with a soldering iron at 230 to 240 C, straight, and let them cool:
   - 16x M3: 2 in each leg, 4 in each carriage TB-11, 4 in TB-16
   - 17x M2.5: 4 in TB-03, 4 in TB-17, 4 in TB-06, 3 in TB-05, 2 in TB-07
   - 3x M2: TB-04

'''+'\n'.join(M)+'''
## At the end

1. Put the battery in from the left and check that no wire is under the deck screws.
2. Plug in the cameras with short USB 3 cables. Leave a loop at the carriage so the height can change.
3. Turn the wheels by hand and steer fully left and right. Nothing may touch.
4. Weigh the car and write it down.

To change the camera angle later, take the camera off first: it covers the 2 lower wedge screws. Screw lengths for each wedge are in `CHECKS.md`.
''')
print(open(H+'/reference/guide.txt',encoding='utf-8').read())
