from data import *
from openpyxl import Workbook
from openpyxl.styles import Font, PatternFill, Alignment, Border, Side
from openpyxl.worksheet.page import PageMargins
OUT='/mnt/project-files/traxxas-order-wheelspin-2026-12-14/final/RoboRacer_Final_Purchase_List_2026-12-15.xlsx'
thin=Side(style="thin",color="808080"); box=Border(top=thin,bottom=thin,left=thin,right=thin)
NAVY="1F3864"; grey=PatternFill("solid",fgColor="F2F2F2"); green=PatternFill("solid",fgColor="E2EFDA"); amber=PatternFill("solid",fgColor="FFF2CC"); red=PatternFill("solid",fgColor="FCE4D6")
F9=Font(size=9); B9=Font(size=9,bold=True); LINK=Font(size=8,color="0563C1",underline="single")
wb=Workbook()
def setup(ws,widths,H,last,cols):
    for i,w in enumerate(widths): ws.column_dimensions[chr(65+i)].width=w
    ws.print_title_rows=f"{H}:{H}"; ws.page_setup.orientation="landscape"; ws.page_setup.paperSize=ws.PAPERSIZE_A4
    ws.page_setup.fitToWidth=1; ws.page_setup.fitToHeight=0; ws.sheet_properties.pageSetUpPr.fitToPage=True
    ws.page_margins=PageMargins(left=0.4,right=0.4,top=0.5,bottom=0.5); ws.print_area=f"A1:{chr(64+cols)}{last}"
    ws.oddFooter.center.text="&A - page &P of &N"; ws.freeze_panes=f"A{H+1}"
def title(ws,t,sub):
    ws["A1"]=t; ws["A1"].font=Font(bold=True,size=14)
    for i,s in enumerate(sub): c=ws.cell(row=2+i,column=1,value=s); c.font=Font(size=9,italic=True)
def hdr(ws,r,cols):
    for i,c in enumerate(cols,1):
        x=ws.cell(row=r,column=i,value=c); x.font=Font(bold=True,color="FFFFFF",size=9); x.fill=PatternFill("solid",fgColor=NAVY)
        x.alignment=Alignment(wrap_text=True,vertical="center",horizontal="center"); x.border=box
    ws.row_dimensions[r].height=30
def cell(ws,r,c,v,fmt=None,center=False,wrap=False,fill=None,font=F9):
    x=ws.cell(row=r,column=c,value=v); x.border=box; x.font=font
    x.alignment=Alignment(vertical="center",wrap_text=wrap,horizontal="center" if center else None)
    if fmt: x.number_format=fmt
    if fill: x.fill=fill
    return x
GBPF='"£"#,##0.00'; INR='"Rs "#,##0'
# ---------- Summary placeholder (filled at end)
S=wb.active; S.title="Summary"
# ---------- UK
U=wb.create_sheet("UK - Wheelspin")
title(U,"1. Import from Wheelspin Models UK (authorised Traxxas dealer)",[
 "Cart (live, 15 Dec 2026): https://wheelspinmodels.co.uk/basket/eJgDXF1aHg/  - 47 lines, 63 items, deliver to India, FedEx collection on Ahmedabad University account.",
 "Prices as listed 15 Dec 2026 incl UK VAT; export price = VAT removed (/1.2). GBP 1 = Rs 120.73. No customs or freight included (plain shop price rule).",
 "Every link opened 15 Dec 2026 (HTTP 200). Stock notes: Maglev 2 of 4 pairs due Fri 18 Dec; TRX5034 shock oil due 15 Dec; 6788, 6838, 6839 ship next day."])
cols=["#","Group","Part no.","Item","Qty","£ each incl VAT","£ line incl VAT","£ line ex VAT","Rs line (ex VAT)","Why we need it","Link"]
H=6; hdr(U,H,cols); r=H+1; f=r
for n,x in enumerate(UK,1):
    fl=grey if n%2==0 else None
    vals=[n,x['g'],x['code'],x['item'],x['q'],x['p'],f"=E{r}*F{r}",f"=ROUND(G{r}/1.2,2)",f"=ROUND(H{r}*{GBP},0)",x['why'],x['link']]
    for i,v in enumerate(vals,1):
        c=cell(U,r,i,v,fmt=GBPF if i in(6,7,8) else (INR if i==9 else None),center=i in(1,5),wrap=i in(4,10),fill=fl)
    c=U.cell(row=r,column=11); c.hyperlink=x['link']; c.font=LINK
    r+=1
l=r-1
cell(U,r,4,f"TOTAL UK ({len(UK)} lines)",font=B9); cell(U,r,5,f"=SUM(E{f}:E{l})",center=True,font=B9)
for col,fmt in ((7,GBPF),(8,GBPF),(9,INR)): cell(U,r,col,f"=SUM({chr(64+col)}{f}:{chr(64+col)}{l})",fmt=fmt,font=B9,fill=green)
UKT=f"'UK - Wheelspin'!I{r}"; UKG=f"'UK - Wheelspin'!G{r}"; UKH=f"'UK - Wheelspin'!H{r}"
setup(U,[4,13,15,44,5,10,10,10,11,26,52],H,r,11)
# ---------- Flipsky
Fs=wb.create_sheet("Import - VESC")
title(Fs,"2. Import from Flipsky (VESC motor controller - not sold by Wheelspin)",[
 "Wheelspin has no VESC (searched 15 Dec 2026). Flipsky official store, price checked 15 Dec 2026. USD 1 = Rs 92.10. No customs/freight included.",
 "Why this model: runs on our 3S packs (8-60 V input). The cheaper Mini FSESC 6.7/6.8 need 4S minimum (14 V), so they would NOT work."])
cols=["#","Group","Model","Item","Qty","US$ each","US$ line","Rs line","Why we need it","Link"]
H=5; hdr(Fs,H,cols); r=H+1; f=r
for n,x in enumerate(FL,1):
    vals=[n,x['g'],x['code'],x['item'],x['q'],x['usd'],f"=E{r}*F{r}",f"=ROUND(G{r}*{USD},0)",x['why'],x['link']]
    for i,v in enumerate(vals,1): cell(Fs,r,i,v,fmt='"$"#,##0.00' if i in(6,7) else (INR if i==8 else None),center=i in(1,5),wrap=i in(4,9))
    c=Fs.cell(row=r,column=10); c.hyperlink=x['link']; c.font=LINK; r+=1
cell(Fs,r,4,"TOTAL VESC import",font=B9); cell(Fs,r,8,f"=SUM(H{f}:H{r-1})",fmt=INR,font=B9,fill=green)
FLT=f"'Import - VESC'!H{r}"
setup(Fs,[4,14,15,48,5,9,9,10,30,60],H,r,10)
# ---------- India
I=wb.create_sheet("India")
title(I,"3. Buy in India (electronics, batteries, screws, tools, consumables)",[
 "Robu.in, Flipkart, IndiaMART. Prices incl GST as listed 15 Dec 2026, shipping extra. Every link opened 15 Dec 2026: all online lines IN STOCK.",
 "LiPo batteries are bought in India because Wheelspin does not export LiPos."])
cols=["#","Group","Item","Qty","Rs each","Rs line","Seller","Why we need it","Link"]
H=5; hdr(I,H,cols); r=H+1; f=r; n=0
for x in IN:
    n+=1; fl=grey if n%2==0 else None
    vals=[n,x['g'],x['item'],x['q'],x['p'],f"=D{r}*E{r}",x['seller'],x['why'],x['link'] or "Made in-house / local shop"]
    for i,v in enumerate(vals,1): cell(I,r,i,v,fmt=INR if i in(5,6) else None,center=i in(1,4),wrap=i in(3,8),fill=fl)
    if x['link']: c=I.cell(row=r,column=9); c.hyperlink=x['link']; c.font=LINK
    r+=1
cell(I,r,3,f"TOTAL INDIA ({n} lines)",font=B9); cell(I,r,6,f"=SUM(F{f}:F{r-1})",fmt=INR,font=B9,fill=green)
INT=f"India!F{r}"
setup(I,[4,15,44,5,9,10,12,28,62],H,r,9)
# ---------- Owned
O=wb.create_sheet("Owned by team")
title(O,"4. Already owned by the team (Rs 0 - not purchased)",["Listed so the college can see the complete car. Corrected 15 Dec 2026: cameras are 2 x D435i (not D435)."])
H=4; hdr(O,H,["#","Area","Item","Qty","Role on the car"]); r=H+1
for n,(a,it,q,role) in enumerate(OWN,1):
    for i,v in enumerate([n,a,it,q,role],1): cell(O,r,i,v,center=i in(1,4),wrap=i in(3,5))
    r+=1
setup(O,[4,12,46,5,50],H,r,5)
# ---------- Tyre plan
T=wb.create_sheet("Tyre plan")
title(T,"5. Tyre plan: 6 full sets of 4 (24 tyres), three grip levels",[
 "Slash 4x4 uses the same 12 mm hex wheel at all four corners, so every pair fits any corner. A set = 2 pairs of the SAME tread (never mix front/rear on a 4x4 unless testing).",
 "Grip is measured by us, not assumed: tilt test - put the car on a board of track surface, raise slowly, angle where it slides = a; friction mu = tan(a). Record for each set."])
H=5; hdr(T,H,["Set","Tyre","Pairs","Tyres","Grip level","Use","Goes to Korea?"]); r=H+1
TP=[("A","Stock BFGoodrich (on the car)","2","4","Medium","Bench, lab break-in, first autonomy runs","No - stays in lab"),
    ("B","Traxxas 5878 BFGoodrich (spare set)","2","4","Medium","Wheel spares after crashes; backup race set","Yes"),
    ("C","Louise Maglev - set 1","2","4","Medium (all-round)","Practice + tuning (lab, then Korea practice days 25-26 May)","Yes"),
    ("D","Louise Maglev - set 2","2","4","Medium (all-round)","RACE SET: new, sealed, scrub-in 2 laps only before qualifying","Yes"),
    ("E","Louise Groove","2","4","Low on loose dirt / long contact on hard floor","Low-grip testing: tune traction control and grip fraction","No - lab"),
    ("F","Louise Uphill","2","4","High (tall blocks)","Ramps and loose surface; race alternative if track is loose","Yes")]
for row in TP:
    for i,v in enumerate(row,1): cell(T,r,i,v,center=i in(1,3,4),wrap=True,fill=amber if row[0]=="D" else None)
    r+=1
cell(T,r,2,"TOTAL",font=B9); cell(T,r,3,12,center=True,font=B9); cell(T,r,4,24,center=True,font=B9)
r+=2
for t in ["Practice sets: A, C, E (+ F for ramps).  Race box: B, C, D, F (16 tyres).",
          "Change from the earlier list: single pairs of Socket, Rock Block and Stinger were removed (one pair cannot make a 4-wheel set); Maglev, Groove and Uphill raised to full sets. Cart updated 15 Dec 2026."]:
    T.cell(row=r,column=1,value=t).font=F9; r+=1
setup(T,[5,34,6,6,26,52,18],H,r,7)
# ---------- Race-day box
R=wb.create_sheet("Race-day box")
title(R,"6. Race-day box (packed for Korea, 25-28 May 2027)",["Everything here is already in the lists above; this is the packing checklist."])
H=4; hdr(R,H,["#","Item","Qty","From list","Packed?"]); r=H+1
RB=[("Drive LiPos 3S 5200 (rotate: 1 in car, 1 cooling, 2 charging)","4","India"),("Compute LiPos 3S 2500","2","India"),("SkyRC T100 chargers (1 + 1 backup)","2","India"),
    ("LiPo bags, cell checkers, travel adapters","3 / 2 / 2","India"),("Spare VESC (FSESC 6.7 PRO) + stock VXL-3s ESC as 2nd fallback","1 + 1","VESC / car"),
    ("Spare Velineon 3500 motor","1","UK"),("Spare 2075X servo + servo gear set","1 + 1","UK"),("Spare front diff, front CV shafts, centre shaft","1 each","UK"),
    ("Crash kit: arms x8, C-hubs, steering blocks, carriers, camber links, towers, bulkheads, rod ends","1 kit","UK"),
    ("Tyre sets B, C, D, F","16 tyres","UK"),("Spare hall switches, voltage sensor, jumper wires, USB Mini-B cable","2 / 1 / 20 / 1","India"),
    ("microSD with flashed Jetson image (spare)","1","India"),("Tools: 10-in-1 kit, 7 mm nut drivers, multimeter, soldering kit, heat shrink, tape, cable ties, CA glue, threadlocker","1 set","India / UK"),
    ("FS-i6X transmitter (kill switch) + spare AA cells","1","India"),("EVA foam offcut for bumper repair","1","India")]
for n,(it,q,src) in enumerate(RB,1):
    for i,v in enumerate([n,it,q,src,"[ ]"],1): cell(R,r,i,v,center=i in(1,3,4,5),wrap=i==2)
    r+=1
setup(R,[4,70,14,12,9],H,r,5)
# ---------- Checks
C=wb.create_sheet("Checks")
title(C,"7. Rule, physics, power and data checks (RoboRacer General Rules v3.2026-draft, posted 8 Dec 2026; no newer version as of 15 Dec 2026)",
 ["PASS = checked against the rule text or a datasheet.  VERIFY = must be measured on the real car (dates in the plan)."])
H=4; hdr(C,H,["#","Area","Requirement","Our car","Result"]); r=H+1
CK=[("Rules","Width 296 mm +/-10% (266-326)","Slash Ultimate 296 mm","PASS"),
("Rules","Length 568 mm +/-10% (511-625)","568 mm + 50 mm EVA foam bumper ahead of stock bumper = ~618 mm; only 7 mm margin","VERIFY (measure with foam)"),
("Rules","Height <= 400 mm at all times","Camera mast design ~310 mm","PASS (measure)"),
("Rules","Weight <= 5 kg fully equipped","Estimate ~4.6-4.9 kg (car ~2.9 + drive pack 0.42 + compute pack 0.19 + Jetson 0.25 + 2x D435i 0.15 + VESC 0.15 + deck/mast/mounts 0.35 + foam 0.08 + wiring 0.2). Tight: small compute pack chosen for this; body shell can be left off (-0.2 kg)","VERIFY (weigh at V0)"),
("Rules","Soft front bumper >= 5 cm, must not fall off","50 mm EVA sheet, bolted with plate","PASS"),
("Rules","Single motor, torque <= 0.237 N.m (100 A @ 3500 rpm/V) +10%","Velineon 3500 (the rule's reference motor); VESC motor-current limit set to 90 A -> below the limit","PASS (set in VESC Tool)"),
("Rules","Drive battery up to 4S LiPo; other batteries unlimited","3S drive packs; separate 3S compute pack","PASS"),
("Rules","Remote kill switch","FS-i6X switch -> STM32 -> VESC zero current; RC relay as 3rd layer","PASS"),
("Rules","All computation onboard; no GPS","Jetson Nano onboard; no GPS","PASS"),
("Rules","Lights","Not required by the rules. We add a Rs 99 status LED (green = autonomous, red = stopped) so the operator and referees see the car state; optional","PASS (not required)"),
("Rules","Signature box 12 x 12 cm","Printed/local box in list","PASS"),
("Power","Motor isolated from computer","Two batteries: drive pack -> VESC -> motor; compute pack -> Bosch power board -> Jetson / STM32 / sensors. Grounds joined at ONE point (STM32-VESC signal ground). Motor current spikes cannot brown out the Jetson","PASS (design)"),
("Power","Servo supply","Servo on its own UBEC from the drive pack (5.25 V, 7 A), not on the compute rail","PASS"),
("Power","Bosch power board input voltage","Board input range not confirmed: must accept the 3S compute pack (11.1-12.6 V)","VERIFY with board datasheet"),
("Power","VESC on 3S","FSESC 6.7 PRO input 8-60 V. 3S = 11.1-12.6 V. OK","PASS"),
("Power","Motor connector","Velineon uses bullet connectors; 3.5 mm female bullets listed","VERIFY size on car"),
("Data","Cameras","2x D435i plug straight into Jetson USB 3 (not STM32). ~0.35 Gbit/s each at 848x480 @ 30 fps depth + colour; 2 cameras ~0.7 of 5 Gbit/s","PASS"),
("Data","IMU","D435i built-in IMUs go to Jetson with the images (time-synced). BNO085 kept as spare, so STM32 is not loaded with IMU traffic","PASS"),
("Data","Motor telemetry","VESC -> Jetson USB directly (speed, current, voltage). Not through STM32","PASS"),
("Data","STM32 load","STM32 only: 2 hall timers (hardware capture, ~0% CPU), 1 voltage ADC, URM37 at 10 Hz, RC receiver, servo PWM, status LED, 100 ms watchdog. Sends one ~32-byte packet at 100 Hz = 3.2 kB/s = ~3% of a 921600-baud link","PASS (no jam)"),
("Data","Jetson USB ports","Nano has 4 USB 3 ports: D435i, D435i, VESC, STM32 = all 4 used. Anything else (keyboard) needs Wi-Fi/SSH or a hub","PASS (full)"),
("Data","Compute headroom","Two D435i + VIO on a Jetson Nano is the real bottleneck, not the STM32. Upgrade path: Orin Nano Super (not in this list)","RISK - noted"),
("Sensors","Sensor count","2x D435i (+2 IMUs), 2 hall switches, 1 voltage sensor, 1 URM37 = 6 sensing devices. Minimum to race: 1 D435i + S1","PASS"),
("Tyres","Wheel fit","All tyres are 12 mm hex Slash 4x4 SC wheels","PASS"),
("Tools","Wheel nut tool","Slash 4x4 wheel nuts are M4 (7 mm). The 17 mm wrench in the earlier list did not fit: removed, 7 mm nut drivers added","FIXED"),
("Travel","LiPo on the flight","Each 3S 5200 pack = 57.7 Wh (< 100 Wh, no airline approval needed); carry-on only, terminals taped, in LiPo bags. Check airline's spare-battery count","VERIFY with airline"),
("Budget","Cap Rs 1.5 lakh +/- 0.5 lakh","See Summary: net spend vs cap and the 35% miscellaneous reserve","See Summary")]
for n,(a,req,ours,res) in enumerate(CK,1):
    fl=green if res.startswith(("PASS","FIXED")) else (amber if res.startswith("VERIFY") or res.startswith("See") else red)
    for i,v in enumerate([n,a,req,ours,res],1): cell(C,r,i,v,center=i in(1,),wrap=True,fill=fl if i==5 else None)
    r+=1
setup(C,[4,9,34,80,20],H,r,5)
# ---------- Summary
title(S,"RoboRacer ICRA 2027 - Ahmedabad University - Final purchase list",[
 "Prepared 15 Dec 2026. Plain shop prices: no customs duty and no freight (Ahmedabad University handles import via FedEx). GBP 1 = Rs 120.73, USD 1 = Rs 92.10.",
 "Base car: Traxxas Slash 4x4 VXL Ultimate (68277-4) from Wheelspin Models UK, authorised Traxxas dealer."])
H=5; hdr(S,H,["#","Part of the budget","Where","Amount (Rs)","Note"]); r=H+1
rows=[("Car + Traxxas spares + tyres + race-day backups","Wheelspin UK",f"={UKT}","47 lines / 63 items, ex UK VAT"),
      ("VESC motor controller (1 + 1 spare)","Flipsky",f"={FLT}","Not sold by Wheelspin"),
      ("Electronics, batteries, chargers, hardware, tools","India",f"={INT}","53 lines, all in stock 15 Dec")]
for n,(a,b,v,note) in enumerate(rows,1):
    for i,x in enumerate([n,a,b,v,note],1): cell(S,r,i,x,fmt=INR if i==4 else None,center=i==1,wrap=i in(2,5))
    r+=1
cell(S,r,2,"NET EXPENSE",font=B9); cell(S,r,4,f"=SUM(D{H+1}:D{r-1})",fmt=INR,font=B9,fill=green); net=r; r+=1
cell(S,r,2,"Miscellaneous reserve for last-minute orders (35% of net)",wrap=True); cell(S,r,3,"Reserve"); cell(S,r,4,f"=ROUND(D{net}*0.35,0)",fmt=INR); misc=r; r+=1
cell(S,r,2,"TOTAL REQUESTED (net + 35%)",font=Font(size=11,bold=True)); cell(S,r,4,f"=D{net}+D{misc}",fmt=INR,font=Font(size=11,bold=True),fill=green); tot=r; r+=2
cell(S,r,2,"Budget cap agreed: Rs 1.5 lakh +/- 0.5 lakh (max Rs 2,00,000)",wrap=True); cell(S,r,4,200000,fmt=INR); cap=r; r+=1
cell(S,r,2,"Net expense vs Rs 2,00,000 cap"); cell(S,r,4,f"=D{net}-D{cap}",fmt='"Rs "#,##0;"Rs -"#,##0',fill=red); cell(S,r,5,"Positive = over the cap",wrap=True); r+=1
cell(S,r,2,"Total requested vs Rs 2,00,000 cap"); cell(S,r,4,f"=D{tot}-D{cap}",fmt='"Rs "#,##0;"Rs -"#,##0',fill=red); r+=2
S.cell(row=r,column=2,value="Option to bring the NET expense under Rs 2,00,000 (remove 3 race-day backups):").font=B9; r+=1
for t,v in [("Spare Velineon motor (UK)",10700),("Spare VESC (Flipsky)",8657),("2nd SkyRC charger (India)",4959)]:
    cell(S,r,2,t); cell(S,r,4,v,fmt=INR); r+=1
cell(S,r,2,"Net after removing these",font=B9); cell(S,r,4,f"=D{net}-SUM(D{r-3}:D{r-1})",fmt=INR,font=B9); r+=2
for t in ["Sheets: UK - Wheelspin | Import - VESC | India | Owned by team (Rs 0) | Tyre plan | Race-day box | Checks.",
          "Team-owned and not bought: Jetson Nano, 2x Intel RealSense D435i, URM37 ultrasonic, BNO085 IMU, STM32 Nucleo-F401RE, Bosch power board.",
          "Every hyperlink in this file was opened on 15 Dec 2026. Prices can change before ordering."]:
    S.cell(row=r,column=1,value=t).font=F9; r+=1
setup(S,[4,52,14,16,40],H,r,5); S.freeze_panes=None
import os; os.makedirs(os.path.dirname(OUT),exist_ok=True); wb.save(OUT); print(OUT)
