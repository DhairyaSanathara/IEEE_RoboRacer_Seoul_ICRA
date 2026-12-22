import re, openpyxl, glob, csv, json, html
from urllib.parse import urlsplit, urlunsplit, parse_qsl, urlencode
def norm(u):
    u = html.unescape(u).rstrip('.,;:)]\'"*`')
    p = urlsplit(u); q = [(k,v) for k,v in parse_qsl(p.query) if not k.startswith('utm_')]
    return urlunsplit((p.scheme, p.netloc.lower(), p.path, urlencode(q), p.fragment))
L = {}
def add(u, src, cat=None, note=None):
    if not u.startswith('http') or 'no.is' in u: return
    n = norm(u); e = L.setdefault(n, dict(cats=set(), srcs=set(), notes=set()))
    e['srcs'].add(src); 
    if cat: e['cats'].add(cat)
    if note: e['notes'].add(note)
rx = re.compile(r'https?://[^\s\)\]>"\'|,<`]+')
# 1 workbook: every cell + hyperlinks; Links sheet categories
wb = openpyxl.load_workbook('/mnt/project-files/chassis-purchase-2026-12-13/RoboRacer_Chassis_Purchase_Comparison_2026-12-13.xlsx')
ws = wb['Links']; hdr = None
for row in ws.iter_rows(values_only=True):
    if hdr is None and row and any(isinstance(c,str) and 'URL' in c.upper() for c in row if c): hdr = row; continue
    if hdr:
        d = dict(zip(hdr, row)); u = next((str(c) for c in row if isinstance(c,str) and c.startswith('http')), None)
        if u: add(u, 'Purchase workbook (Links sheet)', d.get('Category') or d.get('category'))
for s in wb.worksheets:
    for row in s.iter_rows():
        for c in row:
            if c.hyperlink and c.hyperlink.target: add(c.hyperlink.target, f'Purchase workbook ({s.title})')
            if isinstance(c.value, str):
                for u in rx.findall(c.value): add(u, f'Purchase workbook ({s.title})')
# 2 all_links.md categories
cat = None
for line in open('/mnt/project-files/chassis-purchase-2026-12-13/all_links.md'):
    if line.startswith('## '): cat = line[3:].strip()
    for u in rx.findall(line):
        src = 'Report 3 research notes' if 'Report 3' in line else 'Seller docs / searches 13 Dec'
        add(u, src, cat)
# 3 Research3 doc (team Drive)
for u in rx.findall(open('/tmp/r3doc.txt').read()): add(u, 'Research3 Google Doc (team Drive, incl. TEAMDISCUSSION)')
# 4 Report 3 Rev 1.1 HTML
for f in glob.glob('/mnt/project-files/reports/report3/source-rev1.1/*.html'):
    for u in re.findall(r'href="(http[^"]+)"', open(f).read()) + rx.findall(open(f).read()): add(u, 'Report 3 Rev 1.1')
# 5 other docs
for f, src in [('/mnt/project-files/chassis-sourcing-2026-12-13/genuine-chassis-sellers-2026-12-13.md','Genuine chassis sellers (13 Dec)'),
               ('/mnt/project-files/chassis-purchase-2026-12-13/what_to_buy_and_why_2026-12-13.md','What to buy and why (13 Dec)')]:
    for u in rx.findall(open(f).read()): add(u, src)
# 6 Report 3 source list domains (S1-S21) without URLs in text: add canonical
for u, c in [("https://icra2027-race.roboracer.ai/rules.html","Official rules / event"),("https://github.com/f1tenth/icra2027_race","Official rules / event"),
             ("https://github.com/f1tenth/roboracer-site","Official rules / event"),("https://f1tenth.readthedocs.io/","F1TENTH build docs"),
             ("https://antoninpvr.github.io/hardware/f1tenth_powerboard","Power electronics"),("https://roboracer.ai/","Official rules / event")]:
    add(u, 'Report 3 Rev 1.1 (source list)', c)
# 7 project Drive / team docs (Sd's RoboRacer Drive)
drive = [("https://drive.google.com/drive/folders/1nl92hCcU0z6I5Rw_f9yL-q0RfqgAsei2","Sd's RoboRacer Drive folder"),
 ("https://docs.google.com/document/d/1x6N5KX7FdL4y8GuJEUh2VSOVlR38RIlYm6tNILoadAM","Research3 doc (team, read-only for us)"),
 ("https://drive.google.com/drive/folders/1ce5l8CC9ZdYFHw52V7PHIzQEuqE-uIk5","Report 3 folder"),
 ("https://drive.google.com/drive/folders/1kxSwEWSOFyDtxm70L09-wcCAO6n9ZFF2","Chassis purchase comparison folder"),
 ("https://drive.google.com/file/d/1mS3D7_CKJgfKhhMqE1r-Ubl9ncYD336R","Purchase workbook rev2 (India alternatives)"),
 ("https://docs.google.com/document/d/1xrbsLoZEVVIURzZ5CnEpBK0GC95SAS0oR_w4Z-VxL0o","What to buy and why, Rev B"),
 ("https://docs.google.com/document/d/1lAzOR9ybeYH-_AGbvtf3jLOmdCANzi0vyGBBx7YrCOk","Genuine chassis sellers"),
 ("https://docs.google.com/document/d/1Ce8mHtJ7pzWqw2lKkiToKySU91pKiNfeJB7bjSYQxTo","Metal chassis options (Config B)"),
 ("https://docs.google.com/document/d/1Ozx_aSZ77kbqgKoevvv2TRyrMYiL-ONJc28tpzO_UxU","Chassis base documentation"),
 ("https://drive.google.com/file/d/1Gy9RlbBewEHZ7B0bJSa9vwQxPTFJk2XS","Alu tub v3 zip"),
 ("https://docs.google.com/document/d/1Ssu0H_LtzobOs1bA_mz5OX-6evhcax9OA0tb6WvqjRM","Project log"),
 ("https://docs.google.com/document/d/1FVT4zieXAeRnQ0x0knkSz_de4xvs8NrLs5t5LlbfkYY","Master plan"),
 ("https://github.com/DhairyaSanathara/IEEE_RoboRacer_Seoul_ICRA","Team GitHub repo")]
for u, n in drive: add(u, 'Project Drive / repo', 'Project documents', n)
rows = []
def guess(u):
    d = urlsplit(u).netloc
    for k, c in [('roboracer','Official rules / event'),('ieee-icra','Official rules / event'),('f1tenth','F1TENTH'),('traxxas','Chassis (Traxxas)'),('cinerigs','Chassis (India)'),
                 ('ubuy','Chassis (India importer)'),('havoc','Chassis (India)'),('crazyrc','Chassis (India)'),('robu','Electronics (India)'),('trampa','ESC'),('vesc','ESC'),
                 ('github','Software / open hardware'),('drive.google','Project documents'),('docs.google','Project documents'),('ebay','eBay listing/search'),('amazon','Amazon')]:
        if k in d or k in u: return c
    return 'Other'
for u, e in L.items():
    c = sorted(e['cats'])[0] if e['cats'] else guess(u)
    rows.append(dict(category=c, url=u, sources='; '.join(sorted(e['srcs'])), note='; '.join(sorted(e['notes']))))
rows.sort(key=lambda r: (r['category'].lower(), r['url']))
json.dump(rows, open('/home/user/wc/links.json','w'), indent=1)
print(len(rows)); from collections import Counter; print(Counter(r['category'] for r in rows).most_common())
