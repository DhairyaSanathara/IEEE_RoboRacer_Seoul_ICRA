import sys
from data import C, G, GBP, DUTY, CI, WS
from openpyxl import Workbook
from openpyxl.styles import Font, PatternFill, Alignment, Border, Side
from openpyxl.utils import get_column_letter as L
H=Font(bold=True,color="FFFFFF"); HF=PatternFill("solid",fgColor="1F3864"); Y=PatternFill("solid",fgColor="FFF2CC"); G1=PatternFill("solid",fgColor="E2EFDA")
th=Side(style="thin",color="BFBFBF"); B=Border(left=th,right=th,top=th,bottom=th); WR=Alignment(wrap_text=True,vertical="top")
def hdr(ws,r,cols):
    for i,c in enumerate(cols,1):
        x=ws.cell(r,i,c); x.font=H; x.fill=HF; x.alignment=WR; x.border=B
def wid(ws,w):
    for i,v in enumerate(w,1): ws.column_dimensions[L(i)].width=v
wb=Workbook()
inp=wb.active; inp.title="Inputs"
rows=[("TOTAL budget incl. car (INR)",150000,"Sd, 14 Dec 2026 16:37 IST: 'total budget of 1.5 lac with the car'"),
("GBP to INR",GBP,"ECB reference 10 Dec 2026"),
("FedEx freight for the car box, INR",15000,"Estimate: contract ~14k, list ~16.5k (10-11 kg volumetric, UK zone C). Replace with FedEx quote."),
("Insurance % of FOB",0.01125,"Customs default"),
("Duty factor on CIF (BCD 70% + IGST 18%, SWS nil)",DUTY,"Total landed = CIF x 2.006 (HS 9503)")]
inp["A1"]="Inputs (yellow = editable; all totals update)"; inp["A1"].font=Font(bold=True,size=13)
hdr(inp,3,["Input","Value","Note"])
for r,(a,b,c) in enumerate(rows,4):
    inp.cell(r,1,a); x=inp.cell(r,2,b); x.fill=Y; inp.cell(r,3,c).alignment=WR
wid(inp,[48,12,90])
BUD,FX,FRT,INS,DU="Inputs!$B$4","Inputs!$B$5","Inputs!$B$6","Inputs!$B$7","Inputs!$B$8"

op=wb.create_sheet("Car options",0)
op["A1"]="Which car fits Rs 1.5 lakh TOTAL (car + spares)?"; op["A1"].font=Font(bold=True,size=14)
hdr(op,3,["Option","Car","Where / stock 14 Dec","Car price","Car export price Rs","Car landed Rs","Left for spares Rs","Verdict","Link"])
opts=[("A (recommended)","Slash 4WD VX3 68454-4 (Low-CG, brushless, 2S/3S)","Wheelspin UK, in stock",439.00,"import","Fits: ~Rs 27-32k left for spares",WS+"traxxas-slash-4wd-vx3-394677/"),
("B","Slash 4X4 VXL Ultimate 68277-4","Wheelspin UK, in stock",559.00,"import","Car eats the whole budget",WS+"traxxas-slash-ultimate-4x4-vxl-362063/"),
("C","Slash 4x4 VXL HD 68386-4","Wheelspin UK, ON ORDER (not in stock)",399.00,"import","Fits, but no stock",WS+"traxxas-slash-4x4-vxl-ehd-371556/"),
("D","Slash 4x4 VXL HD or VX3, duty already paid","Cinerigs Mumbai (authorised India), SOLD OUT, ETA unknown",59000,"india","Best value if they give a date",CI.replace('/product/','/')+"?s=slash+4x4&post_type=product")]
for r,(o,car,w,p,kind,v,lk) in enumerate(opts,4):
    if kind=="import":
        vals=[o,car,w,f"GBP {p:.2f} incl UK VAT",f"=ROUND({p}/1.2*{FX},0)",f"=ROUND((E{r}+{FRT}+E{r}*{INS})*{DU},0)",f"={BUD}-F{r}",v,lk]
    else:
        vals=[o,car,w,f"Rs {p:,} (GST incl)",p,p,f"={BUD}-F{r}",v,lk]
    for i,x in enumerate(vals,1):
        c=op.cell(r,i,x); c.border=B; c.alignment=WR
        if i in (5,6,7): c.number_format='"Rs "#,##0'
    if o.startswith("A"):
        for i in range(1,10): op.cell(r,i).fill=G1
op["A9"]=("Why A: the VX3 has the same Low-CG chassis as the Ultimate and the same running gear we will move onto our own plate chassis, it is in stock today at an authorised dealer, "
          "and it leaves money for the parts that actually break. The Ultimate's extras (aluminium blocks, GTR aluminium shocks) are nice but cost the whole spares budget after 100.6% duty. "
          "If Cinerigs confirms a VXL HD/VX3 date before ~20 Dec, option D is the best value of all.")
op["A9"].alignment=WR; op.merge_cells("A9:I9"); op.row_dimensions[9].height=70
wid(op,[16,36,30,20,14,14,14,28,40])

ws=wb.create_sheet("Buy list (option A)",1)
ws["A1"]="Buy list for option A: VX3 + essential spares, total max Rs 1.5 lakh"; ws["A1"].font=Font(bold=True,size=14)
hdr(ws,3,["#","Section","Part no.","Description","Buy from","Unit Rs","Qty","Line Rs","Link","Note"])
keep={"TRX3655 (BK)":2,"TRX6845X":1,"TRX6846":1,"TRX6882X":1,"TRX6879":1,"TRX5379X":1,"TRX3956":2,"TRX6852A":1,"TRX2754":1,"TRX1654":2,"TRX7468X":1,"TRX5034":1,"TRX5480X":1}
r=4; n=0
def put(vals,lk):
    global r
    for i,v in enumerate(vals,1):
        c=ws.cell(r,i,v); c.border=B; c.alignment=WR
    ws.cell(r,7).fill=Y
    for i in (6,8): ws.cell(r,i).number_format='"Rs "#,##0'
    c=ws.cell(r,9); c.hyperlink=lk; c.font=Font(color="0563C1",underline="single"); r+=1
n+=1; put([n,"Car","TRX68454-4","Slash 4WD VX3 RTR (vehicle, no battery), FedEx collect on university account, landed incl. duty","Wheelspin UK (import)","='Car options'!F4",1,f"=F{r}*G{r}",WS+"traxxas-slash-4wd-vx3-394677/","Ask Wheelspin to remove the TQi transmitter"],WS+"traxxas-slash-4wd-vx3-394677/")
s0=r
for sec,pn,d,src,p,q,lk,note in C:
    if pn in keep:
        n+=1; put([n,sec,pn,d,src,p,keep[pn],f"=F{r}*G{r}",lk,note],lk)
for sec,pn,d,src,p,q,lk,note in G:
    if "standoffs" in d: continue
    n+=1; put([n,sec,pn,d,src,p,q,f"=F{r}*G{r}",lk,"ESTIMATE"],lk)
e=r-1; r+=1
def tot(lbl,f,b=True):
    global r
    ws.cell(r,4,lbl).font=Font(bold=b); c=ws.cell(r,8,f); c.number_format='"Rs "#,##0'; c.font=Font(bold=b); r+=1
tot("Car (landed)","=H4",False)
tot("Spares + hardware (India, duty paid)",f"=SUM(H{s0}:H{e})",False)
t=r; tot("TOTAL",f"=SUM(H4:H{e})")
tot("Budget",f"={BUD}")
tot("Left (keep as buffer for FedEx/duty differences)",f"=H{t+1}-H{t}")
ws.cell(r,4,"Within budget?").font=Font(bold=True); ws.cell(r,8,f'=IF(H{t}<={BUD},"YES","NO - trim")').font=Font(bold=True)
r+=2
ws.cell(r,1,"Note: VX3 uses composite GTR shocks and its own servo; check servo/shock parts against the VX3 manual before buying more. All spares above are common Slash 4x4 parts (arms, diff gears, spur, driveshaft, hubs).").alignment=WR
ws.merge_cells(start_row=r,start_column=1,end_row=r,end_column=10); ws.row_dimensions[r].height=32
wid(ws,[4,11,13,46,22,12,6,12,40,30]); ws.freeze_panes="A4"
wb.save(sys.argv[1])
