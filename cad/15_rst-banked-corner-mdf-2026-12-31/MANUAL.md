# Banked corner kit (RST, laser-cut MDF): build manual

31 Dec 2026 · rev A · editable copy: Claude Doc (team); PDF: MANUAL_banked_corner_kit.pdf

## What this kit is

This kit is a 180° banked hairpin for the r-series car (stock Traxxas Slash 4X4 VXL Ultimate, r0). It is 12 laser-cut 6 mm MDF modules that press-fit together with no screws and no glue. The deck rises smoothly from flat to 12° over the first 45° of the turn, holds 12° for 90°, and returns to flat over the last 45°.

![The 180° hairpin, 12 modules, with the r0 car to scale](renders/01_hairpin_180.png)

Each module is a small rigid box: three vertical ribs, up to four stringers, an outer guard wall and three curved deck panels. Every part has its name engraved on it, so sorting and assembly need no drawings.

| Item | Value |
| --- | --- |
| Full bank angle | 12.0° |
| Entry and exit ramps | 45° of arc each, half-cosine profile, so the deck has no crease anywhere |
| Deck (driving surface) | 0.98 m wide on the slope: inner edge at radius 1.21 m, outer edge at 2.19 m |
| Lane centre radius | 1.70 m (1.77 × the car’s 0.96 m full-lock radius) |
| Height at the outer edge | 208 mm (deck underside), 214 mm (deck top) |
| Guard wall | 50 mm above the deck, along the outer edge |
| Module | 15° of arc. Four types: T1 (0° to 3°), T2 (3° to 9°), T3 (9° to 12°), C (constant 12°) |
| 180° hairpin | T1, T2, T3, 6 × C, then T3, T2, T1 turned round (12 modules) |
| 90° banked corner | T1, T2, T3, then T3, T2, T1 turned round (6 modules, peaks at 12° in the middle) |
| Floor space for 180° | about 4.4 m × 2.2 m |
| Material | 6 mm MDF, 600 × 400 mm sheets (laser bed size assumed) |

![Entry view: the deck rises from flat to 12° over the first 45°](renders/03_entry_ramp_view.png)

The exit modules are not separate parts. You cut T1, T2 and T3 twice and build the exit set as the mirror image, by turning the same parts over.

## What you need

A full 180° hairpin takes 73 sheets of 6 mm MDF (600 × 400 mm), 22 wooden dowels and 8 printed lead-in ramps. Plan on about 10 hours of laser time and an afternoon of assembly for two people.

| Item | 180° hairpin | 90° corner | Notes |
| --- | --- | --- | --- |
| 6 mm MDF sheets, 600 × 400 mm | 73 (packed set, keys included) | 35 (per-module sets + keys sheet) | Seven 8 × 4 ft boards (2440 × 1220 mm) cut into 12 pieces each give 84 sheets |
| Test sheet, 600 × 400 mm | 1 | 1 | Step 1 |
| Hardwood dowel Ø 8 mm, cut to 20 mm | 22, plus 4 spare | 10, plus 2 spare | Two per module joint |
| Bow-tie keys (MDF, in the files) | 33 | 15 | Three per module joint |
| Lead-in ramps, 3D-printed | 8 | 8 | 245 mm long, four across each free end; PLA or PETG |
| Weight when built | 52 kg | 21 kg | Heaviest module: C, 5.1 kg |

Tools: laser cutter with a bed of at least 600 × 400 mm, caliper, soft mallet, 5 m tape measure, string and a pin (or a long straight batten) for the arcs, digital angle gauge or a phone inclinometer app, masking tape and a marker, fine sandpaper for burrs, and a small saw for the dowels.

**Laser time.** The packed set has 246.6 m of cut line and 13.2 m of score line. Cutting time in hours is about 246,600 ÷ your 6 mm MDF cutting speed in mm/s ÷ 3600. At 10 mm/s that is 6.9 hours of cutting, so plan about 10 hours with sheet changes. Time the test sheet (2.4 m of cut) to get your real figure.

**MDF cost.** Ask the supplier for seven 2440 × 1220 × 6 mm plain MDF boards, or 73 pieces pre-cut to 600 × 400. I did not check current prices; use a local quote.

**Files.** Everything is in the team repo folder `cad/15_rst-banked-corner-mdf-2026-12-31/` and the same folder in the RoboRacer Drive.

| Folder | What it holds |
| --- | --- |
| `dxf_sheets/HAIRPIN_180_ALL/` | 73 sheets: every part of a complete 180° hairpin, keys included. The cheapest way to cut it |
| `dxf_sheets/T1`, `T2`, `T3`, `C` | One module per set (4, 6, 7 and 8 sheets). For cutting module by module, or a 90° corner |
| `dxf_sheets/KEYS/` and `00_TEST/` | 33 keys on one sheet; the fit-test sheet |
| `dxf_parts/` | Every part alone, one DXF each, to re-cut a broken part |
| `print_stl/` | Lead-in ramp, print 8 |
| `model/` | 3D model of each module and of the whole hairpin (GLB and STL) |
| `drawings/` | Set-out plan, bank profile, set-out table (CSV) |
| `source/` | The generator: change `params.py`, run `build.py` |
| `report.json` | Every check result and the full parts table |

Each sheet is a DXF in millimetres with three layers: CUT (red), ENGRAVE (blue, part names) and SHEET (the sheet outline, do not cut). A PNG preview sits next to each DXF.

## Step 1: fit-test coupon and laser settings

Cut the test sheet first and tune three numbers before cutting anything else. Press fits only work if the slots match your MDF and your laser. One test sheet costs a few minutes; a wrong setting costs 73 sheets.

The test sheet is `00_TEST_sheet01of01.dxf`. It holds TEST-SLOTS (nine slots and five dowel holes), TEST-STRIP (a 90 × 20 mm bar), a jigsaw knob pair (TEST-KNOB-M and TEST-KNOB-F) and a bow-tie key with its pocket (TEST-KEY, TEST-POCKET).

1. Measure the MDF thickness with a caliper at four places on the sheet and take the average. If it is not 6.0 mm, the files must be regenerated with that value (change `T` in `params.py` and run `build.py`).
2. Use your lab’s normal setting for 6 mm MDF on the CUT layer (red). Put the ENGRAVE layer (blue, single-line part names) on a fast, low-power score. Switch ENGRAVE off if you only want cut lines. Use air assist and hold the sheet flat with weights or pins, because MDF bows.
3. Cut the test sheet. Every part must drop out without pushing. If not, slow down or add power before going further.
4. Measure TEST-STRIP. It is drawn to come out at exactly 90.0 × 20.0 mm. If it measures 89.9 mm, your kerf is 0.10 mm wider than the files assume, so set `KERF = 0.15 + (90.0 − measured)`.
5. Push the strip into each slot. The labels are the slot size minus the sheet thickness (−.20 to +.20 mm). Find the slot where the strip goes in with firm thumb pressure and stays put without a mallet. Set `SLOT_TRIM` to that label + 0.05 (best slot +.05 gives SLOT\_TRIM 0.10; best slot −.05 gives 0.00).
6. Tap an 8 mm hardwood dowel into the five holes (7.7 to 8.1 mm). Pick the one that needs a light mallet tap and holds firmly; set `DOWEL_HOLE` to it.
7. Check the knob pair and the key. The knob should click in by hand. The key should need a light tap into its pocket and then hold the two halves together. If both are loose, the kerf value is too small; if both are too tight, it is too large.

If all four checks pass with the default numbers (T 6.0, KERF 0.15, SLOT\_TRIM 0.00, DOWEL\_HOLE 7.9), cut the files as they are. If any number changed, regenerate the files first (one command, about 4 minutes) and cut from the new files. Do not try to fix fits by sanding: a full hairpin has about 500 joints (168 deck tabs, 82 tenons, 80 jigsaw knobs, 40 half-laps, plus wall tabs, keys and dowels).

## Step 2: cutting and sorting the parts

For a full 180° hairpin, cut the 73 sheets in `dxf_sheets/HAIRPIN_180_ALL/`. That set holds every part of all 12 modules plus the 33 keys, packed tightly. To cut one module at a time, or a 90° corner, use the per-module sets instead (`T1`: 4 sheets, `T2`: 6, `T3`: 7, `C`: 8, `KEYS`: 1).

1. Load the DXF in millimetres. Switch off the SHEET layer (it is only the 600 × 400 outline). Cut CUT (red); score or skip ENGRAVE (blue).
2. Let the laser cut inside holes before outlines (most software does this by default), so small parts do not shift.
3. After each sheet, check every mortise and slot is clear. MDF sometimes leaves a slug stuck in a slot; push it out now, not during assembly.
4. Sort parts into one box per module type: T1, T2, T3, C, keys. Parts with the same name are identical, so any C-S3 fits any C module.

![Sheet 1 of the packed 180° set: deck panel, stringer, keys. Red = cut, blue = engraved name](dxf_sheets/HAIRPIN_180_ALL/HAIRPIN_180_ALL_sheet01of73.png)

Every part is engraved with its name, `module-part`:

| Code | Part |
| --- | --- |
| R0, R1, R2 | Ribs: start of the module, middle, end |
| A, B | Inner and outer half of a long rib, joined by a jigsaw knob |
| S1 to S4 | Stringers, from the inside of the corner outwards |
| W | Outer guard wall |
| D1, D2, D3 | Deck panels, from the inside outwards |
| K | Bow-tie key that locks two modules together |
| > | On transition deck panels: points to the higher-bank end |

| Module | Ribs | Stringers | Wall | Deck | Parts |
| --- | --- | --- | --- | --- | --- |
| T1 | R1, R2A, R2B | S3, S4 | W | D1, D2, D3 | 9 |
| T2 | R0A/B, R1A/B, R2A/B | S1 to S4 | W | D1, D2, D3 | 14 |
| T3 | R0A/B, R1A/B, R2A/B | S1 to S4 | W | D1, D2, D3 | 14 |
| C | R0A/B, R1A/B, R2A/B | S1 to S4 | W | D1, D2, D3 | 14 |

T1 has no start rib: its first edge lies flat on the floor, and the deck is too low there for the inner stringers.

## Step 3: assembling one module

One module takes about 15 minutes and needs no tools except a soft mallet. Build it the right way up on a flat floor or table, in this order. The pictures show a C module; T2 and T3 are the same with lower ribs.

![Module C exploded: ribs (red), stringers (blue), wall (purple), deck (tan)](renders/04_module_C_exploded.png)

1. **Join the long ribs.** Press each B half onto its A half with the jigsaw knob: R0A + R0B, R1A + R1B, R2A + R2B. Do it flat on the table so the joint ends up flush.
2. **Mid rib and stringers.** Stand the four stringers S1 to S4 on their long bottom edge, slots facing up, in order from the inside. Lower the mid rib R1 onto them, its slots facing down, so the half-laps interlock. This is the tightest fit in the kit: press it home with the heel of your hand or light mallet taps, working along the rib.
3. **End ribs.** Each stringer ends in a tenon at both ends. Push R0 onto the tenons at the start of the module and R2 onto the tenons at the end, until the tenon ends sit flush with the outer face of the rib.
4. **Wall.** Push the wall W inwards onto the outer end tabs of all three ribs. Its bottom edge stands on the floor.
5. **Deck.** Lower D1 onto the rib tabs along the inner edge, then D2 (its jigsaw knobs drop into D1), then D3 (knobs into D2, outer edge against the wall). The tab tops sit 0.4 mm below the deck surface, so the deck stays smooth.
6. **Check.** The module stands without rocking, every deck seam is flush, and every tab is fully home.

![Assembly steps A to D for one C module; new parts in solid colour](renders/11_assembly_steps_A-D.png)

**T1** is built the same way with fewer parts: R2 halves, the small mid rib R1, stringers S3 and S4 (they stand on the floor with one tenon into R2), the wall, then the deck. Its start edge lies on the floor, and the deck stays within 2 mm of the floor for the first 2° of arc.

**Exit modules (T3', T2', T1')** use the same parts turned over. Build them as the mirror image: every engraved name ends up on the opposite face, and the transition deck panels go in name side down. The slots only line up one way, so a part fitted the wrong way round will not go in.

## Step 4: setting out and joining the modules

Mark the floor first, then place the modules on the marks one by one and lock each joint with two dowels and three keys. Two people take about two hours for the full hairpin, plus the module builds.

**Mark the floor** (numbers from the set-out plan, `drawings/A_setout_plan.pdf`):

![Set-out plan: corner centre, radii, joint lines J0 to J12 with bank angle and wall height at each](drawings/A_setout_plan.png)

1. Mark the corner centre with a cross of tape. Everything is measured from it.
2. With a tape measure or a string pinned at the centre, draw the inner edge arc at R 1210 mm and the outer edge at R 2190 mm, from the entry line round to the exit line (180°).
3. Mark the 13 joint lines J0 to J12, every 15°. Each joint line runs straight from the inner arc to the outer arc and points at the centre. Check them with a tape: joint to joint is 571.7 mm along the outer edge and 315.9 mm along the inner edge (straight-line distances).
4. Check the floor is flat with the angle gauge. A slope of more than 0.3° will show up in the bank angle.

**Join the modules**, starting at the entry and working round:

1. Place T1 between J0 and J1, start edge on J0, inner edge on the 1210 arc.
2. Tap two 8 mm dowels into the dowel holes of T1’s end rib (R2) from the joint face, until they stand out 14 mm.
3. Push T2 onto the dowels until its start rib (R0) sits tight against T1’s R2. Its inner edge follows the 1210 arc.
4. Drop three bow-tie keys into the pockets that straddle the joint on the deck, one per deck band. Tap them flush with a mallet.
5. Repeat for T3, the six C modules, then the exit modules T3', T2' and T1'. That is 11 joints: 22 dowels and 33 keys.
6. **Lead-in ramps.** At the entry (J0) and the exit (J12) the deck edge stands 6 mm above the floor. Push four printed lead-in ramps (245 mm each) against each free edge to make a smooth step for the wheels.

![A module joint: three bow-tie keys (green) drop into the pockets across the joint](renders/10_module_joint_keys.png)

The C modules are symmetric, so they can face either way. The kit also builds a clockwise turn: mirror the whole plan, which turns every transition module over, as for the exit set.

For a 90° corner, use T1, T2, T3, then T3', T2', T1' straight away (6 modules, 5 joints, 10 dowels, 15 keys). The bank peaks at 12° at the middle joint.

## Step 5: checking the finished corner

The corner is right when the bank angle and the edge heights match the table below within ±0.3° and ±2 mm. Measure with a digital angle gauge (or a phone inclinometer app) laid across the slope, pointing at the corner centre, after zeroing it on the floor.

| Where | Bank angle | Deck top at the wall | Deck top at the lane (R 1700) |
| --- | --- | --- | --- |
| Joint J0 (start of T1) | 0.0° | 6 mm | 6 mm |
| Middle of T1 | 0.8° | 20 mm | 13 mm |
| Joint J1 (T1 to T2) | 3.0° | 57 mm | 32 mm |
| Middle of T2 | 6.0° | 107 mm | 58 mm |
| Joint J2 (T2 to T3) | 9.0° | 161 mm | 84 mm |
| Middle of T3 | 11.2° | 196 mm | 103 mm |
| Joints J3 to J9 | 12.0° | 214 mm | 110 mm |
| Middle of each C module | 12.0° | 210 mm | 110 mm |

The exit side reads the same in reverse (J10 = 9.0°, J11 = 3.0°, J12 = 0°). At the wall, the deck is about 4 mm lower in the middle of a module than at its joints: the wall is straight, so the deck’s outer edge comes 19 mm closer to the centre there.

Then check by hand and with the car:

- Run a hand along every joint: no step you can feel between deck panels or modules, and every key flush.
- Press down hard on each deck band in the middle of each module: no creak or visible sag.
- Drive the r0 car through slowly by hand control first, on the lane and 30 cm either side of it. Nothing should scrape: the closest the car’s underside comes to the deck is 18 mm.
- Then raise the speed in steps. On dry, matte MDF the 12° bank lets the car corner about 23% faster than on the flat at the same radius (theory: 4.5 m/s against 3.6 m/s). Real grip on painted MDF may be lower, so find the limit gradually.

## Taking it apart, storage and finishing

The corner comes apart in the reverse order, and modules can stay built for transport.

- **Keys:** lift each one out with a thin flat blade at its wide end.
- **Modules:** pull them straight apart along the joint. The dowels stay in one of the two ribs.
- **Storage:** keep modules built and stand C modules on their wall side, or take them down to flat parts. Keep each module’s parts together with tape or a bag.
- **Worn fits:** MDF fibres crush a little every time. If a fit goes loose after many builds, one layer of masking tape on the tab tightens it again. For a new set, regenerate with `SLOT_TRIM` 0.05 smaller.

**Finishing.** Raw MDF swells and loses its fit when wet, so seal it before regular use.

1. Do the fit test (Step 1) on parts with the same finish you will use, because paint adds thickness.
2. Seal the deck top, the deck edges and the wall with sanding sealer or acrylic primer. Mask the tabs and slots, or leave the hidden ribs and stringers raw.
3. Paint the deck matte. Gloss paint lowers grip, and the corner speed depends on grip. The official RoboRacer simulator uses grip values of 0.38 (grass) to 0.72 (packed dirt), so a matte surface is closer to race conditions.
4. Lane edge lines, if the cameras need them, can be 50 mm tape along the inner and outer edges.

## Why these numbers, and the checks that were run

Every size comes from the r0 car data in the team’s mechanical repo (r0 branch, 28 Dec 2026) and the team’s track rules. The aim was one kit that the final Traxxas car can race on, so nothing has to be rebuilt later.

| Decision | Value | Reason |
| --- | --- | --- |
| Bank angle | 12° | Team track spec is 12° with a 15° cap. The official RoboRacer simulator’s off-road loop banks up to 8°, so 12° trains for a harder case. At R 1.7 m it raises the cornering limit by about 23% |
| Lane radius | 1.70 m | Team rule: 1.77 × the car’s full-lock turning radius (0.96 m for r0) |
| Deck width | 0.98 m | RoboRacer race tracks are at least 1 m wide; this is 3.3 car widths (r0 is 296 mm wide) |
| Ramp length and shape | 45°, half-cosine | Zero bank rate at both ends, so the deck has no crease where it leaves the floor or meets the 12° section. A straight-line ramp left a 7° crease at the outer edge |
| Guard wall | 50 mm above the deck | About half the 109 mm tyre: stops a slide off the high side without hiding the car from cameras |
| Module size | 15° | The biggest part (a deck panel, 581 × 320 mm) still fits a 590 × 390 mm usable bed |
| Material | 6 mm MDF | Standard laser stock; flat, stiff and cheap |

![Bank profile round the hairpin: half-cosine ramps against a straight-line ramp](drawings/B_bank_profile.png)

| Check | Result |
| --- | --- |
| Every part fits the 590 × 390 mm usable bed | Yes, every part |
| Curved deck panels flattened to cut shapes | C panels exact (cones); transition panels within 0.09% strain, edge error 0.005 mm |
| 3D overlap of parts inside each module | Only the designed half-lap press fits (7 to 59 mm³ each, from the 0.05 mm squeeze) |
| 3D overlap across all 11 module joints | None. One rib tab clashed with the next module’s deck and was fixed |
| Step or crease in the deck at joints | 0.0 mm step, 0.0° crease at every joint, including where T1 meets the floor |
| Gap between a support and the deck underside | At most 1.3 mm along one edge of a part (a vertical 6 mm part under a 12° slope touches along one edge) |
| r0 driven through on five lanes, R 1.4 to 2.0 m | Underside clearance at least 18 mm; steepest climb 9.4°; body roll 12.0° |
| Chassis twist through the ramps | 20.7 mm across the four wheels, inside the 24 to 30 mm shock travel; shifts 1.9 N (29% of one wheel’s load) between diagonals |
| Deck panel strength | 0.27 mm sag and 1.96 MPa (safety factor 15) under a 3 g bump of a 5 kg car on one wheel |
| Tipping over standing still on 12° | Not possible: tan 12° = 0.21, the r0 tip limit is 1.98 |
| Corner speed at R 1.7 m, grip 0.786 | 4.47 m/s banked against 3.62 m/s flat (theory) |

The team’s b26 bench car can also use the corner, but its underside clears the deck by only 4 mm at the tightest point.

## Limits, troubleshooting and open points

The kit is finished as a stand-alone 90° or 180° corner. Three things are still open before it can be placed on a race layout.

- **Where it goes on the new track.** No new track drawing exists yet in the team GitHub or the RoboRacer Drive (checked 31 Dec 2026), and the official ICRA 2027 track and rules are still “to be announced”. The kit’s radius and width follow the team rules, so it should drop into any layout built on them.
- **Laser bed and MDF.** The files assume a 600 × 400 mm bed and 6.0 mm MDF. A different bed or thickness needs one regeneration run (change `SHEET` or `T` in `params.py`).
- **Inner edge.** Along the inside of the corner the deck edge stands 6 mm above the floor. A car that cuts inside drops 6 mm. Printed edge ramps like the lead-in ramps would fix it if needed.

Known soft spots:

- **T1 and T1'** are very low (the deck is under 20 mm high in the first half). Part of their deck rests on the floor, and the inner and middle deck bands span about 0.45 m without a stringer. By estimate the deck sags about 1 mm under the car’s wheel there, which is less than the gap to the floor.
- **Wall ends at J0 and J12** are tied to the rest only at one end and the middle. If cars hit the wall there, tape the free end to the floor.

| Problem | Likely cause | Fix |
| --- | --- | --- |
| Parts do not drop out of the sheet | Laser power or speed | Slow down or add power; re-run the test sheet |
| Half-laps need a hammer, or fall apart | Slot width does not suit your MDF | Change `SLOT_TRIM` by 0.05 mm and regenerate |
| Deck panel will not sit down flat | A tab not fully home, or a slug left in a mortise | Press along the rib; clear the mortise |
| Module rocks on the floor | Floor not flat | Slip card or tape under the low end rib |
| Gap at a module joint | Dowels not fully home, or a key proud | Push the modules together; tap the keys flush |
| Bank reads 0.5° off everywhere | Floor slope, or gauge not zeroed on the floor | Zero the gauge on the floor next to the corner and measure again |

Sources for the race facts: [RoboRacer ICRA 2027 3D race page](https://roboracer.ai/3d) (climbs, drops and banked turns) and the official simulator [f1tenth/roboracer\_sim](https://github.com/f1tenth/roboracer_sim) (off-road loop banked up to 8°). Car data: team mechanical repo, r0 branch.
