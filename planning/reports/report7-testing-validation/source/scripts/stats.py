import numpy as np
from scipy import stats
from scipy.stats import fisher_exact, binom
print('7/10 vs 10/10', fisher_exact([[7,3],[10,0]]))
print('7/10 vs 10/10 one-sided', fisher_exact([[10,0],[7,3]],alternative='greater'))
for a,b,n in [(7,10,10),(14,20,20),(21,30,30),(15,20,20),(10,20,20),(28,40,40),(35,50,50)]:
    print(a,b,n,fisher_exact([[b,n-b],[a,n-a]])[1])
# exact power fisher two-sided alpha .05
def power(p1,p2,n,alpha=0.05,alt='two-sided'):
    pw=0
    pa=binom.pmf(np.arange(n+1),n,p1); pb=binom.pmf(np.arange(n+1),n,p2)
    for x in range(n+1):
        if pa[x]<1e-12: continue
        for y in range(n+1):
            if pb[y]<1e-12: continue
            if alt=='two-sided':
                p=fisher_exact([[x,n-x],[y,n-y]])[1]
            else:
                p=fisher_exact([[y,n-y],[x,n-x]],alternative='greater')[1]
            if p<alpha: pw+=pa[x]*pb[y]
    return pw
res={}
for p1,p2 in [(0.7,1.0),(0.7,0.95),(0.8,1.0),(0.7,0.9),(0.8,0.95),(0.5,0.9)]:
    for alt in ['two-sided','greater']:
        for n in range(5,120):
            if power(p1,p2,n,alt=alt)>=0.8:
                print(p1,p2,alt,'n per arm',n); res[(p1,p2,alt)]=n; break
# power at n=10
print('power n=10 0.7v1.0', power(0.7,1.0,10), power(0.7,1.0,10,alt='g'))
# clopper pearson
for k,n in [(10,10),(20,20),(30,30),(29,30),(7,10),(9,10)]:
    lo,hi=stats.binomtest(k,n).proportion_ci(method='exact')
    print(k,n,lo,hi, 'one-sided lower 95%', binom.ppf if False else (0.05**(1/n) if k==n else None))
# rule: laps to show P(clean)>=0.9 with 95% conf zero failures
import math
for p in [0.8,0.9,0.95]:
    print('zero-fail n for p>=',p, math.ceil(math.log(0.05)/math.log(p)))
# lap-time sample size: two-sample t, alpha .05 two-sided, power .8
from statsmodels.stats.power import TTestIndPower
an=TTestIndPower()
for d in [0.5,0.8,1.0,1.5,2.0]:
    n=an.solve_power(effect_size=d,alpha=0.05,power=0.8)
    print('d',d,'t n',math.ceil(n),'MW n',math.ceil(n/0.864))
