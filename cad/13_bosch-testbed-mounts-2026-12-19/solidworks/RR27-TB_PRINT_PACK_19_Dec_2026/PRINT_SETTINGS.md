# PRINT SETTINGS: RR27-TB Bosch test-bed mounts, exported from SolidWorks (19 Dec 2026)

> **HOLD (19 Dec 2026, 10:30 IST):** do NOT print TB-07, TB-09, TB-11 or TB-12 from these files (rev 1 or rev 2), and do not buy screws from section 8 yet. The SolidWorks rebuild found: clamp-nut pockets closed inside the wall (TB-07/09/11), gussets over the lower clamp holes (TB-07/09), TB-07 outer screws with nothing to screw into, and TB-12 holes that miss the carriage at 10 deg and more. Corrected parts, print files and screw list come from the native SolidWorks build in `solidworks/`. The other parts are fine to print.

Material **PETG** for every part. The STLs are already turned to the print orientation, so drop them on the bed as they come.

**Print these files, not older copies.** TB-01, TB-03, TB-05, TB-07, TB-09, TB-11, TB-12 and all TB-14 wedges differ from the cloud rev 2 files on purpose. **TB-11, TB-12 and TB-14 only fit each other: never mix old and new ones.**

- TB-01: 1 mm deeper reliefs at the rear edge, so the rear saddle nuts have room.
- TB-03: the board posts sit 2.5 mm further back and the Jetson ports face right. Otherwise the Jetson touches the rear saddle or the power board.
- TB-05: the board posts are 10.5 mm high, not 4, because the Nucleo pins stick out 8.4 mm below the board. The posts take M2.5 inserts and screws, because an M3 head hits the pin header.
- TB-07, TB-09, TB-11: the clamp nut pockets were closed inside the wall, so no nut could go in. They now open into the 20 mm bore. Drop the nuts in before the post.
- TB-07, TB-09: two gussets blocked the lower clamp screws. They moved to the corner of the wall.
- TB-07: the two outer screw holes had nothing under them once the old body posts are off. They now sit over the two 2.9 mm holes in the bumper holder.
- **TB-07, new on 20 Dec:** the front window is open at the top, so the ultrasonic sensor can slide in. With a TB-07 printed from an older file, cut out the 5 mm bar across the top front, between the two screw posts.
- TB-11, TB-12, TB-14: the camera shelf blocked the two lower screws. The screws are now 21 mm apart, with channels in the shelf for the screwdriver. The holes in TB-12 are short slots for the 10 to 20 degree wedges, and its back plate is 5 mm taller.
- TB-01, TB-03, TB-04, TB-05, TB-09: the engraved names run along the car, with FRONT > pointing forward where there is room.

General settings (OrcaSlicer / PrusaSlicer / Cura): 0.4 mm nozzle, 0.2 mm layers, nozzle 235-245 °C, bed 75-85 °C, part fan 30-50 %, **no supports**, brim 5 mm on tall thin parts (posts, legs).
Holes are modelled at final size: M3 clearance 3.4, M3 insert 4.0 (for 4.0 x 5.7 inserts), M2.5 insert 3.4, M2 insert 3.2. Do one test coupon first if your printer runs tight.
Heat-set inserts: iron at 230-240 °C, push straight, let them cool before loading.
Strength: layer lines run across the load on every part that carries a bending load (posts printed standing, so the walls take the bending; the deck is printed top face down).

| File | Qty | Infill | Walls | Supports | Time (each) | Orientation / note |
|---|---|---|---|---|---|---|
| `RR27-TB-01_Main-deck-open-20-mm-grid_PETG_x1.stl` | 1 | 30% gyroid | 4 | no | ~5.5 h | Print top face down (on the bed). Ribs and keel posts point up. Push an M3 nut into every hex trap you will use. |
| `RR27-TB-02a_Right-leg-rear_PETG_x1.stl` | 1 | 100% | 5 | no | ~25 min | Print standing on the foot. Plate hole: drill 3.2 mm with TB-J1, countersink 90 deg to 6.3 mm from below (same as the stock holes). |
| `RR27-TB-02b_Right-leg-front_PETG_x1.stl` | 1 | 100% | 5 | no | ~25 min | Print standing on the foot. Plate hole: drill 3.2 mm with TB-J1, countersink 90 deg to 6.3 mm from below (same as the stock holes). |
| `RR27-TB-03_Jetson-tray_PETG_x1.stl` | 1 | 40% | 4 | no | ~1 h | Bosses up. The 4 thumb screws sit outside the board, so the Jetson comes off without tools. Ports face right. |
| `RR27-TB-04_BFMC-power-board-tray_PETG_x1.stl` | 1 | 40% | 4 | no | ~50 min | Bosses up. Check the 3 board holes against the real board with a caliper before printing (measured from the team CAD). |
| `RR27-TB-05_STM32-Nucleo-F401RE-tray-over-the-steering_PETG_x1.stl` | 1 | 40% | 4 | no | ~1.1 h | Plate on the bed, bosses up. M2.5 inserts in the 3 board posts. Uses the two BFMC 20 mm standoffs already on the arrow plate; TB-05s is the third support. |
| `RR27-TB-05s_Spacer-20-mm-for-the-Nucleo-tray_PETG_x1.stl` | 1 | 100% | 4 | no | ~8 min | Or use a bought M3 x 20 mm standoff like the two BFMC ones. |
| `RR27-TB-06_IMU-BNO085-rigid-mount-on-the-spine-at-the-car-s_PETG_x1.stl` | 1 | 100% | 6 | no | ~20 min | Board +X = engraved arrow = car forward. Rigid (team decision 13 Dec). 6-axis mode, magnetometer off (motor is 20 mm away). |
| `RR27-TB-07_Nose-module-front-camera-mast-socket-URM37-cradl_PETG_x1.stl` | 1 | 40% | 5 | no | ~2.2 h | Base flat on the bed. Remove the two front body posts (case_holder_front) first: the nose covers that area. Put the M3 nuts in the clamp pockets from inside the bore. |
| `RR27-TB-08_URM37-retaining-cap_PETG_x1.stl` | 1 | 100% | 4 | no | ~10 min | Print flat side down. |
| `RR27-TB-09_Rear-mast-saddle-on-the-rear-shock-tower_PETG_x1.stl` | 1 | 50% | 5 | no (lies on its side; the 20 mm socket bore bridges) | ~2 h | Print lying on its side (as in the STL). Remove the two rear body posts (case_holder_back) first. Saddle sits on the tower top, cheeks either side of it. Nuts go in from inside the bore. |
| `RR27-TB-10a_Camera-post-20x20-tube-140-mm_PETG_x1.stl` | 1 | 100% (it is all wall) | 6 | no | ~1 h | Print standing. Above 185 mm camera centre use a 20x20x1.5 aluminium tube (printed post drops below ~90 Hz, near the 62 Hz driveshaft line). |
| `RR27-TB-10b_Camera-post-20x20-tube-100-mm_PETG_x1.stl` | 1 | 100% (it is all wall) | 6 | no | ~45 min | Print standing. |
| `RR27-TB-10c_Camera-post-20x20-tube-220-mm_PETG_x1.stl` | 0 (optional) | 100% | 6 | no | ~1.6 h | Optional. For heights above 185 mm prefer the aluminium tube. |
| `RR27-TB-11_Camera-carriage_PETG_x2.stl` | 2 | 60% | 5 | no | ~50 min | Print standing (sleeve axis vertical). 2 needed: front and rear. Nuts go in from inside the bore. |
| `RR27-TB-12_D435i-cradle_PETG_x2.stl` | 2 | 60% | 5 | no | ~40 min | Print on its back plate. Bolt it to the carriage before the camera goes on: the lower screws sit behind the camera. To change the pitch, take the camera off (3 screws). |
| `RR27-TB-14-00_Pitch-wedge-0-deg_PETG_x2.stl` | 2 | 100% | 4 | no | ~10 min | Sets camera pitch exactly (repeatable extrinsics for data sets). Number engraved on the back. |
| `RR27-TB-14-05_Pitch-wedge-5-deg_PETG_x2.stl` | 2 | 100% | 4 | no | ~10 min | Sets camera pitch exactly (repeatable extrinsics for data sets). Number engraved on the back. |
| `RR27-TB-14-10_Pitch-wedge-10-deg_PETG_x2.stl` | 2 | 100% | 4 | no | ~10 min | Sets camera pitch exactly (repeatable extrinsics for data sets). Number engraved on the back. |
| `RR27-TB-14-15_Pitch-wedge-15-deg_PETG_x2.stl` | 2 | 100% | 4 | no | ~10 min | Sets camera pitch exactly (repeatable extrinsics for data sets). Number engraved on the back. |
| `RR27-TB-14-20_Pitch-wedge-20-deg_PETG_x2.stl` | 2 | 100% | 4 | no | ~10 min | Sets camera pitch exactly (repeatable extrinsics for data sets). Number engraved on the back. |
| `RR27-TB-13_Small-module-plate_PETG_x2.stl` | 2 | 30% | 3 | no | ~20 min | Sits on the deck strip beside the Jetson, left side (grid nodes x -70 and -50, y +50). The second is a spare: on the right side it would stand in front of the Jetson ports. |
| `RR27-TB-J1_Drill-jig-for-the-2-leg-holes_PETG_x1.stl` | 1 | 40% | 4 | no | ~1.5 h | Print top plate on the bed. Battery, battery holder and limiters out. Tongues drop into battery-strap slots 1+2 (rear hole) or 4+5 (front hole). |

Total about 390 cm³ at full density (about 350 g PETG with these infills), about 23 h for the whole kit including all wedges.
Print order if you are in a hurry: TB-J1 (drill jig), TB-02a/b, TB-01, TB-03, TB-04, TB-06, TB-07, TB-09, TB-10a/b, TB-11 x2, TB-12 x2, the 10 and 5 deg wedges, then the rest.

Hardware: see `CHECKS.md`, section "Screws, nuts and inserts". It replaces the list in the cloud README, because some screw lengths there do not fit.
