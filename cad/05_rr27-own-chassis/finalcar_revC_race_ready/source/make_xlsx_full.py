import sys, os, collections
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from openpyxl import Workbook
from openpyxl.styles import Font, PatternFill, Alignment
import slash_model as S, rr27_chassis_design as R, rr27_full_car as FC
from ref_filter import REF
OUT = sys.argv[1] if len(sys.argv) > 1 else 'out'
F = Font(name='Arial', size=10); FB = Font(name='Arial', size=10, bold=True, color='FFFFFF'); FI = Font(name='Arial', size=10, color='0000FF')
HF = PatternFill('solid', fgColor='1F3864'); YF = PatternFill('solid', fgColor='FFFF00')
wb = Workbook()
def sheet(ws, head, rows, widths, price_col=None, qty_col=None):
    ws.append(head)
    for c in ws[1]: c.font = FB; c.fill = HF; c.alignment = Alignment(wrap_text=True, vertical='center')
    for r in rows: ws.append(r)
    n = len(rows) + 1
    for row in ws.iter_rows(min_row=2, max_row=n):
        for c in row: c.font = F; c.alignment = Alignment(wrap_text=True, vertical='top')
    if price_col:
        for i in range(2, n + 1):
            pc = ws['%s%d' % (price_col, i)]; pc.font = FI; pc.fill = YF; pc.number_format = '#,##0.00'
            tc = ws['%s%d' % (chr(ord(price_col) + 1), i)]; tc.value = '=%s%d*%s%d' % (qty_col, i, price_col, i); tc.number_format = '#,##0.00'; tc.font = F
        ws['%s%d' % (chr(ord(price_col)), n + 1)] = 'Total'; ws['%s%d' % (chr(ord(price_col)), n + 1)].font = Font(name='Arial', bold=True)
        t = ws['%s%d' % (chr(ord(price_col) + 1), n + 1)]; t.value = '=SUM(%s2:%s%d)' % (chr(ord(price_col) + 1), chr(ord(price_col) + 1), n); t.font = Font(name='Arial', bold=True); t.number_format = '#,##0.00'
    for i, w in enumerate(widths): ws.column_dimensions[chr(65 + i)].width = w
    ws.freeze_panes = 'A2'
ws = wb.active; ws.title = 'Parts we make'
rows = []
for p in R.PARTS:
    if p.key in ('CP05b', 'CP10b', 'CP11g2', 'CP11g3', 'CP11g4'): continue
    m = p.mfg
    rows.append([p.key, p.name, m['material'], m['thick'] if p.key in ('CP01', 'CP02', 'CP06', 'CP08', 'CP11a', 'CP11b') else '', m['process'], m['finish'], m['qty'],
                 'step/%s.step' % p.key, 'dxf/%s.dxf' % p.key if p.key in ('CP01', 'CP02', 'CP06', 'CP08', 'CP11a', 'CP11b') else '', m['note'], None])
sheet(ws, ['Part', 'Name', 'Material', 'Thickness (mm)', 'Process', 'Finish', 'Qty per car', 'STEP file', 'DXF file', 'Notes', 'Unit price (quote)', 'Line total'],
      rows, [7, 38, 30, 10, 24, 18, 8, 18, 14, 40, 12, 12], price_col='K', qty_col='G')
n = len(rows) + 3
ws['A%d' % n] = 'Yellow/blue cells: fill in the manufacturer quote per unit. Tolerances: ISO 2768-m; hole positions +/-0.1; CP03 bearing bore 15 H7. Rev B = lead camera-only layout, still pre-measurement: do not cut until positions marked VERIFY are measured.'
ws['A%d' % n].font = Font(name='Arial', size=9, italic=True)
ws2 = wb.create_sheet('Bought hardware')
sheet(ws2, ['Code', 'Description', 'Qty per car', 'Notes', 'Unit price', 'Line total'], [[k, d, q, nn, None] for k, d, q, nn in R.BOUGHT + FC.BOUGHT_B], [12, 55, 10, 55, 12, 12], price_col='E', qty_col='C')
wse = wb.create_sheet('Electronics and sensors')
erows = [[p.key, p.pn, p.name, 0 if r else 1, 'OPTIONAL (hidden, not fitted)' if r else g, p.note, None] for p, g, r in FC.ELEC]
sheet(wse, ['Key', 'Part no. / type', 'Name', 'Qty fitted', 'Group', 'Notes', 'Unit price (INR)', 'Line total'], erows, [10, 18, 55, 9, 28, 45, 12, 12], price_col='G', qty_col='D')
ws3 = wb.create_sheet('Bought Slash parts kept')
cnt = collections.Counter(k for k, *_ in REF)
rows = [[k, S.PARTS[k].pn, S.PARTS[k].name, cnt[k], S.PARTS[k].group] for k in sorted(cnt, key=lambda k: (S.PARTS[k].group, k))]
sheet(ws3, ['Key', 'Traxxas part no.', 'Name', 'Qty on car', 'Group'], rows, [10, 14, 50, 10, 28])
ws3.cell(len(rows) + 3, 1, 'Removed from the stock Slash (replaced by our parts): ' + ', '.join(sorted(__import__('ref_filter').REMOVED)) + '. Spares quantities: see Slash_4x4_VXL_parts_and_spares.xlsx.').font = Font(name='Arial', size=9, italic=True)
wb.save(OUT + '/RR27_finalcar_revC_parts_list.xlsx'); print('rows', len(rows))
