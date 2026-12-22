import sys, json, collections
sys.path.insert(0,'/home/user/pk/tools')
ROOT='/home/user/pk/out/RR27_new_car_real_parts_2026-12-16'
P=json.load(open(ROOT+'/parts_list.json'))
C=collections.Counter(p['q'] for p in P)
# ---------- VERIFY ----------
v=['# VERIFY list - measure these on the real parts (16 Dec 2026)','',
'Tools: digital caliper, kitchen scale (0.1 g), steel rule, phone camera. Write each value into the VERIFY sheet of `RR27_new_car_parts_list_2026-12-16.xlsx` and into the part\'s `PART.md`, then fix the CAD.','',
'## Most important first (they decide the layout)','',
'1. **Battery bay vs drive pack (RRP-012, RRP-049).** Traxxas gives the bay as 165 x 49.5 x 23/25 mm. A typical 3S 5200 hard case is about 138 x 46 x 37 mm, so it may be too tall for the stock hold-down. Buy one pack first, try it, and measure it.',
'2. **Slash tub and bulkhead hole positions (RRP-002 to RRP-005).** Every deck and mast hole depends on them. Photograph the tub from the top with a ruler, then caliper the hole centres from one datum (front bulkhead face, car centre line).',
'3. **VESC case (RRP-047).** Flipsky\'s page gives 100 x 92 x 22.5 mm and 380 g for the aluminium case; check the real case, the mounting tabs and where the switch and leads come out.',
'4. **Motor shaft and mount (RRP-031, RRP-032).** Shaft diameter (3.175 vs the 2.8 a dealer page shows), mount-hole pitch, weight.',
'5. **Centre shaft OD and length (RRP-037)** for the S1 magnet collar, and room in the spur-gear face for 4 magnets (RRP-033).',
'6. **Bosch BFMC power board (RRP-051):** outline, holes, height. It may already be in the team\'s BFMC Inventor export on the laptop (Downloads\\RoboRacer\\01_CAD_working).',
'7. **Which BNO085 board** the team owns (RRP-063) and whether the Jetson is B01 (RRP-060).',
'8. **Whole car:** weight with everything on (limit 5 kg), length with bumper (limit 625 mm), width with nerf bars (limit 326 mm).','',
'## Every part with something to check','','| # | Part ID | Part | CAD quality | What to measure / check |','|---|---|---|---|---|']
i=0
for p in P:
    if p['verify'] or p['q'] in 'CD':
        i+=1; v.append(f"| {i} | {p['id']} | {p['name']} | {p['q']} | {p['verify'] or 'No CAD exists: measure outline, holes and weight'} |")
open(ROOT+'/VERIFY_list.md','w').write('\n'.join(v)+'\n')
NV=i
# ---------- laptop downloads ----------
DL=[('RRP-060','Jetson_Nano_Dev_Kit_3D_b01.stp (NVIDIA official STEP, copy on GitHub, LFS)','https://github.com/Technulgy-LGNU/OpenSource-Mechanics/raw/HEAD/Team_Faabs/HBG%20v2023/OBG/Jetson/Jetson_Nano_Dev_Kit_3D_b01/Jetson_Nano_Dev_Kit_3D_b01.stp','1_CAD'),
('RRP-062','D435i_Solid.SLDPRT (SolidWorks part, LFS)','https://github.com/iko0725/SensorPerch/raw/HEAD/hardware/mechanical/Realsense/D435i_Solid.SLDPRT','1_CAD'),
('RRP-062','RealSense_D435.SLDPRT (SolidWorks part, LFS)','https://github.com/DiScarlet/Drone/raw/HEAD/CAD/Components/Vision/RealSense_D435.SLDPRT','1_CAD'),
('RRP-064','NUCLEO-F401RE.step (21 MB, LFS)','https://github.com/plus381-robotics/kicad-parts/raw/HEAD/3dmodels/NUCLEO-F401RE.step','1_CAD'),
('RRP-031','TRA-3351R_manual.pdf (Velineon 3500 instructions)','https://cdn.shopify.com/s/files/1/0024/8617/3749/files/TRA-3351R_manual.pdf','4_DATASHEETS'),
('RRP-065','SS451A datasheet (Honeywell, Farnell copy)','https://www.farnell.com/datasheets/3154558.pdf','4_DATASHEETS'),
('RRP-067','URM37 datasheet (DFRobot SEN0001, Farnell copy)','https://www.farnell.com/datasheets/3178383.pdf','4_DATASHEETS'),
('RRP-067','URM37 datasheet (DigiKey copy)','https://mm.digikey.com/Volume0/opasdata/d220001/medias/docus/6063/SEN0001.pdf','4_DATASHEETS'),
('RRP-068','FS-iA10B info sheet','https://www.rcscomponents.kiev.ua/datasheets/FS-IA10B-inf.pdf','4_DATASHEETS')]
MANUAL=[('RRP-062','Intel D435/D435i STEP + D400 datasheet','https://www.intel.com/content/www/us/en/products/sku/190004/intel-realsense-depth-camera-d435i/downloads.html','Intel page; pick "CAD file" and "datasheet"'),
('RRP-060','NVIDIA Jetson Nano Developer Kit 3D model (needs NVIDIA developer login)','https://developer.nvidia.com/embedded/downloads','search "Jetson Nano Developer Kit 3D"'),
('RRP-064','ST NUCLEO-F401RE 3D model + UM1724','https://www.st.com/en/evaluation-tools/nucleo-f401re.html','tab "CAD Resources"'),
('RRP-047','Flipsky FSESC 6.7 PRO case drawing (image on product page)','https://flipsky.net/products/fs-esc-6-6','save the dimension picture'),
('RRP-001','Traxxas 68277-4 owner manual + exploded views (already partly in Drive RRP-001)','https://traxxas.com/slash-4x4-vxl-ultimate-68277-4','"Support" tab'),
('RRP-030','Traxxas 2075R servo page','https://traxxas.com/','search 2075R')]
ps=['# Run on the laptop in PowerShell:  powershell -ExecutionPolicy Bypass -File get_blocked_files.ps1',
'# Downloads files the cloud could not reach into the matching part folders next to this script.','$ErrorActionPreference = "Continue"','$here = Split-Path -Parent $MyInvocation.MyCommand.Path']
for pid,what,url,sub in DL:
    fn=url.split('/')[-1].replace('%20','_')
    ps.append(f'$d = Get-ChildItem "$here\\parts" -Directory | Where-Object {{ $_.Name -like "{pid}_*" }} | Select-Object -First 1')
    ps.append(f'New-Item -ItemType Directory -Force -Path "$($d.FullName)\\{sub}" | Out-Null')
    ps.append(f'try {{ Invoke-WebRequest -Uri "{url}" -OutFile "$($d.FullName)\\{sub}\\{fn}" -UseBasicParsing; Write-Host "OK  {pid} {fn}" }} catch {{ Write-Host "FAIL {pid} {fn}" }}')
open(ROOT+'/get_blocked_files.ps1','w').write('\r\n'.join(ps)+'\r\n')
dl=['# Files the cloud could not download','',
'The cloud session can only reach GitHub, PyPI and a few other hosts. Maker sites (Traxxas, Intel, NVIDIA, ST, Flipsky, Robu, Farnell) are blocked, and GitHub files stored with Git LFS are refused. These need one run on the laptop.','',
'## Automatic: run `get_blocked_files.ps1` (in this folder) on the laptop','','| Part | File | URL | Goes to |','|---|---|---|---|']
dl+=[f'| {a} | {b} | {c} | {d} |' for a,b,c,d in DL]
dl+=['','## By hand in a browser (sign-in or button needed)','','| Part | File | Page | Where on the page |','|---|---|---|---|']
dl+=[f'| {a} | {b} | {c} | {d} |' for a,b,c,d in MANUAL]
open(ROOT+'/LAPTOP_DOWNLOADS.md','w').write('\n'.join(dl)+'\n')
# ---------- README ----------
subs=collections.OrderedDict()
for p in P: subs.setdefault(p['sub'],[]).append(p)
r=['# RR27 new car - real parts collection (16 Dec 2026)','',
'Data collection for the new car that replaces the BFMC 2026 car: every part that goes into it, with the best real CAD that exists, its datasheet numbers and what still has to be measured. This feeds the precise SolidWorks assembly.','',
'Base car: Traxxas Slash 4x4 VXL Ultimate 68277-4 (RRP-001, already in the Drive Parts Library). Electronics from the 15 Dec final purchase list: Jetson Nano, 2x RealSense D435i, BNO085, Nucleo-F401RE, Flipsky FSESC 6.7 PRO, SS451A hall switches, URM37, FlySky FS-iA10B, Bosch BFMC power board.','',
'## What is in this folder','',
'- `RR27_new_car_parts_list_2026-12-16.xlsx`: the numbered parts list (sheet "Parts list"), CAD quality key, VERIFY sheet.',
'- `parts/RRP-NNN_<name>/`: one folder per part, with `1_CAD/` (STEP / STL / DAE) and `PART.md` (part number, maker, link, dimensions, mass, CAD quality, bounding box of every CAD file, what to verify).',
'- `VERIFY_list.md`: what to measure on the real parts, most important first.',
'- `LAPTOP_DOWNLOADS.md` + `get_blocked_files.ps1`: files the cloud could not reach (maker sites, Git LFS); one PowerShell run on the laptop puts them in the right folders.',
'- `parts_list.json`, `source/`: the data and scripts that built all of this (rerun `build.py` after measuring).','',
f'## Numbers','',f'- {len(P)} part lines (RRP-002 to RRP-{len(P)+1:03d}), in 7 subsystems.',
f"- CAD quality: A maker's CAD or our design file {C['A']}, B 3rd-party model of the real part {C['B']}, C our model from datasheet numbers {C['C']}, S standard part (ISO) {C['S']}, D no CAD exists {C['D']}.",
f'- {NV} lines on the VERIFY list.','',
'## The honest gap','',
'Traxxas publishes no CAD for any Slash part, and none exists on GitHub (searched 16 Dec 2026). Those 40-odd parts are quality D: their geometry has to come from calipers on the real car, starting from our estimated Fusion model "RR27 Traxxas Slash 4x4 VXL detailed chassis" and the Traxxas exploded views in Drive RRP-001. Everything we bolt on (electronics, batteries, fasteners, our own plates) now has a real or datasheet-sized model.','',
'## How to use in SolidWorks','',
'1. Open STEP files directly (File > Open > STEP); STL/DAE meshes import as graphics bodies for reference only.',
'2. For fasteners, SolidWorks Toolbox (ISO) gives threaded versions of the same sizes; the STEP files here are thread-less ISO envelopes.',
'3. Start the assembly from the chassis datum: origin on the ground at mid-wheelbase, X forward, Y left, Z up (same frame as our earlier Fusion models).','',
'## Parts by subsystem','']
for s,ps_ in subs.items():
    r+=[f'### {s}','','| ID | Part | PN | Qty | CAD |','|---|---|---|---|---|']
    r+=[f"| {p['id']} | {p['name']} | {p['pn']} | {p['qty'] or '-'} | {p['q']} |" for p in ps_]; r.append('')
r+=['## Sources and licences','',
'- Intel D435 mesh: IntelRealSense/realsense-ros (Apache-2.0). D435 solid: robotont/robotont-mechanics. Jetson Nano mesh: ros-mobile-robots/robot_component_models (BSD-3-Clause, built from NVIDIA datasheets; provenance page included). Jetson simplified STEP: StefansAI/JetCar. BNO085: adafruit/Adafruit_CAD_Parts (MIT) and Eidon-AI/eidon-tracker. XT60: OpenHornet / opatiny (KiCad-derived). TO-92: KiCad packages3D. VESC-6 board reference: UCSD ECE148 team repo. Nucleo-64 enclosure: AntoninPvr/dev-board-enclosures.',
'- Our own: CP08-CP15 rev C STEP (project files rr27-chassis/finalcar_revC), all datasheet envelopes and ISO standard parts (source/gen_parts.py).',
'- Traxxas data: official 68277-4 parts list (Drive RRP-001/4_DATASHEETS), traxxas.com spec page (568 x 296 x 193 mm, WB 324, 2.28 kg, servo 2075R, battery bay 165 x 49.5 x 23/25 mm).']
open(ROOT+'/README.md','w').write('\n'.join(r)+'\n')
print('verify',NV)
