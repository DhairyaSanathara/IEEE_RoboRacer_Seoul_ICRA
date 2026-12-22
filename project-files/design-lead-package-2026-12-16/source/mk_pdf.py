"""Build the dossier HTML + PDF. python mk_pdf.py OUTDIR (expects OUTDIR/fig/*.png from figs.py)"""
import sys, os, json, html, base64, asyncio
import pkgdata as P, massdata as MD, verifydata as V

OUT = sys.argv[1]
st = json.load(open(OUT + '/fig/figstats.json'))
M = st['M']; X, Y, Z = st['CG']; T = 253.0
RO = T / (2 * Z) * 0.9
HI = sum(r['hi'] for r in MD.ROWS); LO = sum(r['lo'] for r in MD.ROWS)
VR = V.all_rows()
e = html.escape
def img(n): return 'data:image/png;base64,' + base64.b64encode(open(OUT + '/fig/' + n, 'rb').read()).decode()
def badge(s):
    c = {'PASS': '#d9ead3', 'AT RISK': '#fce5cd', 'FAIL': '#f4cccc', 'UNKNOWN': '#fff2cc', 'ACTION': '#ddebf7', 'N/A': '#eeeeee', 'POOR': '#f4cccc', 'OK': '#fff2cc', 'Good': '#d9ead3',
         'HIGH': '#f4cccc', 'MED': '#fff2cc', 'LOW': '#d9ead3', 'CHANGE': '#fce5cd', 'VERIFY': '#fff2cc', 'OPEN': '#f4cccc', 'NEW': '#ddebf7'}
    for k, v in c.items():
        if str(s).startswith(k): return '<span class="b" style="background:%s">%s</span>' % (v, e(str(s)))
    return e(str(s))
def table(cols, rows, widths=None, cls=''):
    h = '<table class="%s"><thead><tr>%s</tr></thead><tbody>' % (cls, ''.join('<th%s>%s</th>' % ((' style="width:%s"' % widths[i]) if widths else '', e(c)) for i, c in enumerate(cols)))
    for r in rows: h += '<tr>%s</tr>' % ''.join('<td>%s</td>' % (x if isinstance(x, str) and x.startswith('<span') else e(str(x))) for x in r)
    return h + '</tbody></table>'

# derived dimension values (evaluate the master table in python for the doc)
vals = {}
for did, grp, par, val, unit, s, src, used in P.DIMS:
    if isinstance(val, str) and val.startswith('='):
        ex = val[1:]
        for k in sorted(vals, key=len, reverse=True): ex = ex.replace('{%s}' % k, '(%r)' % vals[k])
        ex = ex.replace('MIN', 'min')
        try: vals[did] = eval(ex)
        except Exception: vals[did] = val
    else: vals[did] = val
def fmt(v): return ('%g' % v) if isinstance(v, (int, float)) else str(v)

subs = sorted(set(r['sub'] for r in MD.ROWS))
sub_rows = []
for s in subs:
    rr = [r for r in MD.ROWS if r['sub'] == s]; m = sum(r['m'] for r in rr)
    sub_rows.append([s[2:], '%d' % m, '%d-%d' % (sum(r['lo'] for r in rr), sum(r['hi'] for r in rr)), '%.0f' % (sum(r['m'] * r['z'] for r in rr) / m), '%.0f %%' % (100 * m / M)])
top_rows = sorted(MD.ROWS, key=lambda r: -r['m'])[:14]

FIND = [
    ('Weight is the tightest rule.', 'Budget %s g nominal (the 16 Dec assembly said 4,572 g; this adds a 150 g body-shell allowance the CAD does not have yet). Margin %d g. With every uncertain line at its high value the car is %s g, over the 5 kg limit. Six mass-reduction options in sheet 4 free up to ~825 g; the box (-270 g) and mast (-150 g) ones are cheap and also lower the CG.' % (format(int(M), ','), 5000 - M, format(int(HI), ','))),
    ('CG height %.0f mm, front/rear %.0f/%.0f, rollover %.2f g.' % (Z, 100 * (162 + X) / 324, 100 - 100 * (162 + X) / 324, RO), 'Built on the winning-car model but with the contact track corrected to 253 mm (that analysis used 230). If the real chassis sits at Traxxas\'s published 47 mm clearance instead of our model\'s 26 mm, the CG rises to %.0f mm and rollover drops to %.2f g: the first thing to measure.' % (st['h21'], st['ro21'])),
    ('Signature box has zero size margin.', 'It is exactly 120.0 x 120.0 mm outside; the rule says "at least" 12 x 12 cm. A panel cut 0.5 mm short fails inspection. Make it 126 x 126 (master B3 = 63).'),
    ('VESC sealed inside the signature box.', 'Thermal risk HIGH (no airflow, case on insulating foam) and the worst service access on the car (box top, Bosch level and shelf come off first). Vent the box and put the case on an aluminium plate, or move the VESC to CP01 next to the motor as the 15 Dec Vehicle Lead Document had it.'),
    ('No free USB port on the Jetson Nano.', 'Two D435i, the Nucleo and the VESC use all four. The general rules let competition rules ask for an empty USB port. Read the VESC over UART through the STM32 (also removes a ground loop) or add a small hub.'),
    ('5 V budget is at the barrel-jack limit.', 'Nano 10 W + two USB-powered D435i + fan + LED is ~20 W = 4.0 A at 5 V, the Nano barrel rating. Measure it (VERIFY station G); one camera until V4 (team decision) gives headroom.'),
    ('Torque rule: 90 A complies.', 'The rule writes the limit as 0.237 N.m = 100 A on a 3500 RPM/V motor, which is our Velineon 3500. A 90 A VESC motor-current limit is under that and inside +10 % of the ideal-Kt figure (87 A). Still confirm the measurement method with the organisers.'),
    ('Kill chain made independent of the compute side.', 'Receiver and relay are powered from the drive-side UBEC; relay NO contacts in the VESC switch loop so power loss or signal loss opens it; receiver failsafe set to kill.'),
    ('Rev D parts that must change for the hardware actually bought:', 'CP08 Jetson holes 92x58 (Orin) to 86x58 (Nano) and drop the CamArray HAT holes; CP09 mast to D435i M3 holes and a wider bar (cameras overhang 23 mm); CP13 pocket to 25.4 x 22.9; battery posts 26 to 38 mm; box to 126 mm with vents; new shelf, URM37 bracket, S1 collar (bore after measuring).'),
    ('18 places where earlier documents disagree', 'are listed in sheet 8 with the value this package uses. The biggest: rolling-chassis mass (1,650 vs ~1,990 g), ground clearance (47 vs 26 mm), camera height (211 vs 150-160 vs 250 mm), one vs two D435i, isolated vs rigid IMU.'),
]

CSS = '''@page{size:A4;margin:14mm 12mm 14mm 12mm}
body{font-family:Carlito,Calibri,Arial,sans-serif;font-size:9.6pt;color:#191919;line-height:1.35}
h1{font-size:20pt;color:#1F3A5F;margin:0 0 2mm 0} h2{font-size:13.5pt;color:#1F3A5F;border-bottom:1.5px solid #1F3A5F;padding-bottom:1mm;margin:6mm 0 2.5mm 0;page-break-after:avoid}
h3{font-size:11pt;color:#1F3A5F;margin:4mm 0 1.5mm 0;page-break-after:avoid}
.sub{color:#666;font-size:9pt} .pb{page-break-before:always}
table{border-collapse:collapse;width:100%;margin:1.5mm 0 3mm 0;font-size:8pt;page-break-inside:auto} tr{page-break-inside:avoid}
th{background:#1F3A5F;color:#fff;text-align:left;padding:1.2mm 1.4mm;font-weight:600} td{border-bottom:0.5px solid #ccd;padding:1mm 1.4mm;vertical-align:top}
table.small{font-size:7.2pt} .b{padding:0.3mm 1.2mm;border-radius:2px;white-space:nowrap}
.kpi{display:flex;gap:3mm;margin:3mm 0} .kpi div{flex:1;border:1px solid #ccd;border-radius:3px;padding:2mm} .kpi b{display:block;font-size:14pt;color:#1F3A5F}
.find li{margin-bottom:1.6mm} img{width:100%} .note{background:#f4f6f9;border-left:3px solid #1F3A5F;padding:2mm 3mm;margin:2mm 0;font-size:9pt}
'''
H = ['<html><head><meta charset="utf-8"><style>%s</style></head><body>' % CSS]
H.append('<h1>RR27 race car: design-lead package</h1><div class="sub">ICRA 2027 RoboRacer, Seoul | Traxxas Slash 4x4 Ultimate running gear on our rev D plates | camera-only, Jetson Nano B01 + STM32 | 16 December 2026 | companion workbook RR27_Design_Lead_Package_2026-12-16.xlsx (live formulas: edit inputs there)</div>')
H.append('<div class="kpi"><div>Mass (nominal)<b>%s g</b>limit 5,000; range %s-%s</div><div>CG height<b>%.0f mm</b>front %.0f %%, x %.0f, y %.0f</div><div>Rollover<b>%.2f g</b>track 253, roll factor 0.9</div><div>Envelope<b>598 x 298 x 311</b>margins 27 / 28 / 89 mm</div><div>Rules<b>%d pass</b>%d at risk, %d unknown</div></div>' % (
    format(int(M), ','), format(int(LO), ','), format(int(HI), ','), Z, 100 * (162 + X) / 324, X, Y, RO,
    sum(1 for r in P.RULES if r[4].startswith('PASS')), sum(1 for r in P.RULES if r[4].startswith('AT RISK')), sum(1 for r in P.RULES if r[4].startswith('UNKNOWN'))))
H.append('<div class="note"><b>What this is.</b> The engineering package around the car, built from the 16 Dec STEP assembly (re-run for per-part masses and positions), the 95-part collection, the 15 Dec final purchase list and Vehicle Lead Document, the 14 Dec CG/rollover analysis and the General Rules v3.2026-draft. It is the authority the CAD threads take dimensions from (sheet 1). Everything marked EST or VERIFY becomes a measured number in one sitting with the list in section 8. Frame: origin on the ground at mid-wheelbase, x forward, y left, z up, mm.</div>')
H.append('<h2>1. Ten findings</h2><ol class="find">' + ''.join('<li><b>%s</b> %s</li>' % (e(a), e(b)) for a, b in FIND) + '</ol>')

H.append('<h2 class="pb">2. Layout and master dimensions</h2><img src="%s">' % img('layout.png'))
H.append('<p class="sub">Boxes are bounding boxes from the 16 Dec assembly; grey = provisional Slash running gear (Traxxas publishes no CAD). The full table with 73 dimensions and formulas is sheet 1 of the workbook; the controlling ones:</p>')
keys = ['G1', 'G5', 'G6', 'G8', 'G9', 'G11', 'G12', 'P2', 'P3', 'P4', 'P6', 'P9', 'P10', 'P13', 'C3', 'C6', 'C10', 'D2', 'D3', 'B4', 'B5', 'B6', 'B7', 'B8', 'E1', 'E2', 'E3', 'E4', 'E6', 'E7']
dm = {d[0]: d for d in P.DIMS}
H.append(table(['ID', 'Parameter', 'Value', 'Status', 'Note'], [[k, dm[k][2], fmt(vals[k]) + ' ' + dm[k][4], badge(dm[k][5].split()[-1] if 'VERIFY' in dm[k][5] or 'CHANGE' in dm[k][5] else dm[k][5]), dm[k][6]] for k in keys], ['5%', '33%', '10%', '9%', '43%'], 'small'))

H.append('<h2 class="pb">3. Mounting interfaces</h2>')
H.append(table(['ID', 'Interface', 'Fastener', 'Positions (car frame)', 'Hole', 'Notes', 'Status'], [list(r[:6]) + [badge(r[6])] for r in P.IFACES], ['4%', '17%', '15%', '18%', '8%', '30%', '8%'], 'small'))

H.append('<h2 class="pb">4. Mass and CG budget</h2><img src="%s">' % img('mass.png'))
H.append(table(['Subsystem', 'Mass (g)', 'Range (g)', 'Mean height (mm)', 'Share'], sub_rows, ['40%', '13%', '17%', '17%', '13%']))
H.append('<h3>Heaviest 14 lines</h3>' + table(['Item', 'Basis', 'Mass (g)', 'x', 'y', 'z'], [[r['name'], r['basis'], '%.0f' % r['m'], '%.0f' % r['x'], '%.0f' % r['y'], '%.0f' % r['z']] for r in top_rows], ['38%', '38%', '9%', '5%', '5%', '5%'], 'small'))
fr = (162 + X) / 324
CHK = [['Total mass', '%d g' % M, '<= 5,000 g', badge('PASS nominal') if M < 5000 else badge('FAIL')], ['Worst case (all lines high)', '%d g' % HI, '<= 5,000 g', badge('AT RISK')],
       ['CG x / y / z', '%.1f / %.1f / %.1f mm' % (X, Y, Z), 'y near 0', badge('PASS')], ['Front / rear axle load', '%.1f / %.1f %%' % (100 * fr, 100 - 100 * fr), '45-50 % front for a 4WD racer', badge('PASS')],
       ['Rollover threshold t/2h x 0.9', '%.2f g' % RO, '> tyre mu (~1.0 EST)', badge('PASS') if RO > 1 else badge('AT RISK')],
       ['Same with Traxxas 47 mm clearance', '%.2f g (h %.0f mm)' % (st['ro21'], st['h21']), '> 1.0', badge('AT RISK')],
       ['Lateral load transfer per g', '%.0f %% of weight' % (100 * Z / T), 'lower is better', '-'], ['Longitudinal transfer per g', '%.0f %%' % (100 * Z / 324), '-', '-'],
       ['Braking nose-over / wheelie', '%.2f g / %.2f g' % ((162 - X) / Z, (162 + X) / Z), '> 1.2 g', badge('PASS')],
       ['Max side slope before tipping', '%.0f deg' % __import__('math').degrees(__import__('math').atan(T * 0.9 / (2 * Z))), 'track slopes ~15 deg (EST)', badge('PASS')],
       ['IMU offset from CG in plan', '%.0f mm' % (((4 - X) ** 2 + (-34 - Y) ** 2) ** 0.5), 'small (lever-arm terms)', '-']]
H.append('<h3>Checks (live in sheet 3)</h3>' + table(['Check', 'Result', 'Target', 'Status'], CHK, ['35%', '25%', '25%', '15%']))
H.append('<img src="%s"><p class="sub">dz = how much higher the plates sit than in our model; 21 mm is the gap between the published 47 mm ground clearance and our 26 mm plate height. Sprung lines move by dz (Slash running gear by 0.6 dz). Type dz into sheet 3 cell D4 after measuring.</p>' % img('sensitivity.png'))
H.append('<h3>Mass-reduction options</h3>' + table(['Option', 'Saves (EST)', 'Effect', 'Recommendation'], [
    ['Signature box on printed corner clips (no Al posts, PVC top/floor)', '~270 g at z 200', 'CG -6 mm', 'do it'],
    ['Tube mast (7075 15x15x1.5) + camera bar instead of the 6 mm T-plate', '~150 g at z 187', 'CG -3 mm', 'with the CP09 redesign'],
    ['One D435i until V4 (team decision)', '~90 g at z 211', 'CG -2 mm', 'V1-V3'],
    ['FSESC without its alu case, on an Al spreader on CP01', '~200 g (VERIFY)', 'cooler VESC', 'after weighing'],
    ['CP08 3 mm -> 2 mm CF with ribs', '~45 g', 'small', 'only if needed'],
    ['Harness built to the wire schedule', '~70 g', 'small', 'automatic']], ['50%', '17%', '13%', '20%']))

H.append('<h2 class="pb">5. Packaging and serviceability</h2>')
H.append(table(['Task', 'How often', 'What comes off first', 'Time now', 'Rating', 'Fix'], [[r[0], r[1], r[2], r[4], badge(r[5]), r[6]] for r in P.SERVICE], ['14%', '10%', '30%', '8%', '7%', '31%'], 'small'))
H.append('<h3>Thermal</h3>' + table(['Source', 'Heat (EST)', 'Where', 'Cooling now', 'Risk', 'Action'], [list(r[:4]) + [badge(r[4]), r[5]] for r in P.THERMAL], ['12%', '13%', '16%', '15%', '6%', '38%'], 'small'))

H.append('<h2 class="pb">6. Wiring and power</h2><img src="%s">' % img('power_block.png'))
H.append('<h3>Wire schedule</h3><p class="sub">Lengths: route between parts in the assembly x 1.15 + 50 mm loop (EST). Cut 10 % long.</p>')
H.append(table(['Wire', 'Circuit', 'From', 'To', 'Current', 'Gauge', 'mm', 'Protection', 'Notes'], [[w[0], w[1], w[2], w[3], w[5], w[6], P.wlen(*w[4]), w[8], w[10]] for w in P.WIRES], ['4%', '10%', '14%', '15%', '10%', '12%', '4%', '11%', '20%'], 'small'))
H.append('<h3>Fuses</h3>' + table(['Fuse', 'Circuit', 'Rating', 'Load', 'Wire', 'Where'], P.FUSES, None, 'small'))
H.append('<h3>Kill chain</h3>' + table(['Layer', 'Trigger', 'Path', 'Result', 'Time'], P.KILL, ['18%', '20%', '27%', '25%', '10%'], 'small'))
H.append('<h3>Grounding</h3><ol>' + ''.join('<li>%s</li>' % e(g) for g in P.GROUND) + '</ol>')
H.append('<div class="note"><b>Compute power budget:</b> Jetson 10 W + 2 x D435i 7 W + Nucleo/sensors 1 W + fan 1 W + LED 1 W = ~20 W = 4.0 A at 5 V (Nano barrel rating 4 A), ~2.0 A from the 3S compute pack, ~60 min per 2500 mAh pack. All EST until measured.</div>')

H.append('<h2 class="pb">7. Rule compliance matrix</h2><p class="sub">General Rules v3.2026-draft as posted 8 Dec 2026. Competition rules page: every section "To be announced" (github.com/f1tenth/icra2027_race, last commit 8 Dec, re-checked 16 Dec 2026).</p>')
H.append(table(['Ref', 'Rule', 'Our design', 'Value', 'Status', 'Evidence / action'], [list(r[:4]) + [badge(r[4]), r[5]] for r in P.RULES], ['9%', '22%', '17%', '11%', '10%', '31%'], 'small'))

H.append('<h2 class="pb">8. Consolidated VERIFY list (one sitting)</h2><p class="sub">%d checks merged from the parts collection (69), the final purchase list, the CG analysis, the 16 Dec assembly and this package. Work station by station: %s. Results go into sheet 7 of the workbook.</p>' % (len(VR), '; '.join('%s %s' % (s[0], s[1]) for s in V.STATIONS)))
for s in V.STATIONS:
    rr = [r for r in VR if r['st'] == s[0]]
    H.append('<h3>Station %s: %s <span class="sub">(%d checks; tools: %s)</span></h3>' % (s[0], e(s[1]), len(rr), e(s[2])))
    H.append(table(['#', 'What', 'How', 'Expected', 'Feeds', 'Measured'], [[r['n'], r['item'], r['how'], r['exp'], r['feeds'], ''] for r in rr], ['5%', '24%', '33%', '14%', '14%', '10%'], 'small'))

H.append('<h2 class="pb">9. Where the earlier documents disagree</h2>')
H.append(table(['Topic', 'Source A', 'Source B', 'This package uses', 'Settled by'], V.CONFLICTS, ['14%', '22%', '22%', '30%', '12%'], 'small'))
H.append('<h2>10. Hand-off to the CAD and body threads</h2><ol>' + ''.join('<li>%s</li>' % e(x) for x in [
    'Take every dimension from sheet 1; when a VERIFY number is measured, change it there first.',
    'CP08: Jetson Nano 86 x 58 M2.5 holes at (-21/65, 17/75); delete the Orin and CamArray HAT holes; keep 15 mm air above the fan.',
    'CP09: D435i 2 x M3 (45 mm) per camera, bar wide enough for 2 x 90 mm cameras at +/-60 (or decide a new camera height first); consider the tube mast (-150 g).',
    'CP13: pocket 25.4 x 22.9 for the Adafruit BNO085, and mount rigid (team decision) unless the team keeps the isolators.',
    'Battery posts 38 mm (after the pack is measured), thumb-screw strap.',
    'Signature box: 126 x 126 outer, vent slots < 5 mm wide, top or rear panel removable without disturbing the electronics; or move the VESC to CP01.',
    'New parts: box shelf on clips, URM37 bracket, S1 collar (bore = measured shaft OD + 0.1), S2 bracket after the real transmission is seen.',
    'Body shell: matte light colour (rule on reflectivity), keep inside 298 mm width and 598 mm length, air inlet over the Jetson fan, opening at the rear underside, budget 150 g.',
]) + '</ol>')
H.append('</body></html>')
open(OUT + '/RR27_Design_Lead_Dossier_2026-12-16.html', 'w').write('\n'.join(H))

import subprocess
JS = """const {chromium}=require('playwright');(async()=>{const b=await chromium.launch();const p=await b.newPage();
await p.goto('file://'+process.argv[2]);await p.waitForTimeout(500);
await p.pdf({path:process.argv[3],format:'A4',printBackground:true,displayHeaderFooter:true,headerTemplate:'<div></div>',
footerTemplate:'<div style="font-size:7pt;width:100%;text-align:center;color:#888">RR27 design-lead package, 16 Dec 2026 - page <span class=pageNumber></span> of <span class=totalPages></span></div>',
margin:{top:'14mm',bottom:'14mm',left:'12mm',right:'12mm'}});await b.close();})();"""
open(OUT + '/pdf.js', 'w').write(JS)
subprocess.run(['node', OUT + '/pdf.js', os.path.abspath(OUT + '/RR27_Design_Lead_Dossier_2026-12-16.html'), os.path.abspath(OUT + '/RR27_Design_Lead_Dossier_2026-12-16.pdf')], check=True)
print('ok')
