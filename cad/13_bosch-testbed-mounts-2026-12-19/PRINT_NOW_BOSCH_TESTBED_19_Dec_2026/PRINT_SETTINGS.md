# PRINT SETTINGS: RR27-TB Bosch test-bed mounts (19 Dec 2026)

> **HOLD (19 Dec 2026, 10:30 IST):** do NOT print TB-07, TB-09, TB-11 or TB-12 from these files (rev 1 or rev 2), and do not buy screws from section 8 yet. The SolidWorks rebuild found: clamp-nut pockets closed inside the wall (TB-07/09/11), gussets over the lower clamp holes (TB-07/09), TB-07 outer screws with nothing to screw into, and TB-12 holes that miss the carriage at 10 deg and more. Corrected parts, print files and screw list come from the native SolidWorks build in `solidworks/`. The other parts are fine to print.

Material **PETG** for every part. The STLs are already turned to the print orientation, so drop them on the bed as they come.

**Rev 2 (19 Dec):** TB-04 and TB-05 fixed (board posts now tied to the frame). Old copies of those two files must not be printed.

General settings (OrcaSlicer / PrusaSlicer / Cura): 0.4 mm nozzle, 0.2 mm layers, nozzle 235-245 °C, bed 75-85 °C, part fan 30-50 %, **no supports**, brim 5 mm on tall thin parts (posts, legs).
Holes are modelled at final size: M3 clearance 3.4, M3 insert 4.0 (for 4.0 x 5.7 inserts), M2.5 insert 3.4, M2 insert 3.2. Do one test coupon first if your printer runs tight.
Heat-set inserts: iron at 230-240 °C, push straight, let them cool before loading.
Strength: layer lines run across the load on every part that carries a bending load (posts printed standing, so the walls take the bending; the deck is printed top face down).

| File | Qty | Infill | Walls | Supports | Time (each) | Orientation / note |
|---|---|---|---|---|---|---|
| `RR27-TB-01_Main-deck-open-20-mm-grid_PETG_x1.stl` | 1 | 30% gyroid | 4 | no | ~5.5 h | Print top face down (on the bed). Ribs and keel posts point up. Push an M3 nut into every hex trap you will use. |
| `RR27-TB-02a_Right-leg-rear_PETG_x1.stl` | 1 | 100% | 5 | no | ~25 min | Print standing on the foot. Plate hole: drill 3.2 mm with TB-J1, countersink 90 deg to 6.3 mm from below (same as the stock holes). |
| `RR27-TB-02b_Right-leg-front_PETG_x1.stl` | 1 | 100% | 5 | no | ~25 min | Print standing on the foot. Plate hole: drill 3.2 mm with TB-J1, countersink 90 deg to 6.3 mm from below (same as the stock holes). |
| `RR27-TB-03_Jetson-tray_PETG_x1.stl` | 1 | 40% | 4 | no | ~1 h | Bosses up. The 4 thumb screws sit outside the board, so the Jetson comes off without tools. |
| `RR27-TB-04_BFMC-power-board-tray_PETG_x1.stl` | 1 | 40% | 4 | no | ~50 min | Bosses up. Check the 3 board holes against the real board with a caliper before printing (measured from the team CAD). |
| `RR27-TB-05_STM32-Nucleo-F401RE-tray-over-the-steering_PETG_x1.stl` | 1 | 40% | 4 | no | ~1.1 h | Plate on the bed, bosses up. Uses the two BFMC 20 mm standoffs already on the arrow plate; TB-05s is the third support. |
| `RR27-TB-05s_Spacer-20-mm-for-the-Nucleo-tray_PETG_x1.stl` | 1 | 100% | 4 | no | ~8 min | Or use a bought M3 x 20 mm standoff like the two BFMC ones. |
| `RR27-TB-06_IMU-BNO085-rigid-mount-on-the-spine-at-the-car-s_PETG_x1.stl` | 1 | 100% | 6 | no | ~20 min | Board +X = engraved arrow = car forward. Rigid (team decision 13 Dec). 6-axis mode, magnetometer off (motor is 20 mm away). |
| `RR27-TB-07_Nose-module-front-camera-mast-socket-URM37-cradl_PETG_x1.stl` | 1 | 40% | 5 | no | ~2.2 h | Base flat on the bed. Remove the two front body posts (case_holder_front) first: the nose uses their 2 holes. |
| `RR27-TB-08_URM37-retaining-cap_PETG_x1.stl` | 1 | 100% | 4 | no | ~10 min | Print flat side down. |
| `RR27-TB-09_Rear-mast-saddle-on-the-rear-shock-tower_PETG_x1.stl` | 1 | 50% | 5 | no (lies on its side; the 20 mm socket bore bridges) | ~2 h | Print lying on its side (as in the STL). Remove the two rear body posts (case_holder_back) first. Saddle sits on the tower top, cheeks either side of it. |
| `RR27-TB-10a_Camera-post-20x20-tube-140-mm_PETG_x1.stl` | 1 | 100% (it is all wall) | 6 | no | ~1 h | Print standing. Above 185 mm camera centre use a 20x20x1.5 aluminium tube (printed post drops below ~90 Hz, near the 62 Hz driveshaft line). |
| `RR27-TB-10b_Camera-post-20x20-tube-100-mm_PETG_x1.stl` | 1 | 100% (it is all wall) | 6 | no | ~45 min | Print standing. |
| `RR27-TB-10c_Camera-post-20x20-tube-220-mm_PETG_x1.stl` | 0 (optional) | 100% | 6 | no | ~1.6 h | Optional. For heights above 185 mm prefer the aluminium tube. |
| `RR27-TB-11_Camera-carriage_PETG_x2.stl` | 2 | 60% | 5 | no | ~50 min | Print standing (sleeve axis vertical). 2 needed: front and rear. |
| `RR27-TB-12_D435i-cradle_PETG_x2.stl` | 2 | 60% | 5 | no | ~40 min | Print on its back plate. The 4 carriage screws sit above and below the camera, so the pitch can be changed with the camera on. |
| `RR27-TB-14-00_Pitch-wedge-0-deg_PETG_x2.stl` | 2 | 100% | 4 | no | ~10 min | Sets camera pitch exactly (repeatable extrinsics for data sets). Number engraved on the back. |
| `RR27-TB-14-05_Pitch-wedge-5-deg_PETG_x2.stl` | 2 | 100% | 4 | no | ~10 min | Sets camera pitch exactly (repeatable extrinsics for data sets). Number engraved on the back. |
| `RR27-TB-14-10_Pitch-wedge-10-deg_PETG_x2.stl` | 2 | 100% | 4 | no | ~10 min | Sets camera pitch exactly (repeatable extrinsics for data sets). Number engraved on the back. |
| `RR27-TB-14-15_Pitch-wedge-15-deg_PETG_x2.stl` | 2 | 100% | 4 | no | ~10 min | Sets camera pitch exactly (repeatable extrinsics for data sets). Number engraved on the back. |
| `RR27-TB-14-20_Pitch-wedge-20-deg_PETG_x2.stl` | 2 | 100% | 4 | no | ~10 min | Sets camera pitch exactly (repeatable extrinsics for data sets). Number engraved on the back. |
| `RR27-TB-13_Small-module-plate_PETG_x2.stl` | 2 | 30% | 3 | no | ~20 min | Sits on the deck strip beside the Jetson, left side (grid nodes x -70 and -50, y +50). Print 2: the second fits the right strip at the same nodes if the Jetson ports face left. |
| `RR27-TB-J1_Drill-jig-for-the-2-leg-holes_PETG_x1.stl` | 1 | 40% | 4 | no | ~1.5 h | Print top plate on the bed. Battery, battery holder and limiters out. Tongues drop into battery-strap slots 1+2 (rear hole) or 4+5 (front hole). |

Total about 390 cm³ at full density (about 350 g PETG with these infills), about 23 h for the whole kit including all wedges.
Print order if you are in a hurry: TB-J1 (drill jig), TB-02a/b, TB-01, TB-03, TB-04, TB-06, TB-07, TB-09, TB-10a/b, TB-11 x2, TB-12 x2, the 10 and 5 deg wedges, then the rest.

Hardware per part is in `../README.md` section 8 and in `parts.json`.
