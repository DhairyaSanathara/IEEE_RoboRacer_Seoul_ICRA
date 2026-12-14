"""Spares workbook grouped by how often parts fail. Reuses order-sheet (Wheelspin, 14 Dec) and Cinerigs/Robu data.
Run: python3 make_spares.py out.xlsx"""
import sys, importlib.util
from openpyxl import Workbook
from openpyxl.styles import Font, PatternFill, Alignment, Border, Side
from openpyxl.utils import get_column_letter as L
def load(p,n):
    s=importlib.util.spec_from_file_location(n,p); m=importlib.util.module_from_spec(s); s.loader.exec_module(m); return m
base="/mnt/project-files/traxxas-order-wheelspin-2026-12-14/"
O=load(base+"make_order_sheet.py","o"); D=load(base+"source_1.5lakh/data.py","d")
GBP,DUTY,FRT=120.73,2.006,1.10
WS="https://wheelspinmodels.co.uk/i/"
ws={r[1]:r for r in O.SPARES}          # Wheelspin order sheet lines
ci={r[1]:r for r in D.C}               # Cinerigs India lines
trim={r[1]:r[4] for r in D.W}          # lines in trimmed cart snapshot bjW6zln3lX
def wsl(gbp): return round(gbp/1.2*GBP*DUTY*FRT)
CAR=146707; CAP=150000
def T(pn,why=None,qty=None,name=None,prefer="auto"):
    """Traxxas line: pick Cinerigs if stocked in India (duty paid), else Wheelspin import."""
    w=ws.get(pn); c=ci.get(pn)
    if not (w or c): raise SystemExit(pn)
    nm=name or (w[2] if w else c[2]); q=qty or (w[4] if w else c[5]); wy=why or (w[3] if w else c[7])
    wl=wsl(w[5]) if w else None
    if c and prefer!="ws":
        return dict(name=nm,pn=pn,qty=q,unit=c[4],why=wy,vendor="Cinerigs, Mumbai (authorised dealer, duty paid)",link=c[6],
            basis="Verified price (Cinerigs store, 14 Dec)",stock="Small shelf stock: confirm",alt=(f"Wheelspin UK ~Rs {wl:,} landed" if wl else ""),trim=trim.get(pn,""))
    return dict(name=nm,pn=pn,qty=q,unit=wl,why=wy,vendor="Wheelspin Models, UK (authorised dealer, import)",link=WS+w[7],
        basis=f"Landed calc: GBP {w[5]:.2f} incl VAT, VAT off, x2.006 duty, +10% freight",stock=w[6],alt=(f"Cinerigs Rs {c[4]:,}" if c else ""),trim=trim.get(pn,""))
def G(name,qty,unit,why,vendor,link,basis="Estimate",pn="Generic"):
    return dict(name=name,pn=pn,qty=qty,unit=unit,why=why,vendor=vendor,link=link,basis=basis,stock="Check",alt="",trim="")
RB="https://robu.in/?post_type=product&s="
GROUPS=[
("G1 Breaks almost every session","Crash parts that snap or bend in normal wall hits and roll-overs. Keep these in the pit box at every test.",[
 dict(name="Heavy-duty suspension arms, L+R pair (front or rear), black",pn="TRX3655",qty=4,unit=1495,why="No.1 crash part: A-arms. 4 pairs = 8 arms = 2 full sets",vendor="Cinerigs, Mumbai (authorised dealer, duty paid)",link=ci["TRX3655 (BK)"][6],basis="Verified price (Cinerigs store, 14 Dec)",stock="Small shelf stock: confirm",alt="Wheelspin TRX3655X ~Rs %s landed"%format(wsl(11.64),","),trim=""), T("TRX6732"), T("TRX6834"),
 T("TRX3643"),T("TRX3644"),T("TRX5525"),T("TRX6742X"),T("TRX6895"),T("TRX6897"),T("TRX7438"),
 T("TRX6832"),T("TRX6837"),T("TRX1952"),T("TRX6854X"),T("TRX6853X"),T("TRX2754"),T("TRX9059X"),
 T("TRX1654X"),T("TRX1654R"),T("TRX1747"),T("TRX1834"),T("TRX3934"),T("TRX6966"),T("TRX6967"),
 G("Front bumper foam, EVA 50 mm sheet (cut 2-3 spare bumpers)",1,1298,"Rule: soft front bumper at least 5 cm. Foam tears in hits.","IndiaMART (Kampun Polymers)","https://www.indiamart.com/proddetail/50-mm-eva-foam-sheet-22793119233.html","Verified price (13 Dec)","EVA-50"),
]),
("G2 Wears out over weeks","Parts that wear with running time rather than crashes. Replace on a schedule.",[
 T("TRX5878-BLK",name="Tyre set 1: BFGoodrich on SCT wheels, glued, 12 mm hex (pair)"),
 G("Tyre set 2: S1 ultra-soft racing compound, glued (pair)",2,wsl(29.40),"Grip test on smooth lab floor","Wheelspin Models, UK (import)",WS+"traxxas-tires-wheels-assembled-glued-s1-260633","Landed calc: GBP 29.40 incl VAT","TRX5863R"),
 G("Tyre set 3: SCT off-road racing tyres, glued (pair)",2,wsl(29.40),"Grip test on 3D off-road track surfaces","Wheelspin Models, UK (import)",WS+"traxxas-tyres-wheels-assembled-glued-sct-361315","Landed calc: GBP 29.40 incl VAT","TRX6964"),
 T("TRX3956R",name="Spur gear 54T 32P (centre diff)",prefer="auto"), T("TRX3956X"),
 T("TRX3945X"),T("TRX3944X"),T("TRX3946X"),
 T("TRX6783"),
 T("TRX7463"),T("TRX7464T"),T("TRX7465T"),T("TRX7468"),T("TRX5469"),T("TRX5032"),T("TRX5034"),
 T("TRX6851R"),T("TRX6852R"),T("TRX6757"),T("TRX6758"),T("TRX6828X"),T("TRX6855"),
 T("TRX6845X"),
 dict(name="Differential oil kit 10K/30K/50K",pn="TRX5136X",qty=1,unit=2900,why="Diff tuning and rebuilds",vendor="Cinerigs, Mumbai (authorised dealer, duty paid)",link=ci["TRX5136X"][6],basis="Verified price (Cinerigs store, 14 Dec)",stock="Small shelf stock: confirm",alt="",trim=""),
 dict(name="Differential oil 100K (centre diff)",pn="TRX5130",qty=1,unit=1060,why="Centre diff refill",vendor="Cinerigs, Mumbai (authorised dealer, duty paid)",link=ci["TRX5130"][6],basis="Verified price (Cinerigs store, 14 Dec)",stock="Small shelf stock: confirm",alt="",trim=""),
]),
("G3 Occasional but race-stopping","Fail rarely, but the car cannot run without them. One spare each.",[
 T("TRX2075X"),T("TRX2072X"),
 T("TRX6882X"),T("TRX6879"),T("TRX5379X"),T("TRX5381"),T("TRX6788"),T("TRX6789"),T("TRX6780"),
 T("TRX6786"),T("TRX5116"),T("TRX5119"),
 T("TRX7421",name="Low-CG chassis conversion kit (spare chassis tub)"),T("TRX6730X"),T("TRX7430X"),T("TRX7429"),T("TRX6839"),T("TRX6838"),
 T("TRX3351R"),T("TRX3355R"),T("TRX3352R"),T("TRX6787"),
]),
("G4 Our electronics and printed parts","Parts we add for autonomy. Printed parts are cheap to remake; keep spares ready.",[
 G("Camera mast, 3D printed spare",4,300,"Mast takes the hit in roll-overs; 3-4 spares","Lab 3D printer (PETG/PA-CF filament)","","Estimate (filament + print time)","PRINT-MAST"),
 G("Sensor / IMU / encoder mounts, 3D printed spares",4,150,"Break with the mast; 3-4 spares each","Lab 3D printer","","Estimate","PRINT-MNT"),
 G("Jetson foam isolation pad (anti-vibration)",2,300,"Protects the computer from jump landings","Amazon.in / local foam",RB+"anti+vibration+foam","Estimate","FOAM"),
 G("Spare microSD 64 GB, cloned with the working image",1,800,"Swap in 2 minutes if the card corrupts at the track","Amazon.in",RB+"microsd+64gb","Estimate","SD-64"),
 G("XT90-S anti-spark loop key (pair)",1,749,"Main power switch, wears with plugging","Probots","https://probots.co.in/amass-xt90-s-anti-spark-female-xt90h-male-connector-pair-10awg-15cm.html","Verified price (14 Dec)","XT90-S"),
 G("Connectors and wire: XT60/XT90, JST, 12 AWG silicone, signal leads, fuses",1,3750,"Crash-damaged leads and spare fuses","Robu.in",RB+"xt60","Estimate","WIRING"),
 G("Spare DC-DC converter for Jetson supply (DFRobot DFR0946)",1,2000,"Power board part that can fail; no compute without it","DFRobot","https://www.dfrobot.com/product-2539.html","Verified price (14 Dec, US$8.90 + ship)","DFR0946"),
 G("Spare drive LiPo 3S 5200 mAh hard case",1,4839,"Packs puff with crashes and age; <= 4S rule","Robu.in","https://robu.in/product/orange-5200mah-3s-45c-11-1-v-hard-case-lithium-polymer-battery-pack-li-po/","Verified price (13 Dec)","LIPO-3S"),
 G("LiPo guard bag 230 x 300 mm",1,331,"Safe charging/storage of spare pack","Robu.in","https://robu.in/product/230mmx300mm-lipo-battery-guard-bag","Verified price (14 Dec)","LIPO-BAG"),
 G("Spare RC receiver FlySky FS-iA6B",1,1599,"Manual override / kill channel","Robu.in","https://robu.in/product/fly-sky-fs-ia6b-rf-2-4ghz-6ch-ppm-output-ibus-port-receiver/","Verified price (14 Dec)","FS-iA6B"),
 G("Spare IMU BNO085",1,2039,"IMU can be damaged in hard landings","Robocraze","https://robocraze.com/products/bno085-9-dof-orientation-imu-sensor-fusion-nano-breakout-board","Verified price (14 Dec)","BNO085"),
 G("Camera FPC cables, spare set",2,300,"Ribbon cables crack at the mast","Arducam / Robu.in",RB+"camera+fpc+cable","Estimate","FPC"),
 G("Threadlocker (blue) + CA tyre glue",1,600,"Screws back out; tyres unglue","Robu.in",RB+"thread+locker","Estimate","GLUE"),
 G("Cable ties, heat shrink, double-sided foam tape",1,500,"Re-wiring after crashes","Robu.in",RB+"cable+tie","Estimate","TIES"),
 G("M3/M4 bolt, nylock and standoff assortment (for our own mounts)",1,2300,"Our own mounts are not in the Traxxas hardware kit","Robu.in",RB+"allen+bolt+kit","Estimate","M3-M4"),
]),
]
H=["#","Part name","Traxxas / part no.","Qty","Unit price INR (landed)","Total INR","Why we need it","Vendor","Buy link","Price basis","Stock (14 Dec)","Other vendor price","In trimmed cart snapshot? (qty)","Cumulative incl. car (Rs 1,46,707)","Within Rs 1.5 lakh cap?"]
W=[5,46,16,6,13,12,44,30,40,30,20,22,14,16,14]
hf=PatternFill("solid",fgColor="D9D9D9"); thin=Side(style="thin",color="BFBFBF")
wb=Workbook(); first=True; prev=None; info=[]
for gname,gdesc,rows in GROUPS:
    sh=wb.active if first else wb.create_sheet(); first=False
    sh.title=gname[:31].replace("/","-")
    sh["A1"]=gname; sh["A1"].font=Font(bold=True,size=13); sh["A2"]=gdesc
    for i,h in enumerate(H,1):
        c=sh.cell(4,i,h); c.font=Font(bold=True); c.fill=hf; c.alignment=Alignment(wrap_text=True,vertical="top"); sh.column_dimensions[L(i)].width=W[i-1]
    r0=5
    for k,d in enumerate(rows):
        r=r0+k
        vals=[k+1,d["name"],d["pn"],d["qty"],d["unit"],f"=D{r}*E{r}",d["why"],d["vendor"],d["link"],d["basis"],d["stock"],d["alt"],
              (f"Yes ({d['trim']})" if d["trim"] else "No")]
        for i,v in enumerate(vals,1):
            c=sh.cell(r,i,v); c.alignment=Alignment(wrap_text=True,vertical="top"); c.border=Border(bottom=thin)
        if d["link"]: sh.cell(r,9).hyperlink=d["link"]; sh.cell(r,9).font=Font(color="0563C1",underline="single")
        start=("Totals!$B$4" if prev is None else f"'{prev[0]}'!$N${prev[1]}")
        sh.cell(r,14,f"={start}+F{r}" if k==0 else f"=N{r-1}+F{r}")
        sh.cell(r,15,f'=IF(N{r}<=Totals!$B$3,"Yes","No - over cap")')
        for col in (5,6,14): sh.cell(r,col).number_format='#,##0'
        if "Estimate" in str(d["basis"]): sh.cell(r,10).font=Font(color="C00000")
    rl=r0+len(rows)-1; rt=rl+1
    sh.cell(rt,2,"Group total").font=Font(bold=True); sh.cell(rt,6,f"=SUM(F{r0}:F{rl})").font=Font(bold=True); sh.cell(rt,6).number_format='#,##0'
    sh.freeze_panes="C5"; sh.auto_filter.ref=f"A4:O{rl}"
    info.append((sh.title,rt,r0,rl,len(rows))); prev=(sh.title,rl)
t=wb.create_sheet("Totals")
t["A1"]="Totals by group"; t["A1"].font=Font(bold=True,size=13)
t["A3"]="Budget cap (Rs)"; t["B3"]=CAP
t["A4"]="Car, already committed (Ultimate landed + clearance)"; t["B4"]=CAR
t["A5"]="Left for spares under the cap"; t["B5"]="=B3-B4"
hdr=["Group","Lines","Group total INR","Of which verified / landed calc","Of which estimates","Cumulative incl. car","Within cap?"]
for i,h in enumerate(hdr,1):
    c=t.cell(7,i,h); c.font=Font(bold=True); c.fill=hf; c.alignment=Alignment(wrap_text=True)
for j,(name,rt,r0,rl,n) in enumerate(info):
    r=8+j; q=f"'{name}'"
    t.cell(r,1,name); t.cell(r,2,n); t.cell(r,3,f"={q}!F{rt}")
    t.cell(r,4,f'=SUMPRODUCT(({q}!F{r0}:F{rl})*ISNUMBER(SEARCH("Verified",{q}!J{r0}:J{rl})))+SUMPRODUCT(({q}!F{r0}:F{rl})*ISNUMBER(SEARCH("Landed calc",{q}!J{r0}:J{rl})))')
    t.cell(r,5,f'=SUMPRODUCT(({q}!F{r0}:F{rl})*ISNUMBER(SEARCH("Estimate",{q}!J{r0}:J{rl})))')
    t.cell(r,6,f"=$B$4+SUM($C$8:C{r})"); t.cell(r,7,f'=IF(F{r}<=$B$3,"Yes","No")')
rt=8+len(info)
t.cell(rt,1,"All spares").font=Font(bold=True)
for col in (2,3,4,5): t.cell(rt,col,f"=SUM({L(col)}8:{L(col)}{rt-1})").font=Font(bold=True)
t.cell(rt+1,1,"Car + all spares").font=Font(bold=True); t.cell(rt+1,3,f"=B4+C{rt}").font=Font(bold=True)
t.cell(rt+2,1,"Over the Rs 1.5 lakh cap by"); t.cell(rt+2,3,f"=MAX(0,C{rt+1}-B3)")
for r in range(3,rt+3):
    for col in range(2,7): t.cell(r,col).number_format='#,##0'
notes=["Notes",
"Prices: Cinerigs = duty-paid India price from their store (14 Dec). Wheelspin = GBP price incl UK VAT, VAT removed on export, x2.006 customs (70% BCD + 18% IGST), +10% freight share; GBP = Rs 120.73.",
"Estimate lines (red in 'Price basis') are not quotes. Check before ordering.",
"Where Cinerigs stocks a part we list Cinerigs (cheaper, no customs). Their shelf stock is small, so confirm before ordering.",
"Trimmed cart snapshot: https://wheelspinmodels.co.uk/basket/bjW6zln3lX/ (28 import-only lines). The live Wheelspin cart now holds only the Ultimate: https://wheelspinmodels.co.uk/basket/OtXNFJGl55/",
"The Ultimate has a centre differential, not a slipper clutch, so there are no slipper pads; the centre diff gear set (G2) takes their place.",
"Quantities follow the 6-month order sheet of 14 Dec. Reduce quantities in column D to fit the budget; all totals update."]
for i,n in enumerate(notes): t.cell(rt+4+i,1,n).font=Font(bold=(i==0))
t.column_dimensions["A"].width=48
for c in "BCDEFG": t.column_dimensions[c].width=17
wb.save(sys.argv[1]); print([(i[0],i[4]) for i in info])
