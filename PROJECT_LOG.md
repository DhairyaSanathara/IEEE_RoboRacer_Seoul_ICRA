# RoboRacer project log

A running, dated record of everything that happens in our IEEE RoboRacer (ICRA 2027, Seoul) project: what was done, what was decided, and where the files are. Newest entries are at the top.

This log is kept in two places that must match:
- **GitHub:** `PROJECT_LOG.md` in the root of this repo
- **Google Drive:** [Google Doc "RoboRacer project log"](https://docs.google.com/document/d/1Ssu0H_LtzobOs1bA_mz5OX-6evhcax9OA0tb6WvqjRM/edit) in the [RoboRacer folder](https://drive.google.com/drive/folders/1nl92hCcU0z6I5Rw_f9yL-q0RfqgAsei2)

## How to add an entry

1. Add a new entry **at the top of the Log section**, under the right date heading (create the date heading if it isn't there). Use the date in India time.
2. Write 1 to 4 short lines: what happened or was decided, and why if it matters.
3. Add a **Files** line with links: repo path and Drive link. If something is only in one place, say so.
4. Make the same change in **both** this file and the Drive doc, in the same sitting.
5. Upload the work itself to both the repo and Drive before logging it. Files over ~10 MB can't go to Drive through Claude: say "repo only" and why.

Entry template:

```
### Title of what happened
What was done or decided, in plain words.
Files: repo `path/` · Drive [name](link)
```

Repo base: https://github.com/DhairyaSanathara/IEEE_RoboRacer_Seoul_ICRA (links below are relative to `main`).

---

## Log

## 28 Dec 2026

### What "A" and "B" mean in the team's mechanical repo (answer)
They are two G-code versions of every b26v1 printed part: A = CAD hole sizes, B = every hole +0.10 mm (b26v1 `b26v1/print/README.md` L24, L197). Print the fit coupon to pick per printer; print both, fit the better, keep the other as spare.
Files: chat answer only (thread "Document the team's mechanical repo")

## 26 Dec 2026

### Final car (b26v1) pictures from the team's mechanical repo
Samarth's b26v1 renders (branch b26v1, commit 5ff3d63, 25 Dec, round 5) captured in 4 views: front-left, rear-right, top, left side. 3D model is `cad/neutral/b26v1_car.glb` there.
Files: repo `docs/odyssix-org/b26v1-renders-2026-12-25/` · Drive [OdyssiX b26v1 final car renders](https://drive.google.com/drive/folders/1FOWhm0HOjQMPmqGPEhiI3fQagFxvqemn)

### IMU dimensions from the team's mechanical repo (answer)
BNO085 (Adafruit 4754) on b26v1 (commit 5ff3d63): board "about 23 x 18 mm" (`docs/B26V1_PARTS.md` L103), M2 holes 17.78 x 20.32 mm, dia 2.5 (`b26v1/FASTENERS.md` L115), PCB 1.6 mm, 2.5 g, printed support 31 x 31 x 7.5 mm. Board size conflicts with the hole pattern (23 Dec version said 25.4 x 22.9 mm): calliper the board.
Files: chat answer only (thread "Document the team's mechanical repo")

## 23 Dec 2026

### Team OdyssiX `mechanical` repo documented; cone (cylinder) colours confirmed
Read all 4 branches of the team org repo (read-only, nothing changed there): main = BST1 track (Dhairya owns it, banking CAD first), b26v1 = the race car on the Reely FS53113CE chassis (231 parts, FEA SF 9.3, 4 calliper checks before driving), b26v0 archived, b23 chassis study.
Cones: blue = left boundary, yellow = right, orange = start/finish + braking, matte paint (main `track/bst1/README.md` lines 40-43, 93). The cylinder is only the sim proxy; real cones are tapered.
Files: repo `docs/odyssix-org/2026-12-23-mechanical-repo-guide.md` · Drive [Team OdyssiX mechanical repo - full guide](https://docs.google.com/document/d/190POwyqZcWo1OSuuk5uBNXVh4AbMlU2fzxbRFjGui5E/edit)

## 22 Dec 2026

### Everything put on GitHub; repo ready to use from a terminal
All 25 open pull requests merged into main in one go, plus a full copy of the shared cloud project folder (2,672 files) under `project-files/`. Added `CLAUDE.md` (current goal, rules, folder map) so Claude Code in a terminal knows the project, and `tools/setup-windows.ps1` to clone the repo to `C:\Users\<you>\roboracer`.
Files: repo `project-files/`, `CLAUDE.md`, `tools/setup-windows.ps1` (repo only: 1.4 GB raw copy is too big for Drive through Claude)

## 21 Dec 2026

### Bosch test car: Jetson UPS and real Orin Nano put back, whole car in one SolidWorks assembly
The 19-20 Dec kit had left out the BFMC 2026 Jetson UPS (Waveshare UPS Power Module C, 3 cells) and used a Jetson Nano B01 instead of the team's Orin Nano dev kit. Both are now taken from the team file `Final+Assembly.stl`. The prints Sd already made are kept. Only 3 small new parts are needed: TB-15 URM37 holder on the printed nose (the real URM37 is too wide for the nose window), TB-16 UPS frame and TB-17 Jetson frame on the printed Jetson tray. Cap TB-08 is not used.
`BFMC2026_FULL_CAR_ONE_ASSEMBLY.SLDASM`: 248 parts on one level, no sub-assemblies, 570 mates good, none loose, nothing missing against the car assembly. Opens from Sd's Desktop folder `IEEE ROBORACER/1_SOLIDWORKS_NEW`.
Files: repo `cad/13_bosch-testbed-mounts-2026-12-19/solidworks/` (`KEEP_CHANGE_PRINT.md`, PR #22) · Drive [PRINT_THESE_3 zip](https://drive.google.com/file/d/1Vni460N6tScEJdwdLiZZzccd2L6TKxW5/view) and [KEEP, CHANGE, PRINT](https://docs.google.com/document/d/10IwmLwkBjLMwe1nEo8viYiMcLKx6A1s6AckU2banf0Q/edit) (SolidWorks files are repo/laptop only, too big for Drive upload)

### Drawing datasheet of our previous car (BFMC 2026, team Odysiix)
20-sheet A3 datasheet drawn straight from the team's own Fusion CAD: cover with key data, general arrangement in 4 views at 1:2 with dimensions (L 348.7, W 193.6, H 149.5, WB 231.4, track 150.3/150.9, tyre 63.8 x 34.4, ground clearance 23.7), iso and exploded views, 4 sections (also as DXF), part call-outs and height stack, a parts list of 48 part types, and a 3-view + iso sheet with sizes for every part. The original Fusion sketches can only be read inside Fusion, so a one-click export script is included.
Files: repo `cad/01_bfmc-odysiix-original/drawing-datasheet-2026-12-21/` · Drive [BFMC car drawing datasheet (21 Dec 2026)](https://drive.google.com/drive/folders/1Jn_quqvZMKQnkG1fpUoHiieLp9HMlSjH) (PDF in 5 parts, Drive upload limit 7 MB; the single 26 MB PDF is repo only)

### Fresh start: Slash 4x4 VXL Ultimate only, simulation first
Restart on Sd's call: the Slash 4x4 VXL Ultimate (68277-4) is the only target car, BFMC is a loose reference, no printing or building for now. Sourced data for every component (Orin Nano Super, STM32 F401RE, VESC vs VXL-3s, UPS, power split, IMU, URM37, 2x D435i), an unbiased LiDAR vs stereo comparison (drop 2D LiDAR, cameras first, 3D LiDAR tested in sim until the 31 Jan gate), the chassis split (keep stock / stock + 6061 parts / new 6061 plate) and a test-then-build HPC sweep plan with gates G0-G4. New finding: the organisers' 3D simulator (f1tenth/roboracer_sim, MuJoCo/MJX) is public. Nothing runs on the HPC until Sd says go.
Files: repo `planning/2026-12-21-slash-sim-first-plan/` · Drive [RR27 fresh start - Slash 4x4 VXL Ultimate, simulation first (21 Dec 2026)](https://docs.google.com/document/d/100x14yQQtANU6qW83r2oYXEUsty9Mr6WZLY4g_fvUeU/edit) · live doc https://claude.ai/artifact/TrURuSEwUZ7Ed7FxZok7Y9

## 20 Dec 2026

### Bosch test car: full SolidWorks car on Sd's Desktop + assembly guide
Desktop folder "IEEE ROBORACER" (Pack and Go, 370 MB, opens with no missing parts or broken mates): every part, all 136 screws/nuts/inserts/washers/sleeves mated, exploded view with collapse animation in build order, 12-page assembly guide PDF, HOW_TO_ASSEMBLE.md. TB-07 nose fixed (a bar blocked the URM37 sensors; old prints: cut the 5 mm top bar between the screw posts). Print pack rev2 replaces the earlier zips.
Files: repo `cad/13_bosch-testbed-mounts-2026-12-19/solidworks/` (commit 21a7995, PR #22) · Drive [SolidWorks native build - CURRENT](https://drive.google.com/drive/folders/1soSu1wa5yt8HZdpV108JyqRUisKioUrW) (full SolidWorks folder is laptop/repo only, too big for Drive upload)

## 19 Dec 2026

### Bosch test car mounts rebuilt natively in SolidWorks (CURRENT print files)
All RR27-TB mounts rebuilt on Sd's laptop as native SolidWorks 2027 parts (feature trees, dimensions file), assembled on the Bosch car: 495 mates, 0 broken, no clash with kept Bosch parts, height 191 mm, ~2.3 kg, CoG z ~66 mm (estimated masses). The rebuild found and fixed faults in the cloud files (closed nut pockets TB-07/09/11, blocked clamp holes, TB-07 screws over nothing, TB-05 Nucleo pin clash, TB-03 Jetson clearance, TB-11/12/14 camera screws). Print only the SolidWorks STLs; TB-11/12/14 fit only each other. Corrected screw list in CHECKS.md. To measure before printing: plate slots/edge, power board holes, Nucleo pin length, Jetson model/ports, rear tower thickness, URM37 size.
Files: repo `cad/13_bosch-testbed-mounts-2026-12-19/solidworks/` (PR #22) · Drive [SolidWorks native build (19 Dec 2026) - CURRENT](https://drive.google.com/drive/folders/1soSu1wa5yt8HZdpV108JyqRUisKioUrW) (assemblies and 141 MB Pack and Go are repo/laptop only)

### Bosch test car: open mount kit RR27-TB (2 cameras, ultrasonic, low CoG)
New screw-on PETG mounts for the BFMC/Bosch car (no body): open 20 mm grid deck with the Jetson low and central, UPS removed, power board centred, IMU at the CoM, front + rear D435i on 20x20 posts with swap-in pitch wedges, URM37 at the nose, drill jig. Clash-checked against the team CAD. CoG 64 mm, 52.6 % front, rollover 1.18 g (mounts alone drop CoG 5 mm; second camera adds it back). Only 2 new holes, bottom plate right edge (x -34.3 and +31.7, 4.5 mm in); nothing drilled in the spine.
Files: repo `cad/13_bosch-testbed-mounts-2026-12-19/` (STL print folder, STEP, drilling PDF, README) · Drive [Bosch test-bed open mounts RR27-TB (19 Dec 2026)](https://drive.google.com/drive/folders/1CYel0hH3LE6hkMB7KXTdI7hAcKBMTph0) (56 MB full reference STL is repo only)

### Motor and ESC datasheets for both cars
Official maker files for the Bosch car motor (Hobbywing QuicRun Fusion SE 1800 Kv), the RR27 motor (Traxxas Velineon 3500 Kv, 3351R) and the RR27 ESC (Flipsky FSESC 6.7 PRO), with a side-by-side spec table. Flag: Flipsky's own manual says the FSESC 6.7 PRO needs 14 V minimum (4S), but its product page says 8 V. Confirm with Flipsky before running it on our 3S packs. Traxxas publishes no current rating or shaft size for the Velineon, so measure the shaft.
Files: repo `vehicle-kb/05_power-motor-control/MOTOR_ESC_DATASHEETS_2026-12-19.md` + `datasheet/` folders under RRP-031, RRP-047, RRP-128 · Drive [Datasheets - motor and ESC, both cars (19 Dec 2026)](https://drive.google.com/drive/folders/150HcOQROiq6XqKa1ygonVu3Uw4bXALuQ) (16 MB Hobbywing original is repo only)

### Vehicle engineering knowledge base (screws to sockets)
One knowledge base for the physical car: 198 items (Slash parts, electronics, connectors, wiring, fasteners, inserts, bearings, 52 printed mounts, machined/CF/laser parts, aero, tools) in 12 systems, one folder per part with PART.md, CAD (STEP/STL/3MF/SLDPRT), drawings, datasheets and preview images; master register (xlsx/csv + live Google Sheet), fastener roll-up and a gaps list. Keeps the Parts Library RRP numbering and RR27-M mount names. Found 13 needed items not on the purchase list (dowels, M3x30/M3x6/M2.5x12/M2x6, 9 mm washers, sleeves, 10x3 magnets, CF tube, 6061 stock, CF plate), ~27 thumb screws vs 16 knobs, and the M-26d/M-26e name clash.
Files: repo [`vehicle-kb/`](vehicle-kb/) (PR #21) · Drive [00 RR27 Vehicle KB - START HERE](https://docs.google.com/document/d/1KunlchwvAw6tGZEQCAQ1RU9L1HIZU6Dv_t-eIYPLEyM), [05_VEHICLE_KB](https://drive.google.com/drive/folders/1uRRZxJ53XXj7cvBizqdcgoEVMN-4MgrH), [Master register sheet](https://docs.google.com/spreadsheets/d/11OQ8Xg24mgri-FdQSPtSCAfmAtUi1rVGfit16y_nFf0)

## 18 Dec 2026

### Drive and GitHub brought up to date; all open pull requests gathered into one
Checked every project file against Sd's RoboRacer Drive. Added what was missing: STEP files, imu.py and a complete zip (all 16 STLs + 4 STEPs) for PRINT NOW (old 8-file zip renamed SUPERSEDED); IMU base STEP, per-part DXFs, DXF preview and README; design-lead README. Marked the current purchase list "CURRENT" and 9 older purchase lists "SUPERSEDED" in 02_ORDERS. New "00 START HERE" Drive index for the team. Drafted a funding-support email to Prof. Aditya Tiwari (IEEE Gujarat), not sent. In GitHub, the 19 open pull requests (14-17 Dec work) are merged into one branch with this log combined, plus the BFMC car mounts STLs.
Files: repo `docs/DRIVE_INDEX.md`, `planning/funding/outreach/`, `cad/14_bfmc-car-mounts-print-2026-12-17/` · Drive [00 START HERE - Drive index](https://docs.google.com/document/d/1j0LTxtf7Jmjkn1QxOoMQOWmJa45agsV8V4TtTQAPbFs/edit) · [Draft email to Prof. Aditya Tiwari](https://docs.google.com/document/d/1obVB9jN_BCxR1b9sGKPCtCNVZH6Cr7tLZi3rlkI1haI/edit)

### Laser-cut IMU base (acrylic DXF)
Sd needs the IMU held level and steady on the car's 19 mm aluminium bracket. Made a 4-plate 3 mm acrylic stack (31 x 53 x 12 mm): glued base block with 4 captive M3 nuts bolts to the bracket's 4 holes; the IMU (BNO085) bolts flat on a removable deck that relocates on 2 snug holes. Rigid, no foam (13 Dec team decision). Bracket hole pattern measured from photos (about ±0.5 mm): cut the test coupon first.
Files: repo `cad/13_imu-laser-base-2026-12-17/` · Drive [IMU laser-cut base (17 Dec 2026)](https://drive.google.com/drive/folders/1TEi9NZ4FbNHaaRfmRWfD0xWoPn_2pOkG)

## 17 Dec 2026

### BFMC car mounts as print-ready STLs
13 STL files taken from the team's own BFMC 2026 CAD (nothing redrawn), each a closed body turned for the print bed. Group A is the team-made mounts: Jetson and camera deck, power board tray and posts, STM32 posts, IMU tray. Group B is chassis plastic that the photos show as factory parts, so print those only as spares. Metal plates, screws and the foam bumper are left out. Not sliced or test printed yet.
Files: repo `cad/13_BFMC_mounts_print_17_Dec_2026/` · Drive [BFMC car mounts - print STLs (17 Dec 2026)](https://drive.google.com/drive/folders/1ppyt31696RZB401bThF1FacseAs1XBvQ)

### Strength re-check fixes: shelf, power board tray, camera clamp, Nucleo tray
The strength thread re-checked the new mounts. The box shelf failed on vibration (about 60 Hz, on the 62 Hz driveshaft line, carrying the kill relay). The power board tray was too floppy standing upright. New versions replace the old ones in the PRINT NOW folder: M-38b (rim and cross ribs, 4 corner screws), M-12b (side cheeks make it a channel, about 150 Hz estimated), M-26e (5.1 mm holes for metal sleeves) and M-35b (M3 bosses OD 8). They were made by editing the laptop's STLs in the cloud. The SolidWorks parts still need the same changes.
Files: repo `cad/12_PRINT_NOW_17_Dec_2026/` · Drive [PRINT NOW 17 Dec 2026](https://drive.google.com/drive/folders/1tDyXWW-FYG3X59s7RHPHt4GIWWW1wQNx)

### Power board tray M-12, IMU mount M-36 and 5 more printed parts
Built in SolidWorks on the laptop and checked in the full car with no clashes. M-12 holds the BFMC power board (80 x 57) upright on the box shelf. It uses 3 M2 inserts on integral posts, rests under the free edges, cable-tie slots and 2 thumb screws. This replaces the BFMC loose 5 mm tubes and the unsupported overhang. Check the 3 board holes on the real board before printing. M-36 is the rigid BNO085 mount on the camera bar and is the one to print (M-10/M-11 are bench only: too wide for the deck gap, and the camera blocks them). Also added: M-33 Jetson Nano tray, M-34 fan guard, M-35 Nucleo tray, M-38 box shelf, M-26d front camera clamp (items 12-16). None has had a strength test yet. The model weighs 5.29 kg, over the 5 kg limit: weigh the real chassis.
Files: repo `cad/12_PRINT_NOW_17_Dec_2026/` · Drive [PRINT NOW 17 Dec 2026](https://drive.google.com/drive/folders/1tDyXWW-FYG3X59s7RHPHt4GIWWW1wQNx)

### IMU mount redesigned (rigid, keyed) for printing
Sd reported that the BFMC IMU mount was a problem. New BNO085 mounts are rigid (13 Dec team decision): M-10 on the deck grid (60 x 40, 4 M2.5 inserts on the Adafruit 20.4 x 17.8 pattern, keyed with one dowel and one slot, +X arrow), and M-11a/b, which clamps onto the 20 x 20 carbon camera spine. Both are in the PRINT NOW folder. The power board tray M-12 is next, from the BFMC CAD outline.
Files: repo `cad/12_PRINT_NOW_17_Dec_2026/` · Drive [PRINT NOW 17 Dec 2026](https://drive.google.com/drive/folders/1tDyXWW-FYG3X59s7RHPHt4GIWWW1wQNx)

### PRINT NOW folder (only parts safe to print today)
These 6 parts were checked against the SolidWorks car: deck nut rails (M-08a x4, M-08b x2), thumb knobs M-09 x16, XT60 holders M-05 x2, TPU cable clips M-06 x12 and the TPU antenna holder M-07. A settings sheet gives the print order. The Jetson tray and the receiver, UBEC and relay trays from pack v1 are withdrawn: they don't fit the car. Their final versions are waiting on caliper sizes.
Files: repo `cad/12_PRINT_NOW_17_Dec_2026/` · Drive [PRINT NOW 17 Dec 2026](https://drive.google.com/drive/folders/1tDyXWW-FYG3X59s7RHPHt4GIWWW1wQNx)

### Strength re-check of the 17 Dec "print now" mounts
Re-checked the mounts from the SolidWorks thread (M-12, M-26d, M-33, M-34, M-35, M-36, M-38) using geometry measured from their STLs. M-38 box shelf fails on vibration: its flat 3 mm floor resonates at about 60 Hz, near the drivetrain, and it carries the kill relay. Fix: add a rim and cross ribs, and use 4 screws. M-12 power-board tray fails only if it stands upright held by its bottom edge (~26 Hz); fix with a gusset or a top tie. M-26d camera clamp needs metal compression sleeves. The rest pass. The model mass is 5.29 kg, 290 g over the rule.
Files: repo `planning/vehicle/structural-validation-2026-12-16/recheck-2026-12-17/` · Drive [Strength and load validation - RR27 race car (16 Dec 2026)](https://drive.google.com/drive/folders/10vdjnJO9cvbxKc2KbZ16b_JKqyKVhhtp)

## 16 Dec 2026

### 3D print pack v1 (board trays and small mounts, ready to slice)
13 printable parts to mount standard RR27-MS1 (20 mm deck grid, 2 thumb screws + 2 steel dowels per module, heat-set inserts): Jetson Nano tray, receiver / UBEC / kill-relay trays with clamp bars, XT60 holders, deck nut rails, thumb knobs, TPU cable clips and antenna holder. About 10 h, 131 g in total. One-page PRINT_LIST.md in print order, with a do-not-print-yet list (camera spine CF, VESC tray 6061, aluminium blocks, camera/box/body parts still changing).
Files: repo `cad/11_rr27-print-pack-v1/` · Drive "RR27 print pack v1"

### Native SolidWorks car, stage 1 (editable parts, aero body)
The new car rebuilt on Sd's laptop as native SolidWorks parts and assemblies (sketches and dimensions, one RR27_dimensions table): Slash Ultimate tub and running gear, electronics, and an aero body with the two D435i in a closed front face. Mated assembly 554 x 301 x 307 mm, 4,869 g (no wiring, diff gears or sway bars yet); overlaps cut from 117 to 10. Next: final modular 3D-printable mounts to standard RR27-MS1 and the load results, Pack and Go, STL.
Files: repo `cad/09_rr27-solidworks-native/` (SLDPRT/SLDASM, repo only: Drive connector size limit) · Drive [stage 1 renders](https://drive.google.com/drive/folders/109w86itc3td1Dk-FH5mBhrzDHozY0bYo)

### First full assembly of the new car (STEP for SolidWorks)
All collected parts placed on the Slash running gear and our rev D plates in one STEP assembly (4 sub-assemblies, 250 parts). Slash parts are PROVISIONAL (named PROV_SLASH_*, estimated shapes) until calipered. Checks: L 598 x W 298 x H 312 mm (rules pass), about 4.57 kg (limit 5), 0 unexpected clashes. Design changes found: CP08 needs Jetson Nano holes, CP09 mast needs D435i holes and a wider top bar, CP13 pocket must fit the BNO085, battery posts about 12 mm longer for the 37 mm drive pack, new shelf in the signature box; hall S2 has no free spot in the provisional transmission.
Files: repo `cad/08_rr27-new-car-assembly/` · Drive "RR27 new car - real parts collection (16 Dec 2026)" / Assembly

### Real parts collected for the new car (data for the precise SolidWorks assembly)
Numbered parts list of every part that goes into the new car (Slash Ultimate base + Jetson Nano, 2x D435i, BNO085, Nucleo, FSESC 6.7 PRO, hall sensors, URM37, FS-iA10B, our plates, fasteners): 95 lines RRP-002 to RRP-096, each with part number, maker, link, dimensions, mass and a folder of CAD. Real CAD found for the D435i (Intel mesh), Jetson Nano, BNO085, XT60, TO-92; datasheet-sized models for motor, servo, VESC, batteries, receiver, URM37 and other boards; ISO models for all fasteners. Traxxas publishes no Slash CAD, so 40-odd Slash parts must be measured: 69-item VERIFY list. Blocked maker files (Intel/NVIDIA/ST STEP, Traxxas manuals) go through a one-click laptop script.
Files: repo `cad/07_rr27-new-car-real-parts/RR27_new_car_real_parts_2026-12-16/` · Drive Parts Library 01_PARTS (RRP-002..RRP-096) + "RR27 new car - real parts collection (16 Dec 2026)"

### Competition document revised from Sd's marked-up print
Applied the hand-marked changes: roles corrected (Diyan Patel Team Lead + Electronics/PCB; Dhairya Sanathara Vehicle Engineer; Philip Ryan Rocha Perception Engineer; Hirva Vekariya System Tester; Samarth Prashant Bankar Technical Mentor, full-stack robotics + embedded), race described as multi-car, internal gate codes, travel-grant note, version line, lab-room request and car-carriage row removed, AU's BFMC entries 2021, 2022, 2024, 2025, 2026 highlighted, Mumbai departure preferred, signature by Prof. Sanjay Chaudhary (Associate Dean, SEAS). Email shortened to match. Later the same day the hardware total was updated to the revised purchase list (₹2,08,636 = ₹1,83,636 + ₹25,000 spare), so totals are ₹12.0 / 16.6 / 25.5 lakh.
Files: repo `planning/university/competition-document-2026-12-15/` · Drive [Competition document for University (15 Dec 2026)](https://drive.google.com/drive/folders/1K_Ki8WvO7ZBnTTIKOAxRJY8lZoiC1RVE)

### Vehicle design-lead package for the race car
One engineering package around the RR27 car (Slash Ultimate running gear on our rev D plates, Jetson Nano + STM32, camera-only): master dimension table with formulas (the authority for the CAD threads), 27 mounting interfaces, mass + CG budget (4,722 g nominal incl. a 150 g body allowance, worst case 5,548 g, CG 92 mm, 48 % front, rollover 1.24 g), packaging/serviceability and thermal review, wiring plan (25 wires, fuses, 3-layer kill chain, grounding), rule matrix (33 lines), one VERIFY list of 98 checks in measuring order, and 18 conflicts between earlier documents. Main flags: weight at risk, signature box has zero size margin (make it 126 mm), VESC sealed in the box (heat + access), no free Jetson USB port, 5 V budget at the Nano's 4 A limit, ground clearance 47 vs 26 mm unresolved.
Files: repo `planning/vehicle/design-lead-package-2026-12-16/` · Drive [Design lead package - RR27 race car (16 Dec 2026)](https://drive.google.com/drive/folders/1Q7QKIGpP9W8L84Fq5vauheSFLKKS3x8z)

### Aero body shell rev B: one front camera, one rear camera
Sd changed the camera plan to one D435i facing forward and one facing back. The front pod now holds one camera at the centre line (116 x 39 mm, x 18-126); the cowl and nose are unchanged. The rear D435i sits inside the signature box, glass flush in the box rear face at x -158.5, z 230 (keep it at z 225 or higher, or the rear tower and bumper enter its view). Its view clears the rear chassis by 22 mm. The URM37 moves to z 110-162 and the VESC outlet stays below z 105, with a heat baffle (the D435i is rated to 35 C). Drag area 0.035 vs 0.054 m2 today (estimate), shell mass about 136 g. Open item: check with the organisers that openings in the signature box rear face are allowed.
Files: repo `cad/10_rr27-aero-body/` ([PR #16](https://github.com/DhairyaSanathara/IEEE_RoboRacer_Seoul_ICRA/pull/16)) · Drive [Aero body shell study (16 Dec 2026)](https://drive.google.com/drive/folders/1l6n6GwtsHNtLV_-a-RYgUb2L5lw-zZfb)

### Aero body shell study (rev A)
Defined the body's aerodynamic shape around the cad/08 car and the design lead's limits. The shell has a high nose (arms and tower run under it), a camera pod with nothing ahead of the D435i glass, a cover with a ducted Jetson scoop, and side pods that duct air to the VESC and motor. The signature box is left fully exposed. Checks: tyres clear by at least 6.4 mm at full lock and bump; nothing in the camera depth view. Drag area is about 1/3 lower than today's car (0.037 vs 0.054 m2, estimate). Lift is about +1.3 N at 15 m/s. Shell mass is about 155 g in 0.5 mm polycarbonate. Decision: no wing or diffuser, because they give under 1.5 N of downforce in corners.
Files: repo `cad/10_rr27-aero-body/` ([PR #16](https://github.com/DhairyaSanathara/IEEE_RoboRacer_Seoul_ICRA/pull/16)) · Drive [Aero body shell study (16 Dec 2026)](https://drive.google.com/drive/folders/1l6n6GwtsHNtLV_-a-RYgUb2L5lw-zZfb)

### 3D "GP" training circuit for Gazebo (and AutoDRIVE export)
New 129.6 m off-road circuit `rr3d_gp` built from our car's limits: 11 F1-style corners (hairpin, banked carousel, esses over a hill, chicane, off-camber, sweeper), kerbs, jumps, turf, start/finish and sector gates, racing line, occupancy + elevation maps. ROS 2 package `roboracer_tracks3d` launches it in Gazebo Harmonic with our car (2x D435i, IMU), lap timer and stack driver. Tested in the cloud: Gazebo laps 23.06 s at full pace (plan 22.89 s), clean. AutoDRIVE needs a Unity import (OBJ + waypoints provided). ICRA 2027 track specs still TBA. Draft PR on branch `claude/project-thread-94z91t`.
Files: repo `software/sim2d-and-ros2/ros2_ws/src/roboracer_tracks3d/` + `software/sim3d/rr3d/gp.py` · Drive [RoboRacer GP 3D training track (16 Dec 2026)](https://drive.google.com/drive/folders/1J0viN5S2HuajM7rqKXC1OlrqqRLAJp5V)

### Aluminium vs carbon fibre verdict for every plate and metal part
Compared the two materials part by part on the same load cases (mass, CG, bending and twist stiffness, bottom-strike strength, failure mode, heat, threads, cost). Verdict: a 7075-T6 3 mm bottom plate; CF top deck, electronics deck, box plates and strap; a 20x20 CF square-tube camera spine; 6061 for the motor mount, VESC tray and blocks. Versus the CAD that is +15 g, with the CG 4.7 mm lower (rollover 1.24 -> 1.30 g). All-aluminium would be 96 g over the 5 kg limit. Also includes material tests M1-M6 and the list of software to install.
Files: repo `planning/vehicle/structural-validation-2026-12-16/aluminium-vs-carbon-fibre/` · Drive [Strength and load validation - RR27 race car (16 Dec 2026)](https://drive.google.com/drive/folders/10vdjnJO9cvbxKc2KbZ16b_JKqyKVhhtp)

### Strength and load validation plan for the RR27 car
Derived nine load cases from the 5 kg design mass, speed and geometry: foam crash 50 g, hard crash 100 g on parts, 0.43 m ramp landing 16 g, bottom-out 45 g, rollover 60 g upside down, cornering and braking 1.2-1.3 g, motor torque, vibration (first mode at least 150 Hz for camera and IMU mounts) and screw clamping. Checked 31 printed mounts and variants in PETG/TPU, including layer direction: 21 pass, 1 marginal, 9 fail as planned. The fixes are an aluminium spine for the camera pod (PETG gives 129 Hz), an aluminium VESC tray (too hot for PETG), a ribbed bumper carrier, screws instead of clips for the box shelf, and battery stops printed on their side. CP03, CP10 and CP11g stay metal. Also includes a SolidWorks Simulation how-to, the mount standard RR27-MS1 (shared with the SolidWorks car thread), print settings, 12 bench and track tests, and a 30-item VERIFY list.
Files: repo `planning/vehicle/structural-validation-2026-12-16/` · Drive [Strength and load validation - RR27 race car (16 Dec 2026)](https://drive.google.com/drive/folders/10vdjnJO9cvbxKc2KbZ16b_JKqyKVhhtp)

## 15 Dec 2026

### Competition document for the University (6 pages + email + car import vs India)
Six-page document for the University administration covering the competition and its history, qualification steps, IEEE/RAS membership and ICRA fees, costs as ranges (₹11.1 / 15.1 / 22.9 lakh, hardware fixed at ₹2,34,764), travel, visa (C-3-1 via BLS Mumbai) and accommodation, team roles incl. Hirva as data and test lead, assets, research plan, risks and approvals. Facts verified by three parallel research passes. Car-only Excel: Wheelspin Ultimate lands ₹1.45-1.69 lakh vs ₹58-59k in India (sold out).
Files: repo `planning/university/competition-document-2026-12-15/` · Drive [Competition document for University (15 Dec 2026)](https://drive.google.com/drive/folders/1K_Ki8WvO7ZBnTTIKOAxRJY8lZoiC1RVE)

### Chassis brief PDF for Prof. Shweta Agarwala (meeting 16 Dec, 11:00)
Prof. Agarwala (Associate Dean, materials) asked for a sketch/CAD, target weight, chassis rules and our materials/fabrication options before advising on chassis design. Made a 5-page A4 brief: CAD views with dimensions (598 x 298 x 310 mm), mass budget (CAD roll-up 3,877 g; target 4.0-4.3 kg), CG (est. 82-93 mm, target <= 90), rules table, 3D off-road load cases, material options and 6 questions. Finding: plate + brace + deck in 3 mm carbon = 393 g (fits the 350-450 g budget); 6061 plate + carbon deck = 523 g; all 6061 = 685 g; signature box (389 g) and mast (230 g) outweigh the plate. Gmail reply draft with the PDF attached created in Sd's personal Gmail (not sent).
Files: repo `planning/meetings/2026-12-16-prof-agarwala-chassis/` · Drive [Chassis brief for Prof. Agarwala (16 Dec 2026)](https://drive.google.com/drive/folders/13_eeonXn7eeUa7Q_t75tJlUCA8ppuEOw)

### FINAL IEEE ICRA purchase Excel + 30-page Vehicle Lead Document (team only)
Sd asked for a first-principles rethink of every part and a 30-page document. An independent audit found: 10 A kill relay could not sit in the 60-90 A drive path; no 12 AWG wire; no Traxxas-to-XT60 adapter for the fallback ESC; 7.5 A fuses too big; no compute-pack charge lead; Jetson fan, battery straps missing; TRX1654R not on the official parts list. Fixes: VESC now the Flipsky 6.7 PRO variant with a built-in 300 A anti-spark switch (US$107), relay wired into its switch loop, XT90-S + adapters removed; 12 AWG wire, XT60 plugs and Traxxas adapter added at Wheelspin; 5 A fuses; 2nd XT60/JST lead; fan; straps; TRX1654; trims (7 mm driver, nylocs, jumpers, LED spare, buck converter). Net Rs 1,99,764 (UK 1,21,205 + VESC 9,855 + India 68,704), total Rs 2,34,764. Cart https://wheelspinmodels.co.uk/basket/FWlRMgpF98/ (46 lines, 59 items, GBP 1,204.64). Files in planning/purchasing/traxxas-order-wheelspin-2026-12-14/final/: Final_IEEE_ICRA_2027_RoboRacer_Purchase_List.xlsx (Drive 1J4piVnnyJ-xMhCCPIqmI52Ia5q9tM-MH) and RoboRacer_Vehicle_Lead_Document_TEAM_ONLY_2026-12-15.pdf (30 pages, 11 diagrams, 112 questions; Drive 1McysVw234P7kPrsuaLpf0O3dCkGDBRw-). Earlier approval xlsx and why-each-part PDF superseded (Drive copies trashed).

### Wheel-speed hall sensor: Honeywell SS451A (through-hole) replaces the A1102 chip
Sd asked how the SMD A1102 could be used. Swapped for Honeywell SS451A (Robu Rs 89, in stock): always-on omnipolar switch, 3-24 V so it runs on the STM32's 3.3 V, 3 through-hole legs (solder wires on, no PCB). Wiring pin 1 3.3 V, pin 2 GND, pin 3 to a timer input with pull-up. Net now Rs 1,99,404, total Rs 2,34,404. Wiring figure encoder/RoboRacer_hall_sensor_SS451A_wiring.png (Drive 1ETe0Fvq_jRwnasyDvbGwUD3hBSj6OZxw); approval xlsx Drive 1aCedqTQNOdtiwByoCGTsJov8_tKAfDmV, team PDF 1zSpwr7N69EoFn-7rQVvNbl2hNHtGHo_z (older copies trashed).

### Purchase list for approval v2 (net Rs 1,99,568 + Rs 35,000 spare) and team-only "why each part" PDF
Sd's new rule: net expense at most Rs 2,00,000 plus a fixed Rs 35,000 spare budget. Changes: one 512 GB microSD (team has a 256 GB), lab multimeter/caliper dropped, Robu replaces Flipkart where it stocks the item, one VESC only, one spare Velineon. Cuts: spare servo, spare front diff, steel CV front shafts, 4th pair of arms, 2nd charger, 2nd VESC. Independent review fixes: DRV5032 (duty-cycled, misses pulses) -> Allegro A1102; XT60-to-DC-jack lead (12 V into Jetson risk) -> XT60/JST lead to the Bosch board; 7.5 A blade fuses added; 6854X/6853X/6828X/1834 removed (not in the official 68277-4 parts list) -> CV stub axles 6754 + 6753. Wheelspin cart 42 lines / 56 items GBP 1,206.76 incl VAT: https://wheelspinmodels.co.uk/basket/tDpv6upiPj/ . UK Rs 1,21,417 + VESC Rs 8,657 + India Rs 69,494 = net Rs 1,99,568; total requested Rs 2,34,568. Files: planning/purchasing/traxxas-order-wheelspin-2026-12-14/final/ (approval xlsx, TEAM_ONLY pdf with purpose + "without it" for every line, wiring, kill chain, tyre plan, rule checks, verify list). Drive 02_ORDERS: xlsx 1AzSaY5D7rTNAPK3H2JOHmPcaCB4agr4T, pdf 1_BKKtycNWfMLZhDGMjcYaCHXRxwAd8D5.

### Final purchase list for the college (all checks done)
One workbook: Summary, UK Wheelspin (47 lines/63 items, GBP 1,363.02 incl VAT, cart https://wheelspinmodels.co.uk/basket/eJgDXF1aHg/), VESC import (2x Flipsky FSESC 6.7 PRO, works on 3S), India (53 lines, all in stock), owned kit (2x D435i, URM37, Bosch power board...), tyre plan (6 full sets, 3 grip levels), race-day box, 27 rule/physics/power/data checks. Net Rs 2,23,107 + 35% misc Rs 78,087 = Rs 3,01,194; net is Rs 23,107 over the Rs 2 lakh cap (trim option listed). Fixes: 17 mm wrench did not fit M4 wheel nuts (7 mm drivers added), single tyre pairs replaced by full sets, Mini VESCs rejected (4S minimum).
Files: repo `planning/purchasing/traxxas-order-wheelspin-2026-12-14/final/` · Drive Parts Library 02_ORDERS

### Wheel-speed sensors: where they go on the Slash and how the data flows
The Velineon motor is sensorless and the ESC gives no rpm, so speed comes from hall switches. S1: 4-magnet printed collar on the long front centre driveshaft, DRV5032 hall switch on a bracket on the tub floor 2-3 mm away. S2: magnets in the spur gear face, hall switch on the gear cover (the rear centre shaft is too short for a collar). Pulses go to STM32 timer capture, then UART to the Jetson, which fuses them with the IMU and camera odometry for speed control and traction control. India list v3 swaps the AS5600 for 4x DRV5032 + magnets (India Rs 47,367, project Rs 1,64,282).
Files: repo `planning/purchasing/traxxas-order-wheelspin-2026-12-14/encoder/` · Drive [sensor positions](https://drive.google.com/file/d/17VBT4a_lO18BpSIA2WmXrnqten_2Whfr/view), [information flow](https://drive.google.com/file/d/1BVGjMynPTJxxaZEVimRLNeew_IhyItoT/view), [India list v3](https://drive.google.com/file/d/1IwtEaIZiLfWHFGyzH_uUu-6ukc4VwllD/view)

- **15 Dec 2026 (Pick one official dealer):** Full build BOM v2 inside Rs 1.5 lakh: car + all Traxxas spares/mounts from Wheelspin UK (Rs 1,02,161 = GBP 846.19 ex VAT, 40 lines / 50 items in cart, share link https://wheelspinmodels.co.uk/basket/O2cPOM8szG/), screws/electronics/batteries/tools from India (Rs 41,388), Rs 6,400 buffer; total Rs 1,49,949. Tab 'Full BOM v2 (Wheelspin + India)' in the live spares sheet. Files: planning/purchasing/traxxas-order-wheelspin-2026-12-14/full_bom_v2/.

## 14 Dec 2026

### Winning car pick: CG, fit and edge-case analysis
Ranked the base cars by the car they become after the Report 3 modifications: 1 Slash 4x4 VXL HD 68386-4 (our alu tub v3 plate fits it, Velineon 3500, Extreme HD parts, 72 mm clearance), 2 VX3 68454-4 (LCG tub only ~4 mm lower CG with our kit, 47 mm clearance, plate must be redrawn), 3 Ultimate 68277-4, 4 Fiesta ST Rally (donor only, 15 deg breakover). Estimated CG with full kit: stock ~105 mm, Config B ~93 mm, Config B optimised ~89 mm. Report 3 corrections: rollover used overall width instead of contact track (threshold ~1.0 g, not 1.4 g, for the stock car with our kit); the 85 mm CG target is not reachable as packed (use <=90 mm + 12 mm wider hexes); 50 mm foam ahead of the stock bumper leaves only 6.8 mm length margin. Camera: D435i 150-160 mm high, 60-90 mm behind the bumper face, 10 deg down; tube mast (single plate fails 150 Hz). All 177 hyperlinks compiled.
Files: repo `planning/vehicle/winning-car-analysis-2026-12-13/` · Drive [Winning car analysis folder](https://drive.google.com/drive/folders/1uiJ1ygTSgvPH03jQcXdrbZotLPnLScAr)

### Funding proposal for Prof. Nimay written (5 pages + team knowledge base)
Formal 5-page proposal (plain black, PDF + Word) covering the competition, the Slash 4x4 VXL HD 68386-4 import via FedEx (VX3 68454-4 alternative), every other component with vendor links, what we own vs what fails the rules (QuicRun 1800 KV, BFMC and Reely cars), IEEE/RAS membership and ICRA registration for 4, and the India-vs-import comparison. All electronics under Consumables. Base Rs 4,39,714; request 1.5x = Rs 6,59,571, upper limit 2x = Rs 8,79,428. Open: professor's full name, team size, exact Jetson/RealSense models.
Files: repo `planning/funding/professor-proposal-2026-12-14/` · Drive [Funding proposal for Prof. Nimay (14 Dec 2026)](https://drive.google.com/drive/folders/1YT22qv772uMSfQiQiuVbQmF3n8lNRtVN)

### Final car = Ultimate; spares workbook grouped by how often parts fail
Sd made the Slash 4x4 VXL Ultimate 68277-4 final (Wheelspin UK cart now holds only the car, ~Rs 1.47 lakh landed incl. clearance, leaving ~Rs 3.3k of the Rs 1.5 lakh cap). New spares workbook: G1 breaks every session (Rs 66k), G2 wears over weeks (Rs 1.34 lakh), G3 occasional but race-stopping (Rs 1.57 lakh), G4 our electronics + printed parts (Rs 22.5k); all spares Rs 3.80 lakh, so none fit inside the cap and need extra funds. Cinerigs (duty paid) used where stocked, else Wheelspin landed calc; estimates marked. Also set up the Drive Parts Library + Parts & Purchases Register sheet (master checklist, all parts by price).
Files: repo `planning/purchasing/traxxas-order-wheelspin-2026-12-14/spares_by_failure/RoboRacer_Spares_by_Failure_Group_2026-12-14.xlsx` · Drive [RoboRacer Parts Library](https://drive.google.com/drive/folders/1N-PXNXMyeDEuXcDTHI7lIcSxEwKsa1Yu)

### Budget is Rs 1.5 lakh TOTAL including the car: Ultimate no longer fits
Sd clarified the Rs 1.5 lakh includes the car. Imported Ultimate lands at ~Rs 1.44 lakh (FedEx Rs 15k est + 100.6% duty), leaving ~Rs 6k. Recommended: Slash VX3 68454-4 from Wheelspin (same Low-CG chassis, in stock, ~Rs 1.20 lakh landed) + Rs 21k essential spares from Cinerigs/Robu = Rs 1.41 lakh. Cheapest if it comes back in stock: Cinerigs VXL HD/VX3 at Rs 58-59k duty-paid. Decision card sent to Sd.
Files: repo `planning/purchasing/traxxas-order-wheelspin-2026-12-14/RoboRacer_Car_plus_Spares_within_1.5_lakh_TOTAL_2026-12-14.xlsx` · Drive Quotations folder (same name)

### Spares cut to a Rs 1.5 lakh budget: India first, import only what India lacks
Sd capped spares, hardware and tools at Rs 1.5 lakh (car separate) and asked to use Indian sources. New buy list: Rs 1.41 lakh = Cinerigs Mumbai (authorised Traxxas, duty paid) Rs 50k for 25 parts + Wheelspin UK import in the car's FedEx box Rs 86k for 29 parts India doesn't stock (incl. tyre sets 2 and 3) + generic Robu hardware/tools ~Rs 5k (estimate). Indian dealer prices are about half of a landed import.
Files: repo `planning/purchasing/traxxas-order-wheelspin-2026-12-14/RoboRacer_Spares_Buy_List_1.5_lakh_India_first_2026-12-14.xlsx` · Drive Quotations folder (same name)

### Final call: buy the Slash Ultimate + all spares from one authorised Traxxas dealer (Wheelspin Models, UK)
Funds are open, so we chose on reliability rather than price. Wheelspin Models (Cannock, UK) is on traxxas.com/findadealer, has the Slash 4X4 VXL Ultimate 68277-4 in stock (GBP 559) and stocks every spare on our 6-month list (76 lines, 123 pieces; only the hardware kit is due 17 Dec). It ships abroad without UK VAT. Order is GBP 1,995 ex VAT (about Rs 2.41 lakh), about Rs 5.6 lakh landed with 100.6% duty (HS 9503 00 10 car / 9503 00 91 parts; university not DSIR-registered). We picked the Ultimate over the VXL HD (which is on order, not in stock) because its extra parts carry over to our plate chassis. Ask Wheelspin to remove the TQi transmitter and Link module (ETA risk; we use the FS-i6X). Backup: Cinerigs Mumbai special order.
Files: repo `planning/purchasing/traxxas-order-wheelspin-2026-12-14/` · Drive Quotations folder: [order sheet xlsx](https://drive.google.com/file/d/1TBpvrmZDb5ja9OcmGrbDxAZaYg3fisU5/view), [order brief](https://docs.google.com/document/d/1gSkg5011XX3c1l1i4-MG53dZsYTG5BPy43oDpuFOdp8/edit)

### Funding proposal rev 2: Ultimate from Wheelspin UK, phased budget from the register
Reissued as one 5-page file (the 1-page brief + a 4-page proposal) for the Associate Dean. The car is the Slash 4x4 VXL Ultimate 68277-4 from Wheelspin UK (authorised dealer), imported by FedEx on AU's account: Rs 1,42,907 landed. Phase 1 sanction is Rs 1,46,707, inside the Rs 1.5 lakh cap. Phases 2 and 3 total Rs 2,53,073, approved in principle, taken from the Parts & Purchases Register (total Rs 3,99,780). The document also covers the legal route (the University as importer of record; the personal-import route was rejected) and customs line by line. The morning brief, budget and options pages are superseded.
Files: repo `planning/funding/associate-dean-brief-2026-12-14/rev2/` · Drive [Funding brief for Associate Dean (14 Dec 2026)](https://drive.google.com/drive/folders/1eU4wjo14FsamSDV_u7zK7EuLJfseVs5-)

### Dean meeting print pack after the team leader's voice notes
The leader's two voice notes (translated to English) asked for three purchase routes, 4-5 customs printouts and a competition one-pager. Added: a three-options sheet (recommends the team buying legally with pre-approval and AU reimbursing; the "personal use" route is flagged as a customs mis-declaration), a customs reference (HS 9503 00 10: 70% BCD + 18% IGST ≈ 100%; the DSIR research concession is unlikely because AU is not in the DSIR directory), talking points and an email draft. Budget updated with the import thread's figures: the request is now ₹1.90 lakh.
Files: repo `planning/funding/associate-dean-brief-2026-12-14/` · Drive [Funding brief for Associate Dean (14 Dec 2026)](https://drive.google.com/drive/folders/1eU4wjo14FsamSDV_u7zK7EuLJfseVs5-)

### Funding brief for the Associate Dean (print-ready PDFs)
Two one-page A4 PDFs for Prof. Sanjay Chaudhary (Associate Dean, AU). Page 1 covers what RoboRacer/ICRA 2027 is, why we compete, how, the plan gates, the money and official links. Page 2 covers worldwide Slash 4x4 prices (VXL HD / VX3 / Ultimate) with landed cost via FedEx, PO-01..08 and the totals. Request: up to ₹1.93 lakh (₹1.25 lakh with the Indian dealer, ₹1.75 lakh imported at worst-case duty, +10% contingency).
Files: repo `planning/funding/associate-dean-brief-2026-12-14/` · Drive [Funding brief for Associate Dean (14 Dec 2026)](https://drive.google.com/drive/folders/1eU4wjo14FsamSDV_u7zK7EuLJfseVs5-)

### Worldwide price check and import brief for the Slash 4x4 (university purchase via FedEx)
Ahmedabad University will pay for the car and customs, with FedEx doing the import. Checked 16 offers for the VXL HD 68386-4 and VX3 68454-4 (US, Austria, Germany, UK, Switzerland, Australia, UAE, India). Importing one car lands at about ₹1.04-1.29 lakh (HS 9503 00 10: BCD 70%, SWS nil, IGST 18% = 100.6% of price + freight). Cheapest overall is still Cinerigs at ₹58,000/59,000 duty-paid, but it is sold out, so ask them for an ETA first. Best import: New Sun Racing (USA) VXL HD US$399.95; in-stock backups Lindinger (AT) VXL HD and Modellbau-Profi (DE) VX3. No research-institution duty exemption (university not DSIR-registered). Brief has a ready proforma request text for procurement/FedEx.
Files: repo `planning/purchasing/slash-import-landed-cost-2026-12-14/` · Drive [Procurement brief](https://docs.google.com/document/d/1Mpsqs8W38ohHOioDj3c3wBdWsF77EG5FdVKlbW_5Li0/edit), [landed-cost xlsx](https://drive.google.com/file/d/1OcbJcxN5pU6ZZCqXWKPaKC_UaxqshR7K/view) (Quotations folder)

### Quotation-request emails drafted to 6 car vendors
Drafted quotation requests for 1 x Slash 4x4 VXL HD (68386-4) / VX3 (68454-4), vehicle only, delivered to India: Cinerigs, Modellbau-Profi (DE), Hobbies Direct (AU), New Sun Racing (US), Havoc Hobby, CrazyRC. Saved as drafts in Sd's Gmail, not sent; Sd fills in the address/phone placeholders and sends.
Files: repo `planning/purchasing/vendor-quotation-requests-2026-12-14/README.md` · Drive [Vendor quotation requests (14 Dec 2026)](https://docs.google.com/document/d/1-RPaf0uxqvzRxW9rrJ1c4qijkNhUNe9dmYlqRsLeOD0/edit)

### Chinese base cars checked (added to the same list)
Sd asked about Chinese cars. Most Chinese "1/10" cars are 400-460 mm long and fail the 511.2 mm minimum. Only ZD Racing DBX-10 (Havoc Rs 56,875, in stock, 3 mm aluminium chassis) is a candidate, if Havoc confirms its length (470 vs 520 mm). UDI UD1002 fits size but is 3.9 kg (fails). Slash 4x4 stays first choice.
Files: same as below.

### Other base cars available in India (not the Slash 4x4)
Sd asked for other models we can buy in India. Checked about 15 more 1/10 4WD cars at Havoc Hobby, CrazyRC, Ubuy India and cart2india against the size and 5 kg rules. Only the Losi Tenacity SCT (535x297, 2.47 kg, Havoc Rs 50,000) passes on paper, and it is sold out. Senton 223S is in stock (Ubuy Rs 40,923 + customs; cart2india Rs 91,100 all-in) but its listed 3.55 kg fails the weight rule. ZD DBX-10 (Havoc, in stock, aluminium chassis) has a disputed length (470 vs 520 mm). Recommendation: stay with the Slash 4x4 plan; ask Havoc about Tenacity SCT / Slash Ultimate restock and the DBX-10 length.
Files: repo `planning/purchasing/other-base-cars-2026-12-14/` · Drive [Other base cars available in India (not Slash) - 14 Dec 2026](https://docs.google.com/document/d/1gTQk3d7gWrFJoav_uxpa1rhzJb4o3FOYdYhaGq17SaM/edit)

## 13 Dec 2026

### India alternatives to the Slash 68386-4: workbook sheet "India alternatives"
Sd asked for every genuine alternative that is available in India. Checked: Cinerigs, Havoc Hobby, MRC Hobbies, CrazyRC, Daddy Drones and Ubuy India (Amazon.in blocks automated browsers).
- No Slash 4x4 is in stock at any Indian dealer.
- In stock today:
  - Slash VX3 68454-4 on Ubuy India: Rs 51,207 plus customs, about Rs 1.14 lakh landed.
  - Ford Fiesta ST Rally BL-2S on Ubuy India: Rs 45,186 plus customs, about Rs 1.01 lakh landed.
  - Losi Baja Rey 1/10 at Havoc: Rs 1,18,750.
- On pre-order at CrazyRC: Fiesta VXL (Rs 83,299) and Fiesta BL-2S (Rs 63,799).
- These fail the rules: Arrma Senton 223S (over 5 kg with the kit), Rustler 4x4, Vorteks, Granite, Raptor R and Baja Rey 2.0.
- The cheapest route is still a Cinerigs backorder (Rs 58-59k).

Files: repo `planning/purchasing/chassis-purchase-2026-12-13/` (xlsx, INDIA_ALTERNATIVES_2026-12-13.md) · Drive chassis purchase folder

### Realistic stock Slash 68386-4 look in Fusion (body on/off) + race car rev F
Sd wanted the car to look like the Traxxas 68386-4 gallery photos. Built in Sd's Fusion (project "RR27 Full Car (Slash 68386-4)"): "RR27 Slash 68386-4 - realistic stock look (body on)" = Slash running gear on aluminium tub v3 + lugged tyres, split-spoke beadlock wheels, tube bumper, skid plate and a short-course body traced from the Traxxas side/front spec photos (516 x 276 mm, 193 mm high; open bed and cab windows; hide the "Body shell" body to see the chassis). Also "RR27 full car rev F" = rev E race car with the same realistic wheels and bumper. Look-alike only, not Traxxas CAD (none is published).
Files: repo `cad/05_rr27-own-chassis/realistic_slash_68386-4/` · Drive chassis purchase folder (RR27_Slash_68386-4_realistic_look.zip, RR27_slash_realistic_overview.png)

### Full car rev E: Slash 68386-4 on the aluminium tub v3, new Fusion project
Built in Sd's Fusion as a new project "RR27 Full Car (Slash 68386-4)": aluminium tub v3 replacing the plastic 6822 tub, Traxxas running gear (our model from the Traxxas drawings; no real Traxxas CAD exists), real maker CAD for the Jetson Orin Nano, Nucleo-F401RE and other electronics, and the RR27 race kit (deck, camera mast, signature box, bumper). Our own plate parts CP01/03/05/06/07 removed. 598 x 298 x 310 mm, inside the size band. Stock motor and servo mounts still to be modelled.
Files: repo `cad/05_rr27-own-chassis/fullcar_revE_alu_tub/` · Drive chassis purchase folder (renders)

### Aluminium tub v3: flat drop-in plate replacing the Slash 4x4 tub, built in Fusion
Sd confirmed the target: a flat aluminium plate with the 6822 footprint and the Traxxas hole pattern, so every 68386-4 part bolts on and only the plastic tub is replaced. v3 = 6061-T6 4 mm plate 310 x 180 mm (29 holes, slots, motor clearance) + 11 aluminium standoffs for the moulded lugs, built in Sd's Fusion (roboraccer, "RR27 aluminium tub v3 - flat drop-in plate for Slash 4x4 (6822)"); DXF exported from Fusion. Shape from the Traxxas drawing + 6822 product photos; same concept as commercial CF Slash 4x4 chassis kits. Positions are estimates: acrylic test fit on the real car before waterjet. Supersedes v1.
Files: repo `cad/05_rr27-own-chassis/alu_tub_v3/` · Drive chassis purchase folder (RR27_AluTub_v3.zip)

### Aluminium tub v1: shape of the real Slash 6822, built in Sd's Fusion
Redrawn to the real tub: 310 x 180 mm (published 6822 spec), layout traced from the Traxxas 68386-4 chassis drawing, 25 mounting holes for the Traxxas parts, 6061-T6 4 mm. Built in Fusion (project roboraccer). Holes are approximate until the real tub is measured; rev0 superseded.
Files: repo `cad/05_rr27-own-chassis/alu_tub_v1/` · Drive chassis purchase folder (RR27_AluTub_v1.zip)

### Aluminium tub (1:1 replacement of Slash tub 6822), preliminary DXF + measuring guide
Sd's decision: the aluminium chassis is a direct copy of the plastic tub, so every Traxxas part bolts on as on the tub. Preliminary DXF (6061-T6 4 mm, 278 x 164 mm, 22 holes, positions estimated) for an acrylic test fit; measuring guide for the real 6822 tub; rev1 after measuring is the waterjet file. The rev D waterjet plates are on hold.
Files: repo `cad/05_rr27-own-chassis/alu_tub_rev0/` · Drive chassis purchase folder (RR27_AluTub_PRELIM_rev0.zip) · [measuring guide](https://claude.ai/artifact/2LrDo81roiYpmKeZfW7z9z)

### Waterjet DXF pack: aluminium chassis plates for the Slash 4x4 VXL 68386-4
Waterjet-ready DXFs (layers CUT + PILOT, mm) from the rev D design: CP01 bottom plate 6061-T6 4 mm (replaces tub 6822), CP02 top deck 3 mm (replaces tie bars 6823), CP06 battery strap 2 mm. Countersinks and the 2 dowel reams are done after cutting. Check the acrylic CP01 on the real bulkheads before cutting metal.
Files: repo `cad/05_rr27-own-chassis/waterjet_revD/` · Drive [chassis purchase folder](https://drive.google.com/drive/folders/1kxSwEWSOFyDtxm70L09-wcCAO6n9ZFF2) (RR27_waterjet_DXF_revD.zip)

### Pitch doc Rev B: bought car as backup base, VXL HD over VX3
Added "Our point of view: the bought car is the backup base": why we buy a full car even though we make our own chassis (backup we can always race, measuring template, cheapest source of running gear and wheels, autonomy starts 15 Jan), how each part moves between the stock tub and our plate, and a base package (VXL HD RTR, spare 6822 tub, spare wheels/tyres, crash spares, about ₹77-79k). Pick changed to Slash 4x4 VXL HD 68386-4 (cheap 6822 tub in India, mature spares, motor clearly passes torque); VX3 only if VXL HD stays out of stock.
Files: repo `planning/purchasing/chassis-purchase-2026-12-13/WHAT_TO_BUY_AND_WHY.md` · Drive [What to buy and why Rev B](https://docs.google.com/document/d/1xrbsLoZEVVIURzZ5CnEpBK0GC95SAS0oR_w4Z-VxL0o/edit)

### Pitch document: what to buy and why
One document to pitch the purchase. It covers: the rules we must meet, how options were scored, the full chassis comparison and why the Slash 4x4 from Cinerigs wins, why the electronics are bought separately, a buy / don't buy list, the budget (about ₹1.2 lakh of POs, about US$2.2k against the US$5k cap), risks, and talking points. Recommendation: Slash VX3 68454-4 (only if KV ≥ 3184 is confirmed, else VXL HD), then our own 6061 plate chassis (Config B).
Files: repo `planning/purchasing/chassis-purchase-2026-12-13/WHAT_TO_BUY_AND_WHY.md` · Drive [What to buy and why](https://docs.google.com/document/d/1xrbsLoZEVVIURzZ5CnEpBK0GC95SAS0oR_w4Z-VxL0o/edit)

### Chassis and parts purchase comparison workbook + laptop folder
Excel workbook with every Report 3 link and new options: 26 full-chassis offers and 74 part offers in 14 categories, each with rule PASS/FAIL (size band, height, mass, torque/KV, 4S), landed INR, weighted score and rank, Verified (Yes/No/Pending), notes, a verification checklist, cost-cap check and a sheet for our own 6061 aluminium chassis with the Slash geometry (Config B). Top picks: Slash 4x4 VXL HD or VX3 68454-4 from Cinerigs (both 85/100), then Config B. New in-band options found: Team Associated Pro4 SC10, Arrma Senton 4x4 223S, Tekno SCT410 2.0 (aluminium kit). Organised folder with manuals, datasheets and design files on Sd's laptop (Downloads\RoboRacer_Chassis_Purchase).
Files: repo `planning/purchasing/chassis-purchase-2026-12-13/` · Drive [Chassis purchase comparison (13 Dec 2026)](https://drive.google.com/drive/folders/1kxSwEWSOFyDtxm70L09-wcCAO6n9ZFF2)

### Metal (aluminium) chassis options checked
Every Traxxas option in Report 3 has a plastic main chassis. No aluminium Slash 4x4 chassis is on sale now (the STRC LCG kit is discontinued). The only ready-made aluminium car in our size band is the Losi Tenacity TT Pro (4 mm 6061, 536 x 297 mm), which is mostly discontinued and would cost ~₹1.1-1.2 lakh landed. Recommendation: our own 6061 plate chassis on Slash running gear (Config B).
Files: same sellers doc, section "Update: which options have a METAL chassis?"

### Cheaper genuine sellers for the Slash 4x4 and chassis spares
Only Indian dealers on Traxxas's own dealer locator: Cinerigs / The Stockist, Mumbai (+91 93722 16165). Their Slash 4x4 VXL HD is ₹58,000 and the new Low-CG Slash 4X4 Brushless VX3 (68454-4) is ₹59,000, both sold out now, versus about ₹1.05 lakh to import one (plus transmitter/BIS customs risk). Buy the 6822 tub on Amazon.in (₹3,856). Get other spares in one bundled order (Cinerigs quote first, then a single US eBay seller), with customs at about 50-110%. Report 3 fix: 6788 is the front diff, 6789 is the rear.
Files: repo `cad/06_ready-made-chassis-bases/F_sourcing/genuine-chassis-sellers-2026-12-13.md` · Drive [Genuine chassis sellers - cheaper sources (13 Dec 2026)](https://docs.google.com/document/d/1lAzOR9ybeYH-_AGbvtf3jLOmdCANzi0vyGBBx7YrCOk/edit)

### Lab photo additions undone (Sd's request)
Sd asked to keep the reports as they were and keep the 20 lab photos out of the team's shared folders. Removed the photo sections from Reports 3, 4 and 6 (back to 38, 36 and 33 pages), took the photos out of the chassis knowledge base and its register, and out of this repo. The photos stay only in Sd's own Drive folder.
Files: repo `planning/reports/` (restored) · Drive [Report 3 folder](https://drive.google.com/drive/folders/1ce5l8CC9ZdYFHw52V7PHIzQEuqE-uIk5), [Reports 4-7 folder](https://drive.google.com/drive/folders/1Bhih1YAdgHYzf6TKgni7X8QujoLTNqJz)

### Reports 4–7, Report 3 Rev 1.1 and a 1–7 alignment review (for Samarth's proofreading)
Applied the team's final decisions from the Research 3 TEAMDISCUSSION tab: one Slash first, Config A then custom Config B, A/B comparison, second car decided at V4. Report 3 Rev 1.1 fixes Samarth's corrections (VESC 120 A burst, IMU rigid with the camera and not isolated, 4WD is our choice, exact size band 266.4–325.6 mm) and adds the PO-01–07 list (₹1.03–1.27 lakh), phases and new gates V0–V6.
New reports: R4 Jetson autonomy software (BFMC Brain teardown, upgrade backlog, CNN vs classical vision), R5 STM32 firmware and who controls what (VESC current limit as torque proof, 100 ms deadman, 3-layer kill chain), R6 lab track (layout B3 + six validation modules, about ₹1.4–1.6 lakh), R7 hard testing (A/B statistics, kill-chain and torture tests, gate evidence matrix). The alignment review lists errata for R1/R2 and 14 open items.
Files: repo `planning/reports/` (report3-vehicle-development/…Rev1.1.pdf, report4-autonomy-software/, report5-embedded-control/, report6-lab-track/, report7-testing-validation/, alignment-review-reports1-7/) · Drive [Reports 4-7 and alignment review](https://drive.google.com/drive/folders/1Bhih1YAdgHYzf6TKgni7X8QujoLTNqJz) + [Report 3 (ICRA 2027)](https://drive.google.com/drive/folders/1ce5l8CC9ZdYFHw52V7PHIzQEuqE-uIk5); PDF copies in the Research3 folder

## 12 Dec 2026

### Report 3: Vehicle Development Dossier (Car1 test mule to Car2 race chassis)
33-page PDF in the style of Reports 1 and 2, built from the Research 3 brief after reading the whole team Drive folder (car_1 544 files, car_2 164 items, Research1/2/3), the BFMC repos and organiser sources. Key calls: Car1 (Reely Deathwatcher EVO, 1:10 on-road 4WD) is a software/electronics mule only until 1 Feb; Car2 = own plate chassis on bought Slash 4x4 running gear, buy a complete Slash now; Velineon 3500 + VESC so the torque rule is provable (QuicRun can't be current-limited); 3S drive + separate 2S compute pack; 6061 bottom plate for v1; no aero, no in-house composites. Lists conflicts with the tinkering paper and organiser questions. For team proofreading.
Files: repo `planning/reports/report3-vehicle-development/` · Drive [Report 3 (ICRA 2027) folder](https://drive.google.com/drive/folders/1ce5l8CC9ZdYFHw52V7PHIzQEuqE-uIk5) · [PDF in Research3 folder](https://drive.google.com/file/d/1lGdp7rH6rbrKvHQfCUWzRM6CH8oj-eHp/view)

### Team chassis knowledge base in Drive (document control)
All chassis work so far (BFMC reference, ready-made bases, Slash model, acrylic prototype, rev D 3D master, plate chassis pack, sourcing, plans, and 7 superseded designs) organised into the team Drive folder car_2 with a numbered folder tree, file names `RR27-CH-<pkg>-<NN>_<TYPE>_<Title>_Rev<X>_<date>`, status tags, a README per package, a master document register + revision log (RR27-CH-001), and a rules summary (RR27-CH-010-04). Big BFMC native CAD exports (~450 MB) wait on Sd's PC for one drag-drop into package 100.
Files: repo `docs/drive-chassis-kb/` · Drive [car_2 chassis knowledge base](https://drive.google.com/drive/folders/1gVjPzwWkUM0lfqFwxzfNoSQbkUclKENP) · [README RR27-CH-000](https://docs.google.com/document/d/13DUCdnNrNFzv47radzG2WuPpW3WZWU-mm_z-T-Pm0rc/edit) · [Register RR27-CH-001](https://docs.google.com/spreadsheets/d/19xmHdix7XzSMcmJ8LqKEgug90Gtz3VU6Diqxi3SwjGc/edit)

### Acrylic prototype assembly guide + 3D viewer
Build guide for the acrylic prototype: what each laser-cut piece is, where it goes and why (first principles), full screw/standoff/insert shopping list with sizes, 8 build steps with 3D pictures (plus a bench step 0 for screws CP02 would block), wiring, tests to run and acrylic tips. Also a rotatable 3D viewer (build steps + explode slider) and STLs for the 7 printed parts.
Files: repo `cad/05_rr27-own-chassis/acrylic_laser_v1/prototype_guide/` · Drive [Prototype assembly guide folder](https://drive.google.com/drive/folders/1RztKRQmZkYE9aXBOJuhr0_1QI69qffvx) · Claude Doc https://claude.ai/artifact/YXn2DHddFnhvquLACEqqAP · 3D viewer https://claude.ai/artifact/SYyaxA47fw4UuaKQ8rwe4w

### Complete chassis cut file (one DXF)
All 13 acrylic plates once each, cut lines only, real size in mm, on one 528 x 672 mm sheet.
Files: repo `cad/05_rr27-own-chassis/acrylic_laser_v1/cut_only/RR27_COMPLETE_CHASSIS_CUT.dxf` · Drive [RR27 acrylic laser-cut DXF pack v1](https://drive.google.com/drive/folders/1nxlwpjzQht8Kcp0gB8NRHqcvT9tUif5q)

### Cut-only DXF for every acrylic plate
Same as the CP01 file for all 13 laser plates (one red CUT layer, no engraving, 1:1 mm), one file each plus all parts on one 3 mm sheet (565 x 670 mm, mast twice to glue into 6 mm).
Files: repo `cad/05_rr27-own-chassis/acrylic_laser_v1/cut_only/` · Drive [RR27 acrylic laser-cut DXF pack v1](https://drive.google.com/drive/folders/1nxlwpjzQht8Kcp0gB8NRHqcvT9tUif5q) (RR27_cut_only_DXF.zip, RR27_ALL_PARTS_3mm_CUT_ONLY.dxf)

### CP01 bottom plate, cut-only DXF
Just the bottom plate with no engraving: outline + all holes/slots, 260 x 164 mm, 3 mm acrylic.
Files: repo `cad/05_rr27-own-chassis/acrylic_laser_v1/RR27_CP01_bottom_plate_CUT_ONLY.dxf` · Drive [RR27_CP01_bottom_plate_CUT_ONLY.dxf](https://drive.google.com/file/d/1GB9aeEgljZluvdChzev5vEeTT1dbz9Pd/view)

### Project log started
This log was created in GitHub and Drive and backfilled from all earlier work. From now on every piece of work gets an entry here. Missing items were also uploaded: the HPC readiness plan and India buy list into the repo, and the LiDAR pros and cons answer into both places.
Files: repo `PROJECT_LOG.md`, `cad/05_rr27-own-chassis/plan/`, `docs/answers/2026-12-11-lidar-pros-and-cons.md` · Drive "RoboRacer project log", [LiDAR pros and cons (11 Dec 2026)](https://docs.google.com/document/d/1122ESmUb1EQL-CZSy7qHx3bT-X7jvxcLD39mtNc3Ais/edit), final DXF preview PNG added to the acrylic folder

### Final single DXF for the acrylic chassis
Sd asked for one file to just cut. All plates are now in one DXF, `RR27_FINAL_acrylic_3mm_ALL_PARTS.dxf`: 3 mm acrylic, sheet at least 565 x 670 mm, mm at 1:1. Red = cut, blue = fill-engrave names, green = line-engrave part outlines. Engrave first, then cut. The camera mast is cut twice and glued to make 6 mm.
Files: repo [`cad/05_rr27-own-chassis/acrylic_laser_v1/`](cad/05_rr27-own-chassis/acrylic_laser_v1/) (commit 3cb1af0) · Drive [RR27_FINAL_acrylic_3mm_ALL_PARTS.dxf](https://drive.google.com/file/d/17fMgV8zb4I1vq8lIyT9ZOE5UpO519yEO/view), folder [acrylic laser](https://drive.google.com/drive/folders/1nxlwpjzQht8Kcp0gB8NRHqcvT9tUif5q)

### Acrylic laser-cut DXF pack v1 (new, simpler direction)
Sd said the detailed Fusion work was not what was wanted, and chose to laser-cut the chassis in acrylic now as a mock-up to place all parts, with part names engraved. Pack has every flat plate (CP01, CP02, CP06, CP08, CP09 mast, CP11a-f signature box, CP12, CP15), sheets per thickness, plus an all-in-3 mm set and a preview PDF. Motor mount, servo blocks, mast feet, IMU cradle and encoder bracket stay 3D-printed.
Files: repo [`cad/05_rr27-own-chassis/acrylic_laser_v1/`](cad/05_rr27-own-chassis/acrylic_laser_v1/) (commit 7cec0bf) · Drive folder [acrylic laser](https://drive.google.com/drive/folders/1nxlwpjzQht8Kcp0gB8NRHqcvT9tUif5q) (zip + preview PDF)

## 11 Dec 2026

### Full car CAD rev D: makers' real 3D models
Fusion design "RR27 final car rev D - real maker models" uses the makers' own STEP files for the Waveshare Jetson carrier (holes 92 x 58 M2.5) and Arducam OV9281 cameras (34 x 34 confirmed). Nucleo rebuilt from ST's board files (3 holes). 0 clashes. Still placeholder shapes: Orin module (needs NVIDIA sign-in), camera HAT, VESC, IMU board, LiDAR.
Files: repo [`cad/05_rr27-own-chassis/finalcar_revD_real_maker_models/`](cad/05_rr27-own-chassis/finalcar_revD_real_maker_models/) (a02a89e) · Drive [rev D folder](https://drive.google.com/drive/folders/1IOUehb8cKLJL3GdwmxqyvuW13Q4UlIBL)

### Full car CAD rev C: race ready, everything mounted
"RR27 final car rev C - race ready" in Fusion: cameras, Jetson, STM32, IMU and wiring all mounted with standoffs and screws. 598 x 298 x 310 mm, about 3.9 kg, 0 clashes. LiDAR and rear cameras are a hidden optional group, so the race config is camera-only. Fixed the see-through rendering in the Fusion builder.
Files: repo [`cad/05_rr27-own-chassis/finalcar_revC_race_ready/`](cad/05_rr27-own-chassis/finalcar_revC_race_ready/) (106c9d8, 65830cf) · Drive [rev C folder](https://drive.google.com/drive/folders/18TxLVKAmVmGcHqHropo1omZ8qf-boG_k)

### Full car CAD rev B: lead's camera-only architecture
Built to the team lead's report: front stereo pair (2 x OV9281, 120 mm baseline, hardware sync), isolated BMI088 IMU, wheel encoder, Jetson Orin Nano 8 GB + STM32 on a carbon deck, rear signature box, soft front foam, kill switch, with space, power and wiring reserved for a LiDAR and rear cameras.
Files: repo [`cad/05_rr27-own-chassis/fullcar_revB_camera_only/`](cad/05_rr27-own-chassis/fullcar_revB_camera_only/) (f5d9dca) · Drive [rev B folder](https://drive.google.com/drive/folders/1cLoAkv1s_aVlVtbqbbOK3xDfZA4Kkx-D) (the 8 MB zip is repo only)

### LiDAR pros and cons answered
LiDAR is accurate and proven but sees ramps as walls, is costly and has no colour. Recommendation: camera-first (stereo + IMU), optionally a cheap 2D LiDAR as a flat-section safety layer, keep ultrasonics. The lead then chose camera-only for now with LiDAR space reserved.
Files: repo [`docs/answers/2026-12-11-lidar-pros-and-cons.md`](docs/answers/2026-12-11-lidar-pros-and-cons.md) · Drive [LiDAR pros and cons doc](https://docs.google.com/document/d/1122ESmUb1EQL-CZSy7qHx3bT-X7jvxcLD39mtNc3Ais/edit)

### HPC readiness plan for an industrial-grade chassis
Plan for using the Ahmedabad University HPC (SolidWorks, Fusion) to build a manufacturing-grade chassis. Needs from our side: remote access (Claude Code on the HPC), university and licence sign-off, a real Slash measured with calipers, one manufacturer contact. Gates: review 5 Feb, tested prototype + priced BOM 15 Mar, frozen race batch 26 Apr 2027. Includes a priced car 1 buy list from Indian shops (~Rs 59k, about the same as a complete Slash).
Files: repo [`cad/05_rr27-own-chassis/plan/`](cad/05_rr27-own-chassis/plan/) · Drive [HPC readiness plan doc](https://docs.google.com/document/d/1hXXjLhnNA6cAn9FObU9Jy159G-HVlZUtcAJzQPTMzm8/edit), [buy list sheet](https://docs.google.com/spreadsheets/d/1uxba27Bb9ftEVI-IGKKu0dWPLTf4v8A-1CLErXGoE08/edit)

### Knowledge base recrawl: 327 PDFs + organiser profiles
Every RoboRacer web page saved as PDF (327 files) with a coverage list mapping each URL to its file, plus profiles of 24 organisers and faculty with Scholar links and 100 paper briefs. Also in Sd's Downloads as RoboRacer-Official-Websites-2026-12-11.
Files: repo [`knowledge-base/`](knowledge-base/) (0a5a18a) · Drive [Knowledge base folder](https://drive.google.com/drive/folders/1PpXtB7ZkzoaoV2yj16-H9uqQc8WoZFra), [coverage list](https://docs.google.com/document/d/1D88nIrOpt4pehSsDHgEoYkmHdgKwqGVNgjNik-LqMLo/edit), [organiser profiles](https://docs.google.com/document/d/1N-FPrCcaAD1MQ5OLAZU_vLvnLMOYBS6MwXna7a3Jc3A/edit) (Drive has the key PDFs, not all 327)

### Lab test track plan
Three layouts to build in the lab: A 8 x 6 m (17.6 m lap, ~Rs 15k), B 12 x 8 m (29.4 m lap, ~Rs 23k, recommended), C 20 x 10 m with split and bridge (~Rs 39k). Walls of 30 cm yellow sunpack with black stripes, plywood ramp modules, Indian BOM. Waiting on the lab's real size.
Files: repo `docs/track/` in [PR 2](https://github.com/DhairyaSanathara/IEEE_RoboRacer_Seoul_ICRA/pull/2) (open, needs merge) · Drive [track doc](https://docs.google.com/document/d/14cQRjsNEyzTKyRFTgvetQH_MiVgSRWf_OpBNUd26Q48/edit), [drawings PDF](https://drive.google.com/file/d/1gEbPXy_7Q0XNV9azC3KveJFYBKdk7XkQ/view)

### Research paper survey
91 autonomous racing papers in 12 topics with briefs, 15 must-reads and a reading order. Start from the ETH ForzaETH stack; UPenn's 2026 3D-track paper matters for ramps. Camera-only localisation is our biggest risk because little literature covers it.
Files: repo `docs/research/` in [PR 1](https://github.com/DhairyaSanathara/IEEE_RoboRacer_Seoul_ICRA/pull/1) (open, needs merge) · Drive [survey doc](https://docs.google.com/document/d/1_4FKBpuaJxoYMvmxspXORbV1Hb0quNakpKcH1dhOL68/edit)

## 10 Dec 2026

### Team voice note and planning session
Team voice note turned into actions: hardware on hand (Jetson Nano, D435, QuicRun 1800KV, F401RE), roles, the Sat 12 Dec meeting, knowledge-base asks. Planning board photos written up as the registration process and corrected vehicle spec checklist. Finding: the QuicRun 1800 KV fails the torque rule (minimum ~3,200 KV); the Jetson Nano can't run ROS 2 Jazzy.
Files: repo [`planning/voice-note-2026-12-10/`](planning/voice-note-2026-12-10/), [`planning/planning-session-2026-12-10/`](planning/planning-session-2026-12-10/) · Drive [Planning session folder](https://drive.google.com/drive/folders/1v12UFm-R1xCTgx0rsrTNJshUWqKh9Q0j)

### Slash 4x4 chassis CAD community search
No public full Slash 4x4 / LCG chassis CAD exists anywhere; only partial parts. Plan: buy and measure or scan a 6822/7421 tub.
Files: repo `cad/06_ready-made-chassis-bases/` (81878f4) · Drive [Chassis base doc](https://docs.google.com/document/d/1Ozx_aSZ77kbqgKoevvv2TRyrMYiL-ONJc28tpzO_UxU/edit)

## 9 Dec 2026

### Team GitHub repo set up
Private repo created by Sd and filled with all team files (CAD, sim code, docs, knowledge base, planning, media), with Git LFS for big files. Rule: everything lives in both the repo and Drive.
Files: repo root (a0e0993) · Drive ["GitHub repo index" doc](https://docs.google.com/document/d/19E2jt6wpGqTxb2a7sQvywz3QMErQmQgN-P5N9hoMERY/edit)

### Knowledge base v1
310 files: official sites, 57 f1tenth repos rated, datasheets, design reference, BFMC stack. Found ICRA 2026 stats (18 of 29 cars ran a Velineon, 22 a VESC, 22 a Hokuyo).
Files: repo [`knowledge-base/`](knowledge-base/) · Drive [Knowledge base folder](https://drive.google.com/drive/folders/1PpXtB7ZkzoaoV2yj16-H9uqQc8WoZFra)

### Official ICRA 2027 rules live: master plan written
Event site went live: only a 3D off-road track, race days 25 to 28 May 2027, registration about 4 Feb to 18 Apr 2027 (needs an autonomous video and priced hardware list). Size band 266-326 mm wide, 511-625 mm long, max 5 kg, signature box required. Our BFMC car fails the size band, so it becomes the development car.
Files: repo [`planning/master-plan/`](planning/master-plan/) · Drive [master plan doc](https://docs.google.com/document/d/1FVT4zieXAeRnQ0x0knkSz_de4xvs8NrLs5t5LlbfkYY/edit)

### Own chassis: detailed Slash model, plate chassis rev A, ready-made bases
Detailed Traxxas Slash 4x4 VXL reference model (233 parts) in Fusion plus a spares list. Sd chose a plate chassis on bought Slash parts; rev A manufacturing package made (estimated positions, not to be cut until measured). Ready-made bases shortlisted: Slash 4x4 + F1TENTH deck + TUM mounts. Cheaper Chinese chassis compared: only the Remo 1025 is Slash-size.
Files: repo [`cad/05_rr27-own-chassis/`](cad/05_rr27-own-chassis/), [`cad/06_ready-made-chassis-bases/`](cad/06_ready-made-chassis-bases/) · Drive [Chassis base folder](https://drive.google.com/drive/folders/1-uhhPtUBtfH5jvxQnDf3Xy4-WV5y64L3)

## 30 Nov 2026

### Camera + ultrasonic winning strategy
The lead ruled out LiDAR. New plan: ZED VIO, depth turned into a virtual scan with slope-aware ground removal, 2.5D height map so ramps aren't obstacles, ultrasonics for blind spots and safety.
Files: repo [`planning/strategy/`](planning/strategy/) · Drive [how we win (camera + ultrasonic)](https://docs.google.com/document/d/15GOZrqYd2ftUJ9_zjAgeIUF0-oZ0R8ja4JZqRv_DOCY/edit)

### Team's real BFMC car CAD, rev B and race car v1
Sd uploaded the team's real CAD (BFMC 2026 car by team Odysiix). Rev B kept the real mesh and only added RoboRacer parts. Race car v1 / v1.1: BFMC chassis, 85 mm printed wheels on stock hubs, single-part printed mounts, 4 HC-SR04 ultrasonics. Built and saved in Fusion.
Files: repo [`cad/01_bfmc-odysiix-original/`](cad/01_bfmc-odysiix-original/), [`cad/04_icra2027-car-revB-and-race-car-v1/`](cad/04_icra2027-car-revB-and-race-car-v1/) · Drive [Odysiix Car Designs folder](https://drive.google.com/drive/folders/1WIHAfb-GtBnE-y2tYvuiTbZmyGHFZxG2)

## 28 Nov 2026

### CAD recreation of the team car from a screenshot
First estimate of the team car from one Fusion screenshot. Superseded on 30 Nov by the real CAD.
Files: repo [`cad/03_team-car-recreation/`](cad/03_team-car-recreation/)

## 11 to 12 Nov 2026

### ICRA 2027 is a 3D off-road race: 3D sim and terrain-aware stack
Built a 3D-terrain simulator, terrain-aware race stack and learned driver (pure Python). 228 test runs: clean time trials 5/6 for both the stack and the ML driver; four-car races still have contact.
Files: repo [`software/sim3d/`](software/sim3d/) · Drive [Simulation folder](https://drive.google.com/drive/folders/1LwbTbk6Vx1YzMgimyBuLNM4JfSXZVS-w)

### Car race-proofed against past winners
Robustness layer, ML driver v2 and stress gates added to the 2D sim and race stack. The car now overtakes (15 of 18 passes, no contact).
Files: repo [`software/sim2d-and-ros2/`](software/sim2d-and-ros2/), [`docs/how-we-win.md`](docs/how-we-win.md) · Drive [how we win doc](https://docs.google.com/document/d/1udbmRmGcFyCYBT9IMwsS6QBUqwKjH5s37LyvpKW_Kms/edit)

### Sd's Ubuntu laptop set up
Upgraded to Ubuntu 24.04.5, ROS 2 Jazzy + Gazebo installed (ROS moved to /home because the root partition is 19 GB). Gazebo race sim runs without crashing after fixes made on the laptop (not yet merged into the repo copy). Open: race_monitor reports a bogus first lap.
Files: laptop `~/roboracer` · Drive [Ubuntu setup log](https://docs.google.com/document/d/1Q5iZjBboof58yGPaCdUU1aUd3n42RYmDRrW4VK3Q9Zs/edit)

### Drive folder set up
RoboRacer folder created in Drive to hold all project docs.
Files: Drive [RoboRacer folder](https://drive.google.com/drive/folders/1nl92hCcU0z6I5Rw_f9yL-q0RfqgAsei2)

## 10 Nov 2026

### First simulation and 3D-printed chassis parts
2D race simulator, ROS 2 + Gazebo workspace and ML driver built; first test videos. 3D-printed chassis parts and full BOM down to the screws.
Files: repo [`software/sim2d-and-ros2/`](software/sim2d-and-ros2/), [`cad/02_deck-v0-nov2026/`](cad/02_deck-v0-nov2026/), [`docs/chassis-README.md`](docs/chassis-README.md) · Drive [Chassis folder](https://drive.google.com/drive/folders/1p6PAOCo5bBBhb_Z8FGqTbauZqqVoaI6Y)

## 7 Nov 2026

### Project started: team bible
Goal: build our own car and win IEEE RoboRacer at ICRA 2027 on the first attempt, with a team of 3. Wrote the team bible: rules, top teams, system architecture, algorithms and a 1,000-hour plan. Registration not open yet at the time.
Files: repo [`docs/team-bible.md`](docs/team-bible.md) · Drive [Team Bible](https://docs.google.com/document/d/1M9m7SZGUvuqyhdnvGXeflfG0A3id5URGSrpgXb3GF7M/edit)
