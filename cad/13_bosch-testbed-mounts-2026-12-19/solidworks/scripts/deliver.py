"""Fills Downloads/main_assembly_bfmc: print files, one STL per assembly (car axes, mm, Z up), SolidWorks files, pictures.  python deliver.py OUT"""
import os,sys,re,glob,shutil,struct,zipfile,numpy as np
from scipy.spatial import cKDTree
from stlio import load,comps,vol
H=os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)),'..'));O=sys.argv[1];D=[O+'/'+n for n in('1_PRINT_THESE','2_ASSEMBLY_STL','3_SOLIDWORKS','4_PICTURES')]
for d in D+[D[0]+'/optional']:os.makedirs(d,exist_ok=True)
rng=np.random.default_rng(1)
def samp(t,n=4000):
    a=np.linalg.norm(np.cross(t[:,1]-t[:,0],t[:,2]-t[:,0]),axis=1);i=rng.choice(len(t),n,p=a/a.sum());r=rng.random((n,2));f=r.sum(1)>1;r[f]=1-r[f];return t[i,0]+r[:,:1]*(t[i,1]-t[i,0])+r[:,1:]*(t[i,2]-t[i,0])
def save(p,t,name):
    n=np.cross(t[:,1]-t[:,0],t[:,2]-t[:,0]);n/=np.maximum(np.linalg.norm(n,axis=1),1e-12)[:,None];r=np.zeros(len(t),[('n','<f4',3),('v','<f4',(3,3)),('a','<u2')]);r['n']=n;r['v']=t
    open(p,'wb').write(name.encode()[:80].ljust(80)+struct.pack('<I',len(t))+r.tobytes())
G={'01':'deck','02a':'deck','02b':'deck','03':'deck','04':'deck','06':'deck','13':'deck','05':'nucleo','05s':'nucleo','07':'nose','08':'nose','15':'nose','16':'deck','17':'deck','10a':'nose','09':'rear','10b':'rear'}
BG={'JETSON':'deck','UPS':'deck','EL_bosch':'deck','BNO':'deck','Nucleo':'nucleo','EL_URM':'nose'}
C=[]
for l in open(H+'/reference/layout_dump.txt'):
    w=l.split();f=w[1].replace('\\','/').split('/')[-1];a=np.array(w[-12:],float);t3=a[9:]*1000;s=f
    if 'TB-14' in f:s='RR27-TB-14-10' if t3[2]>0 else 'RR27-TB-14-05'
    g=[p for d in('stl_sw','stl_parts') for p in glob.glob(f'{H}/reference/{d}/{s}.STL')];assert len(g)==1,(f,g)
    t=(load(g[0])@a[:9].reshape(3,3)+t3)[:,:,[2,0,1]];x=t[:,:,0].mean()
    m=re.match(r'RR27-TB-(\w+?)_',f+'_') if f.startswith('RR27') else None
    if f.startswith('BOSCH'):k='nucleo' if 'standoff' in f else 'chassis'
    elif f.startswith('HW'):k=None
    elif 'D435' in f or (m and m[1] in('11','12')) or 'TB-14' in f:k='nose' if x>0 else 'rear'
    elif m:k=G[m[1]]
    else:k=next(v for q,v in BG.items() if f.startswith(q))
    C.append([f,k,t])
pts=[(samp(t),k) for f,k,t in C if k and not (f.startswith('BOSCH_') )];P=np.vstack([p for p,_ in pts]);K=np.repeat([k for _,k in pts],[len(p) for p,_ in pts]);T=cKDTree(P)
for c in C:
    if c[1] is None:
        d,i=T.query(c[2].reshape(-1,3));v=K[i[d<d.min()+.6]];u,n=np.unique(v,return_counts=True);c[1]=str(u[n.argmax()])
kept=load(H+'/reference/BOSCH_kept_parts_sw_axes.stl')[:,:,[2,0,1]]
j=lambda q:np.concatenate([t for f,k,t in C if q(f,k)])
A=[('A0_FULL_CAR_chassis+mounts+electronics',np.concatenate([j(lambda f,k:1),kept])),('A1_CHASSIS_you_already_have',np.concatenate([j(lambda f,k:k=='chassis'),kept])),
('A2_ALL_MOUNTS_with_electronics_and_screws',j(lambda f,k:k!='chassis')),('A3_ALL_PRINTED_PARTS_in_place',j(lambda f,k:f.startswith('RR27'))),
('A4_DECK_Jetson_power-board_IMU',j(lambda f,k:k=='deck')),('A5_NUCLEO_tray',j(lambda f,k:k=='nucleo')),('A6_FRONT_camera_and_ultrasonic',j(lambda f,k:k=='nose')),('A7_REAR_camera',j(lambda f,k:k=='rear'))]
for k in('deck','nucleo','nose','rear','chassis'):
    n={};[n.__setitem__(f,n.get(f,0)+1) for f,q,_ in C if q==k];print(k,n)
for n,t in A:
    save(f'{D[1]}/{n}.stl',t,n);q=t.reshape(-1,3);print(n,len(t),'tri',q.min(0).round(1),q.max(0).round(1))
Q=[('15','URM37-holder-NEW',1),('16','UPS-frame-NEW',1),('17','Jetson-frame-NEW',1),('J1','drill-jig',1),('01','main-deck',1),('02a','right-leg-rear',1),('02b','right-leg-front',1),('03','Jetson-tray',1),('04','power-board-tray',1),('05','Nucleo-tray',1),('05s','Nucleo-spacer',1),('06','IMU-mount',1),('07','nose-module',1),('09','rear-saddle',1),('10a','front-camera-post-140',1),('10b','rear-camera-post-100',1),('11','camera-carriage',2),('12','camera-cradle',2),('13','small-module-plate',1),('14-10','front-camera-wedge-10deg',1),('14-05','rear-camera-wedge-5deg',1)]
X=[('10c','tall-camera-post-220',1),('14-00','camera-wedge-0deg',1),('14-15','camera-wedge-15deg',1),('14-20','camera-wedge-20deg',1)]
for L,d in((Q,D[0]),(X,D[0]+'/optional')):
    for p,n,q in L:
        g=glob.glob(f'{H}/PRINT_NOW/RR27-TB-{p}_*.stl');assert len(g)==1,(p,g);o=f'{d}/TB-{p}_{n}_PRINT-{q}.stl';shutil.copy2(g[0],o);t=load(o);z=np.ptp(t.reshape(-1,3),axis=0);assert comps(t)[0]==1 and abs(t[:,:,2].min())<.01;print(f'TB-{p}',q,z.round(1),round(vol(t)/1000*1.27*q,1),'g solid')
shutil.copy2(H+'/PRINT_NOW/PRINT_SETTINGS.md',D[0]);shutil.copy2(H+'/CHECKS.md',O);shutil.copy2(H+'/KEEP_CHANGE_PRINT.md',O)
for f in glob.glob(H+'/renders/*.png'):shutil.copy2(f,D[3])
shutil.copy2(H+'/drawings/RR27-TB_drill_holes.pdf',O+'/DRILL_2_HOLES_print_at_100_percent.pdf');shutil.copy2(H+'/drawings/RR27-TB_part_sheets.pdf',O+'/PART_SHEETS.pdf')
with zipfile.ZipFile(H+'/RR27-TB_Bosch_testbed_PackAndGo.zip') as z:
    for i in z.namelist():
        if i.upper().endswith(('.SLDPRT','.SLDASM','.SLDDRW','DIMENSIONS.TXT')):open(D[2]+'/'+os.path.basename(i),'wb').write(z.read(i))
