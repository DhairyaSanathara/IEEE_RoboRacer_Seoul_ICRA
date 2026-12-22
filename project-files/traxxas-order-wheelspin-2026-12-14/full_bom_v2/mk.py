import pickle
from openpyxl import Workbook
from openpyxl.styles import Font, PatternFill, Alignment, Border, Side
B=pickle.load(open('B.pkl','rb'))
wb=Workbook(); ws=wb.active; ws.title="Full BOM v2 1.5 lakh"
H=PatternFill("solid",fgColor="1F3864"); G=PatternFill("solid",fgColor="E2EFDA"); IMPF=PatternFill("solid",fgColor="DDEBF7"); INDF=PatternFill("solid",fgColor="FFF2CC")
thin=Side(style="thin",color="BFBFBF"); box=Border(top=thin,bottom=thin,left=thin,right=thin)
ws["A1"]="RoboRacer full build BOM v2: Rs 1.5 lakh for everything, from scratch"; ws["A1"].font=Font(bold=True,size=14)
ws["A2"]="Traxxas car + all Traxxas parts/mounts from Wheelspin Models UK. Screws, nuts, electronics, batteries, tools from India. Plain shop prices (no customs/freight). GBP 1 = Rs 120.73, UK VAT removed."
ws["A2"].font=Font(italic=True,color="595959")
cols=["Group","Item","Part no.","Qty","Unit Rs","Total Rs","Buy from","Vendor","Link","Why","Price"]
for i,c in enumerate(cols,1):
    x=ws.cell(row=4,column=i,value=c); x.font=Font(bold=True,color="FFFFFF"); x.fill=H; x.alignment=Alignment(vertical="center")
r=5; first=r; last_g=None
for g,item,pn,q,u,src,ven,link,why,basis in B:
    vals=[g if g!=last_g else "",item,pn,q,u,f"=D{r}*E{r}",src,ven,"Buy" if link else "",why,basis]
    for i,v in enumerate(vals,1):
        c=ws.cell(row=r,column=i,value=v); c.border=box
        if i in (5,6): c.number_format='#,##0'
    if link:
        ws.cell(row=r,column=9).hyperlink=link; ws.cell(row=r,column=9).font=Font(color="0563C1",underline="single")
    ws.cell(row=r,column=7).fill=IMPF if src.startswith("Import") else (INDF if src=="India" else G)
    if g!=last_g: ws.cell(row=r,column=1).font=Font(bold=True)
    last_g=g; r+=1
lastrow=r-1
r+=1
for lab,f in [("TOTAL",f"=SUM(F{first}:F{lastrow})"),("Budget cap","150000"),("Left",f"=F{r+1}-F{r}")]:
    ws.cell(row=r,column=2,value=lab).font=Font(bold=True)
    c=ws.cell(row=r,column=6,value=f if not f.isdigit() else int(f)); c.font=Font(bold=True); c.number_format='#,##0'; c.fill=G
    r+=1
r+=1
ws.cell(row=r,column=2,value="By source").font=Font(bold=True); r+=1
for s,note in [("Import - Wheelspin UK","One order, collected by FedEx on AU account"),("India","Robu / Amazon.in / local shops"),("Buffer","Contingency")]:
    ws.cell(row=r,column=2,value=s); c=ws.cell(row=r,column=6,value=f'=SUMIF(G{first}:G{lastrow},"{s}",F{first}:F{lastrow})'); c.number_format='#,##0'; ws.cell(row=r,column=10,value=note); r+=1
ws.cell(row=r,column=2,value="Wheelspin order, GBP ex VAT"); c=ws.cell(row=r,column=6,value=f'=ROUND(F{r-3}/120.73,2)'); c.number_format='"£"#,##0.00'; r+=2
ws.cell(row=r,column=2,value="By group").font=Font(bold=True); r+=1
for g in dict.fromkeys(x[0] for x in B):
    ws.cell(row=r,column=2,value=g)
    # group label only on first row: sum by contiguous range
    idx=[i for i,x in enumerate(B) if x[0]==g]; a=first+idx[0]; b=first+idx[-1]
    c=ws.cell(row=r,column=6,value=f"=SUM(F{a}:F{b})"); c.number_format='#,##0'; r+=1
r+=1
for n in ["Owned items (Jetson Nano, D435, BNO085, F401RE) are counted at Rs 0. If the team must buy compute: Orin Nano Super Rs 65,049 does not fit.",
          "Race-day box = parts that let us swap instead of repair at the final: spare wheel set, complete front CV pair, servo gears, spare deck/mounts.",
          "Next if money frees up: spare servo 2075X Rs 5,066, complete front diff 6788 Rs 3,436, spare ESC 3355R Rs 11,043, spare motor 3351R Rs 10,700.",
          "Not imported: screws, nuts, washers, wheel nuts, LiPos (cannot ship), charger, radio, wiring, tools: all bought in India."]:
    ws.cell(row=r,column=1,value=n).font=Font(color="595959"); r+=1
for col,w in zip("ABCDEFGHIJK",[24,52,13,5,9,10,20,15,7,40,26]): ws.column_dimensions[col].width=w
ws.freeze_panes="C5"; ws.auto_filter.ref=f"A4:K{lastrow}"
wb.save('/home/user/up/bom_v2.xlsx')
print(first,lastrow)
