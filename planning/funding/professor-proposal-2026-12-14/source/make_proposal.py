import html, budget as B
def inr(n):
    n=int(round(n)); s=str(n)
    if len(s)<=3: return s
    head,tail=s[:-3],s[-3:]
    parts=[]
    while len(head)>2: parts.insert(0,head[-2:]); head=head[:-2]
    if head: parts.insert(0,head)
    return ",".join(parts)+","+tail
e=html.escape
def rows(rs,show_status=False):
    out=[]
    for r in rs:
        rid,item,status,q,u,vendor,link,note=r
        amt=q*u
        out.append(f"<tr><td>{rid}</td><td>{e(item)}</td><td class=c>{q}</td><td class=r>{inr(u) if u else 'TBA'}</td><td class=r>{inr(amt) if u else 'TBA'}</td><td><a href=\"{link}\">{e(vendor)}</a></td></tr>")
    return "\n".join(out)
TH="<tr><th>No.</th><th>Item</th><th>Qty</th><th>Unit (Rs.)</th><th>Amount (Rs.)</th><th>Vendor (linked)</th></tr>"
tv,tc,tk,tm,tf=[B.tot(x) for x in (B.VEHICLE,B.CONSUMABLES,B.CONDITIONAL,B.MECH,B.FEES)]
base=tv+tc+tm+tf
links=[]
for grp in (B.VEHICLE,B.CONSUMABLES,B.CONDITIONAL,B.MECH,B.FEES):
    for r in grp: links.append((r[0],r[5],r[6]))
linkhtml="".join(f"<div>{i}. {e(v)}: {e(u)}</div>" for i,v,u in links)
if __name__=="__main__":
    doc=open("proposal_template.html").read()
    for k,v in dict(VEH=rows(B.VEHICLE),CON=rows(B.CONSUMABLES),CND=rows(B.CONDITIONAL),MEC=rows(B.MECH),FEE=rows(B.FEES),TH=TH,
        TV=inr(tv),TC=inr(tc),TK=inr(tk),TM=inr(tm),TF=inr(tf),BASE=inr(base),B125=inr(base*1.25),B15=inr(base*1.5),B2=inr(base*2),
        BASEK=inr(base+tk),LINKS=linkhtml,N=str(B.N),FEEPP=inr(round(420*B.USD)+round(25*B.USD)+round(11*B.USD)),
        BASEL=f"{base/1e5:.2f}",B15L=f"{base*1.5/1e5:.2f}",B2L=f"{base*2/1e5:.2f}").items():
        doc=doc.replace("{{"+k+"}}",v)
    open("AU_RoboRacer_ICRA2027_Funding_Proposal.html","w").write(doc)
    print(base, base*1.5, base*2, base+tk)
