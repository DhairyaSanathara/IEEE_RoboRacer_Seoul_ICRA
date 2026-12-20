"""Fills the Desktop folder beside 1_SOLIDWORKS: print files, assembly STLs, pictures, guide, checks, README.  python desktop.py DELIVERED DESKTOP"""
import sys,shutil,os,re,glob
H=os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)),'..'));S,O=sys.argv[1:3]
for a,b in(('1_PRINT_THESE','2_PRINT_THESE'),('2_ASSEMBLY_STL','3_ASSEMBLY_STL'),('4_PICTURES','4_PICTURES')):shutil.copytree(f'{S}/{a}',f'{O}/{b}',dirs_exist_ok=True)
for f in('CHECKS.md','DRILL_2_HOLES_print_at_100_percent.pdf','PART_SHEETS.pdf'):shutil.copy2(f'{S}/{f}',O)
shutil.copy2(H+'/drawings/RR27-TB_ASSEMBLY_GUIDE.pdf',O+'/ASSEMBLY_GUIDE.pdf')
t=open(H+'/HOW_TO_ASSEMBLE.md',encoding='utf-8').read().replace('](renders/','](4_PICTURES/').replace('`drawings/RR27-TB_ASSEMBLY_GUIDE.pdf`','`ASSEMBLY_GUIDE.pdf`').replace('open `SA_TB_mounts.SLDASM`','open `1_SOLIDWORKS/SA_TB_mounts.SLDASM`')
open(O+'/HOW_TO_ASSEMBLE.md','w',encoding='utf-8').write(t)
for p in re.findall(r'\]\((4_PICTURES/[^)]+)\)',t):assert os.path.exists(O+'/'+p),p
open(O+'/README.md','w',encoding='utf-8').write('''# IEEE ROBORACER: Bosch car with the RR27-TB mounts

Keep all files in `1_SOLIDWORKS` together. The assemblies look for their parts in that folder.

| Open this | To see |
|---|---|
| `1_SOLIDWORKS/RR27-TB_Bosch_testbed.SLDASM` | The whole car, with every screw, nut, insert and spacer |
| `1_SOLIDWORKS/SA_TB_mounts.SLDASM` | The mounts only. Faster to open |
| `ASSEMBLY_GUIDE.pdf` | 12 pages: everything pulled apart, the parts table, then one page per step with the screws named |
| `HOW_TO_ASSEMBLE.md` | The same steps as text with pictures |
| `2_PRINT_THESE` | STL files for the printer. `PRINT-2` means print it twice |
| `3_ASSEMBLY_STL` | One STL per assembly, to look at. Do not print these |
| `4_PICTURES` | Pictures of the car, pulled apart and put together |
| `DRILL_2_HOLES_print_at_100_percent.pdf` | The 2 new holes in the bottom plate |
| `PART_SHEETS.pdf` | One page per part |
| `CHECKS.md` | Check results, the screw list, what to measure first |

## See how it goes together in SolidWorks

1. Open the assembly. Click the ConfigurationManager tab, the third icon above the part list.
2. Open **Default**. Double-click **Exploded View1** to pull everything apart. Double-click again to close it.
3. Right-click it and choose **Animate collapse**. The parts come together in build order.
4. Only in `SA_TB_mounts`: under **Display States**, below the configurations, double-click a step, for example *Step 6 Nose and URM37*. Only the parts of that step stay visible. *Display State-1* shows everything again.

Screws, nuts and inserts have names starting with `HW_`. The black wheels, motor and battery are one picture of the real car, not single parts.

## Before you print

- Measure the 6 things at the end of `CHECKS.md` on the real car.
- TB-07 changed on 20 December 2026: the ultrasonic sensor did not fit into the older one. Use the file in this folder.
- TB-11, TB-12 and TB-14 fit only each other. Do not mix them with older prints.
''')
n=sum(len(f) for _,_,f in os.walk(O));print('files',n,'MB',round(sum(os.path.getsize(os.path.join(d,x)) for d,_,f in os.walk(O) for x in f)/1e6,1))
