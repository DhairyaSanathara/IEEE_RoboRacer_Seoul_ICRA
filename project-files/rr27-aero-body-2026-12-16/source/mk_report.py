"""Writes RR27_aero_study.md (the full study) from aero_numbers.json + checks.json. python3 mk_report.py <outdir>"""
import sys, os, json
sys.path.insert(0, os.path.dirname(__file__))
import aero_body as A
od = sys.argv[1]
N = json.load(open(os.path.join(od, 'aero_numbers.json'))); C = json.load(open(os.path.join(od, 'checks.json')))
dr = {d['v']: d for d in N['drag_N']}; li = {d['v']: d for d in N['lift']['table']}
tyre = C['tyre_min_clearance_mm'][0]
def tab(rows, head):
    return '\n'.join(['| ' + ' | '.join(head) + ' |', '|' + '---|' * len(head)] + ['| ' + ' | '.join(str(c) for c in r) + ' |' for r in rows])

md = f"""# RR27 aero body shell: design study (rev B, 16 Dec 2026)

ICRA 2027 RoboRacer car on the Traxxas Slash 4x4 Ultimate, camera-only: **one RealSense D435i looking forward and one looking rearward** (Sd, 16 Dec), Jetson Nano B01, FSESC 6.7 PRO in the signature box. Rev B replaces rev A's two forward cameras. This study defines the body's shape and the evidence for it. The editable SolidWorks car is built in the thread "Build editable realistic car in SolidWorks"; it mates these surfaces in.

**Labels used below.** COMP = computed from the geometry or from physics. EST = an estimate from reference data (Hoerner *Fluid-Dynamic Drag*, Hucho *Aerodynamics of Road Vehicles*, published RC and wheel data), good to roughly +/-30 %. No CFD was run (see section 8).

## 1. The answer in one paragraph

At the speeds this car really reaches, aerodynamic forces are small. Corners on a 1-1.5 m wide track are taken at 2-4 m/s, where the dynamic pressure is under 10 Pa. Straights reach 10-16 m/s. Even at 15 m/s, drag is about {dr[15]['faired']} N and lift about {li[15]['lift_N']:+.1f} N, against a car weight of about 46 N. So the shell is **not** a downforce device, and drag reduction buys only hundredths of a second per straight. It is designed, in this order, for:
1. zero net lift and no nose-up pitching over crests and jumps on the 3D track,
2. an unobstructed view for both cameras (nothing enters either camera's depth field of view),
3. cooling the Jetson, VESC and motor with ducted ram air,
4. protecting the electronics from hits and dust,
5. a mass inside the design lead's 150 g allowance (the car is ~4.72 kg against a 5 kg limit),
6. and only then low drag. The faired car still has about one third less drag area than today's bare car.

## 2. Speed range (COMP)

- Motor Velineon 3500 Kv on 3S (11.1 V): {N['speed']['motor_noload_rpm']} rpm no-load.
- Traxxas lists the 68277-4 gear ratio as 11.82:1, giving {N['speed']['wheel_noload_rpm']} wheel rpm. With a 111 mm tyre, that is **{N['speed']['v_noload_3S_stock_mps']} m/s no-load**, or {N['speed']['v_noload_4p2V_cell_full_mps']} m/s on a full pack. The 11.82 figure and the tyre diameter are both VERIFY items.
- What the car actually reaches depends on the straights. A simple straight-line model ({N['straight_model']}) gives:

{tab([(s['straight_m'], s['v_end_base'], s['v_end_faired'], s['t_base_s'], s['t_faired_s'], s['saved_s']) for s in N['straight_line']], ['straight (m)', 'exit speed today (m/s)', 'exit speed faired (m/s)', 'time today (s)', 'time faired (s)', 'saved (s)'])}

- Design speeds: **corners 2-4 m/s, typical straight 8-13 m/s, longest straight up to ~16 m/s**. The aero numbers below are given for 3-20 m/s.
- Reynolds number: car length at 10 m/s gives {N['Re_car_10mps']:,} (transitional). The camera pod chord gives {N['Re_pod_10mps']:,} (laminar). Laminar separation is likely on the pod and nose shoulders, so generous radii matter more than fine shape.

## 3. Body concept and controlling dimensions

Car frame: origin on the ground at mid-wheelbase, x forward, y left, z up, mm. All values are in the STEP and the station table (`RR27_aero_stations.csv`).

{tab([(r['group'], r['x'], r['y_centre'], r['half_w_bottom'], r['half_w_top'], r['z_bottom'], r['z_top'], r['exp_top'], r['exp_bottom'], r['width_blend_p']) for r in __import__('csv').DictReader(open(os.path.join(od, 'RR27_aero_stations.csv')))], ['part', 'x', 'y centre', 'half-w bottom', 'half-w top', 'z bottom', 'z top', 'n top', 'n bottom', 'p'])}

Each station is a superellipse section. `n` sets how square the section is (2 = ellipse, 6 = nearly rectangular with rounded corners). The half-width blends from bottom to top with power `p`.

**Nose.** The tip face at x 258 spans z 40-94 and is 108 wide; the EVA bumper (at least 50 mm, a rule) bonds ahead of it to x 314. The nose top climbs at 34 deg so that it stays at least 5 mm under the cameras' lower view ray (z = 198.5 - 0.675(x - 126.5)). The 34 deg slope also gives the nose a small downward pressure load that counters body lift.

**High nose and cowl (x 112-210).** The underside is at z 100, so the front A-arms, steering links, camber links, diff and tower all pass **under** the body instead of through slots. The cowl is narrow at tyre height (half-width 78-80), which keeps it clear of the front tyre at 25 deg lock and 35 mm bump. It widens only at the top (half-width 94), where it must cover the front shock tower (top z 152, half-width 82). The cowl top at x 190 is 155: just over the tower, and just under the camera ray. Those three constraints meet here, which makes this the tightest spot on the car.

**Cover (x -37 to 100).** The cover top is z 175-178, so the Jetson fan (top z 160) has 15 mm of air above it. The half-width is up to 96. The lower edge runs at z 46 and the shell is open underneath; the stock tub is the floor.

**Tail.** The tail ends in a Kamm base at x -37, 5 mm into the signature box's front face. Nothing is faired behind or around the box, so it stays fully exposed. The rear suspension and the rear tower stay uncovered.

**Side pods (x -93 to 78, y centre +/-108).** The pods are 54 wide and run z 46-106, sitting in the front tyres' wake. They do three jobs: they clean the tyre wake along the sides, they house the cooling ducts (left pod to the VESC box, right pod to the motor), and they give side-impact protection to the battery bays.

**Front camera pod.** It carries one D435i on the centreline: glass at x 126, centre z 211, y 0. The rim is flush with the glass, so nothing sits ahead of it. The maximum section is 116 x 39: the 90 mm camera, a right-angle USB-C plug on one end, and the walls. The plan taper is 11.7 deg and the top taper 4 deg, both under the ~12-15 deg separation limit. The tail is at x 18, with an 84 x 21 base. The pod is now half as wide as rev A's twin-camera pod, which halves its drag and skin mass.
- Height is unchanged: the camera still has to look over the 34 deg nose, so it stays at z 211.
- The front keep-out still pins the nose and cowl tops. A single centred frustum at the cowl (x 190) is wider than the cowl, so the constraint is the same as before.

**Rear camera.** One D435i looks backward from **inside the signature box**. Its glass sits flush in the box's rear face at x -158.5, y 0, centre z 230, behind a 90.6 x 25.6 slot. The box already has to exist, and it is the stiffest, best-protected and highest structure at the back of the car, so it becomes the rear camera housing. This choice was compared with two alternatives:
- *On top of the box (z ~325):* the best view, but it raises the CG about 3.5 mm. It is also the first thing hit in a rollover, and it shakes on the tall box.
- *On the pod tail, looking back over the box:* the box blocks the whole view.

Points about the in-box position:
- Its lower view ray clears the rear shock tower top, the shocks, the rear bumper and the rear tyres at full bump; see section 4 for the numbers. The camera must sit at z 225 or higher: at z 211 the lower ray only just clears the rear tower top (165).
- The box's rear face sits in the car's separated wake, so the window costs no drag.
- In off-road running the wake recirculates dust onto that glass. Wipe it between runs and check the depth fill rate before each run.
- The URM37 moves below the window to z 110-162. The VESC outlet stays below z 105.
- **Heat:** the D435i is rated for 0-35 C ambient, and the VESC sits in the same box. Separate the camera compartment from the VESC with the shelf as a baffle. Duct the VESC air in at the box base and out of the low rear slot, so hot air never passes the camera.
- Mount the camera bracket to the box's aluminium corner posts (or to the deck through them), not to the PVC-foam panels, so it does not vibrate.
- The USB-C lead goes forward through the box's front face into the cover, to the Jetson.

**Pylon.** A NACA 0025 section, 70 mm chord, about 18 mm exposed between the cover and the pod. It carries the front camera's USB-C lead; the D435i port is on the end face, so use right-angle plugs. The camera bracket inside it bolts to the deck: it is structure, not body.

**Jetson scoop.** A raised inlet, 44 x 13 mm (about 6 cm2), at x 84, centred on the fan (y +46), with its top at z 189, under the pod. It feeds a plenum over the 40 mm fan. Exhaust is through 2 x 4 gills, each 4 x 40 mm (12.8 cm2), on the cover shoulders at x -30 to 10. This is a low-pressure region, and the exhaust area is twice the inlet area. Cut the gills in SolidWorks after shelling.

**Signature box.** 126 x 126 mm outside, which is the design lead's recommendation (3 mm margin each side on the 120 rule), at x -158 to -32, z 91-311. Vertical edges r <= 3, kept square so it reads as a 12 x 12 cm box. The rear face has three openings: the rear camera window (z 217-243), the URM37 (z 110-162) and the VESC outlet slot (60 x 8 mm, below z 105). VERIFY with the organisers that openings in the rear face are acceptable; the side walls stay solid over the full 100-300 band.

**Finish.** Light matte colour, painted inside the polycarbonate. The draft rules forbid finishes that stop other cars detecting this car, so no mirror, chrome or IR-absorbing black. Matte black only on the camera bezel, to cut reflections into the lenses.

## 4. Clearance checks (COMP, against the cad/08 assembly)

- **Tyres.** The front tyre envelope (R 55.5, width 43) was swept from -25 to +25 deg of lock at -20 to +35 mm of bump; the rear from -20 to +40 mm. Minimum gap to the body: **{tyre['gap']} mm** ({tyre['wheel']}, steer {tyre['steer']} deg, bump {tyre['bump']} mm, at x {tyre['body_point'][0]} y {tyre['body_point'][1]} z {tyre['body_point'][2]}).
- **Camera view.** One keep-out frustum per camera, each starting at its D435i glass edges: lower ray 34 deg, upper 32 deg, sides 46.5 deg. That is the depth FOV of 87 x 58 deg, plus 2 deg pitch-down allowance, plus 3 deg margin. Body points inside: {sum(C['keepout_points_inside'].values())}. Front camera: minimum body gap under its lower ray (which already includes the 3 deg margin) is {C['keepout_min_gap_below_lower_ray_main_body_mm']} mm. Rear camera: the closest rear chassis point is {C['rear_view_min_gap_mm']['gap']} mm under its lower ray, at {C['rear_view_min_gap_mm']['at']}. Chassis parts inside either keep-out (excluding parts being replaced): front {len(C['chassis_points_in_camera_keepout']['front'])} (the stock front body post and its clip, which must be cut down anyway), rear {len(C['chassis_points_in_camera_keepout']['rear'])}.
  - If the front camera is pitched down more than 2 deg, it sees the **stock front shock tower top**, with or without a body. That is a chassis limit. To pitch further, raise the pod about 1.1 mm per extra degree.
- **Parts through the skin** (checked with 60 sample points per part, above the shell's open lower edge):
  - Old T-mast CP09, old signature-box panels and the old CP08 deck outline cross the skin. All three are being replaced, so they are not body problems.
  - Front shock bodies: 2 sample points at x 178-181, |y| 79, z 111-117 sit on the cowl's lower edge. Trim a 5 mm relief in the edge there.
  - Jetson board corner (x -28, y 86, z 110): 2 points within ~1 mm of the cover's lower corner. Check after the deck redesign.
  - **Stock front body post** (x 183-187, |y| < 12, z 150-186) and its clip pin (z 155-161) go through the cowl top. Cut the post to z <= 150 or remove it, and mount the shell with magnets or clips on the deck standoffs.
  - The new CP08 deck outline must fit inside the body: |y| <= 88 for x -32 to 95, |y| <= 70 for x > 100.
- **Envelope.** The body spans {C['body_envelope_mm']['min']} to {C['body_envelope_mm']['max']}. The car stays 598 x 298 x 311 mm (rules: 511-625, 266-326, <= 400).

## 5. Drag, lift and power

### Frontal area (COMP, rasterised projection of the geometry)
{tab([(k.replace('_COMP', ''), v) for k, v in N['frontal_area_m2'].items()], ['what', 'area (m2)'])}

The faired car has slightly **more** frontal area than today's bare car, because the pods and cover fill the gaps between parts. It has much less drag because the shapes are rounded instead of bluff.

### Drag build-up (areas COMP, coefficients EST)
Faired car:
{tab([(i['item'], i['area_m2'], i['Cd'], i['CdA_m2'], i['source']) for i in N['drag_buildup_faired']], ['component', 'area m2', 'Cd', 'CdA m2', 'basis'])}

Today's car (cad/08 assembly, bare):
{tab([(i['item'], i['area_m2'], i['Cd'], i['CdA_m2']) for i in N['drag_buildup_baseline']], ['component', 'area m2', 'Cd', 'CdA m2'])}

**CdA faired {N['CdA_faired_m2_EST']} m2 against {N['CdA_baseline_m2_EST']} m2 today** (both include +10 % for interference). {N['CdA_uncertainty']}.

{tab([(d['v'], d['q_Pa'], d['base'], d['faired'], d['power_base_W'], d['power_faired_W']) for d in N['drag_N']], ['v (m/s)', 'q (Pa)', 'drag today (N)', 'drag faired (N)', 'power today (W)', 'power faired (W)'])}

### Lift (EST)
The shell has a rounded top over an open floor at 46 mm, with no diffuser, which gives C_L ~ +0.2 on its plan area ({N['body_plan_area_m2_COMP']} m2, COMP). The 34 deg nose ramp contributes C_L ~ -0.45 on its 0.014 m2. Net ClA = {N['lift']['ClA_m2_EST']} m2 of lift:

{tab([(d['v'], d['lift_N'], d['pct_weight']) for d in N['lift']['table']], ['v (m/s)', 'lift (N)', '% of weight'])}

This is small, and most of it sits over the cowl crest near the front axle. The nose ramp pushes down at the same station, so the pitch balance is close to neutral. The real check is a car on a scale in front of a fan, or a coast-down test (VERIFY). If the car lifts its nose over crests, add a 5 mm gurney lip to the nose tip top edge.

## 6. Trade-offs

**Downforce vs drag.** {N['corner_speed_note']}. In that regime:
- a rear wing (240 x 60 mm, C_L 1.2) makes {N['rear_wing_alternative'][0]['downforce_N']} N at 5 m/s and {N['rear_wing_alternative'][3]['downforce_N']} N at 15 m/s;
- a sealed ground-effect floor (C_L -0.35 on 0.11 m2) makes {N['ground_effect_floor_alternative'][0]['downforce_N']} N at 5 m/s, against 46 N of weight.

So there is no useful downforce in corners, where grip matters. A wing adds mass high up and is the first thing broken in a crash. A floor or diffuser needs a stable ride height and would ground out and lose its seal on the 3D track's ramps and bumps. **Decision: no wing, no diffuser. Target zero lift instead.** The stock tub is the flat floor, and the stock rear skid ramp is the only "diffuser".

**Cooling vs drag.** All three ducts together pass {N['cooling_drag'][1]['Ls']} L/s at 10 m/s. Their momentum drag is only {N['cooling_drag'][1]['momentum_drag_N']} N, about 4 % of body drag. Cooling is nearly free at this scale, so the ducts are sized generously:

{tab([(c['item'], c['heat_W'], c['dT_K'], c['need_Ls'], ', '.join(f"{r['v']} m/s: {r['Ls']}" for r in c['ram']), c['design']) for c in N['cooling']], ['heat source', 'heat (W)', 'allowed air rise (K)', 'airflow needed (L/s)', 'ram airflow (L/s)', 'design'])}

- The Jetson fan stays mandatory: the car sits still on the grid and in the pits. The scoop only helps it when moving.
- Fit 0.5 mm stainless mesh on every inlet: the 3D track may throw dust.
- The VESC, sealed in the box with no airflow, would heat-soak. This is the design lead's conflict: the duct plus the outlet slot resolves it, but measure the case temperature after 10 hard laps (VERIFY).

**Camera field of view vs fairing.**
- The pod puts **nothing ahead of the glass**. No transparent window either: the D435i projects IR dots and measures stereo disparity, and a cover would add reflections and stray IR. Intel requires specific cover materials and an air gap for that.
- The pod's blunt front face costs some drag (Cd ~0.42 against ~0.1 for an aerofoil nose). That cost is accepted.
- The cowl and nose are cut down to stay under the lower view ray. That is why the nose is a 34 deg wedge and not a long, low, flat nose.
- Pitching the cameras down more than 2 deg would require raising the pod (see section 4).
- Rear camera: anything added behind the box must stay out of its frustum. That rules out a tail fairing, a boat-tail on the box, a rear wing, an antenna or a tall rear bumper. This is a second reason to leave the back of the car bare.

**Mass vs everything.** The body is estimated at {N['mass_g_EST']['total']} g against the design lead's 150 g allowance:
{tab([(k, v) for k, v in N['mass_g_EST'].items()], ['item', 'g'])}

- The shell uses 0.5 mm polycarbonate, not the 0.75-1 mm of a stock SC body (~190 g).
- Do not print the shell: printed PETG at 1 mm would be 350 g or more.
- In the straight-line model, 350 g of body costs nothing measurable, because the car is traction-limited ({N['straight_line_mass_tradeoff']}). The real risk is the **5 kg rule**, not lap time.

**Signature box vs aero.** The box is the single largest drag item: about one quarter of the faired CdA. An early version of this study added an elliptic nose fairing to the box. It was dropped, because the box must stay exposed and readable as a 12 x 12 cm box to other cars' sensors. The front camera pod, now 116 wide against the 126 box, shields the middle of the box's face. The rear camera adds no drag: it sits in the box's rear face, which is already in the wake.

## 7. How the SolidWorks thread should use this
1. Insert > Assembly > the `RR27_aero_body_ALL.step` parts are in the car frame. Mate the assembly origin to the car origin (ground, mid-wheelbase).
2. For an editable shell: Insert > Curve > Curve Through XYZ Points, once for each `sections_sldcrv/MAIN_*.sldcrv` and `PODL_/PODR_/CAMPOD_/SCOOP_` file. Then Lofted Surface through them in station order. Then Thicken 0.5 mm inward, or Shell the solid and remove the bottom face. Changing a section is done by editing its file, or by editing `aero_body.py` and re-running it.
3. Fillets: 3 mm minimum where the pods meet the body. Pod front rim r 6.
4. Cut the camera windows (slots 90.6 x 25.6 at y +/-60, centre z 211, x 126), the scoop inlet, the gills, the VESC outlet and the pylon pass-through.
5. Body mounts: cut down the stock front post. Four 6 x 3 mm magnets on deck standoffs, plus one rear clip on the box front.

## 8. Why no CFD (yet)
A 3D RANS run of a 0.6 m car at Re 4e5 with rotating wheels and an open underbody needs a fine mesh and a transition model to beat the reference-based estimate. A coarse cloud run would produce precise-looking but unreliable numbers, and the decisions above do not depend on the third digit. If the team wants CFD later, the useful run is OpenFOAM simpleFoam (k-omega SST) on `RR27_aero_body_ALL.step` plus wheels, at 10 m/s, with a moving ground. It should check one thing only: whether the cowl crest separates and lifts the nose. A fan-and-scale test on the real car is cheaper and more convincing.

## 9. VERIFY on the real car (rev B adds the rear-camera checks)
See `VERIFY_aero.md` (same folder).

## Files
`RR27_aero_body_ALL.step` (assembly, car frame), `RR27_AERO_01..04 *.step` (single parts), `RR27_AERO_90_camera_keepout_REFERENCE.step`, `sections_sldcrv/` (SolidWorks curves), `RR27_aero_sections_3D.dxf`, `RR27_aero_sections_2D_sheet.dxf`, `RR27_aero_stations.csv`, `RR27_aero_spec_sheet.pdf`, `renders/`, `aero_numbers.json`, `checks.json`, `source/` (aero_body.py, check.py, aero_calc.py, render.py, export_sections.py, spec_sheet.py, mk_report.py).
"""
open(os.path.join(od, 'RR27_aero_study.md'), 'w').write(md)
print('ok')
