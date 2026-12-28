# Team OdyssiX `mechanical` repo: full guide (read 23 Dec 2026)

Source: https://github.com/IEEE-Roboracer-OdyssiX/mechanical (private, team org = the bible).
Read-only. Nothing was changed in the org. Read through Sd's signed-in Chrome on 23 Dec 2026, ~09:20 UTC.
Every fact below is taken from a repo file; the file and line are given where it matters. Anything that is my own note is marked **Note**.

Commits read:

| Branch | Commit | Last commit (author) | Files |
|---|---|---|---|
| `main` (default) | `6c28191` | 23 Dec 2026 03:35 IST (Samarth030312) | 17 |
| `b26v1` (the car to race) | `1eff354` | 23 Dec 2026 06:11 IST (Samarth030312) | 593 |
| `b26v0` (archived) | `fc01820` | 23 Dec 2026 06:11 IST (Samarth030312) | 15 |
| `b23` (chassis study) | `3c36db5` | 22 Dec 2026 01:18 IST (Samarth030312) | 345 |

Issues: 0. Pull requests: 8, all merged, all by Samarth030312 (#1 link README to org, #2 remove owner line, #3 BST1 track build + BOM "CAD home for Dhairya", #4 b26v1 Windows CAD/FEA handoff + photos, #5 b26v1 handoff, #6 drop redundant handoff doc, #7 remove b26/ from main, #8 adopt CONTEXT.md).

---

## 1. Answer: what colour do we paint the cylinders?

The "cylinders" are the **track boundary cones** (the sim models each cone as a cylinder). The repo says:

- **Blue = left-hand boundary, yellow = right-hand boundary, orange = start/finish and braking markers.**
  `main` · `track/bst1/README.md` lines 40–43:
  > "Why these colours (blue / yellow / orange): blue = left-hand boundary, yellow = right-hand boundary (RoboRacer / FS-Driverless convention), orange = start/finish + braking markers."
- **Matte finish** so the D435i sees flat colour: same file, lines 45–46 ("Print hollow, 2 perimeters, matte finish").
- **Paint to buy:** same file, line 93: "Matte paint / primer for cones | emulsion, 3 colours | ₹350–500".
- Line 92: "~70 Boundary cones (blue/yellow/orange)".

Important detail (lines 36–39): the cylinder is only the **simulation proxy**. "The real cones are proper tapered FS-style cones; the cylinder is just the sim proxy. Build real cones; match the ⌀ and height envelope." Envelope (line 26–28): body ⌀56 × 100 mm, base 70 × 70 × 12 mm, total ≈ 112 mm.

The repo does **not** say how many of the ~70 are each colour. **Note:** that count comes from the BST1 layout in the `simulation` repo (line 102–103), which I have not read.

Other track colours in the same file, so nobody paints the wrong thing:
- Tyre-stack run-offs: **black** (lines 50, 56–57)
- Right-apex banking: **magenta** (line 64)
- Start/finish curb: **light blue** (line 81)

No other cylinder in any branch is to be painted. The shock bodies are "black moulded" stock parts (`b23` `docs/PARTS.md` line 149) and the shock caps are red anodised aluminium (line 163).

---

## 2. What the repo is and its rules

`main` · `README.md`: "CAD + manufacturing-controlled source: chassis, drivetrain, camera/IMU mounts, enclosure, drawings, BOM export, revision history. Large binaries -> Drive/LFS with manifests." Links to the org's `team-handbook` repo (conventions, org map, ADR index).

`main` · `CONTEXT.md`:
- Per-car work lives on its own branch (`b23`, `b26…`), not on `main`. `main` holds the shared docs and the track (lines 5–6).
- Hard rules (lines 11–18): never bypass safety controls (100 ms STM32 deadman, RC e-stop, kill-chain); never change torque/safety limits, flash firmware, energise the motor, change the BOM or a rule interpretation without human approval; **no direct pushes to `main`: one Issue → one branch → PR → review → merge. Only the maintainer (Samarth) reviews and merges** (line 15–16); every test result records commit SHA + hardware rev + config + environment + outcome; no secrets in repo.
- Propose an ADR (in team-handbook `docs/decisions/`) before changing a public interface.

`.github/CODEOWNERS` (all lines commented out, handles still to fill): embedded @samarth, perception @ryan, planning @samarth, simulation @diyan, **mechanical @dhairya**, telemetry @hirva.
`.github/ISSUE_TEMPLATE/task.md`: problem, source, approach, testable acceptance criteria, dependencies, owner/reviewer/due/risk, evidence.
`.github/PULL_REQUEST_TEMPLATE.md`: linked issue, summary, test evidence, hardware rev/config, risk & rollback, interfaces changed (ADR).

---

## 3. `main`: the BST1 track (Dhairya owns this)

`track/bst1/README.md` line 3: "**Owner: Dhairya** (everything physical)". This is the manufacturing source of record; the geometry source of truth is the `simulation` repo (`sim3d/bst1`, `sim3d/models/`). A track geometry change is an ADR, not a silent edit (lines 4–6).

Design constraints (lines 13–19): car b26, wheelbase 0.26 m, width ≈ 0.19 m, min turn radius 0.454 m, D435i at ≈ 0.12 m height. Board 10.38 × 5.0 m green, µ ≈ 0.85. Lane 0.40 m. Min corner radius ≈ 0.80 m (1.77× the car's limit).

| # | Item | Qty | Spec | Material | Est. ₹ |
|---|---|---|---|---|---|
| 1 | Boundary cones | ~70 | ⌀56 × 100 body, 70 × 70 × 12 base, ≈112 mm tall; pitch 0.55 m; 0.25 m off centreline; blue/yellow/orange, matte | FDM PETG or PLA, TPU for most-hit; **not resin** | 1,600–2,000 + paint 350–500 |
| 2 | Tyre-stack run-offs | 3 | ⌀110 × 80 mm, black, OUTSIDE the cones at left apex + two top crowns | real RC tyres on dowel, or TPU/foam | 300–500 |
| 3 | Right-apex banking | 1 | 2.20 × 0.60 m skin, outer edge +12° (≈125 mm), magenta; ribs: right triangle base 0.587 m, rise 0.125 m, every ~0.3 m; don't exceed ~15° | coroplast over rib frame | 400–600 |
| 4 | Bridge crest | 1 | two 1.0135 m ramps at 9.37° (+165 mm) + 1.00 m deck, 0.37 m wide, side rails, solid underside | foamboard/ply or FDM ramps | 700–900 |
| 5 | Start/finish curb | 1 | 0.40 × 0.08 m, 12 mm high, light blue, drivable | FDM or painted ply | 100–150 |
| 6 | Board | 1 | 10.38 × 5.0 m, owned | — | 0 |
| | Consumables | | glue, tape, dowel, screws | | 300–400 |
| | **Total** | | | | **≈ ₹3,800–4,500** |

Why the cones are over-scale (lines 32–35): a 1:10 FS cone is 25–33 mm, too small for the D435i at a few metres; height is set by camera detectability from 0.12 m.
Resin verdict (lines 105–109): no resin for the track (brittle, UV-fragile, small batches, costly); resin only for small non-impact fixtures.

`track/bst1/cad/README.md`: one subfolder per component with native file + `.step`, PDFs in `drawings/`. Folders: `banking/` (**start here**), `cones/`, `tyre_stacks/`, `bridge/`, `curb/`, `drawings/`. **Note:** none of these subfolders exist yet; the CAD is ours to make (banking first, "Dhairya is on this CAD", line 60).

`track/bst1/reference/`: 9 named lab photos: bridge box (100 cm, 16.5 cm), bridge deck with rope coils / edge rails / long rope boundary / red 37 marking, coroplast banking panels (magenta, white, grey), green-board sketch (L 1038 × W 500, "Drivable Curb"), on-ramp wedge (101.35 cm, 16.5 cm and 14.5 cm rise, ~9°).

---

## 4. `b23`: the chassis study (Reely Deathwatcher EVO BL 4WD)

`README.md`: the team's study car taken apart and rebuilt in SolidWorks 2019: **63 parts, 154 components**, plus first-principles dynamics in C++ and Python that must agree. Every number tagged M (measured), P (scaled from photo) or A (assumed).

Car in numbers (README lines 46–51): wheelbase 260 mm; track 167.5 mm; mass without battery 1275 g; tyres 60 × 26 mm; shaft 4WD, 62T spur; shocks 57.9 / 57.5 mm eye-to-eye, 15.9 mm stroke; weight split 46.1 / 53.9 %; lateral grip limit 0.79 g‡; roll-over 2.54 g‡; spring rate 3.1 N/mm†; understeer gradient −0.22 °/g‡; stop from 5 m/s in 1.59 m‡. (‡ assumes µ 0.80 or CoG height 33 mm; † photo-scaled.)

Findings (lines 57–62): slides before it rolls (chase grip, not a lower car); almost neutral (critical speed 26 m/s); gearing sets top speed, not launch (grip limit under 11 A of a 40 A ESC); centre shaft ~3 MPa; 1 mm at the upper-arm ends moves the front roll centre > 4 mm; plate length is **328 mm** (log said 365–370) and front arm names in the log look swapped.

Not modelled: body shell, motor, battery, servo body, electronics, inside of sealed diffs. Not measured yet: diff ratio, tyre friction, CoG height, arm hinge heights.

Docs on the branch:
- `docs/PARTS.md` (46 kB): every part with photo, grouped: chassis (plate, upper deck, standoffs, labels), front bumper, shocks, towers and bulkheads, front suspension, hinge blocks and pins, rear suspension, steering (bellcranks, drag link, tie rods, servo link, ball ends, brass bush, horn), centre drive (shaft, input cups), and more. Chassis plate: 2 mm grey anodised aluminium, 328 mm long, edges folded 10 mm at 45°, six 44 × 9 mm slots.
- `docs/MEASUREMENTS.md`: all measured values and how 4 source conflicts were settled (plate 328 mm; lower arm 47.75 / upper 35.8 mm; CAD symmetric; slot 396 mm²). Springs: free length 26.5 mm, OD 16.92 mm, wire 1.44 mm, 3.7 active coils. Bumper foam 130.02 × 15.3 mm.
- `docs/VEHICLE_DYNAMICS.md` (18 kB): 11 sections: conventions, static loads, CoG and inertia, load transfer and grip, suspension, steering, bicycle model, nonlinear step steer, powertrain, uncertainty, what it leaves out.
- `docs/HOW_TO_MEASURE.md`: step-by-step for diff ratio, tyre friction (tilt board, pull with a scale, skid test), CoG height (tip, lift-and-weigh, hang) and arm hinge heights.
- `docs/TEARDOWN.md`, `docs/CAD_DESIGN.md` (native features only, one `params.py`, parts in car coordinates, fixed placement without mates, shocks at ride height 1.2 mm compressed; render colours e.g. red anodised RGB 190, 28, 52), `docs/VERIFICATION.md` (0 interferences at ride height and at ±20° / ±25° steering; 16 key dimensions match to 0.000 mm), `docs/OPEN_IN_ANY_TOOL.md`, `docs/REFERENCES.md`.
- `cad/`: SolidWorks assembly + 63 parts + 3 drawings, 64 STEP, 64 STL, 1 GLB, 1 Parasolid, 3 drawing PDFs, `bill_of_materials.csv`.
- `dynamics/`: C++17 (`src/main.cpp`, `include/vehicle.hpp`, CMake) and Python (`b23_dynamics.py`, `compare.py`); results in `results.csv`, `camber.csv`, `steering.csv`, `step_steer.csv`. CI (`.github/workflows/ci.yml`) checks that C++ reproduces the committed results.
- `media/`: 80 PNG renders/figures, 33 JPG photos of the real car. MIT licence; `THIRD_PARTY.md` notes the car is a commercial product.

---

## 5. `b26v1`: the car we will race

`README.md` lines 1–3: "the b26 race car, rebuilt on the real b23 chassis … 231 components, 0 rebuild errors, a whole-car FEA solved in Ansys 2025 R1, and vehicle dynamics recomputed for the new mass."

Loadout (line 13 and `BUILD_NOTES.md` line 22): Jetson Orin Nano dev kit, Waveshare UPS Power Module C (3 × Samsung INR21700-50S), STM32 Nucleo-F401RE, BNO085 (Adafruit 4754), **one** RealSense D435i, BFMC power board, Hobbywing QuicRun Fusion SE (1800 KV, ESC in the can, ⌀36 × 58.1), SJT DL3017 servo, Pro-Range 5200 mAh 2S LiPo. **No URM37** on v1 (kept for a later b26v2). All mounts printed in **PLA**.

### Car in numbers (README lines 47–54)
| | | | |
|---|---|---|---|
| Mass, CAD | 2197 g (battery incl., 280 g placeholder) | Weight split F/R | 46.4 / 53.6 % |
| Mass with wiring | 2346 g | CoG height | 46.3 mm |
| CoG, CAD | (1.20, 47.62, 136.04) mm | Roll-over threshold | 1.81 g‡ |
| Wheelbase / track | 260 / 167.5 mm | Lateral grip limit | 0.78 g‡ |
| Yaw inertia | 17.4 g·m² | Understeer gradient | −0.20 °/g‡ |
| Lowest PLA SF | 9.3 (Final Mount) | Ride frequency F/R | 9.5 / 8.7 Hz |

**Note:** `b26v1/CoG.md` line 27 gives 47.7 / 52.3 % for the CAD-only mass; the README's 46.4 / 53.6 % is the with-wiring figure used by the dynamics. Both are in the repo.

What changed from b23 (lines 58–61): roll-over drops from 2.5 g to 1.8 g (still slides first at ~0.8 g); load transfer 6.4 N/g vs 2.5; ride 9.5 Hz vs 13.7; body roll 1.23 °/g; the b23 servo was drawn wrong (real DL3017 lies on its side, output forward); v0 mounts corrected.

### Frame (CoG.md lines 13–17)
x = car right (0 at centreline), y = up (0 at ground, ride height), z = rearward (0 at front axle, rear axle at 260). mm.

### Mass breakdown (CoG.md lines 47–58)
b23 rolling chassis with white rims/slicks, fasteners, 21T pinion 800.6 g · Jetson 174 [A] · UPS + 3 cells 331 · Nucleo 77 · D435i 75 · BNO085 2.5 · power board 50 [A] · Fusion SE 201 · servo 56 · **battery 280 [A, still to weigh]** · PLA mounts 150.1 (Final Mount 95.3, battery holder 15.1, limiters 4.7 + 5.3, PDB support 14.5, servo brackets 4.5 + 4.3, IMU support 4.3, STM32 posts 2 × 1.0). Total 2197.2 g. Wiring allowance +149 g → 2346.2 g, CoG (−0.78, 46.25, 139.47).

### PLA mounts (`docs/B26V1_PARTS.md`)
Final Mount (tower: base strip on deck, pillars, 4 mm plate for Jetson/UPS, D435i shelf) · battery holder (frame over the b23 battery posts) · battery limiters front and rear (cups) · IMU support (31 × 31 mm cup, 4 M2 nut seats) · 2 STM32 posts (⌀8 × 20 mm) · servo brackets inner and outer · power-board support (3 mm plate, M2 bosses, one leg to the plate). Wheels: white nylon 20-spoke rims, black slick 60 × 26 tyres.

Colours from photos (`BUILD_NOTES.md` lines 72–78): PLA mounts black (28, 28, 30); rims white; LiPo wrap orange (232, 96, 20); 21700 cells green (78, 168, 118); QuicRun black with orange band; D435i black; brass standoffs.

### Fasteners (`b26v1/FASTENERS.md`)
Rules (lines 5–9): self-tap into PLA with ⌀2.89 pilot (M3) / ⌀2.5 (M2.5); cut the thread once, back out, refit; **0.3–0.4 N·m**; recheck after the first hour (PLA creep); DIN 125-A washer under every head on PLA, nylon washers on PCBs; **no threadlocker on PLA**. All A2 stainless or 8.8 zinc.
Shopping list (lines 15–36): M3 × 8 cap ×2, M3 × 10 cap ×1, M3 × 14 cap ×2, M3 × 30 cap ×2, M3 × 8 countersunk ×8, M3 × 10 countersunk ×2, M3 × 10 pan self-tapping ×2, M3 nut ×2, M2.5 × 5 pan ×8, M2.5 × 10 brass standoff ×4, M2.5 × 8 brass standoff ×4, M2.5 × 10 stud ×4, M2.5 × 28 pan ×1, M2 × 8 pan ×4, M2 × 6 pan ×3, M2 nut ×4, M2 nylon spacer 3.8 ×4, 1/4-20 × 3/8 in cap ×1 (D435i), M3 steel washers ×8, M3/M2.5 nylon washers ×6. Per-joint sections: Final Mount, Jetson/UPS stack, D435i, IMU, STM32, battery, servo, power board, motor, holes not used.

### FEA (`b26v1/ANSYS_REPORT.md`)
- Result (line 3): every PLA mount holds 3 g cases with **SF ≥ 9.3** against printed-PLA yield.
- Solver of record Ansys MAPDL 2025 R1 on a SLURM cluster (8 cores, 51 s); built and cross-checked in Mechanical 2027 R1 Student on Windows. Mesh 115,116 nodes / 55,474 elements, 2.5 mm. Dated 2026-12-23. PASS.
- 15 bodies (5 aluminium 6061, 10 PLA). PLA: E 3.5 GPa, ν 0.36, yield 35 MPa. Bonded contacts, screws not modelled. Fixed at the gearbox screw holes and deck front holes. 9 electronics as point masses.
- Load cases: LC1 3 g down; LC2 3 g down + 1.5 g side; LC3 3 g down + 2 g forward.
- Per mount worst stress → SF: Final Mount 3.764 MPa → 9.3; IMU support 3.643 → 9.6; battery holder 17.5; front limiter 26.4; servo bracket outer 31.1; STM32 posts 30.6 / 33.2; servo bracket inner 47.6; rear limiter 56.0; PDB support 64.1. Aluminium: upper deck SF 13.7 (peak at a fixed hole), motor mount 25.6, plate 31.5, bellcrank posts 32.9.
- Max deflection 0.44 mm at the camera-shelf corner (LC2).
- Build advice (lines 106–109): screws and creep fail first, not strength; print the Final Mount plate-flat on the bed; **Final Mount and IMU support at ≥ 40 % infill, 4 perimeters**, others fine at 20 %.
- Limits: static only, no impact/fatigue/thermal (PLA softens ~55 °C and the Jetson heatsink is near the Final Mount plate), bonded contacts, isotropic PLA.
- **Note:** the report's line 6 says the two Ansys versions agree within 0.2 %; its own table (line 79) and the b26v1 README say up to 0.4 % (the IMU support). Small, but the two figures differ.

### Build notes (`b26v1/BUILD_NOTES.md`)
Ground rules: b23 chassis is the truth (144 b23 components unmoved); photos beat v0 CAD; reuse a v0 part only where it fits.
Result: 231 components (144 b23 + 87 new), 0 rebuild errors, **1 interference**: Fusion SE can × b23 upper-deck spine, 140.7 mm³, blamed on the b23 deck being drawn as a plain ±10 mm strip (the stock 540 motor is the same size and fits the real car).

**Measure before driving (★):**
1. Deck spine width over the motor at z 152–210 (if wider than ±8.8 mm the can rubs).
2. Nucleo mounting holes (assumed 2 holes 56 mm apart).
3. Plate hole at (27.5, z 124.5) for the power-board leg (⌀2.2, to tap M2.5).
4. Battery mass (280 g placeholder; the only open input to the CoG).

Other placeholders: battery 46 × 25 mm [A] (length 135 measured 22 Dec), servo ear-to-output 10 mm, Jetson mass 174 g, UPS standoff 8 mm, power-board mass 50 g, Nucleo mass 77 g (upper bound), D435i screw engagement 4.5 mm, wiring 149 g, PLA density 1240 kg/m³ solid.

Corrections to v0: Final Mount rear holes 16.0 → 15.4 mm; base holes cut to (±7.7, 213) + centre (0, 120); Jetson pattern now true 86 × 58 M2.5; UPS shares the Jetson holes, hanging cells-down on 8 mm standoffs; motor relief added; battery holder thinned to 4 mm; front cup relieved for the steering link; rear cup right arm removed; IMU nut seats AF 3.9 → 4.2; servo on its side on Reely servo holes; horn rebuilt vertical; power board over the servo on a printed bracket.
Not carried from v0: case holders, connecting plate, v0 suspension, sponge, gear covers, v0 motor model (⌀44 × 93, wrong).

### Verification (`docs/VERIFICATION.md`)
44/44 b26 parts rebuild; 231/231 components resolve; 63/63 b23 files unchanged; mass/CoG identical after reopen; exports for all 104 parts; C++ 203 checks pass, Python agrees on 62/62 to 0.2 %. **Not done:** steering-lock and suspension-travel clash tests with the new parts, and any real-car test.

### Other contents
`cad/neutral/b26v1_car.step` (9.1 MB), `.x_t`, `.glb`; `cad/solidworks/b26v1_car.SLDASM` + bare b23 assembly; `cad/bill_of_materials_b26v1.csv`; `b26v1/fea/b26v1_wholecar_static-3g/` (HPC job script, inputs, results.json, setup/post scripts, point masses); `dynamics/` with b26v1 results; `b26v0_analysis/` (copy of the v0 record); 133 PNG + 71 JPG media. CI runs on pushes to `b26v1` and `main`.

---

## 6. `b26v0`: last season's car (archived, do not build)

`README.md` lines 3, 11: Inventor/Fusion assembly of the same electronics on PLA mounts; kept for reference only. The ~330 MB v0 CAD stays in the team Drive folder `b26v0` (line 51).

Why archived (lines 17–28): own frame values instead of the measured chassis; knobbly tyres instead of white 20-spoke rims + slicks; placeholder electronics (motor ⌀44 × 93 vs real ⌀36 × 58.1); Final Mount rear holes 16.0 vs 15.4 mm; base holes landing on nothing; 2 of 4 Jetson spacers off-pattern; plate holes matching nothing; UPS offset 10.5 mm; IMU nut seats too small; servo and power board misplaced.

`analysis/`:
- `components_spec.md`: identifies every part from photos: Reely chassis FS53113CE(I) (max 7.2 V NiMH / 7.4 V LiPo), Jetson with AW-CB375NF Wi-Fi, Nucleo MB1136 rev C, QuicRun Fusion SE 1800 KV, SJT DL3017 on the 6 V servo rail, BFMC power board (XT90, rails VBAT / BOOST-ADJUST / AUX1 5V / AUX2 5V / RPI 5V / BOOST 18V·12V / SERVO 6V), URM37 V5.0 in the bin but not on v1.
- `battery_power.md`: two power sources: Pro-Range 5200 mAh 2S 7.4 V 35C hard orange case → BFMC power board (boost 9/12.1/18 V 6 A, servo 6 V 5 A, aux 5 V 1 A, RPi rail 5 V 4 A); Waveshare UPS (C), input 15–19 V, 3 × INR21700-50S → Jetson only. A spare robu.in soft-pack 2S also exists. Open: is the UPS charged from the power board?
- `open_measurements.md`, `measured_values_2026-12-22.md`, `powerboard.md`, `image_index.md`, `CAD_NOTES.md`.

---

## 7. What this means for us (mechanical)

**Note** (my reading, not repo text):
1. Our assigned job on `main` is the BST1 track, starting with the banking CAD (`cad/banking/`, native + STEP + dimensioned PDF). Cones in blue / yellow / orange, matte.
2. The car to support is **b26v1 on the Reely FS53113CE chassis**, not the Traxxas Slash and not the old BFMC Odysiix frame.
3. Four quick calliper/scale jobs block the b26v1 build (the ★ list in section 5).
4. Any change goes Issue → branch → PR, reviewed and merged only by Samarth. We have not opened anything in the org.
