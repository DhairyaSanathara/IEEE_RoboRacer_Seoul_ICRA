import pickle,sys
sys.argv=['x','/tmp/_o.xlsx']; sys.path.insert(0,'/mnt/project-files/traxxas-order-wheelspin-2026-12-14')
import make_order_sheet as M
W={'68277-4': 'Base race car', '3655X': 'Most-broken crash part', '6834': 'Hinge pins bend', '6832': 'Spare front hubs', '6837': 'Spare steering blocks', '1952': 'Spare rear hubs', '3643': 'Camber links bend', '3644': 'Camber links bend', '7430X': 'Front bulkhead cracks', '7429': 'Rear bulkhead cracks', '6839': 'Front tower breaks', '6838': 'Rear tower breaks', '6845X': 'Steering servo saver wears', '7438': 'Steering link bends', '5525': 'Rod ends pop off', '1834': 'Body clips get lost', '6966': 'Body latch breaks', '6967': 'Body latch breaks', '6757': 'Driveshaft service kit', '9059X': 'Drive pins shear', '6854X': 'Front axles twist', '6853X': 'Rear axles twist', '6828X': 'Diff yokes strip', '6855': 'Centre shaft bends', '6882X': 'Differential rebuild gears', '5381': 'Diff seals leak', '3956R': 'Main gear strips', '3944X': 'Cooler motor, heavier car', '3945X': 'Stock pinion spare', '2754': 'Axle pins shear', '5116': 'Wheel bearings wear', '2072X': 'Servo gears strip', '7463': 'Shock rebuild, leaks', '7448': 'Stiffer front springs', '7449': 'Stiffer rear springs', '5034': 'Shock oil refill', '5469': 'Shock ends snap', '1654R': 'Wheel hex rounds out', '5878-BLK': 'Spare wheels and tyres', '6851R': 'Race-day driveshaft swap'}
P={pn.replace("TRX",""):price for sec,pn,d,w,q,price,st,slug in M.SPARES}; P["68277-4"]=559.00
B=pickle.load(open('B4.pkl','rb'))
P.update({'L-T3145SBTR':17.58,'L-T3146SBTR':17.58,'L-T3154SBTR':18.99,'L-T3223SBTR':18.99,'FAST1106B':15.19,'FAST1116B':15.19})
from openpyxl import Workbook
from openpyxl.styles import Font, PatternFill, Alignment, Border, Side
from openpyxl.worksheet.page import PageMargins
wb=Workbook(); ws=wb.active; ws.title="UK purchase list"
thin=Side(style="thin",color="808080"); box=Border(top=thin,bottom=thin,left=thin,right=thin)
ws["A1"]="RoboRacer (Ahmedabad University) - Parts to import from Wheelspin Models UK"; ws["A1"].font=Font(bold=True,size=14)
ws["A2"]="Wheelspin Models, Cannock UK (authorised Traxxas dealer). Deliver to India, collected by FedEx on Ahmedabad University account. Cart: wheelspinmodels.co.uk/basket/97LUFLoA07/"
ws["A3"]="Prices as listed on 15 Dec 2026 (incl UK VAT). Export price = UK VAT removed. GBP 1 = Rs 120.73. Every link checked 15 Dec 2026."
for c in ("A2","A3"): ws[c].font=Font(size=9,italic=True)
cols=["#","Group","Traxxas no.","Item","Qty","£ each (incl VAT)","£ line (incl VAT)","£ line ex VAT","Rs line","Why we need it","Link"]
H=5
for i,c in enumerate(cols,1):
    x=ws.cell(row=H,column=i,value=c); x.font=Font(bold=True,color="FFFFFF",size=9); x.fill=PatternFill("solid",fgColor="1F3864"); x.alignment=Alignment(wrap_text=True,vertical="center",horizontal="center"); x.border=box
r=H+1; n=0; first=r
short={"1 Car":"Car","6 Crash spares (import)":"Crash","7 Driveline + wear (import)":"Driveline/wear","8 Race-day box (import)":"Race-day","8b Extra tyres (import)":"Extra tyres"}
grey=PatternFill("solid",fgColor="F2F2F2")
for g,item,pn,q,u,src,ven,link,why,basis in B:
    if not src.startswith("Import"): continue
    n+=1
    vals=[n,short[g],("TRX"+pn if not pn[0] in "LF" else pn),item,q,P[pn],f"=E{r}*F{r}",f"=ROUND(G{r}/1.2,2)",f"=ROUND(H{r}*120.73,0)",W.get(pn,why),link]
    for i,v in enumerate(vals,1):
        c=ws.cell(row=r,column=i,value=v); c.border=box; c.font=Font(size=9); c.alignment=Alignment(vertical="center",wrap_text=(i==4))
        if i in (6,7,8): c.number_format='"£"#,##0.00'
        if i==9: c.number_format='#,##0'
        if i in (1,5): c.alignment=Alignment(horizontal="center",vertical="center")
        if i==11: c.hyperlink=link; c.font=Font(size=8,color="0563C1",underline="single")
        if n%2==0: c.fill=grey
    r+=1
last=r-1
items=sum(x[3] for x in B if x[5].startswith("Import"))
for lab,col,f,fmt in [("TOTAL ("+str(n)+" lines, "+str(items)+" items)",5,f"=SUM(E{first}:E{last})",'0')]:
    ws.cell(row=r,column=4,value=lab).font=Font(bold=True)
for col,f,fmt in [(5,f"=SUM(E{first}:E{last})",'0'),(7,f"=SUM(G{first}:G{last})",'"£"#,##0.00'),(8,f"=SUM(H{first}:H{last})",'"£"#,##0.00'),(9,f"=SUM(I{first}:I{last})",'#,##0')]:
    c=ws.cell(row=r,column=col,value=f); c.font=Font(bold=True); c.number_format=fmt; c.border=box; c.fill=PatternFill("solid",fgColor="E2EFDA")
r+=2
for t in ["Shipping: FedEx collection from Wheelspin on the Ahmedabad University account (not included above). Proforma invoice with UK VAT removed to be requested from Wheelspin.",
          "Not ordered from UK (bought in India): LiPo batteries, charger, radio, screws/nuts/washers, wiring, tools, electronics.",
          "Customs duty, freight and clearance are handled by the university and are not included in these prices."]:
    ws.cell(row=r,column=1,value=t).font=Font(size=9); r+=1
for col,w in zip("ABCDEFGHIJK",[4,11,12,44,5,9,9,9,9,24,62]): ws.column_dimensions[col].width=w
ws.row_dimensions[H].height=30
ws.print_title_rows=f"{H}:{H}"; ws.page_setup.orientation="landscape"; ws.page_setup.paperSize=ws.PAPERSIZE_A4
ws.page_setup.fitToWidth=1; ws.page_setup.fitToHeight=0; ws.sheet_properties.pageSetUpPr.fitToPage=True
ws.page_margins=PageMargins(left=0.4,right=0.4,top=0.5,bottom=0.5); ws.print_area=f"A1:K{r}"
ws.oddFooter.center.text="Page &P of &N"; ws.freeze_panes=f"A{H+1}"
out='/mnt/project-files/traxxas-order-wheelspin-2026-12-14/full_bom_v2/RoboRacer_Wheelspin_UK_Purchase_List_2026-12-15_v2.xlsx'
wb.save(out); print(n,items,out)
