import pickle
from openpyxl import Workbook
from openpyxl.styles import Font, PatternFill, Alignment, Border, Side
from openpyxl.worksheet.page import PageMargins
B=pickle.load(open('B6.pkl','rb'))
L=[r for r in B if r[5]=="India"]
buy=[r for r in L if r[7]]; local=[r for r in L if not r[7]]
wb=Workbook(); ws=wb.active; ws.title="India purchase list"
thin=Side(style="thin",color="808080"); box=Border(top=thin,bottom=thin,left=thin,right=thin)
ws["A1"]="RoboRacer (Ahmedabad University) - Parts to buy in India"; ws["A1"].font=Font(bold=True,size=14)
ws["A2"]="Electronics, batteries, screws/nuts, tools and consumables from Indian sellers (Robu.in, Flipkart, Cinerigs, IndiaMART). Prices incl. GST, shipping extra."
ws["A3"]="Every link, price and stock status checked on 15 Dec 2026: all items in stock."
for c in ("A2","A3"): ws[c].font=Font(size=9,italic=True)
cols=["#","Group","Part no.","Item","Qty","Rs each","Rs line","Seller","Why we need it","Link"]
H=5
def hdr(r):
    for i,c in enumerate(cols,1):
        x=ws.cell(row=r,column=i,value=c); x.font=Font(bold=True,color="FFFFFF",size=9); x.fill=PatternFill("solid",fgColor="1F3864"); x.alignment=Alignment(wrap_text=True,vertical="center",horizontal="center"); x.border=box
hdr(H)
short={"2 Compute + sensors":"Compute/sensors","3 Power + safety":"Power/safety","4 Our mounts + hardware (India)":"Hardware","5 Tools + consumables (India)":"Tools/consum."}
grey=PatternFill("solid",fgColor="F2F2F2")
r=H+1; n=0
def put(rows,r,n):
    first=r
    for g,item,pn,q,u,src,ven,link,why,basis in rows:
        n+=1
        vals=[n,short[g],pn,item,q,u,f"=E{r}*F{r}",ven,why,link or "Made in-house / local"]
        for i,v in enumerate(vals,1):
            c=ws.cell(row=r,column=i,value=v); c.border=box; c.font=Font(size=9); c.alignment=Alignment(vertical="center",wrap_text=(i==4))
            if i in (6,7): c.number_format='#,##0'
            if i in (1,5): c.alignment=Alignment(horizontal="center",vertical="center")
            if n%2==0: c.fill=grey
        if link: c=ws.cell(row=r,column=10); c.hyperlink=link; c.font=Font(size=8,color="0563C1",underline="single")
        r+=1
    return r,n,first
r,n,f1=put(buy,r,n); l1=r-1
ws.cell(row=r,column=4,value=f"Subtotal: buy online ({len(buy)} lines)").font=Font(bold=True)
c=ws.cell(row=r,column=7,value=f"=SUM(G{f1}:G{l1})"); c.font=Font(bold=True); c.number_format='#,##0'; s1=r
r+=2
ws.cell(row=r,column=1,value="Made by us / local shop (our own designs, no web link)").font=Font(bold=True); r+=1
r,n,f2=put(local,r,n); l2=r-1
ws.cell(row=r,column=4,value="Subtotal: in-house / local").font=Font(bold=True)
c=ws.cell(row=r,column=7,value=f"=SUM(G{f2}:G{l2})"); c.font=Font(bold=True); c.number_format='#,##0'; s2=r
r+=1
ws.cell(row=r,column=4,value="TOTAL INDIA").font=Font(bold=True)
c=ws.cell(row=r,column=7,value=f"=G{s1}+G{s2}"); c.font=Font(bold=True); c.number_format='#,##0'; c.fill=PatternFill("solid",fgColor="E2EFDA"); c.border=box
r+=2
for t in ["Already owned by the team (not bought): Jetson Nano, Intel RealSense D435, BNO085 IMU, STM32 Nucleo-F401RE.",
          "Car, Traxxas spares, mounts and 16 extra tyres are on the separate Wheelspin UK purchase list.",
          f"Whole project: UK Rs {sum(x[3]*x[4] for x in B if x[5].startswith('Import')):,} + India Rs {sum(x[3]*x[4] for x in L):,} + contingency Rs {[x for x in B if x[0]=='9 Contingency'][0][4]:,} = Rs {sum(x[3]*x[4] for x in B):,} (cap Rs 1.5 lakh +/- 0.5 lakh)."]:
    ws.cell(row=r,column=1,value=t).font=Font(size=9); r+=1
for col,w in zip("ABCDEFGHIJ",[4,13,14,42,5,8,9,13,22,60]): ws.column_dimensions[col].width=w
ws.row_dimensions[H].height=28
ws.print_title_rows=f"{H}:{H}"; ws.page_setup.orientation="landscape"; ws.page_setup.paperSize=ws.PAPERSIZE_A4
ws.page_setup.fitToWidth=1; ws.page_setup.fitToHeight=0; ws.sheet_properties.pageSetUpPr.fitToPage=True
ws.page_margins=PageMargins(left=0.4,right=0.4,top=0.5,bottom=0.5); ws.print_area=f"A1:J{r}"
ws.oddFooter.center.text="Page &P of &N"; ws.freeze_panes=f"A{H+1}"
out='/mnt/project-files/traxxas-order-wheelspin-2026-12-14/full_bom_v2/RoboRacer_India_Purchase_List_2026-12-15_v4.xlsx'
wb.save(out); print(out,len(buy),len(local))
