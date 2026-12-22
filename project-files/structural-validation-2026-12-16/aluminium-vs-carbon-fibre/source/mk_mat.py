"""Build the aluminium vs carbon fibre report (PDF) and workbook (xlsx). python mk_mat.py OUTDIR"""
import sys, os, html, subprocess
import matcmp as X, calc as C
from openpyxl import Workbook
from openpyxl.styles import Font, PatternFill, Alignment
from openpyxl.utils import get_column_letter

OUT = sys.argv[1]; os.makedirs(OUT, exist_ok=True)
TAG = 'RR27_Aluminium_vs_CarbonFibre_2026-12-16'
e = html.escape
PL = X.plate_rows(); C1 = X.cp01_checks(); SP = X.spine_rows()

# mass / CG of three builds, relative to the design-lead CAD (CF plates + 7075 6 mm mast)
REC = [(+147, 28), (SP[2]['mass'] - 190, 190)]                       # 7075 CP01, CF square tube spine
ALL_AL = [(+236, 28), (+55, 87), (+114, 101), (+29, 198), (SP[1]['mass'] - 190, 190)]
ALL_CF = [(-3, 28), (SP[2]['mass'] - 190, 190)]                        # CF QI bottom + CF spine
BUILDS = [('Design-lead CAD as drawn (CF plates, 7075 plate mast)', []), ('RECOMMENDED: 7075 bottom, CF decks/box, CF tube spine', REC),
          ('All aluminium (6061 4 mm bottom, 2.5/3 mm decks, 2020 spine)', ALL_AL), ('All carbon fibre (QI bottom, CF tube spine)', ALL_CF)]
BROWS = []
for lab, ch in BUILDS:
    m, z, ro = X.car_variant(ch)
    BROWS.append((lab, '%.0f' % m, '%+.0f' % (m - X.M_CAR), '%.1f' % z, '%.2f' % ro, '%.0f' % (5000 - m)))

# ------------------------------------------------------------------ xlsx
wb = Workbook(); H = Font(bold=True, color='FFFFFF'); HF = PatternFill('solid', fgColor='1F3864')
def sheet(name, cols, rows, widths, first=False):
    ws = wb.active if first else wb.create_sheet(); ws.title = name; ws.append(cols)
    for c in ws[1]: c.font = H; c.fill = HF; c.alignment = Alignment(wrap_text=True, vertical='top')
    for r in rows: ws.append(list(r))
    for i, w in enumerate(widths): ws.column_dimensions[get_column_letter(i + 1)].width = w
    for row in ws.iter_rows(min_row=2):
        for c in row: c.alignment = Alignment(wrap_text=True, vertical='top')
    ws.freeze_panes = 'A2'; return ws
sheet('1 Verdict', ['Part', 'Use', 'Why', 'Runner-up'], X.VERDICT, [30, 40, 100, 34], first=True)
sheet('2 Builds', ['Build', 'Mass g', 'vs CAD g', 'CG z mm', 'Rollover g', 'Margin to 5 kg g'], BROWS, [60, 10, 10, 10, 10, 14])
sheet('3 Materials', ['Key', 'Material', 'E GPa (0/90)', 'E GPa (45)', 'G GPa', 'Density', 'Strength MPa (yield Al / ultimate CF)', 'Strength at 45', 'Fatigue MPa', 'Elongation %', 'k W/mK', 'Max C', 'Tappable', 'Cost', 'Source'],
      [(k, m['name'], m['E'], m['E45'], m['G'], m['rho'], m['s'], m['s45'], m['fat'], m['elong'], m['k'], m['tmax'], 'yes' if m['tap'] else 'no', m['cost'], m['src']) for k, m in X.MATS.items()],
      [8, 34, 9, 9, 7, 8, 12, 10, 9, 9, 7, 7, 8, 40, 60])
sheet('4 Plates', ['Part', 'Option', 'Thickness', 'Mass g', 'vs CF ref g', 'Height z', 'Bending stiffness vs CF ref (E t^3)', 'Twist stiffness vs CF ref (G t^3)'],
      [(r['part'], r['opt'], r['t'], round(r['mass']), round(r['dm']), r['z'], round(r['bend'], 2), round(r['twist'], 2)) for r in PL], [9, 16, 9, 9, 10, 8, 16, 16])
sheet('5 CP01 checks', ['Option', 'Sandwich stress at 45 g MPa', 'Landing fatigue SF', 'Point strike stress MPa', 'Strike SF', 't needed for SF 1 mm', 'Failure mode'],
      [(r['opt'], round(r['s_sand'], 1), round(r['sf_sand'], 1), round(r['s_strike']), round(r['sf_strike'], 2), round(r['treq'], 2), r['mode']) for r in C1], [16, 14, 12, 14, 10, 14, 34])
sheet('6 Camera spine', ['Option', 'First mode Hz (need 150)', 'Mass g', 'Note'], [(r['opt'], round(r['f']), round(r['mass']), r['note']) for r in SP], [40, 14, 9, 70])
sheet('7 Material tests', ['ID', 'Test', 'How', 'Measure', 'Pass / use'], X.MAT_TESTS, [5, 26, 70, 34, 44])
sheet('8 Software', ['Software', 'Cost / licence', 'What it is for', 'Tests', 'Link'], X.SOFTWARE, [36, 24, 70, 22, 50])
wb.save(os.path.join(OUT, TAG + '.xlsx'))

# ------------------------------------------------------------------ report
def tbl(cols, rows, cls='small'):
    h = '<table class="%s"><thead><tr>%s</tr></thead><tbody>' % (cls, ''.join('<th>%s</th>' % e(c) for c in cols))
    for r in rows: h += '<tr>' + ''.join('<td>%s</td>' % e(str(x)) for x in r) + '</tr>'
    return h + '</tbody></table>'
b = []
b.append('<div class="cover"><div class="kicker">AU RoboRacer · ICRA 2027 · RR27 race car</div><h1>Aluminium vs carbon fibre</h1><div class="sub">Part-by-part comparison on the car\'s load cases, final verdict, test plan and the software to install</div><div class="meta">16 Dec 2026 · companion to "Strength and load validation" · estimates until the material tests M1-M6 are done</div></div>')
b.append('<h2>1. Final verdict</h2><p><b>Use aluminium where the part touches the ground, gets hot, needs threads or takes repeated impacts. Use carbon fibre where the part sits high and only needs stiffness for its weight.</b> In practice: a 7075-T6 bottom plate; carbon-fibre top deck, electronics deck and box plates; a carbon-fibre square-tube camera spine; and 6061 for the motor mount, VESC tray and every small machined block. This matches what proven 1/10 off-road race buggies use (7075 chassis, CF upper decks and towers). The recommended build weighs about the same as the CAD (+15 g), but its CG is 4.7 mm lower and its rollover limit rises from 1.24 to 1.30 g. An all-aluminium car would be 96 g OVER the 5 kg limit.</p>')
b.append(tbl(['Part', 'Use', 'Why', 'Runner-up'], X.VERDICT, 'verdict'))
b.append('<h2>2. What each build does to the car</h2>' + tbl(['Build', 'Mass g', 'vs CAD g', 'CG z mm', 'Rollover g', 'Margin to 5 kg'], BROWS) +
         '<p>The all-aluminium car adds about 0.37 kg and breaks the 5 kg limit (the design-lead package already rates weight AT RISK). The all-CF car is the lightest, but its bottom plate is brittle on an off-road track. The recommended mix puts the heavy, tough material at the bottom where it also lowers the CG, and the light material up high.</p>')
b.append('<h2>3. The materials, honestly</h2>' + tbl(['Material', 'E 0/90', 'E 45', 'G', 'Density', 'Strength', 'At 45', 'Fatigue', 'Elong. %', 'k W/mK', 'Max C', 'Tap'],
         [(m['name'], m['E'], m['E45'], m['G'], m['rho'], m['s'], m['s45'], m['fat'], m['elong'], m['k'], m['tmax'], 'yes' if m['tap'] else 'no') for m in X.MATS.values()]))
b.append('''<ul><li><b>Stiffness per weight (plates):</b> plate bending stiffness goes with E t<sup>3</sup>, and mass with density x t. For the same mass, CF 0/90 is about 3.8x stiffer in bending than aluminium (E/&rho;<sup>3</sup>: 13.4 vs 3.5). This is CF's real advantage.</li>
<li><b>Twist:</b> cheap 3K twill sheet is all 0/90. Its in-plane shear modulus is only about 4.5 GPa, against 26 GPa for aluminium, so <b>at the same thickness 0/90 CF is about 6x floppier in twist</b>. Quasi-isotropic sheet (with &plusmn;45 plies) closes most of the gap. Ask the seller for the layup, or measure it with test M2 or M3.</li>
<li><b>Strength:</b> CF's 600 MPa (along the fibres) is above 7075's 503 MPa yield. But CF has no yield: at its limit it cracks. After an impact it can hold hidden delamination that cuts its compression strength by 40-60%, and that damage does not show from the top.</li>
<li><b>Toughness and repair:</b> aluminium stretches 11-12% before breaking, so it dents, warns you and can be straightened. CF stretches 1-4% and is replaced.</li>
<li><b>Heat:</b> CF's epoxy Tg is about 80 C (Easy Composites sheet), the same as the motor can temperature, and CF conducts heat about 30x worse than aluminium. So nothing CF goes near the motor or the VESC.</li>
<li><b>Threads:</b> aluminium can be tapped M3 directly, which suits the 20 mm grid. CF cannot be tapped: it needs nuts, nut rails or bonded inserts.</li>
<li><b>Electricity:</b> both conduct. Insulate every board from a CF or Al deck with nylon standoffs and Kapton tape. CF touching bare aluminium in damp conditions corrodes the aluminium, so use anodised Al or nylon washers where they meet.</li>
<li><b>Cost in India:</b> a 300 x 200 x 3 mm 3K CF sheet is listed at Rs 10,900 imported (cart2india, Dec 2026). The same 6061 sheet is about 0.5 kg, so roughly Rs 250-300 of metal plus cutting. CF also needs diamond tooling and dust extraction to cut safely (the dust is conductive and harmful to breathe).</li></ul>''')
b.append('<h2>4. Plate options, mass and stiffness</h2><p>Plate areas come from the 16 Dec CAD volumes. The reference for each part is CF 0/90 at its CAD thickness (= 1.00).</p>' +
         tbl(['Part', 'Option', 't mm', 'Mass g', 'vs CF ref', 'z mm', 'Bending x', 'Twist x'],
             [(r['part'], r['opt'], r['t'], round(r['mass']), '%+.0f' % r['dm'], r['z'], '%.2f' % r['bend'], '%.2f' % r['twist']) for r in PL]))
b.append('<h2>5. Bottom plate CP01 on the load cases</h2><p><b>Sandwich bending.</b> CP01 and CP02, tied by the posts about 60 mm apart, act as one beam over the 324 mm wheelbase. At the 45 g bottom-out with 4.2 kg sprung, the bending moment is %.0f N.m. Every option stays under 6 MPa, so global strength is never the problem, provided all 5 posts are fitted.</p>'
         '<p><b>Point strike.</b> In the 45 g bottom-out on a ramp edge, the whole car lands on one 20 mm point midway between two posts (a 124 mm span, 80 mm effective width). This case is conservative.</p>' % (C1[0]['Mb'] / 1000) +
         tbl(['Option', 'Sandwich MPa', 'Landing fatigue SF', 'Strike MPa', 'Strike SF', 't for SF 1', 'What happens'],
             [(r['opt'], '%.1f' % r['s_sand'], '%.0f' % r['sf_sand'], '%.0f' % r['s_strike'], '%.2f' % r['sf_strike'], '%.2f' % r['treq'], r['mode']) for r in C1]) +
         '<p>On static numbers, 3 mm CF (SF 1.05-1.13) and 3 mm 7075 (SF 0.88, a small permanent dent) are nearly a tie, and 6061 needs 4.3 mm. The choice is made by the failure mode. The bottom plate will be hit hundreds of times. 7075 dents a little and can be straightened in a vice. CF collects hidden delamination and then fails suddenly, possibly mid-race. 7075 is also 6x stiffer in twist than 0/90 CF, tappable, and its extra 147 g lowers the CG.</p>')
b.append('<h2>6. Camera spine</h2>' + tbl(['Option', 'First mode Hz (need 150)', 'Mass g', 'Note'], [(r['opt'], '%.0f' % r['f'], '%.0f' % r['mass'], r['note']) for r in SP]) +
         '<p>Every option clears 150 Hz. The highest mass on the car decides it: the 20 mm CF square tube gives 502 Hz at about 58 g. Fallback: 6061 square tube 20x20x1.5 (393 Hz, 78 g), which is cheap and easy to get. The round CF tube is lightest but lets the cameras rotate unless it is keyed.</p>')
b.append('<h2>7. Test it yourself: material tests M1-M6</h2><p>Buy one small sheet of each candidate first: 6061 3 mm, 7075 3 mm and the exact CF sheet you would buy. These quick tests settle the numbers that matter. Then put the measured E and strength into matcmp.py and re-run it.</p>' +
         tbl(['ID', 'Test', 'How', 'Measure', 'Pass / use'], X.MAT_TESTS))
b.append('<h2>8. Software to install</h2>' + tbl(['Software', 'Cost / licence', 'What it is for', 'Tests', 'Link'], X.SOFTWARE) +
         '<p class="note">Minimum set: SolidWorks Simulation (have), Python, Audacity, Tracker, phyphox, VESC Tool and STM32CubeIDE. Add Ansys Student (with ACP) and eLamX2 only if you decide on CF plates and want the layup analysed properly.</p>')
b.append('<h2>Sources</h2><ul class="small"><li>Easy Composites, <a href="https://media.easycomposites.co.uk/datasheets/EC-TDS-High-Strength-Carbon-Sheet.pdf">High Strength Carbon Sheet TDS</a> (QI layup: 644/443 MPa, 47.4/27.1 GPa, 1.47 g/cc, Tg 80 C).</li>'
         '<li>cart2india, <a href="https://www.cart2india.com/sheets/300x200x3mm-carbon-fiber-sheet-panel-plain-weavematte-finish/00000000004389834207">300x200x3 mm 3K CF sheet</a>, Rs 10,900 incl. duty and GST (Dec 2026).</li>'
         '<li>Ansys, <a href="https://www.ansys.com/academic/students/ansys-student">Ansys Student</a> (free for verified students, Mechanical + ACP, 128k nodes, Windows).</li>'
         '<li>TU Dresden, <a href="https://tu-dresden.de/ing/maschinenwesen/ilr/lft/elamx2/elamx?set_language=en">eLamX2</a>. Aluminium properties: ASM / Aerospace Specification Metals data sheets for 6061-T6 and 7075-T6.</li>'
         '<li>Masses, positions and areas: design-lead package massdump (16 Dec 2026); load cases: RR27 strength and load validation (16 Dec 2026, PR #17).</li></ul>')
CSS = open('/tmp/sv/mk_pack.py').read().split("CSS = '''")[1].split("'''")[0] + 'table.verdict td{font-size:7.8pt}'
HP = os.path.join(OUT, TAG + '.html')
open(HP, 'w').write('<!DOCTYPE html><html><head><meta charset="utf-8"><title>RR27 aluminium vs carbon fibre</title><style>%s</style></head><body>%s</body></html>' % (CSS, '\n'.join(b)))
js = '''const {chromium}=require('playwright');(async()=>{const b=await chromium.launch();const p=await b.newPage();await p.goto('file://%s');
await p.pdf({path:'%s',format:'A4',printBackground:true,displayHeaderFooter:true,headerTemplate:'<div></div>',
footerTemplate:'<div style="font-size:7px;width:100%%;text-align:center;color:#888">RR27 aluminium vs carbon fibre · 16 Dec 2026 · page <span class="pageNumber"></span> / <span class="totalPages"></span></div>',margin:{top:'14mm',bottom:'14mm',left:'12mm',right:'12mm'}});await b.close();})();''' % (HP, os.path.join(OUT, TAG + '.pdf'))
open(os.path.join(OUT, 'pdf.js'), 'w').write(js)
subprocess.run(['node', os.path.join(OUT, 'pdf.js')], check=True, timeout=120)
for r in BROWS: print(r)
