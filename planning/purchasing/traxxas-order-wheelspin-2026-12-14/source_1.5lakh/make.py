import sys
from data import *
from openpyxl import Workbook
from openpyxl.styles import Font, PatternFill, Alignment, Border, Side
from openpyxl.utils import get_column_letter as L
H=Font(bold=True,color="FFFFFF"); HF=PatternFill("solid",fgColor="1F3864"); Y=PatternFill("solid",fgColor="FFF2CC")
th=Side(style="thin",color="BFBFBF"); B=Border(left=th,right=th,top=th,bottom=th); WR=Alignment(wrap_text=True,vertical="top")
def hdr(ws,r,cols):
    for i,c in enumerate(cols,1):
        x=ws.cell(r,i,c); x.font=H; x.fill=HF; x.alignment=WR; x.border=B
def wid(ws,w):
    for i,v in enumerate(w,1): ws.column_dimensions[L(i)].width=v
wb=Workbook()
inp=wb.active; inp.title="Inputs"
rows=[("Budget for spares, parts, hardware and tools (INR)",150000,"Sd, 14 Dec 2026: 'not more than 1.5 lakh'. The car is NOT in this budget (see 'Car' sheet)."),
("GBP to INR",GBP,"ECB reference 10 Dec 2026"),
("Import duty factor (BCD 70% + IGST 18%, SWS nil)",DUTY,"x2.006 of CIF; HS 9503 00 91 for parts"),
("Freight + insurance share for imported spares",FRT,"+10%: spares ride in the same FedEx box as the car (university account)")]
inp["A1"]="Inputs (yellow = editable)"; inp["A1"].font=Font(bold=True,size=13)
hdr(inp,3,["Input","Value","Note"])
for r,(a,b,c) in enumerate(rows,4):
    inp.cell(r,1,a); x=inp.cell(r,2,b); x.fill=Y; inp.cell(r,3,c).alignment=WR
wid(inp,[52,12,90])
BUD,FX,DU,FR="Inputs!$B$4","Inputs!$B$5","Inputs!$B$6","Inputs!$B$7"

ws=wb.create_sheet("Buy list (1.5 lakh)",0)
ws["A1"]="RoboRacer spares + hardware buy list, max Rs 1.5 lakh (car bought separately)"; ws["A1"].font=Font(bold=True,size=14)
ws["A2"]=("Rule used: buy in India wherever the part is in stock (Cinerigs = authorised Traxxas dealer, duty already paid, GST invoice). "
          "Import from Wheelspin (authorised UK dealer) only what India does not stock, in the same FedEx shipment as the car. "
          "Prices checked live 14 Dec 2026. Generic items are estimates until a specific Robu/Amazon listing is picked.")
ws["A2"].alignment=WR; ws.merge_cells("A2:L2"); ws.row_dimensions[2].height=48
cols=["#","Section","Part no.","Description","Buy from","Listed price","Landed unit Rs","Qty","Line Rs","Stock 14 Dec","Link","Note"]
hdr(ws,4,cols); r=5; n=0
def row(vals,link):
    global r
    for i,v in enumerate(vals,1):
        x=ws.cell(r,i,v); x.border=B; x.alignment=WR
    ws.cell(r,8).fill=Y
    for c in (7,9): ws.cell(r,c).number_format='"Rs "#,##0'
    x=ws.cell(r,11); x.hyperlink=link; x.font=Font(color="0563C1",underline="single")
    r+=1
start=r
for sec,pn,d,src,p,q,lk,note in C:
    n+=1; row([n,sec,pn,d,src,f"Rs {p:,} (GST incl)",p,q,f"=G{r}*H{r}","In stock",lk,note],lk)
for sec,pn,d,g,q,slug,note in W:
    n+=1; lk=WS+slug+"/"
    row([n,sec,pn,d,"Wheelspin UK (import, with car)",f"GBP {g:.2f} incl UK VAT",f"=ROUND({g}/1.2*{FX}*{DU}*{FR},0)",q,f"=G{r}*H{r}","In stock",lk,note],lk)
for sec,pn,d,src,p,q,lk,note in G:
    n+=1; row([n,sec,pn,d,src,"estimate",p,q,f"=G{r}*H{r}","Check on order",lk,note],lk)
end=r-1; r+=1
def tot(label,formula,bold=True):
    global r
    ws.cell(r,4,label).font=Font(bold=bold); x=ws.cell(r,9,formula); x.number_format='"Rs "#,##0'; x.font=Font(bold=bold); r+=1
tot("Bought in India: Cinerigs",f'=SUMIF(E{start}:E{end},"Cinerigs (India)",I{start}:I{end})',False)
tot("Imported from Wheelspin (landed, incl duty)",f'=SUMIF(E{start}:E{end},"Wheelspin UK (import, with car)",I{start}:I{end})',False)
tot("Generic hardware/tools in India (estimate)",f'=SUMIF(E{start}:E{end},"Robu.in",I{start}:I{end})',False)
tr=r; tot("TOTAL",f"=SUM(I{start}:I{end})")
tot("Budget",f"={BUD}")
tot("Left in budget",f"=I{tr+1}-I{tr}")
ws.cell(r,4,"Within budget?").font=Font(bold=True); ws.cell(r,9,f'=IF(I{tr}<={BUD},"YES","NO - trim")').font=Font(bold=True)
wid(ws,[4,11,13,46,24,20,12,6,12,12,40,26]); ws.freeze_panes="A5"

op=wb.create_sheet("Optional (if money left)",1)
hdr(op,1,["Part no.","Description","Buy from","Landed Rs","Link","Note"])
for i,(sec,pn,d,src,p,q,lk,note) in enumerate(OPT,2):
    for j,v in enumerate([pn,d,src,p,lk,note],1): op.cell(i,j,v).alignment=WR
    op.cell(i,4).number_format='"Rs "#,##0'
wid(op,[12,46,22,12,60,26])

car=wb.create_sheet("Car (separate)",2)
car["A1"]="The car is outside the Rs 1.5 lakh parts budget"; car["A1"].font=Font(bold=True,size=13)
hdr(car,3,["Item","Where","Price","Landed estimate","Note"])
car.append(["Slash 4X4 VXL Ultimate 68277-4","Wheelspin Models UK (authorised), in stock","GBP 559 incl VAT = GBP 465.83 export","about Rs 1.2-1.3 lakh with FedEx + 100.6% duty","FedEx collection on Ahmedabad University account"])
car.append(["(cheaper) Slash 4WD VX3 68454-4","Wheelspin, in stock","GBP 439 incl VAT = GBP 365.83 export","about Rs 0.95-1.0 lakh","Same LCG chassis family"])
for row_ in car.iter_rows(min_row=4):
    for c in row_: c.alignment=WR
wid(car,[34,40,34,36,44])

why=wb.create_sheet("Why India first",3)
t=["Indian dealer prices already include customs and GST, so they come out about half of an import.",
"Example: diff gear set 6882X costs Rs 2,000 at Cinerigs vs about Rs 3,900 landed from the UK (GBP 17.53 incl VAT, minus VAT, x2.006 duty, +10% freight).",
"Cinerigs (Mumbai) is the authorised Traxxas dealer for India (traxxas.com/findadealer): genuine parts, GST invoice in the university's name.",
"Items Cinerigs does not stock (CV/stub axles, blocks, bulkheads, towers, GTR rebuild kits, bearing kit, hardware kit, tyres) are imported from Wheelspin in the SAME FedEx box as the car, so they add little freight.",
"Amazon.in could not be checked from here today (site blocks automated access); if a part shows cheaper there from a genuine seller, swap it in and the totals update."]
for i,x in enumerate(t,1):
    c=why.cell(i,1,x); c.alignment=WR
why.column_dimensions["A"].width=140
wb.save(sys.argv[1])
