import pickle,sys
sys.argv=['x','/tmp/_o.xlsx']; sys.path.insert(0,'/mnt/project-files/traxxas-order-wheelspin-2026-12-14')
import make_order_sheet as M
P={pn.replace("TRX",""):price for sec,pn,d,w,q,price,st,slug in M.SPARES}; P["68277-4"]=559.00
B=pickle.load(open('B.pkl','rb'))
from openpyxl import Workbook
from openpyxl.styles import Font, PatternFill, Alignment, Border, Side
from openpyxl.worksheet.page import PageMargins
wb=Workbook(); ws=wb.active; ws.title="UK order checklist"
thin=Side(style="thin",color="808080"); box=Border(top=thin,bottom=thin,left=thin,right=thin)
ws["A1"]="RoboRacer - Wheelspin Models UK order checklist"; ws["A1"].font=Font(bold=True,size=14)
ws["A2"]="Wheelspin Models, Cannock UK (authorised Traxxas dealer). Deliver to India, collected by FedEx on Ahmedabad University account. Cart: wheelspinmodels.co.uk/basket/O2cPOM8szG/"
ws["A3"]="Prices as listed 14-15 Dec 2026 (incl UK VAT). Export price = VAT removed. GBP 1 = Rs 120.73. Printed: ____/____/2026   Checked by: ______________"
for c in ("A2","A3"): ws[c].font=Font(size=9,italic=True)
cols=["#","Group","Traxxas no.","Item","Qty","£ each (incl VAT)","£ line (incl VAT)","£ line ex VAT","Rs line","In cart","Received","Notes"]
H=5
for i,c in enumerate(cols,1):
    x=ws.cell(row=H,column=i,value=c); x.font=Font(bold=True,color="FFFFFF",size=9); x.fill=PatternFill("solid",fgColor="1F3864"); x.alignment=Alignment(wrap_text=True,vertical="center",horizontal="center"); x.border=box
r=H+1; n=0; first=r
short={"1 Car":"Car","6 Crash spares (import)":"Crash","7 Driveline + wear (import)":"Driveline/wear","8 Race-day box (import)":"Race-day"}
grey=PatternFill("solid",fgColor="F2F2F2")
for g,item,pn,q,u,src,ven,link,why,basis in B:
    if not src.startswith("Import"): continue
    n+=1
    vals=[n,short[g],"TRX"+pn,item,q,P[pn],f"=E{r}*F{r}",f"=ROUND(G{r}/1.2,2)",f"=ROUND(H{r}*120.73,0)","☐","☐",""]
    for i,v in enumerate(vals,1):
        c=ws.cell(row=r,column=i,value=v); c.border=box; c.font=Font(size=9); c.alignment=Alignment(vertical="center",wrap_text=(i==4))
        if i in (6,7,8): c.number_format='"£"#,##0.00'
        if i==9: c.number_format='#,##0'
        if i in (1,5,10,11): c.alignment=Alignment(horizontal="center",vertical="center")
        if i in (10,11): c.font=Font(size=12)
        if n%2==0: c.fill=grey
    r+=1
last=r-1
items=sum(x[3] for x in B if x[5].startswith("Import"))
for lab,col,f,fmt in [("TOTAL ("+str(n)+" lines, "+str(items)+" items)",5,f"=SUM(E{first}:E{last})",'0')]:
    ws.cell(row=r,column=4,value=lab).font=Font(bold=True)
for col,f,fmt in [(5,f"=SUM(E{first}:E{last})",'0'),(7,f"=SUM(G{first}:G{last})",'"£"#,##0.00'),(8,f"=SUM(H{first}:H{last})",'"£"#,##0.00'),(9,f"=SUM(I{first}:I{last})",'#,##0')]:
    c=ws.cell(row=r,column=col,value=f); c.font=Font(bold=True); c.number_format=fmt; c.border=box; c.fill=PatternFill("solid",fgColor="E2EFDA")
r+=2
for t in ["Before paying: ask Wheelspin to (1) quote FedEx collection on the AU account instead of their GBP 79.99 Int Express, (2) issue a proforma with VAT removed, (3) confirm they ship to India.",
          "Not ordered from UK (bought in India): LiPo batteries, charger, radio, screws/nuts/washers, wiring, tools, electronics.",
          "Out of stock on 15 Dec: TRX5034 shock oil 50 wt (expected back same day). Check stock again on order day."]:
    ws.cell(row=r,column=1,value=t).font=Font(size=9); r+=1
for col,w in zip("ABCDEFGHIJKL",[4,11,12,46,5,9,9,9,9,7,8,14]): ws.column_dimensions[col].width=w
ws.row_dimensions[H].height=30
ws.print_title_rows=f"{H}:{H}"; ws.page_setup.orientation="landscape"; ws.page_setup.paperSize=ws.PAPERSIZE_A4
ws.page_setup.fitToWidth=1; ws.page_setup.fitToHeight=0; ws.sheet_properties.pageSetUpPr.fitToPage=True
ws.page_margins=PageMargins(left=0.4,right=0.4,top=0.5,bottom=0.5); ws.print_area=f"A1:L{r}"
ws.oddFooter.center.text="Page &P of &N"; ws.freeze_panes=f"A{H+1}"
out='/mnt/project-files/traxxas-order-wheelspin-2026-12-14/full_bom_v2/RoboRacer_Wheelspin_UK_Order_Checklist_2026-12-15.xlsx'
wb.save(out); print(n,items,out)
