import sys, os, re, shutil, json, datetime
sys.path.insert(0,'/home/user/pk/tools')
import parts_data as D, gen_parts as G, cadquery as cq, trimesh
from openpyxl import Workbook
from openpyxl.styles import Font, PatternFill, Alignment
from openpyxl.utils import get_column_letter
ROOT='/home/user/pk/out/RR27_new_car_real_parts_2026-12-16'
RAW='/home/user/pk/raw'; RCM='/home/user/pk/dl/rcm'
REVC='/mnt/project-files/rr27-chassis/finalcar_revC/step'
shutil.rmtree(ROOT,ignore_errors=True); os.makedirs(ROOT+'/parts')
QTXT={'A':"Maker's own CAD/mesh, or our own design file",'B':'3rd-party model of the real part','C':'Our model from datasheet numbers (envelope + holes) - VERIFY','S':'Standard part, ISO dimensions (no threads)','D':'No CAD exists - measure the real part'}
def slug(s): return re.sub(r'[^A-Za-z0-9]+','-',s).strip('-')[:48]
def measure(path):
    if path.lower().endswith(('.step','.stp')):
        try:
            s=cq.importers.importStep(path); bb=s.val().BoundingBox()
            return f'{bb.xlen:.1f} x {bb.ylen:.1f} x {bb.zlen:.1f}'
        except Exception as e: return 'read error'
    if path.lower().endswith('.stl'):
        m=trimesh.load(path,force='mesh'); e=m.extents; return ' x '.join(f'{v:.1f}' for v in e)
    return ''
rows=[]; n=1
for p in D.P:
    n+=1; pid=f'RRP-{n:03d}'; p['id']=pid
    folder=f"{ROOT}/parts/{pid}_{slug(p['name'])}"; os.makedirs(folder+'/1_CAD'); 
    files=[]
    for src,dst in p['cad']:
        out=f'{folder}/1_CAD/{dst}'
        if src.startswith('gen:'):
            cq.exporters.export(G.from_key(src),out)
        elif src.startswith('rev:'):
            shutil.copy(f"{REVC}/{src[4:]}",out)
        elif src.startswith('raw/'):
            s=f"{RAW}/{src[4:]}"
            if s.endswith('.stl') and 'd435' in s and not os.path.exists(s):
                m=trimesh.load(f'{RAW}/d435_intel_official_mesh.dae',force='mesh'); m.apply_scale(1000); m.export(s)
            shutil.copy(s,out)
        elif src.startswith('rcm/'):
            nm=src[4:]
            if nm.endswith('.stl'):
                m=trimesh.load(f'{RAW}/jn_rmr.stl'); m.apply_scale(1000); m.export(out)
            else: shutil.copy(f'{RAW}/jn_provenance.md',out)
        files.append(dst)
    if p['gen']:
        kind,args=p['gen']; dst=f"{slug(p['name'])}_datasheet_envelope.step"
        cq.exporters.export(G.GEN[kind](**args),f'{folder}/1_CAD/{dst}'); files.append(dst)
    meas={f:measure(f'{folder}/1_CAD/{f}') for f in files}
    if not files: os.rmdir(folder+'/1_CAD')
    p['files']=files; p['meas']=meas; p['folder']=os.path.basename(folder)
    md=[f"# {pid} {p['name']}",'',f"| Field | Value |",'|---|---|',
        f"| Part number | {p['pn']} |",f"| Maker | {p['maker']} |",f"| Qty on car | {p['qty'] or 'as needed'} |",f"| Subsystem | {p['sub']} |",
        f"| Source | {D.P and {'KIT':'Inside the Slash Ultimate box','UK':'Wheelspin UK list','VESC':'Flipsky import','IN':'India list','OWN':'Team owns it','MAKE':'We make it'}[p['st']]} |",
        f"| Key dimensions | {p['dims']} |",f"| Mass | {p['mass']} |",f"| CAD quality | {p['q']} - {QTXT[p['q']]} |",
        f"| Product / source link | {p['src'] or '-'} |",f"| Datasheet | {p['ds'] or '-'} |",'',
        '## Files in 1_CAD','']
    md+= [f"- `{f}` - bounding box {meas[f]} mm" if meas[f] else f"- `{f}`" for f in files] or ['- none (see quality D: measure)']
    md+=['','## VERIFY on the real part','',p['verify'] or 'Nothing flagged.','','## Notes','',p['notes'] or '-','']
    open(f'{folder}/PART.md','w').write('\n'.join(md))
json.dump([{k:v for k,v in p.items() if k not in ('gen',)} for p in D.P],open(ROOT+'/parts_list.json','w'),indent=1,default=str)
# ---------------- workbook ----------------
wb=Workbook(); ws=wb.active; ws.title='Parts list'
hdr=['Part ID','Subsystem','Part','Part number','Maker','Qty','Comes from','Key dimensions (mm)','Mass','CAD quality','CAD files (bounding box mm)','Product / source link','Datasheet','VERIFY on the real part','Notes','Folder']
ws.append(hdr)
SRC={'KIT':'Slash box','UK':'Wheelspin UK','VESC':'Flipsky','IN':'India','OWN':'Team owns','MAKE':'We make'}
for p in D.P:
    ws.append([p['id'],p['sub'],p['name'],p['pn'],p['maker'],p['qty'] or 'as needed',SRC[p['st']],p['dims'],p['mass'],p['q'],'\n'.join(f"{f} ({p['meas'][f]})" if p['meas'][f] else f for f in p['files']) or 'none',p['src'],p['ds'],p['verify'],p['notes'],'parts/'+p['folder']])
fills={'A':'C6EFCE','B':'DDEBF7','C':'FFF2CC','S':'EDEDED','D':'F8CBAD'}
for r in ws.iter_rows(min_row=2):
    r[9].fill=PatternFill('solid',fgColor=fills[r[9].value])
    for c in r: c.alignment=Alignment(wrap_text=True,vertical='top')
for i,w in enumerate([9,16,38,22,14,7,12,30,18,8,44,40,30,44,40,30],1): ws.column_dimensions[get_column_letter(i)].width=w
for c in ws[1]: c.font=Font(bold=True,color='FFFFFF'); c.fill=PatternFill('solid',fgColor='1F3864')
ws.freeze_panes='C2'; ws.auto_filter.ref=ws.dimensions
k=wb.create_sheet('CAD quality key'); k.append(['Code','Meaning','Count'])
import collections; C=collections.Counter(p['q'] for p in D.P)
for q in 'ABCSD': k.append([q,QTXT[q],C[q]]); k.cell(k.max_row,1).fill=PatternFill('solid',fgColor=fills[q])
k.column_dimensions['B'].width=70
v=wb.create_sheet('VERIFY'); v.append(['#','Part ID','Part','What to measure / check','Done','Measured value'])
i=0
for p in D.P:
    if p['verify'] or p['q'] in 'CD':
        i+=1; v.append([i,p['id'],p['name'],p['verify'] or 'Measure outline, holes, weight (no CAD)','',''])
for i,w in enumerate([5,9,40,80,8,30],1): v.column_dimensions[get_column_letter(i)].width=w
for r in v.iter_rows(min_row=2):
    for c in r: c.alignment=Alignment(wrap_text=True,vertical='top')
wb.save(ROOT+'/RR27_new_car_parts_list_2026-12-16.xlsx')
print(len(D.P),'parts', dict(C), 'verify rows', i)
