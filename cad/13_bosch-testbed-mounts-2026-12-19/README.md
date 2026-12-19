# RR27-TB: open mount kit for the Bosch test car (19 Dec 2026)

> **HOLD (19 Dec 2026, 10:30 IST):** do NOT print TB-07, TB-09, TB-11 or TB-12 from these files (rev 1 or rev 2), and do not buy screws from section 8 yet. The SolidWorks rebuild found: clamp-nut pockets closed inside the wall (TB-07/09/11), gussets over the lower clamp holes (TB-07/09), TB-07 outer screws with nothing to screw into, and TB-12 holes that miss the carriage at 10 deg and more. Corrected parts, print files and screw list come from the native SolidWorks build in `solidworks/`. The other parts are fine to print.

The team's BFMC/Bosch car (Reely chassis, team Odysiix CAD) becomes the IEEE RoboRacer ICRA 2027 **test bed** until the Slash-based RR27 car arrives.
There is no body and no top. It is a set of screwed-on, visible, PETG mounts that carry everything the car already has
(battery, motor + ESC, Jetson, Bosch power board, Nucleo-F401RE, BNO085) plus **2x D435i (front + rear)** and **1x URM37 ultrasonic at the front**.
Camera height is adjustable; the whole car stays well under the 400 mm height limit.

Everything was designed against the team's own CAD of the car (`Final+Assembly.stl`, split into its 2,785 parts and measured), and clash-checked against it.

> **Rev 2 (19 Dec 2026, later the same day):** TB-04 (power board tray) and TB-05 (Nucleo tray) fixed. In rev 1, two of the board posts on TB-04 sat inside a window and printed as loose pieces, and two posts on TB-05 hung over a window edge. Each post now sits on a 6.5 mm pad with ribs tied to the frame. **If you downloaded the STLs before this fix, throw away the old TB-04 and TB-05 files.** Every STL is now checked to be one solid piece.

## 1. What is in this folder

| Path | What |
|---|---|
| `PRINT_NOW_BOSCH_TESTBED_19_Dec_2026/` | **The STLs to print**, already turned to the print orientation, named `ID_name_PETG_xQTY.stl`, plus `PRINT_SETTINGS.md` and one zip of everything |
| `step/` | One STEP per part, **in its position on the car** (open them together in SolidWorks and they assemble themselves) |
| `RR27-TB_kit_ASSEMBLY_car_frame.step` | All kit parts in one STEP, car frame |
| `RR27-TB_BFMC-kept-parts_reference_car_frame.stl` | The Bosch car parts that STAY (full detail, 56 MB), same frame, for checking in SolidWorks. `..._LIGHT_60k.stl` = 3 MB version |
| `drawing/RR27-TB_drilling_drawing_bottom_plate.pdf` | Page 1: A4 1:2 dimensioned. Page 2: **A3 1:1 template** to tape on the plate |
| `renders/` | iso, side, top, front, rear views (kit in colour, kept Bosch parts grey) |
| `clash_check.json`, `mass_cog.json`, `parts.json` | Check results and the part table as data |
| `source/` | `tb_build.py` (CadQuery generator, all dimensions at the top), `tb_check.py` (clashes, mass, CoG, mast frequency, renders), `tb_drill.py`, helpers |

**Frame used everywhere:** mm, origin on the ground at mid-wheelbase, centre line; +X forward, +Y left, +Z up.
SolidWorks: insert the STEPs at the origin; if you bring in the team's Fusion model instead, X_fus = x - 59.7, Z_fus = 260.45 - y, Y_fus = z + Y0 (Fusion is Y-up).

## 2. Holes to drill: only 2, both in the bottom plate (main tray), right-hand edge

Nothing is drilled in the spine / transmission tray. The deck bolts to holes that are already there.

| Hole | Where (from above, front to the right) | Car frame |
|---|---|---|
| **A (rear)** | Right edge, **4.5 mm in from the edge**, midway between battery-strap slot 1 and slot 2 (slots counted from the rear), i.e. 11.0 mm in front of the slot-1 centre | x = -34.3, y = -62.5 |
| **B (front)** | Right edge, 4.5 mm in from the edge, midway between slot 4 and slot 5, 11.0 mm in front of the slot-4 centre. A to B = **66.0 mm** | x = +31.7, y = -62.5 |

How: battery, battery holder and limiters out. Drop the printed jig **TB-J1** into slots 1+2 (hole A) or 4+5 (hole B), 2.0 mm pilot, then 3.2 mm through.
Countersink 90 deg to 6.3 mm diameter **from the underside** (same as the stock holes). An M3x8 countersunk screw (ISO 10642) goes up into the insert in each leg (TB-02a/b).
Check first that no wire runs under the right edge at these two spots (the motor/ESC end at y = -50, so there is 12 mm of clearance).
No jig yet? Print page 2 of the drawing at 100 %, check the 100 mm bar, tape it on and centre-punch.

## 3. Why it looks like this (the physics)

* **Heavy things low and central.** The Jetson moved from the BFMC tower (board at about z 100) onto a flat deck 78 mm up, centred on the car. The Waveshare UPS + 3x 18650 is gone, because the Bosch power board already powers the Jetson from the drive battery. The power board came in from its outboard right-hand position to the centre line. Compute stack: **565 g at z 100 -> 372 g at z 94.**
* **Jetson at the rear, power board in front.** The motor sits rear-right and the servo and front diff sit front. Putting the Jetson (200 g) behind mid-wheelbase and the light power board in front gives **52.6 % front**, close to the 50-55 % a 4WD car wants for turn-in without push. The first layout (Jetson in front) was 54.2 %.
* **Battery still slides out to the left.** The deck has legs only on the right (TB-02a/b). The keel posts sit on the spine, so the battery bay stays open.
* **IMU on the CoM.** The BNO085 sits on the spine at (0.6, 0.3, 67), 5.6 mm from the computed CoG (6.0, 1.8, 64.0). Any offset r adds a false acceleration a = alpha x r + omega x (omega x r) in every turn; at 5 mm and 3 rad/s yaw rate that is 0.05 m/s², which is negligible. It is mounted rigid, per the team decision of 13 Dec. Use 6-axis mode with the magnetometer off, because the motor is 20 mm away.
* **Cameras on the ends, posts on the centre line.** A front and a rear D435i at about 150 mm cannot go low (they must see over the wheels and the nose), so they *raise* the CoG. Putting them on the centre line keeps the left/right balance (51.2 % left). Putting them at the very ends raises yaw inertia (Izz 0.012 -> 0.022 kg·m²). That makes the car turn in more lazily, but it is also more stable, which the controller will see. Expect this, and log it.
* **Post stiffness.** Each camera is a 72 g mass on a cantilever. Its first mode f = (1/2π)·√(3EI/L³/m) must stay well above the 62 Hz centre-driveshaft line and give clean images (the RR27-MS1 standard asks for 150 Hz or more). The printed 20x20 tube is fine up to about **185 mm camera centre at the front and 200 mm at the rear**. Above that, use a **20x20x1.5 aluminium tube** in the same sockets and clamps (table in section 5).
* **Repeatable camera pose.** Swap-in pitch wedges (0/5/10/15/20 deg, engraved) replace a slotted hinge. A data set recorded at "front 150 mm / 10 deg" can be rebuilt exactly, and that matters for training. The 4 wedge screws sit above and below the camera, so the pitch changes with the camera still on.
* **Same pose as the RR27.** The 20x20 post matches the RR27 20x20 carbon-fibre camera spine, and the carriage, cradle and wedges carry over unchanged. Set the test-bed camera height and pitch to the RR27 values once they are frozen (still open: 150-211 mm). The deck uses the RR27 20 mm grid with M3 nut traps (mount standard RR27-MS1), so modules made for the test bed fit the RR27 deck.
* **Ultrasonic low at the nose.** The URM37 sits at z 63, in front of the bumper, below the camera's view and looking straight ahead. Check that the foam bumper does not stand higher than the transducers (VERIFY list).

## 4. Numbers: old BFMC layout vs this kit (point-mass model, kept parts from the team CAD)

| Layout | Mass | CoG x, y, z (mm) | Front | Left | Rollover (track/2 ÷ h) | Izz |
|---|---|---|---|---|---|---|
| Old BFMC (1 camera on the tower, UPS, outboard board) | 2,138 g | 4.2, -1.1, 60.3 | 51.8 % | 49.3 % | 1.25 g | 0.012 kg·m² |
| **This kit, 2x D435i at 150 mm + URM37** | **2,259 g** | **6.2, 1.8, 64.0** | **52.7 %** | 51.2 % | **1.18 g** | 0.022 kg·m² |
| This kit with the same single camera as the old car | 2,103 g | 16.9, 1.9, 57.4 | 57.3 % | 51.3 % | 1.31 g | 0.018 kg·m² |
| Both, no cameras | old 2,066 g / new 1,930 g | z 58.1 / **52.9** | 51.0 / 51.2 % | | 1.30 / **1.42 g** | |

To be clear: the new mounts **lower** the CoG by 5 mm and save 136 g. The second camera at an RR27-like height then puts back more than that.
Rule of thumb: each 10 mm of camera height adds about 1 mm of CoG height. Track 150.5 mm, wheelbase 231.3 mm (team CAD). The published Reely figure is 260 mm, so measure it (VERIFY).
1.18 g is still far above what 64 mm rubber tyres can grip (about 0.9-1.0 g), so the car slides before it can roll.

## 5. Camera height table (choose the post)

| Camera centre height | Front post | Front 1st mode, printed / Al | Rear post | Rear 1st mode, printed / Al |
|---|---|---|---|---|
| 110 | TB-10a cut, or Al | 577 / 3,181 Hz | (min about 144) | |
| 130 | TB-10a | 268 / 1,477 | TB-10b | 2,718 / 15,008 |
| **150 (default)** | **TB-10a** | **162 / 888** | **TB-10b** | **562 / 3,097** |
| 165 | TB-10a | 121 / 662 | TB-10b | 309 / 1,700 |
| 185 | TB-10a (limit) | 88 / 480 | TB-10c | 179 / 982 |
| 200 | Al tube | 71 / 391 | TB-10c (limit) | 131 / 718 |
| 230 | Al tube | 51 / 278 | Al tube | 81 / 443 |
| 250 | Al tube | 42 / 229 | Al tube | 63 / 344 |

Lowest camera centre: about 105 mm at the front and 144 mm at the rear (rear saddle on the shock tower).
Height limit: the front socket floor is at z 49.7. A post of 330 mm or less keeps the top of the car under 385 mm, inside the 400 mm rule with margin.
The camera carriage slides and clamps anywhere on the post (2x M3 clamp). Mark the post every 10 mm with a fine pen so heights can be repeated.

## 6. Parts (print settings in `PRINT_SETTINGS.md`)

| ID | Part | Qty | What it does |
|---|---|---|---|
| TB-01 | Main deck, open 20 mm grid | 1 | Carries the Jetson, power board and modules; keel posts on the 2 rear spine holes (tapped bulkhead) and 2 front spine holes |
| TB-02a / b | Right legs, rear / front | 1 + 1 | Deck to bottom plate on the 2 new holes |
| TB-03 | Jetson tray (86 x 58) | 1 | Jetson on inserts, 4 thumb screws outside the board, so it comes off without tools |
| TB-04 | Power board tray | 1 | Bosch power board turned 90 deg, centred |
| TB-05 + TB-05s | Nucleo tray + 20 mm spacer | 1 + 1 | Over the steering, on the 2 kept BFMC 20 mm standoffs + spacer on the free arrow-plate hole |
| TB-06 | IMU mount | 1 | BNO085 on the spine at the CoM, arrow = forward |
| TB-07 + TB-08 | Nose module + URM37 cap | 1 + 1 | On the bumper holder; front post socket + ultrasonic cradle |
| TB-09 | Rear saddle | 1 | On the rear shock tower, using the 2 rear body-post holes |
| TB-10a / b / c | Camera posts 140 / 100 / 220 mm | 1 / 1 / optional | 20x20 tubes |
| TB-11 | Camera carriage | 2 | Slides and clamps on the post |
| TB-12 | D435i cradle | 2 | 1/4-20 tripod screw + 2 M3 back screws with sleeves |
| TB-14-00..20 | Pitch wedges 0/5/10/15/20 deg | 2 each | Sets the camera pitch |
| TB-13 | Small module plate | 2 | RC receiver, kill relay, voltage sensor |
| TB-J1 | Drill jig | 1 | For the 2 new holes |

Total: about 390 cm³ of plastic at full density (about 350 g of PETG with the infills given) and about 23 h of printing, including every wedge.

## 7. Take these off the Bosch car first

The BFMC "Final Mount" tower; the Jetson standoffs; the Waveshare UPS + 18650 holder; the old camera holder; both front body posts (case_holder_front); both rear body posts (case_holder_back); the BFMC IMU tray; the outboard power-board mount; the Nucleo plate.
**Keep** the two 20 mm standoffs on the front arrow plate; TB-05 uses them. Keep every screw that comes out and sort them. The 2 rear keel screws (M3x28 into the motor bulkhead) are replaced by M3x30.

## 8. Hardware to buy (whole kit, + about 20 % spare is sensible)

| Item | Qty | Used in |
|---|---|---|
| M3 heat-set insert (4.0 x 5.7) | 17 | legs 4, Nucleo tray 3, URM37 cap 2, carriages 8 |
| M2.5 heat-set insert | 8 | Jetson tray 4, IMU 4 |
| M2 heat-set insert | 3 | power board tray |
| M3x30 socket cap | 5 | deck keel 4, Nucleo spacer 1 |
| M3x30 countersunk | 2 | nose through the bumper holder |
| M3x25 socket cap | 2 | nose |
| M3x16 socket cap | 2 | rear saddle through the tower |
| M3x12 socket cap | 26 | leg tops 2, Jetson 4, power board 4, post clamps 8, carriage clamps 4, module plates 4 |
| M3x8 socket cap | 8 | Nucleo standoffs 2, URM37 cap 2, camera backs 4 |
| M3x6 socket cap | 3 | Nucleo board |
| M3x8 countersunk (ISO 10642) | 2 | legs, from under the plate |
| M3x12 countersunk | 2 | IMU mount to spine |
| M2.5x6 | 8 | Jetson, IMU board |
| M2x6 | 3 | power board |
| M3 nyloc nut | 11 | keel 2, Nucleo 1, IMU 2, nose 4, saddle 2 |
| M3 hex nut | 26 | deck traps 14, post and carriage clamps 12 |
| 1/4-20 x 1/4 in screw | 2 | D435i tripod thread |
| Metal sleeve 3.2 x 5 x 4 | 4 | D435i back screws |
| Wedge screws per camera | 2x M3x14 (lower) + 2x upper: 0 deg M3x14, 5 deg M3x16, 10 deg M3x20, 15 deg M3x22/25, 20 deg M3x25 | carriage to cradle through the wedge |
| Thumb knobs RR27-M-09 (printed, from the RR27 kit) | 12 | on the M3x12s of the Jetson, power board and module plates |
| Optional: 20x20x1.5 aluminium square tube | 300 mm | camera heights above 185 mm (front) / 200 mm (rear) |

## 9. Assembly order

1. Strip the car (section 7). Weigh it with the battery in, and note the number.
2. Drill holes A and B (section 2). Deburr them.
3. Press in all the heat-set inserts (soldering iron at 230-240 °C, square to the face).
4. Fit the legs TB-02a/b to the plate with the M3x8 countersunk screws from below.
5. Put M3 nuts in the deck traps you will use. Set the deck TB-01 on the keel posts and legs. Fit the 2 rear keel M3x30 into the tapped bulkhead, then the 2 front M3x30 with nyloc nuts under the spine, then the 2 leg M3x12. Do the screws up hand-tight first, then tighten them all.
6. IMU mount TB-06 on the spine (countersunk screws + nyloc nuts), board arrow forward.
7. Nucleo: TB-05 on the 2 BFMC standoffs + TB-05s spacer.
8. Jetson tray and power board tray with thumb screws. Route the battery lead under the deck, along the spine.
9. Nose TB-07 on the bumper holder (it replaces the 2 bumper screws). URM37 in the cradle, cap TB-08.
10. Rear saddle TB-09 on the tower (2x M3x16 through the old body-post holes).
11. Posts into the sockets, then clamp them. Carriage, wedge and cradle, then the camera. Default setup: front 150 mm with the 10 deg wedge, rear 150 mm with the 5 deg wedge.
12. Cables: a short USB 3 cable to each camera, clipped to the post. Leave a loop at the carriage so the height can change.
13. Measure the CoG (section 10, Phase 0) and write the numbers in the log.

## 10. Test phases (same plan as the RR27, with the Research3 targets)

| Phase | What | Pass when |
|---|---|---|
| 0 Bench | Fit check; kill switch; **measure the CoG**: 4 kitchen scales under the wheels give x and y. Then raise the rear axle by a known angle θ: h = r_wheel + L·ΔW_front / (W·tan θ), with r = 32 mm, L = wheelbase | Kill < 100 ms; measured CoG within 5 mm of the model (64 mm); weights logged |
| 1 Calibration | Camera intrinsics, then extrinsics per wedge (store one file per height/pitch); IMU bias at rest | Reprojection < 0.5 px; IMU yaw drift logged |
| 2 Slow laps, 1 m/s | Record camera + IMU + wheel speed bags; check vibration on the images at the post (look for blur) | No dropped frames; wheel-speed error < 3 % |
| 3 Racing line, 2-3 m/s | Same stack as planned for the RR27 | 10 clean laps; rail deviation < 5 %; latency < 80 ms |
| 4 Pose sweep | Repeat laps at heights 130/150/170/190 and pitches 5/10/15 to pick the RR27 camera pose with data | One data set per pose, named by height + wedge |
| 5 Crash / foam | Low-speed hits into foam; then check every mount and the camera pose | No cracks; camera extrinsics move < 0.5 deg |

## 11. VERIFY on the real car before printing the matching part

1. Bosch power board: 3 M2 hole positions, measured with a caliper (taken from the team CAD) -> TB-04.
2. Jetson carrier standoff thread: M2.5 or M3? (the tray uses M2.5 inserts) -> TB-03.
3. D435i back screw spacing: 45 mm, M3 -> TB-12.
4. URM37 board size (51 x 22 assumed) and transducer height -> TB-07.
5. Can you reach a nut under the spine at the 2 front keel holes? If not, use M3 inserts in the keel posts instead.
6. Wheelbase: 231 mm (CAD) or 260 mm (Reely spec)?
7. The foam bumper must not stand higher than the URM37 transducers (z about 63).
8. Battery: does the 10000 mAh pack (190 x 70 x 50) fit under the deck with the legs on the right? The 5200 mAh pack does in CAD.

If a number is different, change it at the top of `source/tb_build.py` and rebuild:
`python tb_build.py <split BFMC pickle> <out>` then `python tb_check.py bfmc.pkl keep.pkl out` (needs cadquery, trimesh, matplotlib).

## 12. Check results

15 contacts found against the kept Bosch parts, and every one is intended. They are: screws that are being replaced (rear keel M3x28, bumper screws, two screws of the removed BFMC tower), faces that touch by design (BFMC standoffs, shock tower, wedge on cradle), and the URM37 sitting in its cradle. Deepest unintended overlap: 0.18 mm (spacer on the arrow plate), which is a print-tolerance contact. Details are in `clash_check.json`.
