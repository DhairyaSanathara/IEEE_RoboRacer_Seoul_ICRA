# RR27 aero body shell: design study (rev B, 16 Dec 2026)

ICRA 2027 RoboRacer car on the Traxxas Slash 4x4 Ultimate, camera-only: **one RealSense D435i looking forward and one looking rearward** (Sd, 16 Dec), Jetson Nano B01, FSESC 6.7 PRO in the signature box. Rev B replaces rev A's two forward cameras. This study defines the body's shape and the evidence for it. The editable SolidWorks car is built in the thread "Build editable realistic car in SolidWorks"; it mates these surfaces in.

**Labels used below.** COMP = computed from the geometry or from physics. EST = an estimate from reference data (Hoerner *Fluid-Dynamic Drag*, Hucho *Aerodynamics of Road Vehicles*, published RC and wheel data), good to roughly +/-30 %. No CFD was run (see section 8).

## 1. The answer in one paragraph

At the speeds this car really reaches, aerodynamic forces are small. Corners on a 1-1.5 m wide track are taken at 2-4 m/s, where the dynamic pressure is under 10 Pa. Straights reach 10-16 m/s. Even at 15 m/s, drag is about 4.72 N and lift about +1.3 N, against a car weight of about 46 N. So the shell is **not** a downforce device, and drag reduction buys only hundredths of a second per straight. It is designed, in this order, for:
1. zero net lift and no nose-up pitching over crests and jumps on the 3D track,
2. an unobstructed view for both cameras (nothing enters either camera's depth field of view),
3. cooling the Jetson, VESC and motor with ducted ram air,
4. protecting the electronics from hits and dust,
5. a mass inside the design lead's 150 g allowance (the car is ~4.72 kg against a 5 kg limit),
6. and only then low drag. The faired car still has about one third less drag area than today's bare car.

## 2. Speed range (COMP)

- Motor Velineon 3500 Kv on 3S (11.1 V): 38850 rpm no-load.
- Traxxas lists the 68277-4 gear ratio as 11.82:1, giving 3287 wheel rpm. With a 111 mm tyre, that is **19.1 m/s no-load**, or 21.7 m/s on a full pack. The 11.82 figure and the tyre diameter are both VERIFY items.
- What the car actually reaches depends on the straights. A simple straight-line model (from 4 m/s, 400 W at the wheels (Velineon 3500 on 3S, EST), traction 0.6 g, Crr 0.03, 4.85 kg, v capped at 95 % of no-load) gives:

| straight (m) | exit speed today (m/s) | exit speed faired (m/s) | time today (s) | time faired (s) | saved (s) |
|---|---|---|---|---|---|
| 8 | 10.0 | 10.1 | 1.137 | 1.132 | 0.005 |
| 15 | 12.9 | 13.1 | 1.75 | 1.736 | 0.014 |
| 25 | 15.7 | 16.1 | 2.447 | 2.418 | 0.029 |

- Design speeds: **corners 2-4 m/s, typical straight 8-13 m/s, longest straight up to ~16 m/s**. The aero numbers below are given for 3-20 m/s.
- Reynolds number: car length at 10 m/s gives 392,157 (transitional). The camera pod chord gives 71,895 (laminar). Laminar separation is likely on the pod and nose shoulders, so generous radii matter more than fine shape.

## 3. Body concept and controlling dimensions

Car frame: origin on the ground at mid-wheelbase, x forward, y left, z up, mm. All values are in the STEP and the station table (`RR27_aero_stations.csv`).

| part | x | y centre | half-w bottom | half-w top | z bottom | z top | n top | n bottom | p |
|---|---|---|---|---|---|---|---|---|---|
| MAIN | 258.0 | 0.0 | 54.0 | 44.0 | 40.0 | 94.0 | 2.6 | 6.0 | 1.0 |
| MAIN | 245.0 | 0.0 | 60.0 | 50.0 | 40.0 | 104.0 | 2.8 | 6.0 | 1.0 |
| MAIN | 228.0 | 0.0 | 66.0 | 58.0 | 54.0 | 118.0 | 3.0 | 6.0 | 1.0 |
| MAIN | 210.0 | 0.0 | 76.0 | 70.0 | 92.0 | 134.0 | 3.0 | 4.0 | 1.0 |
| MAIN | 190.0 | 0.0 | 78.0 | 94.0 | 100.0 | 155.0 | 5.0 | 8.0 | 3.0 |
| MAIN | 170.0 | 0.0 | 80.0 | 94.0 | 100.0 | 163.0 | 4.6 | 8.0 | 2.5 |
| MAIN | 140.0 | 0.0 | 80.0 | 92.0 | 100.0 | 167.0 | 3.6 | 8.0 | 1.0 |
| MAIN | 112.0 | 0.0 | 75.0 | 92.0 | 100.0 | 170.0 | 3.6 | 4.0 | 1.0 |
| MAIN | 100.0 | 0.0 | 88.0 | 94.0 | 72.0 | 173.0 | 3.8 | 5.0 | 1.0 |
| MAIN | 80.0 | 0.0 | 92.0 | 95.0 | 46.0 | 175.0 | 3.8 | 6.0 | 1.0 |
| MAIN | 25.0 | 0.0 | 96.0 | 96.0 | 46.0 | 178.0 | 4.0 | 6.0 | 1.0 |
| MAIN | -10.0 | 0.0 | 94.0 | 94.0 | 46.0 | 178.0 | 4.0 | 6.0 | 1.0 |
| MAIN | -37.0 | 0.0 | 92.0 | 90.0 | 46.0 | 176.0 | 3.8 | 6.0 | 1.0 |
| PODL | 78.0 | 108.0 | 14.0 | 10.0 | 52.0 | 86.0 | 2.4 | 4.0 | 1.0 |
| PODL | 66.0 | 108.0 | 24.0 | 18.0 | 47.0 | 100.0 | 2.8 | 6.0 | 1.0 |
| PODL | 30.0 | 108.0 | 27.0 | 22.0 | 46.0 | 106.0 | 3.0 | 6.0 | 1.0 |
| PODL | -40.0 | 108.0 | 27.0 | 22.0 | 46.0 | 106.0 | 3.0 | 6.0 | 1.0 |
| PODL | -80.0 | 108.0 | 22.0 | 17.0 | 48.0 | 98.0 | 2.8 | 6.0 | 1.0 |
| PODL | -93.0 | 108.0 | 14.0 | 10.0 | 52.0 | 88.0 | 2.4 | 4.0 | 1.0 |
| PODR | 78.0 | -108.0 | 14.0 | 10.0 | 52.0 | 86.0 | 2.4 | 4.0 | 1.0 |
| PODR | 66.0 | -108.0 | 24.0 | 18.0 | 47.0 | 100.0 | 2.8 | 6.0 | 1.0 |
| PODR | 30.0 | -108.0 | 27.0 | 22.0 | 46.0 | 106.0 | 3.0 | 6.0 | 1.0 |
| PODR | -40.0 | -108.0 | 27.0 | 22.0 | 46.0 | 106.0 | 3.0 | 6.0 | 1.0 |
| PODR | -80.0 | -108.0 | 22.0 | 17.0 | 48.0 | 98.0 | 2.8 | 6.0 | 1.0 |
| PODR | -93.0 | -108.0 | 14.0 | 10.0 | 52.0 | 88.0 | 2.4 | 4.0 | 1.0 |
| CAMPOD | 126.0 | 0.0 | 52.0 | 52.0 | 196.5 | 226.5 | 6.0 | 6.0 | 1.0 |
| CAMPOD | 123.0 | 0.0 | 56.0 | 56.0 | 193.5 | 229.5 | 6.0 | 6.0 | 1.0 |
| CAMPOD | 116.0 | 0.0 | 58.0 | 58.0 | 192.0 | 231.0 | 6.0 | 6.0 | 1.0 |
| CAMPOD | 95.0 | 0.0 | 58.0 | 58.0 | 192.0 | 231.0 | 6.0 | 6.0 | 1.0 |
| CAMPOD | 55.0 | 0.0 | 52.0 | 52.0 | 194.5 | 228.5 | 5.0 | 5.0 | 1.0 |
| CAMPOD | 18.0 | 0.0 | 42.0 | 42.0 | 201.0 | 222.0 | 4.0 | 4.0 | 1.0 |
| SCOOP | 84.0 | 46.0 | 22.0 | 22.0 | 160.0 | 189.0 | 6.0 | 6.0 | 1.0 |
| SCOOP | 60.0 | 46.0 | 23.0 | 23.0 | 160.0 | 189.0 | 6.0 | 6.0 | 1.0 |
| SCOOP | 20.0 | 46.0 | 20.0 | 20.0 | 160.0 | 182.0 | 6.0 | 6.0 | 1.0 |
| SCOOP | -8.0 | 46.0 | 12.0 | 12.0 | 160.0 | 178.0 | 6.0 | 6.0 | 1.0 |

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

- **Tyres.** The front tyre envelope (R 55.5, width 43) was swept from -25 to +25 deg of lock at -20 to +35 mm of bump; the rear from -20 to +40 mm. Minimum gap to the body: **6.4 mm** (front, steer 25 deg, bump 35 mm, at x 134 y 85 z 135).
- **Camera view.** One keep-out frustum per camera, each starting at its D435i glass edges: lower ray 34 deg, upper 32 deg, sides 46.5 deg. That is the depth FOV of 87 x 58 deg, plus 2 deg pitch-down allowance, plus 3 deg margin. Body points inside: 0. Front camera: minimum body gap under its lower ray (which already includes the 3 deg margin) is 0.6 mm. Rear camera: the closest rear chassis point is 22.3 mm under its lower ray, at [-184, 0, 178]. Chassis parts inside either keep-out (excluding parts being replaced): front 2 (the stock front body post and its clip, which must be cut down anyway), rear 0.
  - If the front camera is pitched down more than 2 deg, it sees the **stock front shock tower top**, with or without a body. That is a chassis limit. To pitch further, raise the pod about 1.1 mm per extra degree.
- **Parts through the skin** (checked with 60 sample points per part, above the shell's open lower edge):
  - Old T-mast CP09, old signature-box panels and the old CP08 deck outline cross the skin. All three are being replaced, so they are not body problems.
  - Front shock bodies: 2 sample points at x 178-181, |y| 79, z 111-117 sit on the cowl's lower edge. Trim a 5 mm relief in the edge there.
  - Jetson board corner (x -28, y 86, z 110): 2 points within ~1 mm of the cover's lower corner. Check after the deck redesign.
  - **Stock front body post** (x 183-187, |y| < 12, z 150-186) and its clip pin (z 155-161) go through the cowl top. Cut the post to z <= 150 or remove it, and mount the shell with magnets or clips on the deck standoffs.
  - The new CP08 deck outline must fit inside the body: |y| <= 88 for x -32 to 95, |y| <= 70 for x > 100.
- **Envelope.** The body spans [-158.0, -134.1, 40.0] to [258.0, 133.9, 311.0]. The car stays 598 x 298 x 311 mm (rules: 511-625, 266-326, <= 400).

## 5. Drag, lift and power

### Frontal area (COMP, rasterised projection of the geometry)
| what | area (m2) |
|---|---|
| baseline_assembly | 0.0566 |
| faired_car | 0.0579 |
| body_only | 0.0455 |
| running_gear_outside_body | 0.0257 |

The faired car has slightly **more** frontal area than today's bare car, because the pods and cover fill the gaps between parts. It has much less drag because the shapes are rounded instead of bluff.

### Drag build-up (areas COMP, coefficients EST)
Faired car:
| component | area m2 | Cd | CdA m2 | basis |
|---|---|---|---|---|
| 4 tyres (front exposed, rears ~50 % shielded) | 0.0143 | 0.55 | 0.0079 | Wickern/Wäschle rotating exposed wheel Cd 0.4-0.7 |
| Suspension arms, links, shocks outside body | 0.004 | 0.9 | 0.0036 | bluff cylinders/plates, Hoerner Cd 0.8-1.2, area est |
| Main body + side pods (rounded nose, tail butts into box) | 0.0238 | 0.3 | 0.0071 | road-vehicle-like body near ground, Hucho Cd 0.25-0.40 |
| Front camera pod, one D435i (blunt face r6, l/d 2.8, tapered tail) | 0.0046 | 0.42 | 0.0019 | Hoerner rounded-front short body Cd 0.35-0.55 |
| Pylon NACA 0025 exposed 21 mm | 0.0004 | 0.12 | 0.0 | thick aerofoil at low Re |
| Signature box above cover (exposed, r3 edges) | 0.0168 | 0.7 | 0.0117 | sharp square prism with free end Cd ~0.85, partly shielded by the camera-pod wake (EST) |

Today's car (cad/08 assembly, bare):
| component | area m2 | Cd | CdA m2 |
|---|---|---|---|
| 4 tyres | 0.0143 | 0.55 | 0.0079 |
| Suspension, towers, shocks fully exposed | 0.006 | 0.9 | 0.0054 |
| Bare deck: Jetson, batteries, cables, plates | 0.01 | 0.95 | 0.0095 |
| T-mast + 2 cameras | 0.006 | 1.05 | 0.0063 |
| Signature box, sharp edges, z 90-311 exposed | 0.024 | 0.85 | 0.0204 |

**CdA faired 0.0355 m2 against 0.0544 m2 today** (both include +10 % for interference). +/-30 % on each; the ratio faired/baseline is more reliable than the absolute values.

| v (m/s) | q (Pa) | drag today (N) | drag faired (N) | power today (W) | power faired (W) |
|---|---|---|---|---|---|
| 3 | 5.3 | 0.29 | 0.19 | 0.9 | 0.6 |
| 5 | 14.7 | 0.8 | 0.52 | 4.0 | 2.6 |
| 8 | 37.8 | 2.06 | 1.34 | 16.4 | 10.7 |
| 10 | 59.0 | 3.21 | 2.1 | 32.1 | 21.0 |
| 12 | 85.0 | 4.62 | 3.02 | 55.5 | 36.2 |
| 15 | 132.8 | 7.22 | 4.72 | 108.4 | 70.8 |
| 18 | 191.2 | 10.4 | 6.79 | 187.3 | 122.3 |
| 20 | 236.0 | 12.84 | 8.39 | 256.9 | 167.8 |

### Lift (EST)
The shell has a rounded top over an open floor at 46 mm, with no diffuser, which gives C_L ~ +0.2 on its plan area (0.0784 m2, COMP). The 34 deg nose ramp contributes C_L ~ -0.45 on its 0.014 m2. Net ClA = 0.0095 m2 of lift:

| v (m/s) | lift (N) | % of weight |
|---|---|---|
| 3 | 0.05 | 0.1 |
| 5 | 0.14 | 0.3 |
| 8 | 0.36 | 0.8 |
| 10 | 0.56 | 1.2 |
| 12 | 0.81 | 1.7 |
| 15 | 1.26 | 2.7 |
| 18 | 1.81 | 3.9 |
| 20 | 2.24 | 4.8 |

This is small, and most of it sits over the cowl crest near the front axle. The nose ramp pushes down at the same station, so the pitch balance is close to neutral. The real check is a car on a scale in front of a fan, or a coast-down test (VERIFY). If the car lifts its nose over crests, add a 5 mm gurney lip to the nose tip top edge.

## 6. Trade-offs

**Downforce vs drag.** Corners on a 1-1.5 m wide indoor track: radius 0.8-3 m, mu ~0.6 -> v = sqrt(mu g r) = 2.2-4.2 m/s, where q < 10 Pa. In that regime:
- a rear wing (240 x 60 mm, C_L 1.2) makes 0.25 N at 5 m/s and 2.29 N at 15 m/s;
- a sealed ground-effect floor (C_L -0.35 on 0.11 m2) makes 0.57 N at 5 m/s, against 46 N of weight.

So there is no useful downforce in corners, where grip matters. A wing adds mass high up and is the first thing broken in a crash. A floor or diffuser needs a stable ride height and would ground out and lose its seal on the 3D track's ramps and bumps. **Decision: no wing, no diffuser. Target zero lift instead.** The stock tub is the flat floor, and the stock rear skid ramp is the only "diffuser".

**Cooling vs drag.** All three ducts together pass 7.1 L/s at 10 m/s. Their momentum drag is only 0.084 N, about 4 % of body drag. Cooling is nearly free at this scale, so the ducts are sized generously:

| heat source | heat (W) | allowed air rise (K) | airflow needed (L/s) | ram airflow (L/s) | design |
|---|---|---|---|---|---|
| Jetson Nano (10 W mode) | 10.0 | 10 | 0.84 | 3 m/s: 0.93, 5 m/s: 1.55, 10 m/s: 3.1 | Scoop 44 x 14 mm (6.2 cm2) ahead of the fan; exhaust gills 2 x 4 slots 4 x 40 mm (12.8 cm2) on the cover shoulders x -30..10 |
| FSESC 6.7 PRO in signature box | 5 avg / 20 peak (97 % eff., 150-600 W through it) | 15 | 1.12 | 3 m/s: 0.48, 5 m/s: 0.8, 10 m/s: 1.6 | Left side-pod inlet 4 cm2 ducted to the box base; outlet slot 60 x 8 mm in the box rear face below z 110 (VERIFY rule) |
| Velineon 3500 motor | 25 avg / 100 peak (85-90 % eff.) | 20 | 2.53 | 3 m/s: 0.72, 5 m/s: 1.2, 10 m/s: 2.4 | Right side-pod inlet 6 cm2 (30 x 20) aimed at the motor can; exit through the open body underside behind the rear axle |

- The Jetson fan stays mandatory: the car sits still on the grid and in the pits. The scoop only helps it when moving.
- Fit 0.5 mm stainless mesh on every inlet: the 3D track may throw dust.
- The VESC, sealed in the box with no airflow, would heat-soak. This is the design lead's conflict: the duct plus the outlet slot resolves it, but measure the case temperature after 10 hard laps (VERIFY).

**Camera field of view vs fairing.**
- The pod puts **nothing ahead of the glass**. No transparent window either: the D435i projects IR dots and measures stereo disparity, and a cover would add reflections and stray IR. Intel requires specific cover materials and an air gap for that.
- The pod's blunt front face costs some drag (Cd ~0.42 against ~0.1 for an aerofoil nose). That cost is accepted.
- The cowl and nose are cut down to stay under the lower view ray. That is why the nose is a 34 deg wedge and not a long, low, flat nose.
- Pitching the cameras down more than 2 deg would require raising the pod (see section 4).
- Rear camera: anything added behind the box must stay out of its frustum. That rules out a tail fairing, a boat-tail on the box, a rear wing, an antenna or a tall rear bumper. This is a second reason to leave the back of the car bare.

**Mass vs everything.** The body is estimated at 136 g against the design lead's 150 g allowance:
| item | g |
|---|---|
| main_shell_PC_0p5 | 90 |
| camera_pod_skin_PC_0p5 | 22 |
| pylon_skin_printed | 12 |
| body_clips_magnets_inserts | 12 |
| total | 136 |
| budget_from_design_lead | 150 |

- The shell uses 0.5 mm polycarbonate, not the 0.75-1 mm of a stock SC body (~190 g).
- Do not print the shell: printed PETG at 1 mm would be 350 g or more.
- In the straight-line model, 350 g of body costs nothing measurable, because the car is traction-limited ([{'straight_m': 8, 'no_body_4p55kg': 1.138, 'body_350g': 1.132, 'body_200g': 1.132}, {'straight_m': 15, 'no_body_4p55kg': 1.752, 'body_350g': 1.735, 'body_200g': 1.736}, {'straight_m': 25, 'no_body_4p55kg': 2.452, 'body_350g': 2.418, 'body_200g': 2.418}]). The real risk is the **5 kg rule**, not lap time.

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
