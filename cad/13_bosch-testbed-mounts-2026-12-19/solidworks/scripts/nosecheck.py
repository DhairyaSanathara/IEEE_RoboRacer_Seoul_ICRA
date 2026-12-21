"""Does the holder TB-15 + URM37 clear the nose TB-07 as printed on 19 Dec (bar across the front window)?"""
import numpy as np,glob,re,sys
from scipy.spatial import cKDTree
from stlio import load
src=open('compare.py').read();i=src.index('def inside');exec('import math\n'+src[i:src.index('def place')])
S='C:/Windows/TEMP/claude/s/941851546672/scratchpad/'
a=load(S+'tb07_19dec.stl').astype(float);b=load(glob.glob('../PRINT_NOW/RR27-TB-07*')[0]).astype(float);sw=load('../reference/stl_sw/RR27-TB-07_nose_module.STL').astype(float)[:,:,[2,0,1]]
qs=sw.reshape(-1,3);T=cKDTree(qs);qb=b.reshape(-1,3);best=None
for k in range(4):
    c,s=[(1,0),(0,1),(-1,0),(0,-1)][k];R=np.array([[c,-s,0],[s,c,0],[0,0,1]]);p=qb@R.T;o=(qs.min(0)+qs.max(0)-p.min(0)-p.max(0))/2;d=T.query(p+o)[0].max()
    if best is None or d<best[0]:best=(d,R,o)
print('pose error',best[0]);A=a@best[1].T+best[2];B=b@best[1].T+best[2]
h=.5;P=np.stack(np.meshgrid(np.arange(165,193,h)+.11,np.arange(-32,32,h)+.13,np.arange(66,81,h)+.17,indexing='ij'),-1).reshape(-1,3)
ia=inside(A,P);ib=inside(B,P);bar=P[ia&~ib];print('bar cm3',len(bar)*h**3/1000,bar.min(0),bar.max(0))
H=load('../reference/stl_sw/RR27-TB-15_urm37_holder.STL').astype(float)[:,:,[2,0,1]]
print('TB-15 inside 19 Dec nose, mm3',(ia&inside(H,P)).sum()*h**3)
U=load('../reference/stl_parts/EL_URM37.STL').astype(float) if glob.glob('../reference/stl_parts/EL_URM37.STL') else None
for l in open('../reference/layout_dump.txt'):
    if 'URM37 ' in l and 'EL_' in l:
        w=np.array(l.split()[-12:],float);q=(U@w[:9].reshape(3,3)+w[9:]*1000)[:,:,[2,0,1]];r=q.reshape(-1,3);print('URM37',r.min(0),r.max(0));print('URM37 gap to bar',cKDTree(bar).query(r)[0].min())
