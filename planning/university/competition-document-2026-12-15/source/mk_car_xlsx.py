from openpyxl import Workbook
from openpyxl.styles import Font, PatternFill, Alignment, Border, Side
from openpyxl.chart import BarChart, Reference
from openpyxl.utils import get_column_letter
wb=Workbook(); ws=wb.active; ws.title="Car - import vs India"
NAVY="12305A"; TEAL="1F6F78"
thin=Side(style="thin",color="C9D3E0"); B=Border(top=thin,bottom=thin,left=thin,right=thin)
ws["A1"]="RoboRacer ICRA 2027 - base car only: import vs buy in India"; ws["A1"].font=Font(bold=True,size=14,color=NAVY)
ws["A2"]="Ahmedabad University. Prepared 15 Dec 2026. Car only (no spares). Blue cells are inputs; landed cost recalculates. Stock as checked 14-15 Dec 2026."
ws["A2"].font=Font(italic=True,size=9)
# inputs
inp=[("GBP to INR",120.73,"ECB reference 10 Dec 2026 (same rate as the purchase list)"),
("EUR to INR",100.71,"ECB reference 10 Dec 2026"),
("USD to INR",92.78,"ECB reference 10 Dec 2026"),
("FedEx freight, one boxed car - LOW (INR)",14000,"Assumed university contract rate. Replace with FedEx quote."),
("FedEx freight, one boxed car - HIGH (INR)",26000,"FedEx India import list rate ~10.5 kg. Replace with FedEx quote."),
("Customs factor on (price + freight)",1.006,"HS 9503 00 10: BCD 70% + SWS nil (Notif. 03/2026) + IGST 18% on (CIF+BCD) = 100.6%"),
("Clearance / broker / disbursement (INR)",3800,"Same figure as the dean brief Rev 2 (14 Dec)"),]
ws["A4"]="INPUTS"; ws["A4"].font=Font(bold=True,color=TEAL)
for i,(a,b,c) in enumerate(inp):
    r=5+i; ws.cell(r,1,a); x=ws.cell(r,2,b); x.font=Font(color="0000FF"); ws.cell(r,3,c).font=Font(size=9,italic=True)
    x.number_format='#,##0.00' if b<200 else '#,##0'
# names: B5 gbp B6 eur B7 usd B8 Flo B9 Fhi B10 factor B11 clr
hdr=["#","Route","Seller (authorised?)","Model / part no.","Stock 14-15 Dec","Shop price","Cur","Shop price INR (plain)","Customs + freight + clearance INR (LOW freight)","LANDED INR - LOW","LANDED INR - HIGH","Lead time / availability","Verdict","Link"]
R0=14
ws.cell(R0-1,1,"COMPARISON (car only)").font=Font(bold=True,color=TEAL)
for j,h in enumerate(hdr,1):
    c=ws.cell(R0,j,h); c.font=Font(bold=True,color="FFFFFF"); c.fill=PatternFill("solid",fgColor=NAVY); c.alignment=Alignment(wrap_text=True,vertical="center"); c.border=B
rows=[
("Import (CHOSEN)","Wheelspin Models, UK (authorised Traxxas dealer, on traxxas.com dealer locator)","Slash 4x4 VXL Ultimate 68277-4","In stock",465.83,"GBP","imp","Ships in days; FedEx collection on AU account","CHOSEN: in stock, authorised, parts carry over to own chassis","https://wheelspinmodels.co.uk/i/traxxas-slash-ultimate-4x4-vxl-362063/"),
("Import","Modellbau Lindinger, Austria (dealer)","Slash 4x4 VXL Ultimate 68277-4","Out of stock until ~10-24 Jan 2027",416.63,"EUR","imp","Misses the 20 Dec purchase gate","Backup if Wheelspin fails (EUR 499.95 incl. 20% VAT; ex-VAT shown)","https://www.lindinger.at"),
("Import","New Sun Racing, USA","Slash 4x4 VXL HD 68386-4 (cheaper model)","Listed available",399.95,"USD","imp","Ships US/MX only: needs a US forwarder","Not chosen: different model, no direct India shipping","https://newsunracing.com/products/68386-4-slash-4x4-vxl-1-10-scale-brushless-short-course-truck"),
("India","Cinerigs / The Stockist, Mumbai (official Traxxas India dealer)","Slash 4x4 VXL HD 68386-4","SOLD OUT",58000,"INR","dom","Restock date not given","Cheapest on paper (duty already paid) but not buyable now; Ultimate not listed","https://cinerigs.in/product/traxxas-slash-4x4-vxl-heavy-duty-rc-truck/"),
("India","Cinerigs / The Stockist, Mumbai","Slash 4x4 VX3 68454-4","SOLD OUT",59000,"INR","dom","Restock date not given","Not buyable now","https://cinerigs.in/product/traxxas-slash-4x4-vx3-brushless-rtr/"),
("India","Cinerigs / The Stockist, Mumbai","Slash 4x4 VXL Ultimate 68277-4","Not listed - special order only",None,"INR","na","Special order, price and date UNCONFIRMED","Ask for a written quote; would avoid the import paperwork","https://cinerigs.in"),
("India (reseller import)","Ubuy India (imports from US store)","Slash 4x4 VX3 68454-4","In stock (10 left)",51207,"INR","ubuy","~30 Dec delivery quoted","Not chosen: not an authorised dealer; shipping + customs shown only at checkout (ESTIMATE)","https://www.ubuy.co.in/product/UCHLREXG0-slash-4x4-brushless-short-course-truck-orange"),
]
fx={"GBP":"$B$5","EUR":"$B$6","USD":"$B$7","INR":"1"}
for i,(route,seller,model,stock,price,cur,kind,lead,verdict,link) in enumerate(rows,1):
    r=R0+i
    vals=[i,route,seller,model,stock,price,cur]
    for j,v in enumerate(vals,1): ws.cell(r,j,v)
    if price is None:
        ws.cell(r,6,"no quote"); ws.cell(r,8,"no quote"); ws.cell(r,9,"-"); ws.cell(r,10,"UNCONFIRMED"); ws.cell(r,11,"UNCONFIRMED")
    else:
        ws.cell(r,8,f"=F{r}*{fx[cur]}")
        if kind=="imp":
            ws.cell(r,10,f"=(H{r}+$B$8)*(1+$B$10)+$B$11")
            ws.cell(r,11,f"=(H{r}+$B$9)*(1+$B$10)+$B$11")
        elif kind=="dom":
            ws.cell(r,10,f"=H{r}"); ws.cell(r,11,f"=H{r}")
        elif kind=="ubuy":
            ws.cell(r,10,f"=(H{r}*0.896+6000)*(1+$B$10)"); ws.cell(r,11,f"=(H{r}*0.896+12000)*(1+$B$10)")
        ws.cell(r,9,f"=J{r}-H{r}")
    ws.cell(r,12,lead); ws.cell(r,13,verdict); c=ws.cell(r,14,link); c.hyperlink=link; c.font=Font(color="0563C1",underline="single")
    for j in range(1,15):
        c=ws.cell(r,j); c.border=B; c.alignment=Alignment(wrap_text=True,vertical="top")
        if j in (8,9,10,11) and price is not None: c.number_format='#,##0'
    ws.cell(r,6).number_format='#,##0.00'
    if i==1:
        for j in range(1,15): ws.cell(r,j).fill=PatternFill("solid",fgColor="E3F1E6"); ws.cell(r,j).font=Font(bold=(j in (2,10,11,13)))
last=R0+len(rows)
n=last+2
notes=["HOW TO READ THIS",
"1. 'Shop price INR (plain)' is the figure used in the purchase list (Rs 56,240 for the chosen car). It has no customs or freight, as the team was asked.",
"2. LANDED = (shop price + FedEx freight) x (1 + 100.6% customs) + Rs 3,800 clearance. This is what the university actually pays when it imports on its own FedEx account.",
"3. The chosen import lands at about Rs 1.45 lakh (low freight) to Rs 1.70 lakh (high freight). Buying in India would cost Rs 58-59k, but no Indian stock exists today and the Ultimate is not listed in India.",
"4. Cheaper route if time allows: ask Cinerigs for a written Ultimate quote and restock date by 20 Dec 2026; if they can deliver by 31 Jan 2027, India saves roughly Rs 0.85-1.1 lakh.",
"5. Research-institution duty concession (Notif. 45/2025-Customs, old 51/96) needs DSIR registration; Ahmedabad University is not in the Oct 2025 DSIR directory, so full duty is assumed.",
"6. Ubuy row: customs base assumed as ~89.6% of the Ubuy price (Ubuy price includes its own margin); shipping Rs 6-12k. ESTIMATE only; real figure at checkout.",
"7. Ship the car WITHOUT batteries (keeps it a normal shipment). Ask Wheelspin to remove the TQi radio if Customs asks for an ETA certificate for 2.4 GHz equipment.",
"Sources: landed-cost workbook (Drive 1OcbJcxN5pU6ZZCqXWKPaKC_UaxqshR7K, 14 Dec), final purchase list for approval (Drive 1AzSaY5D7rTNAPK3H2JOHmPcaCB4agr4T, 15 Dec), dean brief Rev 2 (14 Dec)."]
for k,t in enumerate(notes):
    c=ws.cell(n+k,1,t); c.font=Font(bold=(k==0),color=TEAL if k==0 else "1B2333",size=10 if k==0 else 9)
widths=[4,16,30,26,20,11,6,14,16,15,15,24,36,40]
for j,w in enumerate(widths,1): ws.column_dimensions[get_column_letter(j)].width=w
ws.column_dimensions["A"].width=38
ws.row_dimensions[R0].height=45
for r in range(R0+1,last+1): ws.row_dimensions[r].height=48
# chart
ch=BarChart(); ch.type="bar"; ch.style=10; ch.title="Landed cost to Ahmedabad University (INR, low freight)"
data=Reference(ws,min_col=10,min_row=R0,max_row=last); cats=Reference(ws,min_col=4,min_row=R0+1,max_row=last)
ch.add_data(data,titles_from_data=True); ch.set_categories(cats); ch.legend=None; ch.height=8; ch.width=18
ws.add_chart(ch,f"A{n+len(notes)+2}")
ws.freeze_panes=f"B{R0+1}"
ws.page_setup.orientation="landscape"; ws.page_setup.fitToWidth=1; ws.sheet_properties.pageSetUpPr.fitToPage=True; ws.page_setup.fitToHeight=0
out="/home/user/compdoc/RoboRacer_Car_Import_vs_India_2026-12-15.xlsx"; wb.save(out); print(out)
