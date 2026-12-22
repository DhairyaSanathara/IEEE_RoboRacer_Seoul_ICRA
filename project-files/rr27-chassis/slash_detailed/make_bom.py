import collections, slash_model as M
from openpyxl import Workbook
from openpyxl.styles import Font, PatternFill, Alignment, Border, Side
from openpyxl.utils import get_column_letter
cnt = collections.Counter((k, g) for k, R, t, g in M.INST)
# key: (pack qty, spares to keep, priority, reason)
SP = {
 'AR3655': (2,4,'A','Arms break in crashes; one spare per corner'),
 'CB9032L': (1,2,'A','Front C-hubs crack on front hits (pack is L+R: count pairs)'),
 'CB9032R': (1,2,'A','Pair with left'),
 'SB9037L': (1,2,'A','Steering blocks break on wall hits (pack is L+R)'),
 'SB9037R': (1,2,'A','Pair with left'),
 'RC9050L': (1,1,'A','Rear carriers crack (pack is L+R, includes 3x41 pins)'),
 'RC9050R': (1,1,'A','Pair with left'),
 'TW9038': (1,1,'A','Front tower takes the hit on roll-overs'),
 'TW9039': (1,1,'B','Rear tower, roll-overs'),
 'SK6830': (1,1,'A','Front bulkhead/skid: front impacts'),
 'SK6829': (1,1,'B','Rear bulkhead'),
 'RB6836': (1,1,'B','Rear bumper'),
 'DS9051': (1,2,'A','Driveshafts pop/bend on impacts'),
 'DS9052': (1,2,'A','Driveshafts pop/bend on impacts'),
 'SA9056': (1,2,'B','Front stub axles (CV) wear'),
 'SA9055': (1,2,'B','Rear stub axles wear'),
 'HB9069': (4,4,'B','Wheel hubs + 2x9.8 pins'),
 'OY9057': (2,2,'B','Output yokes wear'),
 'TL5539': (2,2,'A','Toe links bend'),
 'CL5539': (2,2,'A','Camber links bend'),
 'CL3644': (2,2,'A','Rear camber links bend'),
 'DL6846': (1,1,'B','Servo link'),
 'HB5525': (12,12,'A','Rod ends / hollow balls pop off'),
 'SH3760A': (2,0,'C','Rebuild with oil/O-rings instead (VERIFY rebuild kit 3762)'),
 'SH3762A': (2,0,'C','Rebuild instead'),
 'SG3956': (1,2,'A','Spur strips on hard landings / bad mesh'),
 'PG3943': (1,1,'A','Pinion wears; keep 1 plus tuning sizes'),
 'SC6878': (1,1,'A','Slipper pads wear (buy pad set 5552 VERIFY)'),
 'SS6893': (1,1,'C','Slipper shaft'),
 'CD6855': (1,1,'B','Centre driveshaft bends'),
 'DH6888': (1,1,'C','Drive hub'),
 'DF6788': (1,0,'C','Rebuild with gears/grease if damaged'),
 'DF6789': (1,0,'C','Rebuild instead'),
 'PN5379': (1,1,'B','Diff ring/pinion set'),
 'BC6845L': (1,1,'B','Bellcrank set incl. servo saver'),
 'SV2075': (1,1,'B','Servo gears strip in crashes'),
 'WH_SCT': (2,4,'B','Wheels (pre-glued tyre/wheel sets sold in pairs)'),
 'TY_SCT': (2,4,'A','Tyres wear fastest on track'),
 'BM6976': (1,1,'C',''),'BM10125': (1,1,'C',''),
 'CH6822': (1,0,'C','Tub rarely breaks'),
 'MO3351R': (1,0,'C','Motor unchanged for race build (VESC drives it)'),
 'BA_LIPO': (1,2,'A','Three packs total for practice days'),
 'P9042L': (4,4,'B','Hinge pin set 9042'),'P9042S': (2,2,'B','In 9042 set'),'P9050': (2,2,'B','With 9050 carriers'),
 'KP9043': (6,6,'B','Screw pins'),
 'P2754': (4,4,'B','Stub axle pins'),
 'N3647': (8,8,'A','Wheel nuts get lost'),
}
HWSP = {'S':(6,6,'A','Screws get lost/stripped: keep one pack each'),'B':(2,2,'B','Bearings: one pack each size'),'N':(8,8,'B','Nuts'),'W':(1,2,'C','Washers')}
wb = Workbook(); ws = wb.active; ws.title = 'Parts and spares'
F = Font(name='Arial', size=10); FB = Font(name='Arial', size=10, bold=True, color='FFFFFF')
hdr = ['Group','Model ref','Part no.','Description','Qty on car','Units per pack','Spares to keep (units)','Packs to buy','Priority','Why / notes']
ws.append(['Traxxas Slash 4x4 VXL (68386-4) detailed chassis: every modelled part, hardware and spares']); ws['A1'].font = Font(name='Arial', size=13, bold=True)
ws.append(['Edit blue cells (units per pack, spares to keep). Packs to buy is a formula. Pack sizes and quantities come from the Traxxas 68286-4 parts list and our exploded-view count: VERIFY on teardown. Priority A = crash/wear item, keep on hand; B = occasional; C = rare.'])
ws['A2'].font = Font(name='Arial', size=9, italic=True)
ws.append([]); ws.append(hdr)
for c in range(1, len(hdr)+1):
    x = ws.cell(4, c); x.font = FB; x.fill = PatternFill('solid', fgColor='1F3864'); x.alignment = Alignment(wrap_text=True, vertical='center')
order = {g: i for i, g in enumerate(M.GROUP_ORDER)}
cnt = collections.Counter({kg: n for kg, n in cnt.items() if not kg[1].startswith('RR27')})
rows = sorted(cnt.items(), key=lambda kv: (order.get(kv[0][1], 99), kv[0][0]))
r = 5
for (k, g), n in rows:
    p = M.PARTS[k]
    if k in SP: pk, sp, pr, why = SP[k]
    elif g == 'RR27 additions': pk, sp, pr, why = 1, (1 if k in ('RR_B09','RR_B11','RR_P08','RR_P09','RR_P02') else 0), ('A' if k in ('RR_B11','RR_B09') else 'C'), ('Printed: reprint as needed' if k.startswith('RR_P') else 'Bought part')
    elif g == 'Slash stock electronics (removed for race)': pk, sp, pr, why = 1, 0, 'C', 'Removed for race build; keep for RC testing'
    elif k[0] in HWSP and g in ('Hardware', 'HW'): pk, sp, pr, why = HWSP[k[0]]
    else: pk, sp, pr, why = 1, 0, 'C', ''
    ws.append([g, k, p.pn, p.name, n, pk, sp, f'=IF(F{r}>0,ROUNDUP(G{r}/F{r},0),0)', pr, why])
    for c in range(1, 11): ws.cell(r, c).font = F
    ws.cell(r, 6).font = Font(name='Arial', size=10, color='0000FF'); ws.cell(r, 7).font = Font(name='Arial', size=10, color='0000FF')
    if pr == 'A': ws.cell(r, 9).fill = PatternFill('solid', fgColor='FCE4D6')
    r += 1
last = r - 1
ws.append([]); r += 1
ws.cell(r, 4, 'Totals').font = Font(name='Arial', size=10, bold=True)
for c, col in ((5, 'E'), (7, 'G'), (8, 'H')):
    ws.cell(r, c, f'=SUM({col}5:{col}{last})').font = Font(name='Arial', size=10, bold=True)
ws.cell(r + 1, 4, 'Priority A lines').font = F; ws.cell(r + 1, 8, f'=COUNTIF(I5:I{last},"A")').font = F
for i, w in enumerate([24, 11, 10, 62, 9, 9, 11, 9, 8, 50], 1): ws.column_dimensions[get_column_letter(i)].width = w
ws.freeze_panes = 'A5'; ws.auto_filter.ref = f'A4:J{last}'
# sheet 2: short buy list
ws2 = wb.create_sheet('Spares buy list')
ws2.append(['Spares to buy (lines with packs > 0), linked to the first sheet']); ws2['A1'].font = Font(name='Arial', size=13, bold=True)
ws2.append(['Part no.', 'Description', 'Packs to buy', 'Priority']); 
for c in range(1, 5): x = ws2.cell(2, c); x.font = FB; x.fill = PatternFill('solid', fgColor='1F3864')
rr = 3
for i in range(5, last + 1):
    v = ws.cell(i, 7).value; pk = ws.cell(i, 6).value
    if v and v > 0:
        ws2.append([f"='Parts and spares'!C{i}", f"='Parts and spares'!D{i}", f"='Parts and spares'!H{i}", f"='Parts and spares'!I{i}"])
        for c in range(1, 5): ws2.cell(rr, c).font = Font(name='Arial', size=10, color='008000')
        rr += 1
for i, w in enumerate([10, 70, 12, 9], 1): ws2.column_dimensions[get_column_letter(i)].width = w
out = '/mnt/project-files/rr27-chassis/slash_detailed/Slash_4x4_VXL_parts_and_spares.xlsx'
wb.save(out); print(out, last - 4, 'lines')
