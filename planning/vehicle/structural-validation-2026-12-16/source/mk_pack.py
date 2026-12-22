"""Build the RR27 structural validation workbook (xlsx) and report (HTML -> PDF).
python mk_pack.py OUTDIR   (PDF needs node + playwright)"""
import sys, os, html, json, subprocess, datetime
import calc as C, content as T
from openpyxl import Workbook
from openpyxl.styles import Font, PatternFill, Alignment, Border, Side
from openpyxl.utils import get_column_letter

OUT = sys.argv[1]; os.makedirs(OUT, exist_ok=True)
DATE = '16 Dec 2026'
TAG = 'RR27_Structural_Validation_2026-12-16'
RES = C.run()

# ------------------------------------------------------------------ workbook
wb = Workbook()
H = Font(bold=True, color='FFFFFF'); HF = PatternFill('solid', fgColor='1F3864')
IN = PatternFill('solid', fgColor='FFF2CC')
COL = {'PASS': 'D9EAD3', 'FAIL': 'F4CCCC', 'MARGINAL': 'FCE5CD', 'KEEP METAL': 'DDEBF7', 'RULE': 'EEEEEE'}
thin = Side(style='thin', color='BBBBBB')
def sheet(name, cols, rows, widths, first=False):
    ws = wb.active if first else wb.create_sheet()
    ws.title = name
    ws.append(cols)
    for c in ws[1]: c.font = H; c.fill = HF; c.alignment = Alignment(wrap_text=True, vertical='top')
    for r in rows: ws.append(list(r))
    for i, w in enumerate(widths): ws.column_dimensions[get_column_letter(i + 1)].width = w
    for row in ws.iter_rows(min_row=2):
        for c in row:
            c.alignment = Alignment(wrap_text=True, vertical='top'); c.border = Border(top=thin, bottom=thin)
            if isinstance(c.value, str) and c.value in COL: c.fill = PatternFill('solid', fgColor=COL[c.value])
    ws.freeze_panes = 'A2'
    return ws

sheet('README', ['RR27 structural validation pack, ' + DATE, ''], [
    ('What', 'Load cases from mass, speed and geometry; pass/fail of every printed mount in PETG/TPU with layer direction; SolidWorks Simulation recipes; mount standard RR27-MS1; print settings; bench and track tests; VERIFY list.'),
    ('Authority', 'Masses, CG and dimensions come from the design-lead package (16 Dec 2026). Part geometry is the PLAN for the RR27-M SolidWorks mounts; re-check every part when its SLDPRT exists (V27).'),
    ('How to use', '1. Fix the Inputs (yellow) as tests give real values. 2. The Load cases sheet recalculates. 3. For a new or changed part use the Quick check sheet. 4. For the full re-check of all parts run source/calc.py (python 3, no extra packages) and rebuild with mk_pack.py.'),
    ('Sheets', '1 Summary, 2 Inputs, 3 Load cases (live formulas), 4 Materials, 5 Part checks, 6 Quick check (live calculator), 7 Mount standard, 8 Print settings, 9 SW Simulation, 10 Test plan, 11 VERIFY'),
    ('Safety factors', 'Repeated loads (landing every lap, cornering): fatigue allowable = 30% of nominal strength, SF >= 1.0. Foam crash: design allowable (75% of nominal), SF >= 1.5. Bottom-out SF >= 1.5. Rollover SF >= 1.2. Hard crash SF >= 1.0 (the part may crack but must keep hold of its device).'),
], [18, 120], first=True)
sheet('1 Summary', ['Verdict', 'Item', 'Finding and fix'], T.SUMMARY, [12, 34, 110])

# Inputs with named rows
ws = sheet('2 Inputs', ['Key', 'Value', 'Unit', 'Parameter', 'Status', 'Source / how to confirm'],
           [(k, v[0], v[1], v[2], v[3], v[4]) for k, v in C.INPUTS.items()], [12, 10, 8, 52, 10, 60])
ROW = {}
for i, k in enumerate(C.INPUTS, start=2):
    ROW[k] = "'2 Inputs'!$B$%d" % i; ws.cell(i, 2).fill = IN
def R(k): return ROW[k]

# simpler explicit formulas
LCF = [
    ('Foam force (N)', '=%s*%s*%s' % (R('foam_sig'), R('foam_w'), R('foam_h'))),
    ('Foam energy (J)', '=B2*%s*%s/1000' % (R('foam_eff'), R('foam_t'))),
    ('LC1a foam crash (g) = F/m x1.2', '=B2/%s/9.81*1.2' % R('m_design')),
    ('Speed the foam alone can stop (m/s)', '=SQRT(2*B3/%s)' % R('m_design')),
    ('Kinetic energy at race speed (J)', '=0.5*%s*%s^2' % (R('m_design'), R('v_race'))),
    ('LC1b hard crash, rigid chassis (g)', '=MAX(B6-B3,0)/(%s/1000)/%s/9.81' % (R('s_bumper'), R('m_design'))),
    ('Landing impact speed (m/s)', '=SQRT(2*9.81*%s)' % R('h_jump')),
    ('LC2a landing (g)', '=(%s*B8^2/(2*(%s+%s)/1000)+9.81)/9.81' % (R('k_peak'), R('s_susp'), R('s_tyre'))),
    ('LC2b bottom-out (g)', '=(%s*%s^2/(2*%s/1000)+9.81)/9.81' % (R('k_peak'), R('v_slap'), R('s_slap'))),
    ('LC3 rollover force on box top (N)', '=%s*%s*%s^2/(2*%s/1000)*1.5' % (R('f_meff'), R('m_design'), R('v_roll'), R('s_roll'))),
    ('LC3 rollover (g, upside down)', '=B11/%s/9.81' % R('m_design')),
    ('LC4 cornering limit (g)', '=MIN(%s,%s/(2*%s))' % (R('mu'), R('track'), R('h_cg'))),
    ('Overall ratio motor:wheel', '=%s/%s*%s' % (R('spur'), R('pinion'), R('diff'))),
    ('Theoretical top speed (m/s)', '=%s*%s*%s/B14/60*PI()*%s/1000' % (R('kv'), R('v_batt'), R('eta_v'), R('tyre_d'))),
    ('LC6 motor torque at current limit (N.m)', '=9.55/%s*%s' % (R('kv'), R('i_max'))),
    ('LC5 drive accel limited by motor (g)', '=B16*B14*0.9/(%s/2000)/%s/9.81' % (R('tyre_d'), R('m_design'))),
    ('LC7 centre shaft frequency at race speed (Hz)', '=%s/(PI()*%s/1000)*%s' % (R('v_race'), R('tyre_d'), R('diff'))),
    ('LC7 motor frequency at race speed (Hz)', '=B18*%s/%s' % (R('spur'), R('pinion'))),
    ('LC8 M3 preload at 0.4 N.m (N)', '=0.4/(0.2*0.003)'),
    ('LC8 bearing stress on a 9 mm washer (MPa)', '=B20/(PI()/4*(9^2-3.2^2))'),
]
ws = sheet('3 Load cases', ['Quantity', 'Value (live)', 'Design value used', 'Derivation (from calc.py, nominal inputs)', 'Use / required SF'],
           [], [44, 14, 16, 110, 40])
for i, (q, f) in enumerate(LCF, start=2):
    ws.cell(i, 1, q); ws.cell(i, 2, f); ws.cell(i, 2).number_format = '0.00'
r0 = len(LCF) + 3
ws.cell(r0, 1, 'Load case derivations').font = Font(bold=True)
for j, l in enumerate(C.LC, start=r0 + 1):
    ws.cell(j, 1, '%s %s' % (l['id'], l['name'])); ws.cell(j, 2, l['value']); ws.cell(j, 3, '%s' % l['unit'])
    ws.cell(j, 4, l['derivation']); ws.cell(j, 5, l['use'] + ('' if l['req_sf'] is None else ' Required SF %.1f' % l['req_sf']))
    for c in ws[j]: c.alignment = Alignment(wrap_text=True, vertical='top')
dv = [('LC1a foam crash', C.A_C1), ('LC1b hard crash (on parts)', C.A_C2), ('LC2a landing', C.A_L), ('LC2b bottom-out', C.A_B), ('LC3 rollover', C.A_R), ('Corner + brake', 1.3), ('First mode, camera / IMU mounts (Hz)', C.F_MIN)]
k = j + 2
ws.cell(k, 1, 'Design accelerations used for the part checks (g)').font = Font(bold=True)
for n, v in dv:
    k += 1; ws.cell(k, 1, n); ws.cell(k, 3, v)

mrows = []
for key, m in C.MAT.items():
    mrows.append((key, m['name'], m['E'], m['rho'], m['sxy'], m['sz'], round(m['dxy'], 1), round(m['dz'], 1), round(m['fxy'], 1), round(m['fz'], 1), m['hdt'], m['tmax'], m['src']))
mrows.append(('Insert M3', 'Brass heat-set M3 x 5.7 in PETG', '', '', 'pull-out %d N nominal' % C.INSERT['M3']['nom'], '', 'design %d N' % C.INSERT['M3']['design'], '', '', '', '', '', C.INSERT['M3']['src']))
mrows.append(('Insert M2.5', 'Brass heat-set M2.5', '', '', 'pull-out %d N' % C.INSERT['M25']['nom'], '', 'design %d N' % C.INSERT['M25']['design'], '', '', '', '', '', C.INSERT['M25']['src']))
sheet('4 Materials', ['Key', 'Material', 'E GPa', 'Density g/cc', 'Nominal XY MPa', 'Nominal Z MPa', 'Design XY (x0.75)', 'Design Z', 'Fatigue XY (x0.30)', 'Fatigue Z', 'HDT C', 'Max service C', 'Source / basis'],
      mrows, [10, 34, 7, 8, 10, 10, 10, 9, 10, 9, 7, 8, 70])

prow = []
for o in RES:
    p, c = o['part'], o['chk']
    cells = {r['case']: ('>10' if r['sf'] >= 10 else '%.2f' % r['sf']) + ' / %.1f' % r['req'] for r in c['res']}
    w = c['worst']
    prow.append((p['id'], p['name'], p['mat'], p['m_dev'], p['m_p'], p['h'], p['a'], p['n'], p['fix'], '%s x %s' % p['root'], p['orient'], p['temp'],
                 cells.get('LC2a landing', '-'), cells.get('LC4/5 corner+brake', '-'), cells.get('LC1a foam crash', '-'), cells.get('LC2b bottom-out', '-'), cells.get('LC3 rollover', '-'), cells.get('LC1b hard crash', '-'),
                 ('%.0f / %.0f' % (c['freq']['f'], c['freq']['need'])) if c.get('freq') else '-', 'OK' if c['temp_ok'] else 'TOO HOT',
                 c['verdict'], w['case'] + ': ' + w['detail'] if w else '', o['fix'], p.get('note', '')))
sheet('5 Part checks', ['ID', 'Part', 'Material', 'Device g', 'Part g', 'Lever h mm', 'Fixing arm a mm', 'Fixings n', 'Fixing type', 'Critical section b x t', 'Bending vs layers', 'Service C',
                        'SF landing (got/need)', 'SF corner+brake', 'SF foam crash', 'SF bottom-out', 'SF rollover', 'SF hard crash', 'First mode Hz (got/need)', 'Heat', 'Verdict', 'Governing case', 'Fix', 'Note'],
      prow, [11, 40, 8, 7, 6, 7, 7, 6, 8, 9, 8, 7, 10, 10, 10, 10, 10, 10, 11, 8, 10, 60, 60, 50])

# Quick check calculator (live)
ws = sheet('6 Quick check', ['Input / result', 'Value', 'Unit', 'Note'], [], [44, 14, 8, 80])
qc = [
    ('Device mass', 25, 'g', 'mass carried by the mount (example: URM37 bracket)', True),
    ('Mount mass', 10, 'g', '', True),
    ('Design acceleration', 100, 'g', '16 landing (fatigue), 50 foam crash, 45 bottom-out, 60 rollover, 100 hard crash', True),
    ('Lever h: CG height above the fixing plane', 20, 'mm', '', True),
    ('Arm a between fixing rows (worst direction)', 30, 'mm', '', True),
    ('Number of fixings n', 2, '-', '', True),
    ('Critical section width b', 30, 'mm', 'wall/leg that carries the bending. A flat tray lying on the deck has no such wall: enter 999 so only the fixings count', True),
    ('Critical section thickness t', 3, 'mm', 'in the bending direction', True),
    ('Allowable stress', 30, 'MPa', 'PETG design: 30 along layers, 15 across; fatigue 12 / 6. PA-CF 52 / 19. TPU 6', True),
    ('Fixing capacity per fixing', 400, 'N', 'M3 insert 400, M2.5 280, snap clip 15, zip tie 90', True),
    ('Required SF', 1.0, '-', '1.0 hard crash / fatigue, 1.2 rollover, 1.5 foam crash and bottom-out', True),
    ('Force F', '=(B2+B3)/1000*B4*9.81', 'N', '', False),
    ('Moment M = F h', '=B13*B5', 'N.mm', '', False),
    ('Tension per fixing (overturning)', '=B14/(B6*MAX(B7/2,1))', 'N', '', False),
    ('Tension per fixing (straight pull-off)', '=B13/B7', 'N', '', False),
    ('Bending stress at the section', '=B14/(B8*B9^2/6)+B13/(B8*B9)', 'MPa', '', False),
    ('SF section', '=B10/B17', '-', '', False),
    ('SF fixing', '=B11/MAX(B15,B16)', '-', '', False),
    ('Verdict', '=IF(MIN(B18,B19)>=B12,"PASS","FAIL")', '', '', False),
]
for i, (a, b, u, n, inp) in enumerate(qc, start=2):
    ws.cell(i, 1, a); ws.cell(i, 2, b); ws.cell(i, 3, u); ws.cell(i, 4, n)
    if inp: ws.cell(i, 2).fill = IN
    else: ws.cell(i, 2).number_format = '0.00'

sheet('7 Mount standard', ['Rule', 'RR27-MS1 requirement'], T.STANDARD, [18, 130])
ws = sheet('8 Print settings', ['Part type', 'Material', 'Orientation', 'Perimeters', 'Top / bottom', 'Infill', 'Layer mm', 'Notes'], T.PRINT, [34, 12, 36, 12, 10, 12, 8, 50])
r = len(T.PRINT) + 3
for a, b in T.PRINT_GLOBAL:
    ws.cell(r, 1, a).font = Font(bold=True); ws.cell(r, 3, b); ws.cell(r, 3).alignment = Alignment(wrap_text=True); r += 1
ws = sheet('9 SW Simulation', ['Case', 'Study type', 'Loads', 'Fixtures and contacts', 'Mesh', 'Read the result'], T.SW_STUDIES, [26, 16, 50, 50, 44, 60])
r = len(T.SW_STUDIES) + 3
ws.cell(r, 1, 'Set-up').font = Font(bold=True); r += 1
for a, b in T.SW_SETUP: ws.cell(r, 1, a); ws.cell(r, 3, b); ws.cell(r, 3).alignment = Alignment(wrap_text=True); r += 1
r += 1; ws.cell(r, 1, 'Traps that give falsely pretty results').font = Font(bold=True); r += 1
for t in T.SW_TRAPS: ws.cell(r, 3, t); ws.cell(r, 3).alignment = Alignment(wrap_text=True); r += 1
ws = sheet('10 Test plan', ['ID', 'Test', 'How', 'Measure', 'Pass if', 'When', 'Cost'], T.TESTS, [5, 24, 60, 28, 42, 18, 16])
r = len(T.TESTS) + 3
ws.cell(r, 2, 'After every session').font = Font(bold=True); r += 1
for t in T.INSPECT: ws.cell(r, 3, t); r += 1
sheet('11 VERIFY', ['ID', 'Item', 'Value used now', 'How to confirm', 'Affects', 'Confirmed value', 'Date / by'], [v + ('', '') for v in T.VERIFY], [6, 44, 30, 26, 34, 14, 12])
XLSX = os.path.join(OUT, TAG + '.xlsx'); wb.save(XLSX)

# ------------------------------------------------------------------ report HTML
e = html.escape
def badge(s):
    c = COL.get(s, 'EEEEEE')
    return '<span class="b" style="background:#%s">%s</span>' % (c, e(s))
def tbl(cols, rows, cls='', raw=()):
    h = '<table class="%s"><thead><tr>%s</tr></thead><tbody>' % (cls, ''.join('<th>%s</th>' % e(c) for c in cols))
    for r in rows:
        h += '<tr>' + ''.join('<td>%s</td>' % (x if i in raw else e(str(x))) for i, x in enumerate(r)) + '</tr>'
    return h + '</tbody></table>'

ctr = {}
for o in RES: ctr[o['chk']['verdict']] = ctr.get(o['chk']['verdict'], 0) + 1
TOPS = C.TOP
body = []
body.append('''<div class="cover"><div class="kicker">AU RoboRacer · ICRA 2027 · RR27 race car</div>
<h1>Strength and load validation</h1><div class="sub">Load cases, printed-mount checks, SolidWorks Simulation how-to, modular mount standard, bench and track tests</div>
<div class="meta">%s · for Sd and the design team · estimates until the VERIFY list is closed</div></div>''' % DATE)
body.append('<h2>1. What this says</h2><p>The car was checked against nine load cases, each derived from its 5.0 kg design mass, its speed and its geometry. The %d printed mounts and variants were then checked against those loads using realistic printed strength, which is about half as strong across the layers as along them. %d pass, %d are marginal and %d fail as planned. Each one that fails has a concrete fix below. The biggest finding is the camera pod. Printed in PETG it is too flexible for the stereo pair (129 Hz against the 150 Hz needed), so it needs an aluminium spine. The FSESC tray, the bumper carrier and the box shelf also need changes before printing.</p>'
            % (len(RES), ctr.get('PASS', 0), ctr.get('MARGINAL', 0), ctr.get('FAIL', 0)))
body.append(tbl(['Verdict', 'Item', 'Finding and fix'], [(badge(a), b, c) for a, b, c in T.SUMMARY], 'sum', raw=(0,)))
body.append('<p class="note">How to get the most out of this: (1) run coupon tests T1-T2 first, because the printed strength is the least certain number here; (2) simulate only the five parts that matter (camera pod, FSESC tray, bumper carrier, battery stops, any printed mast foot); (3) prove the hand calculations with the drop and crash ladders T4-T6, using an ADXL375 accelerometer. Don\'t simulate every bracket: the hand checks in the workbook cover them.</p>')

body.append('<h2>2. Inputs</h2><p>Mass, CG and dimensions are from the design-lead package of 16 Dec (the authority for the CAD). The design mass is the 5.0 kg rule limit, not the 4.72 kg estimate, so a heavier car still passes. Yellow cells in the workbook are the values to replace once tests give real ones.</p>')
body.append(tbl(['Key', 'Value', 'Unit', 'Parameter', 'Status', 'Source'], [(k, v[0], v[1], v[2], v[3], v[4]) for k, v in C.INPUTS.items()], 'small'))
body.append('<p>Gearing check: motor to wheel %.2f:1. At 3S the no-load motor speed is %.0f rpm, so the loaded top speed is about %.1f m/s, with the centre shaft at %.0f rpm. The car can therefore reach well above the 8 m/s used for the hard-crash case; the race track (straight length, ramps) limits it, not the motor.</p>' % (TOPS['ratio'], TOPS['rpm_nl'], TOPS['v_top'], TOPS['shaft_rpm']))

body.append('<h2>3. Load cases</h2>')
for l in C.LC:
    body.append('<div class="lc"><div class="lch"><b>%s</b> %s <span class="val">%s %s</span></div><p>%s</p><p class="use">Use: %s%s · direction %s</p></div>'
                % (l['id'], e(l['name']), l['value'], e(l['unit']), e(l['derivation']), e(l['use']), '' if l['req_sf'] is None else ' Required SF %.1f.' % l['req_sf'], e(l['dir'])))
body.append('<p><b>Design accelerations applied to every part:</b> landing 16 g (repeated, fatigue allowable), cornering + braking 1.3 g (repeated), foam crash 50 g (SF 1.5), bottom-out 45 g (SF 1.5), rollover 60 g upside down (SF 1.2), hard crash 100 g (SF 1.0). The hard-crash value is below the 212 g rigid-chassis bound because every plate, standoff and screw between the bumper and the mount flexes and spreads the pulse. That assumption is the one T6 must confirm.</p>')
body.append(tbl(['Torque N.m', 'Preload N', 'Under bare head MPa', 'On 7 mm washer MPa', 'On 9 mm washer MPa'],
                [('%.1f' % c['T'], '%.0f' % c['F'], '%.0f' % c['s_head'], '%.0f' % c['s_w7'], '%.0f' % c['s_w9']) for c in C.CLAMP], 'small'))
body.append('<p class="note">Clamping table (LC8): PETG holds about 12 MPa long-term without creeping loose, and its short-term compressive limit is about 40-50 MPa. 0.4 N.m on a 9 mm washer is the setting to use.</p>')

body.append('<h2>4. Materials and the layer problem</h2><p>A printed part is laminated. Along the layers it is close to the filament maker\'s value. Across the layers it depends on how well each layer welded to the one below, typically 40-70% of that. Here Z is taken as 50%, and a 0.75 process knock-down (voids, under-extrusion, insert heat damage) is applied to both. Repeated loads use 30% of nominal, because printed PETG has no reliable fatigue curve. Coupon test T1 replaces the assumed numbers with ours.</p>')
body.append(tbl(['Material', 'E GPa', 'Nominal XY / Z MPa', 'Design XY / Z', 'Fatigue XY / Z', 'Max service C', 'Basis'],
                [(m['name'], m['E'], '%g / %g' % (m['sxy'], m['sz']), '%.0f / %.0f' % (m['dxy'], m['dz']), '%.0f / %.0f' % (m['fxy'], m['fz']), m['tmax'], m['src']) for m in C.MAT.values()], 'small'))
body.append('<p>Heat-set inserts: M3 brass, design pull-out 400 N (half the 813 N Sculpteo measured for M3 short inserts in PA12). M2.5: 280 N. Test T2 gives the real value for our iron and filament.</p>')

body.append('<h2>5. Part checks</h2><p>Each part was checked under every case for the stress at its critical section (along or across the layers, depending on how it is printed), the load on each fixing (insert pull-out, washer pull-through, clip or zip tie), its service temperature, and the first natural frequency where it carries a camera or sensor. SF shows the value achieved over the value required. The geometry is what the SolidWorks car thread planned; each part gets re-checked when its SLDPRT exists.</p>')
rows = []
for o in RES:
    p, c = o['part'], o['chk']; w = c['worst']
    fq = ('%.0f / %.0f Hz' % (c['freq']['f'], c['freq']['need'])) if c.get('freq') else '-'
    rows.append((e(p['id']), e(p['name']), e(p['mat']), badge(c['verdict']), ('%s / %.1f<br><small>%s</small>' % ('&gt;10' if w['sf'] >= 10 else '%.2f' % w['sf'], w['req'], e(w['case']))) if w else '-', fq,
                 'OK' if c['temp_ok'] else '<b>%d C: too hot</b>' % p['temp'], e(o['fix'])))
body.append(tbl(['ID', 'Part', 'Mat.', 'Verdict', 'Worst SF', 'Mode', 'Heat', 'Fix'], rows, 'parts', raw=tuple(range(8))))
body.append('<h3>Governing numbers</h3>')
body.append(tbl(['ID', 'Governing case and numbers'], [(o['part']['id'], (o['chk']['worst']['case'] + ': ' + o['chk']['worst']['detail']) if o['chk']['worst'] else '-') for o in RES], 'small'))

body.append('<h2>6. SolidWorks Simulation: how to do it yourself</h2><h3>Set-up once</h3>')
body.append(tbl(['Step', 'What to do'], T.SW_SETUP, 'small'))
body.append('<h3>One study per case</h3>')
for s in T.SW_STUDIES:
    body.append('<div class="lc"><div class="lch"><b>%s</b> <span class="val">%s study</span></div><p><b>Loads.</b> %s</p><p><b>Fixtures and contacts.</b> %s</p><p><b>Mesh.</b> %s</p><p><b>Read the result.</b> %s</p></div>' % tuple(e(x) for x in s))
body.append('<h3>Traps that give falsely pretty results</h3><ol>' + ''.join('<li>%s</li>' % e(t) for t in T.SW_TRAPS) + '</ol>')
body.append('<p class="note">Order of work: hand check (Quick check sheet) → SolidWorks static on the five critical parts → frequency study on the camera pod → coupon and drop tests → put the measured values back into the Inputs sheet and re-run. A simulation that disagrees with a hand check by more than about 2x has a set-up error, so find it before believing either.</p>')

body.append('<h2>7. Modular mount standard RR27-MS1</h2><p>This answers the BFMC 2026 car\'s main problem: its mounts were stacked, glued and screwed from below, so changing one part meant removing its neighbours. The SolidWorks car thread already has this standard and is building the RR27-M mounts to it.</p>')
body.append(tbl(['Rule', 'Requirement'], T.STANDARD, 'small'))
body.append('<h3>Print settings per part</h3>')
body.append(tbl(['Part type', 'Material', 'Orientation', 'Perimeters', 'Top/bottom', 'Infill', 'Layer', 'Notes'], T.PRINT, 'small'))
body.append(tbl(['', 'Settings'], T.PRINT_GLOBAL, 'small'))

body.append('<h2>8. Bench and track tests</h2><p>These confirm the analysis on the real car, in this order. The one item to buy is an ADXL375 ±200 g accelerometer (about Rs 1,500), because the BNO085 and D435i IMUs saturate at ±8-16 g and sample too slowly to see a 150 Hz mode. A torque screwdriver and an IR thermometer are also needed if the lab has none.</p>')
body.append(tbl(['ID', 'Test', 'How', 'Measure', 'Pass if', 'When', 'Cost'], T.TESTS, 'small'))
body.append('<h3>After every session</h3><ul>' + ''.join('<li>%s</li>' % e(t) for t in T.INSPECT) + '</ul>')

body.append('<h2>9. VERIFY list</h2><p>The results can only be trusted once these are confirmed. Write the confirmed value into sheet 11 and the Inputs sheet.</p>')
body.append(tbl(['ID', 'Item', 'Value used now', 'How to confirm', 'Affects'], T.VERIFY, 'small'))
body.append('''<h2>Sources</h2><ul class="small">
<li>Design-lead package 16 Dec 2026 (masses, CG, dimensions, interfaces): repo planning/vehicle/design-lead-package-2026-12-16 (PR #15).</li>
<li>ICRA 2027 General Rules v3.2026-draft (5 kg, 0.237 N.m, soft bumper 50 mm, signature box) and the organiser sim track iv26 ramp heights (lab-track plan).</li>
<li>Prusament PETG technical data sheet: <a href="https://cdn.shopify.com/s/files/1/1745/6181/files/prusament-petg-v0-technical-data-sheet.pdf">printed specimens 39-42 MPa, 1.7-1.8 GPa, HDT 68 C at 1.8 MPa</a>.</li>
<li>Sculpteo, <a href="https://www.sculpteo.com/en/3d-learning-hub/design-guidelines/pull-out-resistance-of-threaded-inserts-testing-and-results/">pull-out resistance of threaded inserts</a> (M3 short 813 N, long 1,258 N in PA12); <a href="https://felix-manley-n4jm.squarespace.com/s/Threaded-Inserts-White-Paper-V1.pdf">threaded inserts white paper</a> (M3 average 1,304 N).</li>
<li>GoEngineer, <a href="https://www.goengineer.com/en-us/blog/comparing-all-solidworks-simulation-packages-basic-to-advanced">comparing SOLIDWORKS Simulation packages</a> (which study is in which level).</li>
<li>Purchase list 15 Dec 2026: Creality CR-PETG, Numakers TPU, Noel temperature-controlled iron for inserts, FSESC 6.7 PRO, Velineon 3500, 2 x D435i.</li></ul>
<p class="small">Generated by source/calc.py + mk_pack.py. Rebuild: python mk_pack.py OUTDIR.</p>''')

CSS = '''@page{size:A4;margin:14mm 13mm}body{font-family:"DejaVu Sans",Arial,sans-serif;font-size:9.2pt;color:#1a1a1a;line-height:1.38}
h1{font-size:24pt;margin:6px 0;color:#1F3864}h2{font-size:14pt;color:#1F3864;border-bottom:2px solid #1F3864;padding-bottom:2px;margin-top:18px;page-break-after:avoid}
h3{font-size:11pt;color:#1F3864;margin:12px 0 4px;page-break-after:avoid}.cover{border-left:6px solid #1F3864;padding:8px 14px;margin-bottom:10px}
.kicker{font-size:9pt;color:#555;text-transform:uppercase;letter-spacing:1px}.sub{font-size:11pt;color:#333}.meta{font-size:8.5pt;color:#666;margin-top:6px}
table{border-collapse:collapse;width:100%;margin:6px 0;page-break-inside:auto}th{background:#1F3864;color:#fff;text-align:left;padding:3px 4px;font-size:8pt}
td{border-bottom:1px solid #ccc;padding:3px 4px;vertical-align:top;font-size:8.2pt}tr{page-break-inside:avoid}table.small td{font-size:7.6pt}table.parts td{font-size:7.4pt}table.parts td:nth-child(5){white-space:nowrap}table.parts td:nth-child(1){white-space:nowrap}
.b{padding:1px 5px;border-radius:3px;font-weight:bold;font-size:7.6pt;white-space:nowrap}.lc{border:1px solid #ccd;border-radius:4px;padding:5px 8px;margin:6px 0;page-break-inside:avoid}
.lch{font-size:9.6pt}.val{float:right;color:#1F3864;font-weight:bold}.use{color:#555;font-size:8pt}.note{background:#f3f6fb;border-left:3px solid #1F3864;padding:5px 8px}
small,.small{font-size:7.6pt}a{color:#1F3864}'''
HTML = '<!DOCTYPE html><html><head><meta charset="utf-8"><title>RR27 strength and load validation</title><style>%s</style></head><body>%s</body></html>' % (CSS, '\n'.join(body))
HP = os.path.join(OUT, TAG + '.html'); open(HP, 'w').write(HTML)
js = '''const {chromium}=require('playwright');(async()=>{const b=await chromium.launch();const p=await b.newPage();await p.goto('file://%s');
await p.pdf({path:'%s',format:'A4',printBackground:true,displayHeaderFooter:true,headerTemplate:'<div></div>',
footerTemplate:'<div style="font-size:7px;width:100%%;text-align:center;color:#888">RR27 strength and load validation · %s · page <span class="pageNumber"></span> / <span class="totalPages"></span></div>',margin:{top:'14mm',bottom:'14mm',left:'12mm',right:'12mm'}});await b.close();})();''' % (HP, os.path.join(OUT, TAG + '.pdf'), DATE)
open(os.path.join(OUT, 'pdf.js'), 'w').write(js)
subprocess.run(['node', os.path.join(OUT, 'pdf.js')], check=True)
json.dump([dict(id=o['part']['id'], verdict=o['chk']['verdict'], worst=o['chk']['worst'], freq=o['chk'].get('freq'), fix=o['fix']) for o in RES], open(os.path.join(OUT, 'results.json'), 'w'), indent=1, default=str)
print('ok', ctr)
