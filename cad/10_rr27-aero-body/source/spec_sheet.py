"""One-page spec sheet (A4 landscape PDF) of the controlling dimensions. python3 spec_sheet.py <outdir>"""
import sys, os, json, base64, math
sys.path.insert(0, os.path.dirname(__file__))
import aero_body as A
od = sys.argv[1]
N = json.load(open(os.path.join(od, 'aero_numbers.json'))); C = json.load(open(os.path.join(od, 'checks.json')))
img = base64.b64encode(open(os.path.join(od, 'renders', 'views_2D_side_plan_front.png'), 'rb').read()).decode()
iso = base64.b64encode(open(os.path.join(od, 'renders', 'iso_front_3q.png'), 'rb').read()).decode()
tyre = C['tyre_min_clearance_mm'][0]
d15 = [d for d in N['drag_N'] if d['v'] == 15][0]; l15 = [d for d in N['lift']['table'] if d['v'] == 15][0]
rows = [
    ('Frame', 'Origin on the ground at mid-wheelbase, x forward, y left, z up, mm (same as cad/08 and the design-lead workbook)'),
    ('Body extent', 'x -37 .. +258 (foam bumper ahead to x 314), |y| <= 134, z 40 .. 178 (cover), pod to z 231; car stays 598 x 298 x 311'),
    ('Nose', 'Tip face x 258, z 40-94, half-width 54; top <= 5 mm under the camera lower ray z = 198.5 - 0.675(x-126.5); EVA foam bonds to the face'),
    ('High nose / cowl', 'Underside z 100 for x 112..190 (front arms, links, tower and diff pass UNDER it); half-width 78-80 at tyre height, 94 only near the top (power-blend p 2.5-3); top z 155 at x 190 (tower 152 + 3), 163 at x 170'),
    ('Cover over deck', 'Top z 175-178 for x -37..80 (Jetson fan top 160 + 15 mm air); half-width 96 max; flat open floor line z 46'),
    ('Tail', 'Kamm base at x -37 (half-width 88-90, z 46-176) butting 5 mm into the signature box front face; nothing aft of the box front'),
    ('Side pods', 'x -93..+78, centred y +-108, half-width 27 (bottom) / 22 (top), z 46-106; open nose = duct inlet; L -> VESC box base, R -> motor'),
    ('Front camera pod', 'ONE forward D435i on the centreline, glass at x 126, centre z 211; rim flush with the glass (nothing ahead of it); max section 116 x 39 at x 116-95; tail x 18, 84 x 21 base; plan taper 11.7 deg, top 4 deg; front edge radius ~6'),
    ('Rear camera', 'ONE rearward D435i inside the signature box, glass flush in the box rear face at x -158.5, y 0, centre z 230 (window slot 90.6 x 25.6). Its view clears the rear tower, shocks, bumper and tyres (see checks). URM37 moves below it to z 110-162. Camera compartment above the shelf, baffled from the VESC (D435i rated 0-35 C ambient)'),
    ('Keep-outs', 'Each camera: lower ray 34 deg, upper 32 deg, sides 46.5 deg from its glass edges (depth FOV 87 x 58 + 2 deg pitch + 3 deg margin). Front one pins the nose/cowl tops; the rear one must stay clear of anything added behind the box'),
    ('Pylon', 'NACA 0025, chord 70, LE x 115, z 160-196 exposed above cover ~18 mm; carries the front USB-C lead; bracket inside bolts to the deck'),
    ('Jetson scoop', 'Inlet lip x 84, 44 wide x 13 high (~6 cm2), centre y +46, top z 189; plenum to the 40 mm fan; exhaust gills 2 x 4 slots 4 x 40 at x -30..10 on the shoulders'),
    ('Signature box', '126 x 126 (x -158..-32, |y| 63), z 91-311, vertical edges r <= 3; fully exposed above z 176 and from behind; rear-face openings: camera window z 217-243, URM37 z 110-162, VESC outlet slot 60 x 8 below z 105 (VERIFY with organisers)'),
    ('Clearances (checked)', 'Tyre envelope (R 55.5, +-25 deg lock, +35 bump front / +40 rear) min gap %.1f mm; front keep-out: 0 body points inside, min %.1f mm under the lower ray; rear keep-out: rear chassis min %.1f mm under its lower ray' % (tyre['gap'], C['keepout_min_gap_below_lower_ray_main_body_mm'], C['rear_view_min_gap_mm']['gap'])),
    ('Material / mass', 'Vacuum-formed polycarbonate 0.5 mm (pod 0.5 mm, pylon printed skin): %d g est. vs 150 g budget. Finish: light matte (rule: no mirror / IR-absorbing paint)' % N['mass_g_EST']['total']),
    ('Mounting', 'Stock Slash front body post (x 183, top z 186) must be cut to <= z 150 or removed; 4 magnets / clips on deck standoffs; quick-release for battery access'),
]
html = f'''<!DOCTYPE html><html><head><meta charset="utf-8"><style>
@page {{ size: A4 landscape; margin: 8mm; }}
body {{ font-family: Arial, Helvetica, sans-serif; font-size: 7.6pt; margin: 0; color: #111; }}
h1 {{ font-size: 13pt; margin: 0 0 2px 0; }} .sub {{ color: #555; font-size: 8pt; margin-bottom: 4px; }}
.wrap {{ display: flex; gap: 8px; }} .l {{ width: 36%; }} .r {{ width: 64%; }}
table {{ border-collapse: collapse; width: 100%; }} td, th {{ border: 1px solid #bbb; padding: 2px 4px; vertical-align: top; }}
th {{ background: #eef1f5; text-align: left; }} td.k {{ font-weight: bold; width: 18%; background: #fafafa; }}
.kpi {{ display: flex; gap: 4px; margin: 4px 0; }} .kpi div {{ flex: 1; border: 1px solid #ccd; border-radius: 3px; padding: 3px; text-align: center; }}
.kpi b {{ display: block; font-size: 11pt; }} img {{ width: 100%; }} .note {{ font-size: 7.2pt; color: #444; }}
</style></head><body>
<h1>RR27 aero body shell - controlling dimensions (rev B, 16 Dec 2026: one camera forward, one rearward)</h1>
<div class="sub">ICRA 2027 RoboRacer car on Traxxas Slash 4x4 Ultimate. Master geometry: <b>RR27_aero_body_ALL.step</b> + section curves <b>sections_sldcrv/*.sldcrv</b> (SolidWorks: Insert > Curve > Curve Through XYZ Points, then Lofted Surface / Boss). Edit <b>aero_body.py</b> station tables and re-run to change it.</div>
<div class="kpi">
<div><b>{N['speed']['v_noload_3S_stock_mps']} m/s</b>no-load top speed, 3S, stock 11.82:1 (COMP)</div>
<div><b>{N['CdA_faired_m2_EST']:.3f} m2</b>CdA faired vs {N['CdA_baseline_m2_EST']:.3f} today (EST +-30 %)</div>
<div><b>{d15['faired']} N / {d15['power_faired_W']:.0f} W</b>drag / power at 15 m/s (base {d15['base']} N)</div>
<div><b>{l15['lift_N']:+.1f} N</b>lift at 15 m/s = {l15['pct_weight']} % of weight (EST, target ~0)</div>
<div><b>{N['mass_g_EST']['total']} g</b>body mass est. (budget 150)</div>
</div>
<div class="wrap"><div class="l"><img src="data:image/png;base64,{img}"></div>
<div class="r"><table>{''.join(f'<tr><td class="k">{k}</td><td>{v}</td></tr>' for k, v in rows)}</table>
<div style="display:flex; gap:6px; margin-top:4px"><img src="data:image/png;base64,{iso}" style="height:205px; width:auto">
<div class="note"><b>Why the body is shaped like this:</b> at the speeds this car really reaches (corners 2-4 m/s, straights 8-16 m/s) every aero force is under ~5 % of the car's weight, so the shell is designed for (1) zero net lift and no nose-up moment over crests, (2) an unobstructed view for both cameras, (3) cooling the Jetson, VESC and motor, (4) protecting the electronics, (5) staying inside a 150 g budget, and only then for drag. Downforce devices (wing, diffuser) are deliberately NOT used: under 1.5 N in any corner, and a ground-effect floor would ground out on the 3D track. Estimates (EST) are reference-based (Hoerner, Hucho); COMP values are computed from the geometry. Full study: RR27_aero_study.md.</div></div>
</div></div></body></html>'''
open(os.path.join(od, 'spec_sheet.html'), 'w').write(html)
print('ok')
