import csv, os, collections
from openpyxl import Workbook
from openpyxl.styles import Font, PatternFill, Alignment
from openpyxl.utils import get_column_letter
OUT='/home/user/stage/_docs'
ids={l.split()[0]:l.split()[1] for l in open('/home/user/work/ids.txt')}
F=lambda k:f"https://drive.google.com/drive/folders/{ids[k]}"
D='2026-12-12'
man=list(csv.DictReader(open('/home/user/stage/manifest.csv')))
# items placed in Drive by server-side copy (not in manifest)
copies=[
('RR27-CH-010-01','010','REQ','Registration process and vehicle specs','A','2026-12-10','REFERENCE','Google Doc','Registration steps and vehicle spec summary'),
('RR27-CH-010-02','010','REQ','ICRA 2027 official race rules (PDF)','Orig','2026-12-11','REFERENCE','PDF','Rules PDF from icra2027-race.roboracer.ai'),
('RR27-CH-010-03','010','REQ','RoboRacer general rules 3.2026 draft text','Orig','2026-12-08','REFERENCE','TXT','Draft general rules as posted 8 Dec 2026'),
('RR27-CH-010-04','010','REQ','Vehicle requirements summary for the chassis','A',D,'RELEASED','Google Doc','Size, weight, bumper, signature box, motor and LiDAR limits, with how RR27 meets them'),
('RR27-CH-100-01','100','DOC','BFMC 2026 car (Odysiix) description','A','2026-11-30','REFERENCE','Google Doc','What the BFMC car is and why it fails the size band'),
('RR27-CH-100-02','100','CAD','Fusion archive 38 designs (.f3z)','Orig','2026-12-12','REFERENCE','f3z 70 MB','Autodesk export of Final Assembly. PENDING drag-drop by Sd'),
('RR27-CH-100-03','100','CAD','Inventor IPT-IAM','Orig','2026-12-12','REFERENCE','zip 140 MB','PENDING drag-drop by Sd'),
('RR27-CH-100-04','100','CAD','AutoCAD DWG','Orig','2026-12-12','REFERENCE','dwg 34 MB','PENDING drag-drop by Sd'),
('RR27-CH-100-05','100','CAD','Mesh STL','Orig','2026-12-12','REFERENCE','stl 119 MB','PENDING drag-drop by Sd'),
('RR27-CH-100-06','100','CAD','OBJ + MTL','Orig','2026-12-12','REFERENCE','zip 45 MB','PENDING drag-drop by Sd'),
('RR27-CH-100-07','100','CAD','Chassis and Suspension Fusion archive (first upload)','Orig','2026-11-30','REFERENCE','f3z','PENDING drag-drop by Sd'),
('RR27-CH-110-01','110','DOC','Chassis base documentation, ready-made options','A','2026-12-10','REFERENCE','Google Doc','Shortlist of bought/open chassis bases, verdicts'),
('RR27-CH-110-03','110','CAD','Slash 2WD printable chassis STL (uploaded by Sd)','Orig','2026-12-09','REFERENCE','zip','OneTwoParts V6, 9 STLs, licence unknown'),
('RR27-CH-110-06','110','IMG','Price screenshot 1','Orig','2026-12-09','REFERENCE','image','Sd price screenshots (7421 / 6822)'),
('RR27-CH-110-08','110','IMG','Price screenshot 2','Orig','2026-12-09','REFERENCE','image',''),
('RR27-CH-110-09','110','IMG','Price screenshot 3','Orig','2026-12-09','REFERENCE','image',''),
('RR27-CH-300-01','300','DOC','Assembly guide, acrylic prototype','A','2026-12-12','CURRENT BUILD','Google Doc','How to build the acrylic prototype, screws, steps, tests'),
('RR27-CH-310-11','310','DOC','Final car rev D notes','D','2026-12-12','CURRENT 3D MASTER','Google Doc','What rev D contains and which maker models were used'),
('RR27-CH-400-01','400','DOC','Chassis sourcing summary','A',D,'RELEASED','Google Doc','Traxxas part numbers, prices, bought vs made verdicts'),
('RR27-CH-400-02','400','BOM','Car 1 buy list India, priced','A','2026-12-11','RELEASED','Google Sheet','Traxxas spares from Indian shops + generic parts'),
('RR27-CH-400-03','400','BOM','Industrial chassis buy list (HPC plan)','A','2026-12-11','RELEASED','Google Sheet','Buy list from the HPC readiness plan'),
('RR27-CH-500-01','500','PLN','HPC readiness plan, industrial-grade chassis','6','2026-12-11','RELEASED','Google Doc','Plan for an industrial design on the university HPC'),
('RR27-CH-910-09','910','DOC','Printed-parts deck package description','A','2026-11-10','SUPERSEDED','Google Doc',''),
('RR27-CH-920-09','920','DOC','Team car screenshot recreation description','A','2026-11-28','SUPERSEDED','Google Doc',''),
('RR27-CH-930-01','930','DOC','ICRA 2027 car rev B description','B','2026-11-30','SUPERSEDED','Google Doc',''),
('RR27-CH-930-02','930','DOC','ICRA 2027 car rev A description','A','2026-11-28','SUPERSEDED','Google Doc',''),
('RR27-CH-930-04','930','DRW','General arrangement DXF','B','2026-11-30','SUPERSEDED','zip',''),
('RR27-CH-930-06','930','IMG','GA preview','B','2026-11-30','SUPERSEDED','image',''),
('RR27-CH-930-12','930','DRW','Rev A GA DXF','A','2026-11-28','SUPERSEDED','dxf',''),
('RR27-CH-930-13','930','CAD','Rev A 3D DXF','A','2026-11-28','SUPERSEDED','dxf',''),
]
for i,t in enumerate(['Race car v1 description','Race car v1.1 description','Race car v1 printed parts notes'],1):
    copies.append((f'RR27-CH-940-{i:02d}','940','DOC',t,'A','2026-12-01','SUPERSEDED','Google Doc',''))
for i in range(4,11): copies.append((f'RR27-CH-940-{i:02d}','940','CAD','v1 / v1.1 STEP, STL, Fusion or printed-only zip','A','2026-12-01','SUPERSEDED','zip',''))
for i in range(11,17): copies.append((f'RR27-CH-940-{i:02d}','940','IMG','Race car v1 / v1.1 render','A','2026-12-01','SUPERSEDED','image',''))
for n,t,ty in [('01','Full car rev B description','DOC'),('02','Full car rev B drawings','DRW'),('03','Full car rev B parts list','BOM'),('04','Full car rev B render','IMG')]:
    copies.append((f'RR27-CH-960-{n}','960',ty,t,'B','2026-12-11','SUPERSEDED','',''))
for n,t,ty in [('02','Final car rev C drawings','DRW'),('03','Final car rev C parts list','BOM'),('04','Final car rev C render','IMG'),('05','Final car rev C complete package','CAD')]:
    copies.append((f'RR27-CH-970-{n}','970',ty,t,'C','2026-12-12','SUPERSEDED','',''))
rows=[(r['doc_no'],r['pkg'],r['type'],r['title'],r['rev'],r['date'],r['status'],r['filename'].rsplit('.',1)[-1]+f" {r['MB']} MB",r['description']) for r in man]+copies
rows.sort(key=lambda r:r[0])
PK=collections.OrderedDict([
('010',('01_REQUIREMENTS','Rules and vehicle requirements','REFERENCE','REQ')),
('100',('02_REFERENCE','BFMC 2026 car (Odysiix) original CAD','REFERENCE','100')),
('110',('02_REFERENCE','Ready-made chassis bases','REFERENCE','110')),
('120',('02_REFERENCE','Traxxas Slash 4x4 VXL detailed model and spares','REFERENCE','120')),
('300',('03_ACTIVE','Acrylic laser-cut prototype v1','CURRENT BUILD','300')),
('310',('03_ACTIVE','Final car rev D, real maker models','CURRENT 3D MASTER','310')),
('320',('03_ACTIVE','Plate chassis manufacturing pack rev A','IN WORK - do not cut','320')),
('400',('04_SOURCING','BOM, spares and buy lists','RELEASED','SRC')),
('500',('05_PLANS','Engineering plans and reports','RELEASED','PLANS')),
('910',('09_ARCHIVE','Traxxas printed-parts deck package (Nov 2026)','SUPERSEDED','910')),
('920',('09_ARCHIVE','Team car screenshot recreation','SUPERSEDED','920')),
('930',('09_ARCHIVE','ICRA 2027 car on BFMC chassis rev A-B','SUPERSEDED','930')),
('940',('09_ARCHIVE','Race car v1 and v1.1 on BFMC','SUPERSEDED','940')),
('950',('09_ARCHIVE','RR27 early chassis layouts','SUPERSEDED','950')),
('960',('09_ARCHIVE','Full car rev B camera-only','SUPERSEDED','960')),
('970',('09_ARCHIVE','Final car rev C race ready','SUPERSEDED','970')),
])
# ---------- register xlsx ----------
wb=Workbook(); ws=wb.active; ws.title='Register'
hdr=['Doc no','Package','Package title','Type','Title','Rev','Date','Status','Format / size','Description','Drive folder']
ws.append(hdr)
for r in rows:
    p=PK[r[1]]; ws.append([r[0],r[1],p[1],r[2],r[3],r[4],r[5],r[6],r[7],r[8],F(p[3])])
def style(ws,widths):
    for c in ws[1]: c.font=Font(bold=True,color='FFFFFF'); c.fill=PatternFill('solid',fgColor='1F3864'); c.alignment=Alignment(wrap_text=True)
    for i,w in enumerate(widths,1): ws.column_dimensions[get_column_letter(i)].width=w
    ws.freeze_panes='A2'; ws.auto_filter.ref=ws.dimensions
style(ws,[17,8,34,6,44,6,11,24,14,60,30])
ws2=wb.create_sheet('Packages'); ws2.append(['Package','Area','Title','Status','Drive folder'])
for k,p in PK.items(): ws2.append([k,p[0],p[1],p[2],F(p[3])])
style(ws2,[9,16,48,24,70])
ws3=wb.create_sheet('Revision log'); ws3.append(['Date','Doc / package','Rev','Change','By'])
for x in [
('2026-11-10','910','A','Printed-parts deck package for a Traxxas base','Claude for Sd'),
('2026-11-28','920','A','Team car recreated from a screenshot','Claude for Sd'),
('2026-11-28','930','A','ICRA car concept on BFMC chassis (rejected)','Claude for Sd'),
('2026-11-30','930','B','Real BFMC mesh kept + RoboRacer additions only','Claude for Sd'),
('2026-12-01','940','A','Race car v1 / v1.1 on BFMC chassis','Claude for Sd'),
('2026-12-09','930/940','-','Superseded: BFMC car fails the official size band (live rules)','Sd decision'),
('2026-12-09','950','A','Early RR27 layouts (custom suspension, Slash-based)','Claude for Sd'),
('2026-12-09','120','A','Detailed Traxxas Slash 4x4 VXL model + spares list','Claude for Sd'),
('2026-12-09','320','A','Plate chassis + bought Slash parts chosen; manufacturing pack rev A (estimated, do not cut)','Sd decision'),
('2026-12-11','960','B','Full car to lead camera-only architecture','Claude for Sd'),
('2026-12-12','970','C','Race-ready: every part mounted with fasteners','Claude for Sd'),
('2026-12-12','310','D','Real maker STEP models; becomes 3D master','Sd decision'),
('2026-12-12','300','A','Acrylic laser pack with engraved names','Claude for Sd'),
('2026-12-12','300','B','Cut-only DXF (Sd: no engraving); this is cut','Sd decision'),
('2026-12-12','000/001','A','Team Drive knowledge base set up with document control','Claude for Sd'),
]: ws3.append(list(x))
style(ws3,[11,14,5,80,16])
ws4=wb.create_sheet('Status codes'); ws4.append(['Code','Meaning','What you may do'])
for x in [('CURRENT BUILD','What the team is building now','Use it, cut it, print it'),
('CURRENT 3D MASTER','Reference 3D model of the car','Design new parts against it'),
('IN WORK - do not cut','Unverified numbers (estimated)','Read only; measure before release'),
('RELEASED','Approved document, not a design','Use it'),
('REFERENCE','Outside or earlier design used for information','Read only'),
('SUPERSEDED','Replaced by a newer revision or package','Do not build; history only')]: ws4.append(list(x))
style(ws4,[24,46,40])
ws5=wb.create_sheet('Not in Drive'); ws5.append(['Item','Size','Where it is','Why'])
for x in [('BFMC native CAD exports 100-02..07','~450 MB','Sd PC Downloads\\RR27_Drive_upload\\RR27-CH-100_BFMC-native-CAD','Too big for the connector: Sd drags folder into package 100'),
('ICRA rev B full assembly STL','116 MB','GitHub repo cad/04_icra2027-car-revB-and-race-car-v1','Too big for the connector'),
('ICRA rev B package zip','47 MB','GitHub repo cad/04_...','Too big for the connector'),
('Acrylic prototype guide pack zip','17 MB','GitHub repo cad/05_rr27-own-chassis/acrylic_laser_v1/prototype_guide','Contents are in package 300 as single files'),
('3D viewer (interactive)','-','https://claude.ai/artifact/SYyaxA47fw4UuaKQ8rwe4w','Web page, not a file'),
('Fusion 360 cloud designs','-','Fusion project "roboraccer"','Live designs; Drive holds the exports')]: ws5.append(list(x))
style(ws5,[36,10,60,50])
wb.save(f'{OUT}/RR27-CH-001_REG_Master-document-register-and-revision-log_RevA_{D}.xlsx')
# ---------- per-package READMEs ----------
INFO={
'100':dict(sum="Original CAD of the team's BFMC 2026 car (team Odysiix). Ground truth for that car. It does NOT meet the ICRA 2027 size band (too small), so it is reference only.",src=["Repo: cad/01_bfmc-odysiix-original","Project files: /mnt/project-files/bfmc-odysiix-original, Final+Assembly.stl, Final+Assembly.dwg"],open=["Sd to drag the native exports (100-02..07) from the PC into this folder","7 Autodesk formats never arrived (igs, sat, smt, stp, dxf, fbx, skp): re-request if needed"]),
'110':dict(sum="Bought and open-source chassis bases we looked at. Best route found: buy Slash 4x4 running gear + official F1TENTH deck (MIT) + TUM Slash mounts (MIT). No public full Slash 4x4 chassis CAD exists.",src=["Repo: cad/06_ready-made-chassis-bases","Project files: /mnt/project-files/ready-made-chassis/"],open=["Printable Slash 2WD tub: licence unknown, 2WD only, test mule at most"]),
'120':dict(sum="Detailed Fusion model of the real Traxxas Slash 4x4 VXL (68386-4), 233 occurrences, 76 unique parts, plus an 82-line spares list with Traxxas part numbers.",src=["Repo: cad/05_rr27-own-chassis/slash_detailed","Fusion: roboraccer / RR27 Traxxas Slash 4x4 VXL detailed chassis"],open=["Dimensions estimated from exploded views: VERIFY with calipers on a real car"]),
'300':dict(sum="Acrylic laser-cut mock-up of the RR27 chassis, used to place every part and check fits before cutting carbon fibre or aluminium. 300-02 is THE file to cut (all 13 plates, 3 mm acrylic, cut lines only).",src=["Repo: cad/05_rr27-own-chassis/acrylic_laser_v1 (cut_only/, prototype_guide/)","Claude Doc guide: https://claude.ai/artifact/YXn2DHddFnhvquLACEqqAP","3D viewer: https://claude.ai/artifact/SYyaxA47fw4UuaKQ8rwe4w"],open=["Build order: fit Jetson carrier feet, Nucleo/HAT standoffs and mast feet on CP08 on the bench before CP02 goes on","Not laser-cut: CP03, CP05, CP07, CP10, CP13, CP14 are printed (300-07)","Record every fit problem found on the prototype for rev E"]),
'310':dict(sum="Reference 3D model of the full car (camera-only race config) with the makers' own STEP models for the Jetson Orin carrier and OV9281 cameras. Design new parts against this model.",src=["Repo: cad/05_rr27-own-chassis/finalcar_revD_real_maker_models","Fusion: roboraccer / RR27 final car rev D - real maker models"],open=["Still simplified shapes (no maker files): Orin module, quad HAT, VESC, BMI088, LiDAR","Open: bumper mount, quad HAT on Orin Nano, ask organisers about LiDAR on signature box"]),
'320':dict(sum="Carbon fibre / aluminium plate chassis (CP01-CP07) that carries bought Traxxas Slash running gear. Positions are ESTIMATED: do not send to a manufacturer until the Slash parts are measured (rev B).",src=["Repo: cad/05_rr27-own-chassis/manufacturing","Project files: /mnt/project-files/rr27-chassis/manufacturing/"],open=["Measure the real transmission, diffs and mounts; release rev B with tolerances and materials","CP04 slipper-shaft support deliberately left out until measured"]),
'910':dict(sum="November 2026 deck of 3D-printed sensor mounts for a Traxxas base. Replaced by the RR27 own-chassis work.",src=["Repo: cad/02_deck-v0-nov2026"],open=[]),
'920':dict(sum="Recreation of the team's existing car from a screenshot (estimated sizes). Replaced by the real BFMC CAD in package 100.",src=["Repo: cad/03_team-car-recreation"],open=[]),
'930':dict(sum="ICRA 2027 car built on the BFMC chassis (rev A concept, rev B with real BFMC mesh). Dropped because the BFMC car fails the official size band.",src=["Repo: cad/04_icra2027-car-revB-and-race-car-v1"],open=["Full assembly STL (116 MB) and package zip (47 MB) are in the repo only"]),
'940':dict(sum="Race car v1 / v1.1: BFMC chassis + 85 mm wheels + printed mounts. Dropped with package 930.",src=["Repo: cad/04_icra2027-car-revB-and-race-car-v1/race_car_v1"],open=[]),
'950':dict(sum="First RR27 own-chassis layouts: custom suspension starter and Slash-based layout. Replaced by the plate chassis (320) and full car (310).",src=["Repo: cad/05_rr27-own-chassis/custom_suspension_starter, slash_based_layout"],open=[]),
'960':dict(sum="Full car rev B to the lead's camera-only architecture (stereo mast, Jetson + STM32 deck, isolated IMU, signature box). Replaced by rev C then rev D.",src=["Repo: cad/05_rr27-own-chassis/fullcar_revB_camera_only","Fusion: roboraccer / RR27 full car rev B - camera-only"],open=[]),
'970':dict(sum="Final car rev C, every part mounted with standoffs, screws and wiring. Replaced by rev D (real maker models).",src=["Repo: cad/05_rr27-own-chassis/finalcar_revC_race_ready","Fusion: roboraccer / RR27 final car rev C - race ready"],open=[]),
}
def table(pk):
    s="| Doc no | Type | Title | Rev | Date | Format |\n|---|---|---|---|---|---|\n"
    for r in rows:
        if r[1]==pk: s+=f"| {r[0]} | {r[2]} | {r[3]} | {r[4]} | {r[5]} | {r[7]} |\n"
    return s
for pk,i in INFO.items():
    p=PK[pk]
    sup={'910':'310 / 300','920':'100','930':'310','940':'310','950':'310 and 320','960':'310','970':'310'}.get(pk)
    md=f"# RR27-CH-{pk}-00 README: {p[1]}\n\n| Field | Value |\n|---|---|\n| Package | RR27-CH-{pk} |\n| Status | **{p[2]}** |\n| Area | {p[0]} |\n| Owner | Chassis team (Sd) |\n| README date | {D} |\n"
    if sup: md+=f"| Superseded by | Package {sup} |\n"
    md+=f"\n## What this is\n\n{i['sum']}\n\n## Files in this folder\n\n{table(pk)}\nFile names follow RR27-CH-<package>-<number>_<TYPE>_<Title>_Rev<X>_<date>. See RR27-CH-000 in 00_ADMIN for the rules.\n\n## Where the sources live\n\n"+"".join(f"- {s}\n" for s in i['src'])
    if i['open']: md+="\n## Open items / verify\n\n"+"".join(f"- {s}\n" for s in i['open'])
    open(f"{OUT}/RR27-CH-{pk}-00_README_{p[1].replace(' ','-').replace(',','')}_RevA_{D}.md",'w').write(md)
# ---------- admin README ----------
fm="| Folder | What goes in it | Link |\n|---|---|---|\n"
for k,n in [('ADMIN','00_ADMIN - Read me first'),('REQ','01_REQUIREMENTS - Rules and vehicle specs'),('REF','02_REFERENCE - Existing and bought designs'),('ACTIVE','03_ACTIVE - RR27 chassis (current design)'),('SRC','04_SOURCING - BOM, spares and buy lists'),('PLANS','05_PLANS - Engineering plans and reports'),('ARCH','09_ARCHIVE - Superseded designs (do not build)')]:
    fm+=f"| {n.split(' - ')[0]} | {n.split(' - ')[1]} | {F(k)} |\n"
pt="| Package | Title | Status | Link |\n|---|---|---|---|\n"+"".join(f"| {k} | {p[1]} | {p[2]} | {F(p[3])} |\n" for k,p in PK.items())
md=f"""# RR27-CH-000 README: Chassis knowledge base and document control

| Field | Value |
|---|---|
| Document | RR27-CH-000 |
| Rev | A |
| Date | {D} |
| Owner | Chassis team (Sd) |
| Applies to | Every file in this Drive folder (car_2) |

## 1. Start here

- **Building the car now?** Go to package **300** (acrylic prototype). The file to laser cut is RR27-CH-300-02; the build guide is RR27-CH-300-01.
- **Designing a new part?** Use the 3D master in package **310** (final car rev D).
- **Buying parts?** Go to **04_SOURCING**.
- **Checking the rules?** Go to **01_REQUIREMENTS**, start with RR27-CH-010-04.
- **Looking for every file?** Open the Master Document Register **RR27-CH-001** in this folder. It lists every document, its revision, status and folder.

## 2. Folder map

{fm}
## 3. Packages

A package is one design or one set of documents. Each package has its own folder and a README (doc number -00) that says what it is, its status, its files, where the sources live, and what is still open.

{pt}
Package numbers: 0xx admin and requirements, 1xx reference designs, 3xx active RR27 work, 4xx sourcing, 5xx plans, 9xx archive.

## 4. File naming

`RR27-CH-<package>-<NN>_<TYPE>_<Title>_Rev<X>_<YYYY-MM-DD>.<ext>`

Example: `RR27-CH-300-02_MFG_Complete-chassis-laser-cut-3mm-CUT-ONLY_RevB_2026-12-12.dxf`

- **RR27** project (our 2027 car), **CH** chassis discipline.
- **Package** three digits, **NN** two-digit document number inside the package (00 is always the README).
- **Date** is the date of that revision (India time).

| TYPE | Meaning |
|---|---|
| README | Package front page |
| REG | Register / index |
| REQ | Requirement, rule |
| DOC | Description, guide, report |
| PLN | Plan |
| DRW | 2D drawing (PDF, DXF for reading) |
| MFG | Manufacturing file (laser DXF, print STL) |
| CAD | 3D model (STEP, GLB, f3z, zip of these) |
| BOM | Parts list, buy list, spares list |
| IMG | Render, screenshot, photo |
| SRC | Scripts that generate the files |
| DATA | Tables, CSV |
| REF | Maker datasheet or maker model |

## 5. Status codes

| Status | Meaning | What you may do |
|---|---|---|
| CURRENT BUILD | What we are building now | Use, cut, print |
| CURRENT 3D MASTER | Reference 3D model of the car | Design against it |
| IN WORK - do not cut | Numbers not verified | Read only; measure first |
| RELEASED | Approved document | Use |
| REFERENCE | Outside or earlier design | Read only |
| SUPERSEDED | Replaced | Do not build; history only |

The status is in the package folder name and in the register.

## 6. Revisions

- Revisions are letters: A, B, C... A change that alters form, fit or function gets a new letter. Outside files keep **Orig**. Plan documents may use numbers (Rev6).
- **Never overwrite a released file.** Upload the new revision with the next letter, then move the old one to 09_ARCHIVE (or mark it SUPERSEDED in the register if it is kept for reference).
- Every change gets one line in the **Revision log** tab of RR27-CH-001 and an entry in the project log.

## 7. How to add a document

1. Pick the package (or create the next free package number and folder with its status tag).
2. Take the next free NN in that package from the register.
3. Name the file by section 4 and upload it.
4. Add a row to the register (Register tab) and a line to the Revision log.
5. Update the package README file table.
6. Add an entry to the project log (Drive doc "RoboRacer project log" and PROJECT_LOG.md in the GitHub repo).

## 8. Where else things live

- **GitHub repo** DhairyaSanathara/IEEE_RoboRacer_Seoul_ICRA, folder `cad/`: source of truth for scripts and large files. Each README names its repo path.
- **Fusion 360** project "roboraccer": live designs. Drive holds the exported files.
- **Files over about 10 MB** go to the repo; the register's "Not in Drive" tab lists them.

## 9. Known gaps (12 Dec 2026)

- BFMC native CAD exports (package 100, 100-02..07, ~450 MB) are waiting on Sd's PC for a drag-drop into package 100.
- Dimensions in packages 120 and 320 are estimated; measure real Slash parts before any manufacturing release.
"""
open(f'{OUT}/RR27-CH-000_README_Chassis-knowledge-base-and-document-control_RevA_{D}.md','w').write(md)
print(len(rows))
