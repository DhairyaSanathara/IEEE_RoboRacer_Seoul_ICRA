import pickle,json
from openpyxl import Workbook
from openpyxl.styles import Font, PatternFill, Alignment, Border, Side
B=pickle.load(open('B.pkl','rb'))
H=PatternFill("solid",fgColor="1F3864"); G=PatternFill("solid",fgColor="E2EFDA"); IMPF=PatternFill("solid",fgColor="DDEBF7"); INDF=PatternFill("solid",fgColor="FFF2CC")
thin=Side(style="thin",color="BFBFBF"); box=Border(top=thin,bottom=thin,left=thin,right=thin)
names={"1 Car":"1 Car","2 Compute + sensors":"2 Compute + sensors","3 Power + safety":"3 Power + safety","4 Our mounts + hardware (India)":"4 Mounts + hardware","5 Tools + consumables (India)":"5 Tools + consumables","6 Crash spares (import)":"6 Crash spares","7 Driveline + wear (import)":"7 Driveline + wear","8 Race-day box (import)":"8 Race-day box"}
wb=Workbook(); wb.remove(wb.active); meta=[]
for g,tab in names.items():
    rows=[r for r in B if r[0]==g]; ws=wb.create_sheet(tab)
    ws["A1"]=tab; ws["A1"].font=Font(bold=True,size=14)
    ws["A2"]="Plain shop prices (no customs/freight). Wheelspin = GBP incl VAT / 1.2 x 120.73."; ws["A2"].font=Font(italic=True,color="595959")
    cols=["Item","Part no.","Qty","Unit Rs","Total Rs","Buy from","Vendor","Link","Why","Price","Bought?"]
    for i,c in enumerate(cols,1):
        x=ws.cell(row=4,column=i,value=c); x.font=Font(bold=True,color="FFFFFF"); x.fill=H
    r=5
    for _,item,pn,q,u,src,ven,link,why,basis in rows:
        for i,v in enumerate([item,pn,q,u,f"=C{r}*D{r}",src,ven,"Buy" if link else "",why,basis,""],1):
            c=ws.cell(row=r,column=i,value=v); c.border=box
            if i in (4,5): c.number_format='#,##0'
        if link: ws.cell(row=r,column=8).hyperlink=link; ws.cell(row=r,column=8).font=Font(color="0563C1",underline="single")
        ws.cell(row=r,column=6).fill=IMPF if src.startswith("Import") else INDF
        r+=1
    ws.cell(row=r,column=1,value="TOTAL").font=Font(bold=True)
    c=ws.cell(row=r,column=5,value=f"=SUM(E5:E{r-1})"); c.font=Font(bold=True); c.number_format='#,##0'; c.fill=G
    imp=sum(x[3]*x[4] for x in rows if x[5].startswith("Import")); ind=sum(x[3]*x[4] for x in rows if x[5]=="India")
    meta.append((tab,r,len(rows),imp,ind,sum(x[3]*x[4] for x in rows)))
    for col,w in zip("ABCDEFGHIJK",[54,13,5,9,10,20,16,7,42,26,10]): ws.column_dimensions[col].width=w
    ws.freeze_panes="B5"
wb.save('/home/user/up/bom_tabs.xlsx'); json.dump(meta,open('meta.json','w')); print(meta)
