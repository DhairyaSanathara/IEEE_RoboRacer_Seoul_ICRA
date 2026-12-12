import sys,re; sys.path.insert(0,'/tmp/r4/R6/scripts')
from bom import B, tot
def inr(n):
    n=int(round(n)); s=str(n)
    if len(s)<=3: return s
    head,tail=s[:-3],s[-3:]
    parts=[]
    while len(head)>2: parts.insert(0,head[-2:]); head=head[:-2]
    if head: parts.insert(0,head)
    return ','.join(parts)+','+tail
def table(p):
    rows=['<table><tr><th style="width:6%">Code</th><th>Item</th><th style="width:6%">Qty</th><th style="width:7%">Unit</th><th style="width:8%">₹/unit</th><th style="width:9%">₹</th><th style="width:22%">Note / source</th></tr>']
    for pk,c,i,q,un,u,n in B:
        if pk!=p: continue
        rows.append(f'<tr><td>{c}</td><td>{i}</td><td>{q}</td><td>{un}</td><td>{inr(u)}</td><td>{inr(q*u)}</td><td>{n}</td></tr>')
    rows.append(f'<tr><td></td><td><b>Package total</b></td><td></td><td></td><td></td><td><b>{inr(tot(p))}</b></td><td></td></tr></table>')
    return '\n'.join(rows)
code=lambda c: sum(q*u for pk,cc,i,q,un,u,n in B if cc==c)
mvt,full,v6=tot('MVT'),tot('FULL'),tot('V6')
lean=mvt-code('I2')+0 if False else mvt-11500-8500-1500-2400
mods=sum(code(c) for c in ['M1','M2','M3','M4','M5','M6'])
R={'TOT_MVT':inr(mvt),'TOT_FULL':inr(full),'TOT_V6':inr(v6),'TOT_CUM':inr(mvt+full),'TOT_ALL':inr(mvt+full+v6),
   'TOT_CONT':inr(round((mvt+full+v6)*1.1,-3)),'TOT_LEAN':inr(round(lean,-3)),'TOT_MODS':inr(mods),
   'BOM_MVT':table('MVT'),'BOM_FULL':table('FULL'),'BOM_V6':table('V6')}
head=open('/tmp/r4/kit/head.html').read().replace('Report 3 - Vehicle Development Dossier','Report 6 - Lab Track Development Dossier')
body=''.join(open(f'/tmp/r4/R6/body{i}.html').read() for i in (1,2,3,4))
for k,v in R.items(): body=body.replace('{{'+k+'}}',v)
assert '{{' not in body, re.findall(r'\{\{\w+\}\}',body)
open('/tmp/r4/R6/build/Report6.html','w').write(head+body+'</body></html>')
print(R['TOT_MVT'],R['TOT_CUM'],R['TOT_ALL'],R['TOT_CONT'],R['TOT_LEAN'],R['TOT_MODS'])
