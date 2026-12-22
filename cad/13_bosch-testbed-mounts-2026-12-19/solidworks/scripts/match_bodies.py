# Match SolidWorks mesh bodies (reference/sw_boxes.txt from BodyBox.exe) to the STL pieces named in split_bosch.py, by box -> reference/bodies.txt in SolidWorks body order
import runpy,os,numpy as np,collections
H=os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)),'..'))
g=runpy.run_path(H+'/scripts/split_bosch.py');a,t,G=g['a'],g['t'],g['G'];of={q:m for m,qs in G.items() for q in qs}
n=t.max()+1;cnt=np.bincount(t,minlength=n);v=a.reshape(-1,9)
tri=a.reshape(-1,3,3);lo=np.full((n,3),1e9);hi=-lo
np.minimum.at(lo,t,tri.min(1));np.maximum.at(hi,t,tri.max(1));B=np.hstack([lo,hi])
L=[l.strip().split('|') for l in open(H+'/reference/sw_boxes.txt')];S=np.array([[float(x) for x in l[2].split()] for l in L]);C=np.array([int(l[1]) for l in L])
print('overall STL',B[:,:3].min(0),B[:,3:].max(0),'SW',S[:,:3].min(0),S[:,3:].max(0))
best=None
for nm,P in {'same':[0,1,2],'car->sw':[1,2,0],'sw->car':[2,0,1]}.items():
    BB=B[:,P+[p+3 for p in P]];D=np.abs(S[:,None]-BB[None]).max(2)
    if best is None or np.median(D.min(1))<best[0]:best=(np.median(D.min(1)),nm,D)
_,nm,D=best;print('axes',nm)
from scipy.optimize import linear_sum_assignment as lsa
r,c=lsa(np.minimum(D,50)+1e-5*np.abs(C[:,None]-cnt[None]))
d=D[r,c];dc=np.abs(C-cnt[c]);print('pieces',n,'bodies',len(S),'worst box diff mm %.4f'%d.max(),'worst facet diff',dc.max(),'total',C.sum(),cnt.sum())
for i in np.where((d>.05)|(dc>10))[0]:print('CHECK',i,C[i],cnt[c[i]],round(d[i],3),of[c[i]])
amb=0
for i in range(len(S)):
    alt=[q for q in np.where(D[i]<.1)[0] if of[q]!=of[c[i]] and abs(cnt[q]-C[i])<=10]
    if alt:amb+=1;print('AMBIGUOUS',i,C[i],of[c[i]],[of[q] for q in alt])
print('ambiguous',amb,'names',len({of[q] for q in c}))
open(H+'/reference/bodies.txt','w').write('\n'.join('%d %s'%(C[i],of[c[i]]) for i in range(len(S)))+'\n')
