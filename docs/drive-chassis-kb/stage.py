import os, zipfile, shutil, csv, glob
P='/mnt/project-files'
S='/home/user/stage'
shutil.rmtree(S, ignore_errors=True)
rows=[]
def zipdir(out, items, base=None):
    """items: list of (src_path, arcname_prefix) ; dirs are walked"""
    with zipfile.ZipFile(out,'w',zipfile.ZIP_DEFLATED,compresslevel=9) as z:
        for src,arc in items:
            if os.path.isdir(src):
                for r,ds,fs in os.walk(src):
                    ds[:]=[d for d in ds if d!='__pycache__']
                    for f in fs:
                        if f.endswith('.pyc'): continue
                        fp=os.path.join(r,f)
                        z.write(fp, os.path.join(arc, os.path.relpath(fp,src)))
            else:
                z.write(src, arc)
def add(pkg, nn, typ, title, rev, date, ext, src, desc, status):
    d=os.path.join(S,pkg); os.makedirs(d,exist_ok=True)
    name=f"RR27-CH-{pkg}-{nn}_{typ}_{title}_Rev{rev}_{date}.{ext}"
    out=os.path.join(d,name)
    if isinstance(src,list): zipdir(out,src)
    else: shutil.copy(src,out)
    rows.append([f"RR27-CH-{pkg}-{nn}",pkg,typ,title.replace('-',' '),rev,date,status,name,round(os.path.getsize(out)/1048576,2),desc])
# 300 acrylic prototype
A=P+'/rr27-chassis/acrylic_laser_v1'; G=P+'/rr27-chassis/acrylic_prototype_guide'
st='CURRENT BUILD'
add('300','02','MFG','Complete-chassis-laser-cut-3mm-CUT-ONLY','B','2026-12-12','dxf',A+'/cut_only/RR27_COMPLETE_CHASSIS_CUT.dxf','THE file to laser cut: all 13 plates in 3 mm acrylic, cut lines only',st)
add('300','03','IMG','Complete-chassis-cut-preview','B','2026-12-12','png',A+'/cut_only/RR27_COMPLETE_CHASSIS_CUT_preview.png','Preview of 300-02',st)
add('300','04','MFG','Per-plate-DXF-CUT-ONLY','B','2026-12-12','zip',[(A+'/cut_only','cut_only')],'One cut-only DXF per plate (CP01, CP02, CP06, CP08, CP09, CP11a-f, CP12, CP15) + all-parts sheet',st)
add('300','05','MFG','Engraved-laser-pack-with-part-names','A','2026-12-12','zip',[(A+'/parts','parts'),(A+'/sheets','sheets'),(A+'/previews','previews'),(A+'/RR27_FINAL_acrylic_3mm_ALL_PARTS.dxf','RR27_FINAL_acrylic_3mm_ALL_PARTS.dxf'),(A+'/README.md','README.md')],'Rev A: cut + engraved names/footprints (layers CUT red, ENGRAVE_LINE green, ENGRAVE_FILL blue). Superseded by Rev B cut-only for cutting, kept for marking reference','SUPERSEDED (kept for reference)')
add('300','06','DRW','Laser-sheet-layout-preview','A','2026-12-12','pdf',A+'/RR27_acrylic_laser_preview.pdf','Sheet layouts of the engraved Rev A pack','SUPERSEDED (kept for reference)')
add('300','07','MFG','3D-print-parts-STL','A','2026-12-12','zip',[(G+'/print_stl','print_stl')],'Printed parts for the prototype: CP03 motor mount, CP05a servo blocks x2, CP07a/b battery stops, CP10a mast feet x2, CP13 IMU cradle, CP14 encoder bracket',st)
add('300','08','CAD','Prototype-3D-model-GLB','A','2026-12-12','glb',G+'/viewer/rr27_prototype.glb','3D model of the assembled prototype (open in any GLB viewer, e.g. Windows 3D Viewer)',st)
add('300','09','IMG','Assembly-hero-view','A','2026-12-12','png',G+'/images/01_hero.png','Assembled prototype',st)
add('300','10','IMG','Assembly-exploded-view','A','2026-12-12','png',G+'/images/02_exploded.png','Exploded view, plate stack',st)
for i in range(1,9):
    add('300',f'{12+i}','IMG',f'Assembly-step-{i}','A','2026-12-12','png',f'{G}/images/step{i}.png',f'Assembly guide step {i}',st)
add('300','21','IMG','Side-view-plate-layers','A','2026-12-12','png',G+'/images/side_layers.png','Side view showing plate layers',st)
add('300','22','IMG','CP01-bottom-plate-top-view','A','2026-12-12','png',G+'/images/top_cp01.png','CP01 with parts placed',st)
add('300','23','IMG','CP08-electronics-deck-top-view','A','2026-12-12','png',G+'/images/top_cp08.png','CP08 with parts placed',st)
add('300','12','SRC','Generator-scripts','A','2026-12-12','zip',[(A+'/laser_dxf.py','laser/laser_dxf.py'),(G+'/source','guide_render'),(G+'/viewer/index.html','viewer/index.html'),(G+'/viewer/meta.json','viewer/meta.json')],'laser_dxf.py (makes the DXFs from the rev D design) + render/viewer scripts',st)
# 310 rev D
D=P+'/rr27-chassis/finalcar_revD'; st='CURRENT 3D MASTER'
add('310','01','BOM','Final-car-parts-list','D','2026-12-12','xlsx',D+'/RR27_finalcar_revD_parts_list.xlsx','Parts list: CP01-CP15 made parts + bought parts + fasteners',st)
add('310','02','CAD','Part-STEP-files-CP01-CP15','D','2026-12-12','zip',[(D+'/step','step')],'One STEP per made part (car frame)',st)
add('310','03','MFG','CP08-electronics-deck-DXF','D','2026-12-12','dxf',D+'/dxf/CP08.dxf','Flat pattern of CP08 deck with rev D maker hole patterns',st)
for i,(f,t) in enumerate([('revD_full','Full-car-render'),('revD_front_right','Front-right-render'),('revD_deck','Electronics-deck-render')]):
    add('310',f'0{4+i}','IMG',t,'D','2026-12-12','png',f'{D}/renders/{f}.png','Render',st)
add('310','07','SRC','Fusion-builder-and-design-scripts','D','2026-12-12','zip',[(D+'/fusion','fusion'),(D+'/source','source')],'Fusion 360 script RR27_FullCar (run in Fusion: Utilities > Scripts) + CadQuery design source',st)
add('310','08','REF','Waveshare-Jetson-Orin-IO-base-B-drawing','D','2026-12-12','pdf',D+'/maker_models/jetson-orin-io-base-b.pdf','Maker drawing of the Jetson carrier (holes 92x58 M2.5)',st)
add('310','09','REF','Arducam-B0223-OV9281-maker-STEP','D','2026-12-12','zip',[(D+'/maker_models/B0223.STP','B0223.STP')],'Maker STEP of Arducam B0223 OV9281 camera (34x34)',st)
add('310','10','REF','Waveshare-Jetson-Orin-IO-base-B-maker-STEP','D','2026-12-12','zip',[(D+'/maker_models/jetson-orin-io-base-b_asm.stp','jetson-orin-io-base-b_asm.stp')],'Maker STEP assembly of Waveshare JETSON-ORIN-IO-BASE-B carrier',st)
# 320 manufacturing rev A
M=P+'/rr27-chassis/manufacturing'; st='IN WORK - do not cut'
import tempfile; T=tempfile.mkdtemp(); zipfile.ZipFile(M+'/RR27_chassis_manufacturing.zip').extractall(T); MZ=T+'/RR27_chassis_manufacturing'
add('320','01','DRW','Plate-chassis-part-drawings','A','2026-12-09','pdf',M+'/RR27_chassis_drawings.pdf','2D drawings CP01-CP07 with material notes',st)
add('320','02','BOM','Plate-chassis-parts-list','A','2026-12-09','xlsx',M+'/RR27_chassis_parts_list.xlsx','Made parts + bought Traxxas parts',st)
add('320','03','CAD','Plate-chassis-STEP','A','2026-12-09','zip',[(MZ+'/step','step')],'Part STEPs + assembly STEP',st)
add('320','04','MFG','Plate-DXF-CP01-CP02-CP06','A','2026-12-09','zip',[(MZ+'/dxf','dxf')],'Flat patterns for CF/alu plates (rev A estimated positions: do not cut)',st)
add('320','05','IMG','Chassis-only-render','A','2026-12-09','png',M+'/render_chassis_only.png','Render',st)
add('320','06','IMG','Chassis-with-Slash-parts-render','A','2026-12-09','png',M+'/render_with_slash.png','Render with Slash running gear',st)
add('320','07','IMG','Other-renders','A','2026-12-09','zip',[(MZ+'/renders','renders')],'Top/side/iso renders',st)
add('320','08','SRC','Fusion-script-and-source','A','2026-12-09','zip',[(MZ+'/fusion','fusion'),(MZ+'/source','source')],'Fusion script RR27_Chassis + rr27_data.json + CadQuery source',st)
# 110 ready made
R=P+'/ready-made-chassis'; st='REFERENCE'
add('110','02','CAD','F1TENTH-deck-bracer-and-TUM-mounts','A','2026-12-09','zip',R+'/chassis_base_cad_files.zip','Open CAD: official F1TENTH platform deck + bracer (MIT), TUM Slash platform mounts (MIT), Sagol Jengban printed deck (BSD-2)',st)
add('110','04','IMG','F1TENTH-deck-and-bracer-preview','A','2026-12-09','png',R+'/deck_bracer_preview.png','Preview',st)
add('110','05','IMG','Slash-2WD-printable-chassis-preview','A','2026-12-09','png',R+'/D_slash_2wd_printable_chassis_uploaded/slash2wd_preview.png','Preview of uploaded OneTwoParts V6 printable 2WD tub',st)
add('110','07','DOC','Community-CAD-search-findings','A','2026-12-10','md','/home/user/work/community_cad_search.md','Result of the 10 Dec search for public Slash 4x4 / LCG chassis CAD (none found)',st)
# 120 slash detailed
SD=P+'/rr27-chassis/slash_detailed'
add('120','01','BOM','Slash-4x4-VXL-parts-and-spares','A','2026-12-09','xlsx',SD+'/Slash_4x4_VXL_parts_and_spares.xlsx','82-line parts and spares list for Traxxas Slash 4x4 VXL 68386-4 (Traxxas part numbers)',st)
add('120','02','IMG','Fusion-detailed-chassis-screenshot','A','2026-12-09','jpg',SD+'/fusion_screenshot_chassis.jpg','Fusion model: 233 occurrences, 76 unique parts',st)
add('120','03','SRC','Slash-model-and-Fusion-builder','A','2026-12-09','zip',[(SD+'/'+f,f) for f in ['slash_model.py','fusion_builder2.py','dsl.py','hw.py','make_bom.py']],'Builds the detailed Slash model in Fusion (dimensions estimated from exploded views: VERIFY)',st)
# 910 printed deck
C=P+'/roboracer-chassis'; st='SUPERSEDED'
add('910','01','DRW','Deck-drawing-top-view','A','2026-11-10','pdf',C+'/deck_drawing_top_view.pdf','Deck drawing',st)
add('910','02','BOM','RoboRacer-car-BOM','A','2026-11-10','xlsx',C+'/RoboRacer_BOM.xlsx','Car BOM ~US$3.9k (estimates)',st)
add('910','03','CAD','Printed-parts-STEP','A','2026-11-10','zip',[(C+'/step','step')],'STEP of all printed parts + upper deck assembly',st)
add('910','04','MFG','Printed-parts-STL-and-deck-DXF','A','2026-11-10','zip',[(C+'/stl','stl'),(C+'/dxf','dxf')],'STL for printing + one-piece laser deck DXF',st)
add('910','05','DATA','Mount-positions-and-deck-holes','A','2026-11-10','zip',[(C+'/mount_positions_car_frame.csv','mount_positions_car_frame.csv'),(C+'/deck_holes.csv','deck_holes.csv')],'Sensor mount positions (car frame) and deck hole table',st)
add('910','06','IMG','Assembly-preview','A','2026-11-10','png',C+'/preview_assembly.png','Preview',st)
add('910','07','IMG','Parts-preview','A','2026-11-10','png',C+'/preview_parts.png','Preview',st)
add('910','08','SRC','CadQuery-source','A','2026-11-10','zip',[(C+'/source','source')],'build_parts.py regenerates everything',st)
# 920 screenshot recreation
TC=P+'/team-car-cad'
add('920','01','BOM','Parts-list','A','2026-11-28','csv',TC+'/parts_list.csv','Parts list (dimensions estimated from a screenshot)',st)
add('920','02','CAD','Assembly-STEP','A','2026-11-28','zip',[(TC+'/ASSEMBLY_team_car.step','ASSEMBLY_team_car.step')],'Assembly STEP, 109 parts',st)
add('920','03','CAD','Part-STEP-and-STL','A','2026-11-28','zip',[(TC+'/step','step'),(TC+'/stl','stl')],'68 part STEPs, 20 team-made STLs',st)
for i,f in enumerate(['render_iso_front_right','compare_photo_vs_cad','render_side_right']):
    add('920',f'0{4+i}','IMG',f.replace('_','-'),'A','2026-11-28','png',f'{TC}/renders/{f}.png','Render',st)
add('920','07','IMG','Other-renders','A','2026-11-28','zip',[(TC+'/renders','renders')],'All renders',st)
add('920','08','SRC','CadQuery-source','A','2026-11-28','zip',[(TC+'/source','source')],'build_car.py',st)
# 930 icra on bfmc
I=P+'/roboracer-icra2027-car'
add('930','03','CAD','RoboRacer-additions-STEP-Fusion-frame','B','2026-11-30','zip',[(I+'/RR_additions_FUSION_frame.step','RR_additions_FUSION_frame.step'),(I+'/RR_additions_car_frame.step','RR_additions_car_frame.step')],'All added parts as STEP, drops straight into Fusion on the BFMC assembly',st)
add('930','05','CAD','New-parts-STL-and-ZED-X-Mini','B','2026-11-30','zip',[(I+'/new_parts_stl','new_parts_stl'),(I+'/N01_ZED_X_Mini_FUSION_frame.stl','N01_ZED_X_Mini_FUSION_frame.stl')],'STL of N01-N09',st)
for i,f in enumerate(['rr_iso_front_left','rr_side_right','rr_top']):
    add('930',f'0{7+i}','IMG',f.replace('_','-'),'B','2026-11-30','png',f'{I}/renders/{f}.png','Render',st)
add('930','10','SRC','Fusion-and-build-scripts','B','2026-11-30','zip',[(I+'/fusion','fusion'),(I+'/source','source'),(I+'/additions.json','additions.json'),(I+'/collision_check.json','collision_check.json')],'Fusion add-parts script + build/render/drawing scripts',st)
add('930','11','CAD','Rev-A-concept-assembly-STEP','A','2026-11-28','zip',[(I+'/old_concept_v1/ASSEMBLY_roboracer_icra2027.step','ASSEMBLY_roboracer_icra2027.step'),(I+'/old_concept_v1/parts_list.csv','parts_list.csv'),(I+'/old_concept_v1/README.md','README.md')],'Rev A ("cartoon") concept, rejected by Sd',st)
# 950 early layouts
for k,(sub,nm) in enumerate([('custom_suspension_starter','Custom-suspension-starter'),('slash_based_layout','Slash-based-layout')]):
    X=P+'/rr27-chassis/'+sub
    pdf=glob.glob(X+'/*.pdf')[0]; png=glob.glob(X+'/*.png')[0]
    add('950',f'0{1+3*k}','DRW',nm+'-layout-views','A','2026-12-09','pdf',pdf,'Layout views',st)
    add('950',f'0{2+3*k}','IMG',nm+'-layout-views','A','2026-12-09','png',png,'Layout views',st)
    add('950',f'0{3+3*k}','SRC',nm+'-scripts-and-DXF','A','2026-12-09','zip',[(X,sub)],'Scripts, Fusion one-liner, DXF, analysis',st)
# 960 rev B
B=P+'/rr27-chassis/fullcar_revB'
add('960','05','CAD','Full-car-STEP-assembly-and-parts','B','2026-12-11','zip',[(B+'/step','step')],'Assembly + part STEPs',st)
add('960','06','MFG','Plate-DXF','B','2026-12-11','zip',[(B+'/dxf','dxf')],'Plate flat patterns',st)
add('960','07','SRC','Fusion-and-source','B','2026-12-11','zip',[(B+'/fusion','fusion'),(B+'/source','source')],'Fusion builder + source',st)
add('960','08','IMG','Other-renders','B','2026-12-11','zip',[(B+'/renders','renders')],'Renders',st)
# 970 rev C extra
CC=P+'/rr27-chassis/finalcar_revC'
add('970','06','IMG','Other-renders','C','2026-12-12','zip',[(CC+'/renders','renders')],'Renders',st)
with open(S+'/manifest.csv','w',newline='') as f:
    w=csv.writer(f); w.writerow(['doc_no','pkg','type','title','rev','date','status','filename','MB','description']); w.writerows(rows)
for r in rows: print(r[8], r[7])
