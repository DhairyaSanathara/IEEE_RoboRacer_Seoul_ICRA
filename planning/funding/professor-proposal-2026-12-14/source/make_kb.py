import budget as B
from make_proposal import inr
def tbl(rows):
    o=["| No. | Item | Status | Qty | Unit (Rs.) | Amount (Rs.) | Vendor | Link | Note |","|---|---|---|---|---|---|---|---|---|"]
    for r in rows:
        i,it,st,q,u,v,l,n=r
        o.append(f"| {i} | {it} | {st} | {q} | {inr(u) if u else 'TBA'} | {inr(q*u) if u else 'TBA'} | {v} | [link]({l}) | {n} |")
    return "\n".join(o)
tv,tc,tk,tm,tf=[B.tot(x) for x in (B.VEHICLE,B.CONSUMABLES,B.CONDITIONAL,B.MECH,B.FEES)]
base=tv+tc+tm+tf
t=open('kb_template.md').read()
for k,v in dict(VEH=tbl(B.VEHICLE),CON=tbl(B.CONSUMABLES),CND=tbl(B.CONDITIONAL),MEC=tbl(B.MECH),FEE=tbl(B.FEES),
   TV=inr(tv),TC=inr(tc),TK=inr(tk),TM=inr(tm),TF=inr(tf),BASE=inr(base),B125=inr(base*1.25),B15=inr(base*1.5),B2=inr(base*2),BASEK=inr(base+tk),
   PP=inr(round(420*B.USD)+round(25*B.USD)+round(11*B.USD))).items():
    t=t.replace("{{"+k+"}}",v)
open('RoboRacer_Funding_Proposal_Knowledge_Base_2026-12-14.md','w').write(t)
