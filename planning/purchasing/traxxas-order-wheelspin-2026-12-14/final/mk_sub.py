from data5 import *
from openpyxl import Workbook
from openpyxl.styles import Font, PatternFill, Alignment, Border, Side
from openpyxl.worksheet.page import PageMargins
OUT='/mnt/project-files/traxxas-order-wheelspin-2026-12-14/final/Final_IEEE_ICRA_2027_RoboRacer_Purchase_List.xlsx'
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
 f"Cart (live, 15 Dec 2026): https://wheelspinmodels.co.uk/basket/FWlRMgpF98/  - {len(UK)} lines, {sum(r['q'] for r in UK)} items, deliver to India, FedEx collection on Ahmedabad University account.",
 "Prices as listed 15 Dec 2026 incl UK VAT; export price = VAT removed (/1.2). GBP 1 = Rs 120.73. No customs or freight included (plain shop price rule).",
 "Every link opened 15 Dec 2026 (HTTP 200). Stock notes: Maglev 2 of 4 pairs due Fri 18 Dec; TRX5034 shock oil due 15 Dec; 6838, 6839, 6753, 6754 ship next day; TRX5034 shock oil out of stock on 15 Dec."])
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
 "Why this model: runs on our 3S packs (8-60 V input; Mini 6.7/6.8 need 4S). This version has a built-in 300 A anti-spark power switch, 12 AWG motor wires and a USB cable included. Price = variant 'With Aluminum Case and Anti-spark switch'."])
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
 "Robu.in first; Flipkart only for 7 small items Robu does not stock; IndiaMART for foam. Prices incl GST as listed 15 Dec 2026, shipping extra. Every link opened 15 Dec 2026: all online lines IN STOCK.",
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
title(O,"4. Already owned by the team (Rs 0 - not purchased)",["Listed so the complete car is visible. Not part of the amount requested."])
H=4; hdr(O,H,["#","Area","Item","Qty","Role on the car"]); r=H+1
OWN2=OWN+[('Storage','256 GB microSD card',1,'Backup OS image')]
for n,(a,it,q,role) in enumerate(OWN2,1):
    for i,v in enumerate([n,a,it,q,role],1): cell(O,r,i,v,center=i in(1,4),wrap=i in(3,5))
    r+=1
setup(O,[4,12,46,5,50],H,r,5)
# ---------- Summary placeholder (filled at end)
S=wb.active; S.title="Summary"
# ---------- Summary
title(S,"FINAL - IEEE RoboRacer ICRA 2027 - Ahmedabad University - Purchase list",[
 "Prepared 15 Dec 2026. Plain shop prices: no customs duty and no freight (Ahmedabad University handles import via FedEx). GBP 1 = Rs 120.73, USD 1 = Rs 92.10.",
 "Base car: Traxxas Slash 4x4 VXL Ultimate (68277-4) from Wheelspin Models UK, authorised Traxxas dealer."])
H=5; hdr(S,H,["#","Part of the budget","Where","Amount (Rs)","Note"]); r=H+1
rows=[("Car, Traxxas spares, tyres, spare motor, tools","Wheelspin UK",f"={UKT}",f"{len(UK)} lines / {sum(r['q'] for r in UK)} items, price ex UK VAT"),
      ("VESC motor controller","Flipsky",f"={FLT}","Not sold by Wheelspin"),
      ("Electronics, batteries, charger, hardware, tools","India",f"={INT}",f"{len(IN)} lines, all in stock 15 Dec")]
for n,(a,b,v,note) in enumerate(rows,1):
    for i,x in enumerate([n,a,b,v,note],1): cell(S,r,i,x,fmt=INR if i==4 else None,center=i==1,wrap=i in(2,5))
    r+=1
cell(S,r,2,"NET EXPENSE (all items listed)",font=B9); cell(S,r,4,f"=SUM(D{H+1}:D{r-1})",fmt=INR,font=B9,fill=green); net=r; r+=1
cell(S,r,2,"Spare budget for last-minute orders and breakages",wrap=True); cell(S,r,3,"Reserve"); cell(S,r,4,35000,fmt=INR); misc=r; r+=1
cell(S,r,2,"TOTAL REQUESTED",font=Font(size=11,bold=True)); cell(S,r,4,f"=D{net}+D{misc}",fmt=INR,font=Font(size=11,bold=True),fill=green); tot=r; r+=2
cell(S,r,2,"Net expense limit",wrap=True); cell(S,r,4,200000,fmt=INR); cap=r; r+=1
cell(S,r,2,"Margin under the limit"); cell(S,r,4,f"=D{cap}-D{net}",fmt=INR,fill=green); r+=2
for t in ["Sheets: Summary | UK - Wheelspin | Import - VESC | India | Owned by team (Rs 0, not requested).",
          "Team-owned and not bought: Jetson Nano, 2x Intel RealSense D435i, URM37 ultrasonic, BNO085 IMU, STM32 Nucleo-F401RE, Bosch power board, 256 GB microSD.",
          "Every hyperlink in this file was opened on 15 Dec 2026. Prices can change before ordering.",
          "Planned first uses of the Rs 35,000 spare budget: 2nd charger (Rs 4,959), 3 more LiPo fire bags (Rs 993), spare radio receiver (~Rs 2,500), short camera USB cables (~Rs 2,400); the rest is kept for breakages.",
          "Drive batteries: buy ONE pack first and check the fit in the battery bay before buying the other three."]:
    S.cell(row=r,column=1,value=t).font=F9; r+=1
setup(S,[4,52,14,16,40],H,r,5); S.freeze_panes=None
import os; os.makedirs(os.path.dirname(OUT),exist_ok=True); wb.save(OUT); print(OUT)
