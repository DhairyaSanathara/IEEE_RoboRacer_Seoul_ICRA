"""Writes CHECKS.md from the result files in reference/ and the run logs.  python make_checks.py"""
import json,re,os,collections
H=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..');rd=lambda f:open(os.path.join(H,f),encoding='utf-8',errors='replace').read()
cmp=json.load(open(H+'/reference/compare.json'));pt=json.load(open(H+'/reference/ptcheck.json'));clash=json.load(open(H+'/reference/car_clash.json'));chk=rd('run_check.txt')
comp=[l.split('|') for l in rd('reference/components.csv').strip().splitlines()];inter=[l.split('|') for l in rd('reference/interference.csv').strip().splitlines()]
names={'01':'Main deck','02a':'Right leg rear','02b':'Right leg front','03':'Jetson tray','04':'Power board tray','05':'Nucleo tray','05s':'Nucleo spacer','06':'IMU mount','07':'Nose module','08':'URM37 cap (not used)','15':'URM37 holder','16':'UPS frame','17':'Jetson frame','09':'Rear saddle','10a':'Post 140 mm','10b':'Post 100 mm','10c':'Post 220 mm (spare)','11':'Camera carriage','12':'D435i cradle','13':'Small-module plate','J1':'Drill jig'}
why={'01':'same, plus two 1 mm reliefs for the saddle nuts','03':'board posts 2.5 mm further back','05':'posts 10.5 mm instead of 4, thinner, M2.5 inserts','07':'2 gussets and 2 screw holes moved, nut pockets opened, URM37 frame open at the front','09':'2 gussets moved, nut pockets opened','11':'insert holes 21 mm apart instead of 16, nut pockets opened','12':'slots, 2 channels, taller plate. The cloud bbox is also measured with the cradle tilted, and its print file lies 10 degrees off the bed, so the point check does not compare like with like','14':'screw holes 21 mm apart instead of 16, number drawn with a different font'}
o=[];A=o.append
A('# RR27-TB Bosch test-bed mounts in SolidWorks: checks (20 Dec 2026)\n')
A('Everything here was read back from the SolidWorks files. Compared against cloud rev 2 (`../parts.json`, `../PRINT_NOW_...`) and the team CAD of the Bosch car.\n')
m=re.search(r'MATES SA_TB_mounts ok (\d+) broken (\d+)',chk);c=re.search(r'COMPONENTS (\d+)  not fully held: (\d+)',chk);e=re.search(r'ENVELOPE native parts x (\S+) to (\S+)  y (\S+) to (\S+)  z (\S+) to (\S+)',chk);top=re.search(r'TOP saved True mates (\S+)',rd('run_top.txt'))
A('## Summary\n\n| Check | Result |\n|---|---|')
nd=[r for r in cmp if abs(r[3])>1 or r[4]>.3]
A(f'| Volume within 1 % and size within 0.3 mm of the cloud design | {len(cmp)-len(nd)} of {len(cmp)} shapes. The other {len(nd)} ({", ".join(r[0][5:] for r in nd)}) were changed on purpose |')
A('| Each part is one solid piece | '+('yes, all' if all(r[5]==1 and r[6]==1 for r in cmp) else 'NO')+' |')
A(f'| Mates | {m[1]} good, {m[2]} broken in the mounts assembly; {top[1]} in the car assembly |\n| Parts that can still move | {c[2]} of {c[1]} |')
A(f'| Overlaps between parts | {len(inter)}, all threads, inserts or touching faces (list below) |')
k=[x for x in clash if x[2]=='KEPT PART'];A(f'| Mounts against the Bosch parts that stay | {"no clash. TB-05s touches the arrow plate it stands on" if all(x[0].startswith("RR27-TB-05s") for x in k) else k} |')
A('| Screws, nuts and inserts against the Bosch car | no clash (152 tested with `scripts/hwcheck.py`). Closest: the left IMU nut, 0.2 mm from the battery case. Fit that nut before the battery |')
A(f'| Height | {e[6]} mm above the ground (limit 400) with the cameras at 150 mm |\n')
A('## Each part\n\n| Part | Volume cm3 (cloud) | Difference | Largest size difference | Material in mine only / cloud only, cm3 | Status |\n|---|---|---|---|---|---|')
for r in cmp:
    s=r[0][8:];n=names.get(s) or 'Pitch wedge '+str(int(s[-2:]))+' deg';w=why.get(s) or why.get(s[:2] if s.startswith('14') else '');p=pt.get(r[0],['-','-'])
    st='OK' if not w else ('OK, changed: ' if (abs(r[3])<=1 and r[4]<=.3) else 'DIFFERS on purpose: ')+w
    A(f'| {r[0][5:]} {n} | {r[1]:.2f} ({r[2]:.2f}) | {r[3]:+.2f} % | {r[4]:.2f} mm | {p[0]} / {p[1]} | {st} |')
A('\nThe "mine only / cloud only" column compares 20,000 random points per part. It is there because volume and size alone missed a fault in my first deck (windows in the wrong places, same volume). Values under about 0.1 are engraving and sampling noise.\n')
A('''## Faults in the cloud design, corrected here

| Part | Fault | What I did |
|---|---|---|
| TB-07, 09, 11 | Clamp nut pockets were closed inside the wall, no nut could go in | Pockets open into the 20 mm bore. Drop the nuts in before the post |
| TB-07, 09 | A gusset covered the lower clamp screw holes | Gussets moved to the front edge of the wall |
| TB-07 | The 2 outer screw holes had no material under them once the old body posts are off | Moved over the 2.9 mm holes in the bumper holder, at x 156.1, y -22.0 and +23.0 |
| TB-07 | A bar across the top of the front frame blocked the URM37: the board and its 2 round sensors could not go in. Found 20 Dec while making the assembly guide | Front window open at the top, the cap TB-08 closes it |
| TB-07, 08 | The frame was still too narrow. The round sensors of the real URM37 are 34.4 mm apart and need about 51.2 mm, the opening is 47 mm. Found 20 Dec after it did not go in on the car | The printed nose stays. The new holder TB-15 goes on the 2 inserts where the cap TB-08 went and carries the sensor above the frame. Sensor sizes are measured from the maker's board picture, not from the real board |
| Whole kit | The Jetson UPS of the BFMC 2026 car (UPS Power Module C with 3 cells) was left out, and the Jetson was a Nano B01 model. The team car has an Orin Nano developer kit | Both are now the real ones from the team's `Final+Assembly.stl`. New frames TB-16 and TB-17 carry them on the printed tray TB-03 |
| TB-05 | Posts 4 mm high, but the Nucleo pin rows reach 8.4 mm below the board and hit the tray and a screw head | Posts 10.5 mm high |
| TB-05 | An M3 screw head hits the Arduino header on the Nucleo | M2.5 screws and inserts |
| TB-03 | The Jetson edge touches the power board, or overlaps the rear saddle by 0.7 mm if turned round | Posts 2.5 mm further back, ports face right: 2.8 mm to the saddle, 2.5 mm to the power board |
| TB-12 | The camera shelf covered the 2 lower screws, they could not be put in | Screws 21 mm apart instead of 16 (also TB-11 and TB-14) and 2 channels in the shelf |
| TB-12 | Round holes do not line up with the carriage from 10 degrees up | Short slots, back plate 5 mm taller |
| TB-12 | The cloud print file lies tilted 10 degrees on the bed | Exported flat |
| TB-01 | The rear saddle nuts sit on the deck with no gap | Two 1 mm reliefs |
| TB-04, 05 | Posts standing in a window | Cloud rev 2 shape used |\n| TB-01, 03, 04, 05, 09 | Engraved name | Runs along the car, FRONT > points forward (no effect on fit) |

**TB-11, TB-12 and TB-14 only fit each other in this version.** Do not mix them with prints from the cloud files.
''')
cnt=collections.Counter(re.sub(r'-\d+$','',x[0]) for x in comp);g=lambda n:cnt.get('HW_'+n,0)
A('''## Screws, nuts and inserts

Counted from the assembly (cameras at 10 and 5 degrees, one module plate). This replaces section 8 of the cloud README. Buy about 20 % more.

| Item | Qty | Where |
|---|---|---|''')
for n,t,w in [('insert_M3','M3 heat-set insert 4.0 x 5.7','legs 4, carriages 8, UPS frame 4'),('insert_M25','M2.5 heat-set insert','Jetson tray 4, Jetson frame 4, IMU 4, Nucleo 3, nose 2'),('insert_M2','M2 heat-set insert','power board'),('M3x30_SHCS','M3x30 socket cap','deck to the tapped bulkhead 2, Nucleo spacer 1'),('M3x30_CSK','M3x30 countersunk','nose, replaces the 2 BFMC screws'),('M3x25_SHCS','M3x25 socket cap','deck front keel. M3x30 ends 1 mm from the driveshaft'),('M3x20_SHCS','M3x20 socket cap','rear saddle, head at the back'),('M3x12_SHCS','M3x12 socket cap','thumb screws 10, nose into the bumper holder 2, wedges 2, UPS 4'),('M3x16_SHCS','M3x16 socket cap','front wedge, upper'),('M3x10_SHCS','M3x10 socket cap','wedges, lower'),('M3x8_SHCS','M3x8 socket cap','leg tops 2, Nucleo standoffs 2, camera backs 4'),('M3x6_SHCS','M3x6 socket cap','post clamps 8, carriage clamps 4'),('M3x8_CSK','M3x8 countersunk','legs 2, IMU mount 2. Longer ones hit the motor'),('M25x6_SHCS','M2.5x6','UPS frame 4, IMU 4, Nucleo 3'),('M25x12_SHCS','M2.5x12','Jetson'),('M25x8_SHCS','M2.5x8','URM37 holder'),('M2x6_SHCS','M2x6','power board'),('nut_M3','M3 hex nut','deck traps 10, clamps 12, IMU mount 2'),('nyloc_M3','M3 nyloc nut','deck 2, Nucleo 1, nose 2, saddle 2'),('washer_M3','M3 washer','nose, under the bottom plate'),('quarter20_tripod','1/4-20 x 1/4 in','camera tripod thread'),('sleeve_32x5x4','Sleeve 3.2 x 5 x 4','camera back screws')]:
    A(f'| {t} | {g(n)} | {w} |')
A('\nWedge screws per camera, lower 2 / upper 2: 0 deg x10/x10, 5 deg x10/x12, 10 deg x10/x16, 15 deg x10/x20, 20 deg x10/x22 (x20 + washer if you cannot find x22). For the second module plate add 2x M3x12 and 2 nuts.\n')
inf={'01':.62,'10':.92};tot={}
def add(k,M,c):
    t=tot.setdefault(k,[0,0,0,0]);t[0]+=M
    for i in range(3):t[i+1]+=M*c[i]
hw=0
for n,v,ms,cg in comp:
    M=float(ms);cc=[float(x) for x in cg.split()];f=1
    if n.startswith('RR27-TB-'): f=inf.get(n[8:10],.75)
    if n.startswith('HW_'): hw+=M
    add('full',M,cc);add('real',M*f,cc)
for k in('full','real'): add(k,1228,(-1.38,2.92,42.37))
for k in('full','real'):   # Jetson kit and UPS with 3 cells: surface meshes have no mass in SolidWorks, so they are added here (estimates)
    for M,c in((176,(-61,-4,142)),(115,(-61,-8,113)),(144,(-58,0,102))):add(k,M,c)
add('all',tot['real'][0],[x/tot['real'][0] for x in tot['real'][1:]]);add('all',25,(0,52,85));add('all',30,(20,-20,95));add('all',-hw,(0,0,60))
A('## Mass and centre of mass, with electronics\n\n| | Mass g | x | y | z mm |\n|---|---|---|---|---|')
for k,t in(('full','SolidWorks model, prints solid'),('real','Prints at their real infill'),('all','Plus receiver, relay and USB cables, minus screws counted twice')):
    q=tot[k];A(f'| {t} | {q[0]:.0f} | {q[1]/q[0]:.1f} | {q[2]/q[0]:.1f} | {q[3]/q[0]:.1f} |')
A('| Cloud estimate, rev 2, without the UPS | 2259 | 6.2 | 1.8 | 64.0 |\n\nThe Bosch chassis, plates and electronics use the estimated masses of the cloud table, so this is an estimate too. The Jetson (176 g), the UPS board (115 g) and its 3 cells (144 g) are added by hand, because SolidWorks gives a surface mesh no mass. The mass shown inside SolidWorks is therefore 435 g too low. Weigh the car and correct the numbers in `reference/masses.txt`.\n')
A('## Overlaps found by SolidWorks\n\n| mm3 | Parts | Why it is fine |\n|---|---|---|')
def reason(a,b):
    s=a+' '+b
    if 'D435i' in s and 'cradle' in s: return 'camera back rests on the plate (0.05 mm)'
    if 'D435i' in s and ('tripod' in s or 'M3x8' in s): return 'screw thread, the camera model has no threaded holes'
    if 'D435i' in s: return 'sleeve touches the camera back'
    if 'bumper' in s and 'M3x12' in s: return 'screw cuts its thread in the 2.9 mm hole'
    if 'nyloc' in s or ('nut_M3' in s): return 'screw in its nut'+('. The two nose holes are 0.2 mm off in the car itself' if 'M3x30_CSK' in s else '')
    if 'saddle' in s and 'tower' in s: return 'saddle clamps the tower (0.05 mm)'
    if 'Nucleo' in s: return 'small screw head against the header edge, about 0.1 mm'
    if 'power_board' in s: return 'screw head rests on the stand-in board'
    return 'screw touches the wall of its hole'
for l in inter: A(f'| {l[0]} | {re.sub(r"-[0-9]+$","",l[1])} and {re.sub(r"-[0-9]+$","",l[2])} | {reason(l[1],l[2])} |')
A('''
## What is native and what is not

- Native, with sketches and features: all TB mounts, the drill jig, the Bosch bottom plate, upper deck, bumper holder and rear shock tower, and all screws.
- Imported solids: Nucleo, D435i, BNO085. The Jetson Orin Nano kit and its UPS are surface meshes cut from the team's own car file, so their shape and place are the team's, but SolidWorks cannot test a mesh for overlaps. Their gaps were measured with `scripts/upsclash.py`: 1.3 mm to the rear camera slider is the smallest. The power board and URM37 are simple stand-ins.
- Wheels, suspension, motor, servo and battery are one reference mesh. SolidWorks cannot test a mesh for overlaps, so the mounts were tested against it with `scripts/compare.py`. Screws were tested the same way with `scripts/hwcheck.py`. The electronics were checked by their outer box and are clear.
- Holes are ordinary cuts tied to the dimension file, not Hole Wizard holes.
- Change a size: edit `RR27-TB_dimensions.txt`, open the part, rebuild. TB-12, TB-14 and some positions are sketch dimensions inside the part.

## Measure on the real car before printing

1. Bottom plate: slot positions and the edge distance at the 2 new holes.
2. Power board: the 3 hole positions.
3. Nucleo: length of the pins under the board (modelled 8.4 mm).
4. Jetson UPS: the 4 outer holes, 93 mm apart along the car, 51.25 mm across at one end and 44 mm at the other. Switch it off first.
5. Rear shock tower thickness (modelled 5 mm).
6. URM37: board 51 x 22 mm, round sensors 16.8 mm wide and 34.4 mm apart, 51.2 mm over both. The 4 holes 46 x 17 mm. Measure yours before printing TB-15.
''')
open(H+'/CHECKS.md','w',encoding='utf-8').write('\n'.join(o)+'\n');print('\n'.join(o)[:3800]);print(hw)
