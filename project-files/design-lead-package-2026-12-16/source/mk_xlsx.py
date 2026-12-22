"""Build RR27_Design_Lead_Package_2026-12-16.xlsx  (python mk_xlsx.py OUT.xlsx)"""
import sys, re
from openpyxl import Workbook
from openpyxl.styles import Font, PatternFill, Alignment, Border, Side
from openpyxl.comments import Comment
from openpyxl.utils import get_column_letter as CL
from openpyxl.worksheet.datavalidation import DataValidation
import pkgdata as P, massdata as MD, verifydata as V

OUT = sys.argv[1]
wb = Workbook()
F = 'Arial'
HFILL = PatternFill('solid', fgColor='1F3A5F'); HFONT = Font(name=F, bold=True, color='FFFFFF', size=10)
INFILL = PatternFill('solid', fgColor='FFF2CC'); BLUE = Font(name=F, color='0000FF', size=10); BLACK = Font(name=F, size=10)
GREEN = Font(name=F, color='008000', size=10); BOLD = Font(name=F, bold=True, size=10); TITLE = Font(name=F, bold=True, size=14, color='1F3A5F')
SUB = Font(name=F, italic=True, size=9, color='666666')
thin = Side(style='thin', color='C8CCD2'); BOX = Border(left=thin, right=thin, top=thin, bottom=thin)
WRAP = Alignment(wrap_text=True, vertical='top')
STATUS_FILL = {'PASS': 'D9EAD3', 'AT RISK': 'FCE5CD', 'FAIL': 'F4CCCC', 'UNKNOWN': 'FFF2CC', 'ACTION': 'DDEBF7', 'N/A': 'EEEEEE',
               'POOR': 'F4CCCC', 'OK': 'FFF2CC', 'Good': 'D9EAD3', 'HIGH': 'F4CCCC', 'MED': 'FFF2CC', 'LOW': 'D9EAD3'}

def head(ws, r, cols, widths=None):
    for i, c in enumerate(cols, 1):
        x = ws.cell(r, i, c); x.fill = HFILL; x.font = HFONT; x.alignment = Alignment(wrap_text=True, vertical='center'); x.border = BOX
    if widths:
        for i, w in enumerate(widths, 1): ws.column_dimensions[CL(i)].width = w
    ws.freeze_panes = ws.cell(r + 1, 1)

def put(ws, r, c, v, font=BLACK, fill=None, fmt=None, wrap=True):
    x = ws.cell(r, c, v); x.font = font; x.border = BOX
    if wrap: x.alignment = WRAP
    if fill: x.fill = PatternFill('solid', fgColor=fill) if isinstance(fill, str) else fill
    if fmt: x.number_format = fmt
    return x

def title(ws, t, sub):
    ws['A1'] = t; ws['A1'].font = TITLE; ws['A2'] = sub; ws['A2'].font = SUB

def sfill(s):
    for k, v in STATUS_FILL.items():
        if s.startswith(k): return v
    return None

# ================================================================== README
ws = wb.active; ws.title = 'README'
title(ws, 'RR27 race car: design-lead package (16 Dec 2026)', 'ICRA 2027 RoboRacer, Traxxas Slash 4x4 Ultimate base, camera-only, Jetson Nano + STM32. Engineering package around the CAD; the CAD threads work FROM sheet 1.')
rows = [
    ('How to use', ''),
    ('1 Master dims', 'The controlling dimensions. Blue cells on yellow = inputs (edit these); black = formulas that follow. Change a value here and every derived dimension and margin updates. CAD threads take their numbers from here.'),
    ('2 Interfaces', 'Every mounting interface: fastener, hole positions in the car frame, hole type, keep-outs, status.'),
    ('3 Mass + CG', 'Every part with mass and position; type real masses into the yellow "Measured" column and the totals, CG, front/rear split and rollover checks update. Cell D4 = chassis height correction (G10 conflict).'),
    ('4 Packaging', 'Service tasks (what comes off to reach what), thermal sources, mass-reduction options.'),
    ('5 Wiring + power', 'Wire schedule with gauges and estimated lengths, fuses, kill chain, grounding rules.'),
    ('6 Rules', 'Line-by-line compliance with General Rules v3.2026-draft (competition rules still "To be announced", checked 16 Dec 2026).'),
    ('7 VERIFY', 'One consolidated list in measuring order (stations A-H) for one sitting with calipers, a scale and a multimeter. Type results in the yellow columns.'),
    ('8 Conflicts', 'Where the earlier documents disagree, and which number this package uses.'),
    ('', ''),
    ('Car frame', 'Origin on the ground at mid-wheelbase, x forward, y left, z up, millimetres. Same frame as rev C/D Fusion and the 16 Dec STEP assembly.'),
    ('Status codes', 'RULE = from the rules | DS = datasheet / maker | CAD = our design file | EST = estimate | VERIFY = measure before cutting | CHANGE = our part must change for the hardware we own | MEAS = measured (fill in) | derived = formula.'),
    ('Sources', 'Assembly 16 Dec (cad/08, checks.json, re-run for per-part masses); parts collection 16 Dec (95 parts, 69 VERIFY); final purchase list + Vehicle Lead Document 15 Dec; winning-car CG analysis 14 Dec; rev C/D plate CAD; General Rules 3.2026-draft as posted 8 Dec 2026.'),
    ('', ''),
    ('Headline numbers (live)', ''),
]
r = 4
for a, b in rows:
    ws.cell(r, 1, a).font = BOLD; c = ws.cell(r, 2, b); c.font = BLACK; c.alignment = WRAP; r += 1
HEAD_R = r
ws.column_dimensions['A'].width = 24; ws.column_dimensions['B'].width = 120

# ================================================================== 1 Master dims
ws = wb.create_sheet('1 Master dims')
title(ws, 'Master dimension table', 'Frame: origin ground / mid-wheelbase, x fwd, y left, z up (mm). Inputs blue on yellow; formulas black. Edit inputs only.')
head(ws, 4, ['ID', 'Group', 'Parameter', 'Value', 'Unit', 'Status', 'Source / note', 'Used by'], [7, 30, 52, 11, 6, 16, 70, 28])
ROW = {}
r = 5
for d in P.DIMS: ROW[d[0]] = r; r += 1
r = 5
for did, grp, par, val, unit, st, src, used in P.DIMS:
    put(ws, r, 1, did, BOLD); put(ws, r, 2, grp); put(ws, r, 3, par)
    if isinstance(val, str) and val.startswith('='):
        f = re.sub(r'\{(\w+)\}', lambda m: 'D%d' % ROW[m.group(1)], val)
        put(ws, r, 4, f, BLACK, fmt='0.0')
    else:
        put(ws, r, 4, val, BLUE, INFILL, fmt='0.0' if not isinstance(val, str) else None)
    put(ws, r, 5, unit); put(ws, r, 6, st, fill=('FCE5CD' if 'VERIFY' in st or 'CHANGE' in st else None)); put(ws, r, 7, src); put(ws, r, 8, used)
    r += 1
DIMREF = lambda k: "'1 Master dims'!$D$%d" % ROW[k]
# conditional-looking margin highlight: add a check column for margins
for k in ('B6', 'E2', 'E4', 'E5', 'E7', 'B9', 'B10'):
    c = ws.cell(ROW[k], 9, '=IF(D%d<=0,"ZERO/NEGATIVE MARGIN",IF(D%d<5,"thin margin","ok"))' % (ROW[k], ROW[k])); c.font = BOLD
ws.cell(4, 9, 'Margin check').font = HFONT; ws.cell(4, 9).fill = HFILL; ws.column_dimensions['I'].width = 22

# ================================================================== 2 Interfaces
ws = wb.create_sheet('2 Interfaces')
title(ws, 'Mounting interfaces', 'Positions in the car frame (mm). CHANGE = rev D part must be re-drawn for the hardware actually bought (Jetson Nano, 2 x D435i, BNO085, FSESC).')
head(ws, 4, ['ID', 'Interface (A -> B)', 'Fastener', 'Positions (car frame, mm)', 'Hole / thread', 'Keep-out, routing, notes', 'Status'], [6, 40, 36, 40, 18, 70, 10])
for i, row in enumerate(P.IFACES):
    for j, v in enumerate(row): put(ws, 5 + i, j + 1, v, BOLD if j == 0 else BLACK, fill=({'CHANGE': 'FCE5CD', 'VERIFY': 'FFF2CC', 'OPEN': 'F4CCCC', 'NEW': 'DDEBF7'}.get(row[6]) if j == 6 else None))

# ================================================================== 3 Mass + CG
ws = wb.create_sheet('3 Mass + CG')
title(ws, 'Mass and CG budget (race configuration)', 'Positions = centre of mass from the 16 Dec assembly. Type real masses in column H (yellow); totals and checks update. Mass used = Measured if filled, else Estimate.')
ws['A3'] = 'Inputs'; ws['A3'].font = BOLD
ws['C4'] = 'Chassis height correction dz (mm): added to z of sprung parts (x sprung factor). 0 = model; 21 = Traxxas 47 mm clearance'; ws['C4'].font = BLACK; ws['C4'].alignment = WRAP
put(ws, 4, 4, 0, BLUE, INFILL); DZ = '$D$4'
ws['C5'] = 'Wheelbase (mm), from master G1'; put(ws, 5, 4, '=' + DIMREF('G1'), GREEN)
ws['C6'] = 'Contact track (mm), from master G5'; put(ws, 6, 4, '=' + DIMREF('G5'), GREEN)
ws['C7'] = 'Body-roll factor for rollover (0.9 = 10 % loss from roll / compliance)'; put(ws, 7, 4, 0.9, BLUE, INFILL)
ws['C8'] = 'Tyre-floor friction coefficient mu (EST, measure on the lab floor)'; put(ws, 8, 4, 1.0, BLUE, INFILL)
ws['C9'] = 'Mass limit (g), from master R6'; put(ws, 9, 4, '=' + DIMREF('R6'), GREEN)
H0 = 11
cols = ['#', 'Subsystem', 'Item', 'Basis of the estimate', 'Estimate (g)', 'Low (g)', 'High (g)', 'Measured (g)', 'Mass used (g)', 'x (mm)', 'y (mm)', 'z model (mm)', 'Sprung factor', 'z used (mm)', 'm*x', 'm*y', 'm*z']
head(ws, H0, cols, [5, 22, 46, 40, 10, 9, 9, 11, 11, 8, 8, 9, 8, 9, 11, 11, 11])
r = H0 + 1; first = r
for i, m in enumerate(MD.ROWS):
    put(ws, r, 1, i + 1); put(ws, r, 2, m['sub']); put(ws, r, 3, m['name'] + ((' - ' + m['desc'][:60]) if m['desc'] and not m['name'].startswith('RRP') and len(m['name']) < 8 else ''))
    put(ws, r, 4, m['basis'])
    put(ws, r, 5, m['m'], BLUE, fmt='0.0'); put(ws, r, 6, m['lo'], BLUE, fmt='0'); put(ws, r, 7, m['hi'], BLUE, fmt='0')
    put(ws, r, 8, None, BLUE, INFILL, fmt='0.0')
    put(ws, r, 9, '=IF(H%d="",E%d,H%d)' % (r, r, r), fmt='0.0')
    put(ws, r, 10, m['x'], BLUE, fmt='0'); put(ws, r, 11, m['y'], BLUE, fmt='0'); put(ws, r, 12, m['z'], BLUE, fmt='0'); put(ws, r, 13, m['sprung'], BLUE, fmt='0.0')
    put(ws, r, 14, '=L%d+M%d*%s' % (r, r, DZ), fmt='0')
    put(ws, r, 15, '=I%d*J%d' % (r, r), fmt='#,##0'); put(ws, r, 16, '=I%d*K%d' % (r, r), fmt='#,##0'); put(ws, r, 17, '=I%d*N%d' % (r, r), fmt='#,##0')
    r += 1
last = r - 1
ws.cell(first, 13).comment = Comment('Sprung factor: share of the line that moves up with the chassis. Slash running gear 0.6 (wheels, hubs, lower arms stay put).', 'design lead')
put(ws, r, 3, 'TOTAL', BOLD)
for c in (5, 6, 7, 9, 15, 16, 17):
    put(ws, r, c, '=SUM(%s%d:%s%d)' % (CL(c), first, CL(c), last), BOLD, fmt='#,##0')
TOT = r
r += 2
ws.cell(r, 3, 'Results (live)').font = BOLD; r += 1
RES = {}
def res(label, f, fmt, key, note=''):
    global r
    put(ws, r, 3, label); put(ws, r, 4, f, BOLD, fmt=fmt); put(ws, r, 5, note, SUB); ws.merge_cells(start_row=r, start_column=5, end_row=r, end_column=12)
    RES[key] = r; r += 1
res('Total mass used (g)', '=I%d' % TOT, '#,##0', 'M')
res('Margin to the 5 kg limit (g)', '=D9-D%d' % (r - 1), '#,##0', 'MARG', 'negative = over the limit')
res('Worst case if every line is at its High (g)', '=G%d' % TOT, '#,##0', 'HI')
res('Best case, every line at Low (g)', '=F%d' % TOT, '#,##0', 'LO')
res('Weight verdict', '=IF(D%d>D9,"FAIL",IF(D%d>D9,"PASS nominal, FAIL worst case","PASS"))' % (RES['M'], RES['HI']), '@', 'V')
res('CG x (mm, + = forward of mid-wheelbase)', '=O%d/I%d' % (TOT, TOT), '0.0', 'X')
res('CG y (mm, + = left)', '=P%d/I%d' % (TOT, TOT), '0.0', 'Y')
res('CG height h (mm)', '=Q%d/I%d' % (TOT, TOT), '0.0', 'Z')
res('Front axle share of weight', '=(D5/2+D%d)/D5' % RES['X'], '0.0%', 'FR', 'static, from CG x')
res('Left side share of weight', '=(D6/2+D%d)/D6' % RES['Y'], '0.0%', 'LR')
res('Static rollover threshold t/(2h) (g)', '=D6/(2*D%d)' % RES['Z'], '0.00', 'RO0', 'rigid car')
res('Rollover threshold with roll factor (g)', '=D%d*D7' % (r - 1), '0.00', 'RO', 'if this is below mu the car can roll before it slides')
res('Roll before slide?', '=IF(D%d<D8,"YES - car can tip before the tyres slide","no - tyres slide first")' % (r - 1), '@', 'RS')
res('Max side slope before tip (deg)', '=DEGREES(ATAN(D6*D7/(2*D%d)))' % RES['Z'], '0', 'SL')
res('Lateral load transfer per g (share of total weight moved to the outside)', '=D%d/D6' % RES['Z'], '0.0%', 'LT', 'h / t')
res('Longitudinal load transfer per g', '=D%d/D5' % RES['Z'], '0.0%', 'LG', 'h / WB')
res('Braking nose-over (rear lifts) at (g)', '=(D5/2-D%d)/D%d' % (RES['X'], RES['Z']), '0.00', 'NO')
res('Wheelie (front lifts) at (g)', '=(D5/2+D%d)/D%d' % (RES['X'], RES['Z']), '0.00', 'WH')
res('Max climb before tipping back (deg)', '=DEGREES(ATAN((D5/2+D%d)/D%d))' % (RES['X'], RES['Z']), '0', 'CL')
res('IMU (BNO085 at 4, -34) offset from CG in plan (mm)', '=SQRT((4-D%d)^2+(-34-D%d)^2)' % (RES['X'], RES['Y']), '0', 'IMU')
r += 1
ws.cell(r, 3, 'Subtotals by subsystem').font = BOLD; r += 1
for s in sorted(set(m['sub'] for m in MD.ROWS)):
    put(ws, r, 3, s); put(ws, r, 4, '=SUMIF($B$%d:$B$%d,C%d,$I$%d:$I$%d)' % (first, last, r, first, last), fmt='#,##0')
    put(ws, r, 5, '=SUMPRODUCT(($B$%d:$B$%d=C%d)*$I$%d:$I$%d*$N$%d:$N$%d)/D%d' % (first, last, r, first, last, first, last, r), fmt='0', ); ws.cell(r, 6, 'mean z (mm)').font = SUB
    r += 1

# ================================================================== 4 Packaging
ws = wb.create_sheet('4 Packaging')
title(ws, 'Packaging, serviceability and thermal review', 'Based on the 16 Dec assembly layout. Rating: Good / OK / POOR. Times are estimates for a practised pit crew.')
head(ws, 4, ['Service task', 'How often', 'What has to come off first (now)', 'Tools', 'Time now (EST)', 'Rating', 'Recommended fix'], [32, 18, 60, 14, 12, 9, 70])
r = 5
for row in P.SERVICE:
    for j, v in enumerate(row): put(ws, r, j + 1, v, BOLD if j == 0 else BLACK, fill=(STATUS_FILL.get(v) if j == 5 else None))
    r += 1
r += 1; ws.cell(r, 1, 'Thermal sources').font = TITLE; r += 1
for j, c in enumerate(['Heat source', 'Heat (EST)', 'Where it sits', 'Cooling path now', 'Risk', 'Action'], 1):
    x = ws.cell(r, j, c); x.fill = HFILL; x.font = HFONT
r += 1
for row in P.THERMAL:
    put(ws, r, 1, row[0], BOLD); put(ws, r, 2, row[1]); put(ws, r, 3, row[2]); put(ws, r, 4, row[3]); put(ws, r, 5, row[4], fill=STATUS_FILL.get(row[4])); put(ws, r, 6, row[5])
    ws.merge_cells(start_row=r, start_column=6, end_row=r, end_column=7); r += 1
r += 1; ws.cell(r, 1, 'Mass-reduction options (pick before cutting parts)').font = TITLE; r += 1
for j, c in enumerate(['Option', 'Saves (g, EST)', 'Height of the mass removed (mm)', 'Effect', 'Cost / effort', 'Recommendation'], 1):
    x = ws.cell(r, j, c); x.fill = HFILL; x.font = HFONT
r += 1
OPTS = [
    ('Signature box: 3 mm PVC panels on printed PETG corner clips instead of 4 x 8x8 Al posts + CF top/floor', 270, 200, 'CG -6 mm, rollover +0.08 g', 'low; reprint', 'DO IT'),
    ('Camera mast: 7075 15x15x1.5 tube + printed/Al camera bar instead of the 6 mm one-piece T-plate', 150, 187, 'CG -3 mm', 'medium; keep baseline rigid', 'DO IT with the CP09 redesign'),
    ('Fit one D435i until V4 (team decision 13 Dec)', 90, 211, 'CG -2 mm', 'none', 'DO IT for V1-V3'),
    ('VESC: FSESC 6.7 PRO without the alu case, on an Al heat-spreader plate on CP01', 200, 106, 'CG -2 mm, better cooling', 'low; VERIFY the bare-board option', 'consider after weighing the case'),
    ('CP08 electronics deck 3 mm CF -> 2 mm CF with ribs', 45, 100, 'small', 'low', 'only if still overweight'),
    ('Wiring allowance: plan the harness from sheet 5 lengths (est. 180 g instead of 250 g)', 70, 90, 'small', 'none', 'automatic if the schedule is followed'),
]
for o in OPTS:
    for j, v in enumerate(o): put(ws, r, j + 1, v, BOLD if j == 0 else BLACK, fmt='#,##0' if j in (1, 2) else None)
    r += 1
put(ws, r, 1, 'Total available', BOLD); put(ws, r, 2, '=SUM(B%d:B%d)' % (r - len(OPTS), r - 1), BOLD, fmt='#,##0')

# ================================================================== 5 Wiring
ws = wb.create_sheet('5 Wiring + power')
title(ws, 'Wiring and power plan', 'Lengths = Manhattan route between the parts in the 16 Dec assembly x 1.15 + 50 mm service loop, rounded up to 10 mm (EST: cut 10 % long, trim on the car).')
head(ws, 4, ['Wire', 'Circuit', 'From', 'To', 'Current cont / peak', 'Wire / gauge', 'Length (mm, EST)', 'Connector A / B', 'Protection', 'Colour', 'Notes'], [6, 20, 30, 34, 18, 22, 10, 18, 22, 10, 50])
r = 5
for w in P.WIRES:
    wid, circ, fr, to, via, cur, ga, con, prot, col, note = w
    vals = [wid, circ, fr, to, cur, ga, P.wlen(*via), con, prot, col, note]
    for j, v in enumerate(vals): put(ws, r, j + 1, v, BOLD if j == 0 else (BLUE if j == 6 else BLACK), fmt='#,##0' if j == 6 else None)
    r += 1
put(ws, r, 6, 'Total length', BOLD); put(ws, r, 7, '=SUM(G5:G%d)' % (r - 1), BOLD, fmt='#,##0'); r += 2
ws.cell(r, 1, 'Fuses').font = TITLE; r += 1
for j, c in enumerate(['Fuse', 'Circuit', 'Rating', 'Load', 'Wire it protects', 'Where'], 1):
    x = ws.cell(r, j, c); x.fill = HFILL; x.font = HFONT
r += 1
for f in P.FUSES:
    for j, v in enumerate(f): put(ws, r, j + 1, v, BOLD if j == 0 else BLACK)
    r += 1
r += 1; ws.cell(r, 1, 'Kill chain').font = TITLE; r += 1
for j, c in enumerate(['Layer', 'Trigger', 'Path', 'Result', 'Time (EST)'], 1):
    x = ws.cell(r, j, c); x.fill = HFILL; x.font = HFONT
r += 1
for k in P.KILL:
    for j, v in enumerate(k): put(ws, r, j + 1, v, BOLD if j == 0 else BLACK)
    r += 1
r += 1; ws.cell(r, 1, 'Grounding rules').font = TITLE; r += 1
for i, g in enumerate(P.GROUND, 1):
    put(ws, r, 1, i, BOLD); put(ws, r, 2, g); ws.merge_cells(start_row=r, start_column=2, end_row=r, end_column=11); ws.row_dimensions[r].height = 30; r += 1
r += 1; ws.cell(r, 1, 'Compute power budget (5 V side)').font = TITLE; r += 1
for j, c in enumerate(['Load', 'Power (W)', 'Basis'], 1):
    x = ws.cell(r, j, c); x.fill = HFILL; x.font = HFONT
r += 1; b0 = r
for load, w, basis in [('Jetson Nano, 10 W mode', 10, 'NVIDIA power mode'), ('D435i x 2 (USB powered)', 7, 'EST 3.5 W each'), ('Nucleo + halls + URM37 + V-sensor', 1, 'EST'),
                       ('Jetson fan', 1, 'EST'), ('Status LED at 20 % brightness', 1, 'EST (full white ~5 W)')]:
    put(ws, r, 1, load); put(ws, r, 2, w, BLUE); put(ws, r, 3, basis); r += 1
put(ws, r, 1, 'Total at 5 V', BOLD); put(ws, r, 2, '=SUM(B%d:B%d)' % (b0, r - 1), BOLD); r += 1
put(ws, r, 1, 'Current at 5 V (A)'); put(ws, r, 2, '=B%d/5' % (r - 1), BOLD, fmt='0.00'); put(ws, r, 3, 'Nano barrel jack is rated 4 A: margin is thin with 2 cameras (VERIFY)'); r += 1
put(ws, r, 1, 'From the 3S compute pack at 90 % (A at 11.1 V)'); put(ws, r, 2, '=B%d/0.9/11.1' % (r - 2), BOLD, fmt='0.00'); r += 1
put(ws, r, 1, 'Compute pack runtime, 80 % of 27.75 Wh (min)'); put(ws, r, 2, '=0.8*27.75/(B%d/0.9)*60' % (r - 3), BOLD, fmt='0'); r += 1

# ================================================================== 6 Rules
ws = wb.create_sheet('6 Rules')
title(ws, 'Rule compliance matrix', 'General Rules v3.2026-draft as posted 8 Dec 2026 (icra2027-race.roboracer.ai). Competition rules: all "To be announced" (repo f1tenth/icra2027_race, last commit 8 Dec, re-checked 16 Dec 2026).')
head(ws, 4, ['Ref', 'Rule (short)', 'Our design', 'Value', 'Status', 'Evidence / action'], [14, 46, 40, 20, 16, 80])
for i, row in enumerate(P.RULES):
    for j, v in enumerate(row): put(ws, 5 + i, j + 1, v, BOLD if j == 0 else BLACK, fill=(sfill(v) if j == 4 else None))
r = 6 + len(P.RULES)
put(ws, r, 1, 'Count', BOLD)
for k, lab in enumerate(['PASS', 'AT RISK', 'UNKNOWN', 'ACTION', 'N/A']):
    put(ws, r + k, 2, lab); put(ws, r + k, 3, '=COUNTIF(E5:E%d,"%s*")' % (4 + len(P.RULES), lab), BOLD)

# ================================================================== 7 VERIFY
ws = wb.create_sheet('7 VERIFY')
title(ws, 'Consolidated VERIFY list (one sitting)', 'Work top to bottom: stations A-H. Type the result in "Measured" and Y/N in "OK?". The "Feeds" column says where the number goes (sheet 1 ID, interface, mass line).')
ws['A3'] = 'Stations: ' + ' | '.join('%s = %s (%s)' % s for s in V.STATIONS); ws['A3'].font = SUB; ws['A3'].alignment = WRAP; ws.row_dimensions[3].height = 60
ws.merge_cells('A3:J3')
head(ws, 4, ['#', 'Station', 'What to check', 'How', 'Expected / design value', 'Feeds', 'Source list', 'Measured', 'OK? (Y/N)', 'Notes'], [6, 7, 48, 50, 26, 30, 26, 14, 8, 24])
dv = DataValidation(type='list', formula1='"Y,N"', allow_blank=True); ws.add_data_validation(dv)
VR = V.all_rows()
for i, v in enumerate(VR):
    r = 5 + i
    for j, x in enumerate([v['n'], v['st'], v['item'], v['how'], v['exp'], v['feeds'], v['src']]): put(ws, r, j + 1, x, BOLD if j < 2 else BLACK)
    put(ws, r, 8, None, BLUE, INFILL); put(ws, r, 9, None, BLUE, INFILL); put(ws, r, 10, None, BLUE, INFILL); dv.add('I%d' % r)
r = 6 + len(VR)
put(ws, r, 3, 'Done', BOLD); put(ws, r, 4, '=COUNTA(H5:H%d)&" of %d measured, "&COUNTIF(I5:I%d,"N")&" not OK"' % (4 + len(VR), len(VR), 4 + len(VR)), BOLD)

# ================================================================== 8 Conflicts
ws = wb.create_sheet('8 Conflicts')
title(ws, 'Where the sources disagree', 'Each line: what the documents say, which value this package uses, and how it gets settled.')
head(ws, 4, ['Topic', 'Source A says', 'Source B says', 'This package uses / recommends', 'Settled by'], [26, 44, 44, 60, 24])
for i, row in enumerate(V.CONFLICTS):
    for j, v in enumerate(row): put(ws, 5 + i, j + 1, v, BOLD if j == 0 else BLACK)

# ================================================================== README headline links
ws = wb['README']
r = HEAD_R
M = "'3 Mass + CG'!$D$%d"
for lab, f, fmt in [('Total mass (g)', '=' + M % RES['M'], '#,##0'), ('Worst case mass (g)', '=' + M % RES['HI'], '#,##0'), ('Weight verdict', '=' + M % RES['V'], '@'),
                    ('CG height (mm)', '=' + M % RES['Z'], '0.0'), ('Front axle share', '=' + M % RES['FR'], '0.0%'), ('Rollover threshold (g)', '=' + M % RES['RO'], '0.00'),
                    ('Overall L x W x H (mm)', "=TEXT(%s,\"0\")&\" x \"&TEXT(%s,\"0\")&\" x \"&TEXT(%s,\"0\")" % (DIMREF('E1'), DIMREF('E3'), DIMREF('E6')), '@'),
                    ('Signature box margin (mm)', '=' + DIMREF('B6'), '0.0'), ('VERIFY progress', "='7 VERIFY'!$D$%d" % (6 + len(VR)), '@')]:
    ws.cell(r, 1, lab).font = BLACK; c = ws.cell(r, 2, f); c.font = GREEN; c.number_format = fmt; c.alignment = Alignment(horizontal='left'); r += 1

for s in wb.worksheets:
    s.sheet_view.zoomScale = 90
    s.page_setup.orientation = 'landscape'; s.page_setup.fitToWidth = 1; s.page_setup.fitToHeight = 0; s.sheet_properties.pageSetUpPr.fitToPage = True
wb.save(OUT)
print('saved', OUT, 'verify rows', len(VR), 'mass rows', len(MD.ROWS))
