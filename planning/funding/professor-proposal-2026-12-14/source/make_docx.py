import sys
from bs4 import BeautifulSoup, NavigableString
from docx import Document
from docx.shared import Pt, Mm
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.oxml.ns import qn
from docx.oxml import OxmlElement
src,dst=sys.argv[1],sys.argv[2]
soup=BeautifulSoup(open(src).read(),'html.parser')
d=Document()
s=d.sections[0]; s.page_height=Mm(297); s.page_width=Mm(210)
for a in ('left_margin','right_margin'): setattr(s,a,Mm(18))
s.top_margin=Mm(16); s.bottom_margin=Mm(16)
st=d.styles['Normal']; st.font.name='Times New Roman'; st.font.size=Pt(10.5)
st.element.rPr.rFonts.set(qn('w:eastAsia'),'Times New Roman')
st.paragraph_format.space_after=Pt(5)
def add_link(p,url,text,size=None):
    part=p.part; rid=part.relate_to(url,'http://schemas.openxmlformats.org/officeDocument/2006/relationships/hyperlink',is_external=True)
    h=OxmlElement('w:hyperlink'); h.set(qn('r:id'),rid)
    r=OxmlElement('w:r'); rp=OxmlElement('w:rPr'); u=OxmlElement('w:u'); u.set(qn('w:val'),'single'); rp.append(u)
    if size: sz=OxmlElement('w:sz'); sz.set(qn('w:val'),str(int(size*2))); rp.append(sz)
    r.append(rp); t=OxmlElement('w:t'); t.text=text; t.set(qn('xml:space'),'preserve'); r.append(t); h.append(r); p._p.append(h)
def fill(p,node,size=None,bold=False):
    for c in node.children:
        if isinstance(c,NavigableString):
            txt=str(c).replace('\xa0',' ')
            if txt.strip()=='' and '\n' in txt: txt=' '
            r=p.add_run(txt); r.bold=bold
            if size: r.font.size=Pt(size)
        elif c.name=='br': p.add_run().add_break()
        elif c.name=='a': add_link(p,c.get('href'),c.get_text(),size)
        elif c.name=='b': fill(p,c,size,True)
        else: fill(p,c,size,bold)
def borders(tbl):
    tblPr=tbl._tbl.tblPr; b=OxmlElement('w:tblBorders')
    for e in ('top','left','bottom','right','insideH','insideV'):
        x=OxmlElement('w:'+e); x.set(qn('w:val'),'single'); x.set(qn('w:sz'),'4'); x.set(qn('w:color'),'000000'); b.append(x)
    tblPr.append(b)
for el in soup.body.find_all(recursive=False):
    cls=el.get('class') or []
    if el.name=='h2':
        p=d.add_paragraph(); r=p.add_run(el.get_text()); r.bold=True; p.paragraph_format.space_before=Pt(8); p.paragraph_format.keep_with_next=True
    elif el.name=='p':
        p=d.add_paragraph(); size=9 if 'small' in cls else None
        if 'center' in cls: p.alignment=WD_ALIGN_PARAGRAPH.CENTER
        elif el.find('br'): p.alignment=WD_ALIGN_PARAGRAPH.LEFT
        else: p.alignment=WD_ALIGN_PARAGRAPH.JUSTIFY
        fill(p,el,size)
    elif el.name=='div' and 'links' in cls:
        for dv in el.find_all('div'):
            p=d.add_paragraph(); p.paragraph_format.space_after=Pt(0); r=p.add_run(dv.get_text()); r.font.size=Pt(8)
    elif el.name=='table':
        cap=el.find('caption')
        if cap:
            p=d.add_paragraph(); r=p.add_run(cap.get_text()); r.bold=True; p.paragraph_format.keep_with_next=True
        trs=el.find_all('tr'); ncol=max(sum(int(c.get('colspan',1)) for c in tr.find_all(['td','th'])) for tr in trs)
        meta='meta' in cls
        t=d.add_table(rows=0,cols=ncol)
        if not meta: borders(t)
        for tr in trs:
            row=t.add_row(); i=0
            for c in tr.find_all(['td','th']):
                span=int(c.get('colspan',1)); cell=row.cells[i]
                if span>1: cell=cell.merge(row.cells[i+span-1])
                p=cell.paragraphs[0]; p.paragraph_format.space_after=Pt(0)
                if 'r' in (c.get('class') or []): p.alignment=WD_ALIGN_PARAGRAPH.RIGHT
                fill(p,c,None if meta else 9,bold=(c.name=='th' or 't' in (tr.get('class') or [])))
                i+=span
        W=[18,156] if meta else {6:[10,72,10,20,22,40],3:[55,40,79],5:[52,26,30,34,32],2:[134,40]}.get(ncol)
        if W:
            t.autofit=False
            for k,gc in enumerate(t._tbl.tblGrid.findall(qn('w:gridCol'))):
                if k<len(W): gc.set(qn('w:w'),str(int(max(W[k],1)*56.7)))
            for row in t.rows:
                for k,c in enumerate(row.cells):
                    if k<len(W) and W[k]: c.width=Mm(W[k])
        d.add_paragraph().paragraph_format.space_after=Pt(2)
d.save(dst)
