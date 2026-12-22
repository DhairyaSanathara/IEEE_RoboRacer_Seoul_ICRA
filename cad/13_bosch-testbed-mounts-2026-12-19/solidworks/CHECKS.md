# RR27-TB Bosch test-bed mounts in SolidWorks: checks (20 Dec 2026)

Everything here was read back from the SolidWorks files. Compared against cloud rev 2 (`../parts.json`, `../PRINT_NOW_...`) and the team CAD of the Bosch car.

## Summary

| Check | Result |
|---|---|
| Volume within 1 % and size within 0.3 mm of the cloud design | 18 of 23 shapes. The other 5 (TB-03, TB-05, TB-07, TB-08, TB-12) were changed on purpose |
| Each part is one solid piece | yes, all |
| Mates | 570 good, 0 broken in the mounts assembly; 9/9 in the car assembly |
| Parts that can still move | 0 of 194 |
| Overlaps between parts | 29, all threads, inserts or touching faces (list below) |
| Mounts against the Bosch parts that stay | no clash. TB-05s touches the arrow plate it stands on |
| Screws, nuts and inserts against the Bosch car | no clash (152 tested with `scripts/hwcheck.py`). Closest: the left IMU nut, 0.2 mm from the battery case. Fit that nut before the battery |
| Height | 191.2 mm above the ground (limit 400) with the cameras at 150 mm |

## Each part

| Part | Volume cm3 (cloud) | Difference | Largest size difference | Material in mine only / cloud only, cm3 | Status |
|---|---|---|---|---|---|
| TB-01 Main deck | 63.99 (64.08) | -0.15 % | 0.00 mm | 0.088 / 0.088 | OK, changed: same, plus two 1 mm reliefs for the saddle nuts |
| TB-02a Right leg rear | 3.97 (3.97) | +0.02 % | 0.00 mm | 0.012 / 0.027 | OK |
| TB-02b Right leg front | 3.97 (3.97) | +0.02 % | 0.00 mm | 0.015 / 0.02 | OK |
| TB-03 Jetson tray | 14.43 (14.46) | -0.21 % | 2.50 mm | 1.679 / 1.531 | DIFFERS on purpose: board posts 2.5 mm further back |
| TB-04 Power board tray | 12.33 (12.34) | -0.11 % | 0.00 mm | 0.029 / 0.067 | OK |
| TB-05 Nucleo tray | 16.77 (16.28) | +3.01 % | 6.50 mm | 0.733 / 0.23 | DIFFERS on purpose: posts 10.5 mm instead of 4, thinner, M2.5 inserts |
| TB-05s Nucleo spacer | 0.82 (0.82) | +0.45 % | 0.00 mm | 0.001 / 0.002 | OK |
| TB-06 IMU mount | 2.27 (2.25) | +0.75 % | 0.00 mm | 0.022 / 0.005 | OK |
| TB-07 Nose module | 38.92 (38.49) | +1.13 % | 0.00 mm | 3.524 / 2.575 | DIFFERS on purpose: 2 gussets and 2 screw holes moved, nut pockets opened, URM37 frame open at the front |
| TB-08 URM37 cap (not used) | 2.36 (1.44) | +64.06 % | 4.70 mm | 0.935 / 0.012 | OK |
| TB-09 Rear saddle | 26.94 (26.94) | +0.01 % | 0.00 mm | 1.855 / 1.758 | OK, changed: 2 gussets moved, nut pockets opened |
| TB-10a Post 140 mm | 23.51 (23.51) | -0.01 % | 0.00 mm | 0.0 / 0.0 | OK |
| TB-10b Post 100 mm | 16.79 (16.79) | +0.02 % | 0.00 mm | 0.0 / 0.0 | OK |
| TB-10c Post 220 mm (spare) | 36.94 (36.94) | +0.00 % | 0.00 mm | 0.0 / 0.004 | OK |
| TB-11 Camera carriage | 19.01 (19.01) | +0.01 % | 0.00 mm | 0.252 / 0.214 | OK, changed: insert holes 21 mm apart instead of 16, nut pockets opened |
| TB-12 D435i cradle | 11.54 (11.53) | +0.11 % | 2.95 mm | 8.134 / 8.08 | DIFFERS on purpose: slots, 2 channels, taller plate. The cloud bbox is also measured with the cradle tilted, and its print file lies 10 degrees off the bed, so the point check does not compare like with like |
| TB-13 Small-module plate | 2.50 (2.50) | +0.09 % | 0.00 mm | 0.002 / 0.003 | OK |
| TB-14-00 Pitch wedge 0 deg | 2.30 (2.31) | -0.31 % | 0.00 mm | 0.075 / 0.081 | OK, changed: screw holes 21 mm apart instead of 16, number drawn with a different font |
| TB-14-05 Pitch wedge 5 deg | 4.32 (4.33) | -0.14 % | 0.00 mm | 0.128 / 0.137 | OK, changed: screw holes 21 mm apart instead of 16, number drawn with a different font |
| TB-14-10 Pitch wedge 10 deg | 6.37 (6.38) | -0.13 % | 0.00 mm | 0.219 / 0.206 | OK, changed: screw holes 21 mm apart instead of 16, number drawn with a different font |
| TB-14-15 Pitch wedge 15 deg | 8.49 (8.49) | -0.02 % | 0.00 mm | 0.245 / 0.241 | OK, changed: screw holes 21 mm apart instead of 16, number drawn with a different font |
| TB-14-20 Pitch wedge 20 deg | 10.70 (10.71) | -0.07 % | 0.00 mm | 0.374 / 0.341 | OK, changed: screw holes 21 mm apart instead of 16, number drawn with a different font |
| TB-J1 Drill jig | 39.13 (39.13) | -0.01 % | 0.00 mm | 0.011 / 0.068 | OK |

The "mine only / cloud only" column compares 20,000 random points per part. It is there because volume and size alone missed a fault in my first deck (windows in the wrong places, same volume). Values under about 0.1 are engraving and sampling noise.

## Faults in the cloud design, corrected here

| Part | Fault | What I did |
|---|---|---|
| TB-07, 09, 11 | Clamp nut pockets were closed inside the wall, no nut could go in | Pockets open into the 20 mm bore. Drop the nuts in before the post |
| TB-07, 09 | A gusset covered the lower clamp screw holes | Gussets moved to the front edge of the wall |
| TB-07 | The 2 outer screw holes had no material under them once the old body posts are off | Moved over the 2.9 mm holes in the bumper holder, at x 156.1, y -22.0 and +23.0 |
| TB-07 | A bar across the top of the front frame blocked the URM37: the board and its 2 round sensors could not go in. Found 20 Dec while making the assembly guide | Front window open at the top, the cap TB-08 closes it |
| TB-07, 08 | The frame was still too narrow. The round sensors of the real URM37 are 34.4 mm apart and need about 51.2 mm, the opening is 47 mm. Found 20 Dec after it did not go in on the car | The printed nose stays. The new holder TB-15 goes on the 2 inserts where the cap TB-08 went and carries the sensor above the frame. Sensor sizes are measured from the maker's board picture, not from the real board |
| Whole kit | The Jetson UPS of the BFMC 2026 car (UPS Power Module C with 3 cells) was left out, and the Jetson was a Nano B01 model. The team car has an Orin Nano developer kit | Both are now the real ones from the team's `Final+Assembly.stl`. New frames TB-16 and TB-17 carry them on the printed tray TB-03 |
| TB-05 | Posts 4 mm high, but the Nucleo pin rows reach 8.4 mm below the board and hit the tray and a screw head | Posts 10.5 mm high |
| TB-05 | An M3 screw head hits the Arduino header on the Nucleo | M2.5 screws and inserts |
| TB-03 | The Jetson edge touches the power board, or overlaps the rear saddle by 0.7 mm if turned round | Posts 2.5 mm further back, ports face right: 2.8 mm to the saddle, 2.5 mm to the power board |
| TB-12 | The camera shelf covered the 2 lower screws, they could not be put in | Screws 21 mm apart instead of 16 (also TB-11 and TB-14) and 2 channels in the shelf |
| TB-12 | Round holes do not line up with the carriage from 10 degrees up | Short slots, back plate 5 mm taller |
| TB-12 | The cloud print file lies tilted 10 degrees on the bed | Exported flat |
| TB-01 | The rear saddle nuts sit on the deck with no gap | Two 1 mm reliefs |
| TB-04, 05 | Posts standing in a window | Cloud rev 2 shape used |
| TB-01, 03, 04, 05, 09 | Engraved name | Runs along the car, FRONT > points forward (no effect on fit) |

**TB-11, TB-12 and TB-14 only fit each other in this version.** Do not mix them with prints from the cloud files.

## Screws, nuts and inserts

Counted from the assembly (cameras at 10 and 5 degrees, one module plate). This replaces section 8 of the cloud README. Buy about 20 % more.

| Item | Qty | Where |
|---|---|---|
| M3 heat-set insert 4.0 x 5.7 | 16 | legs 4, carriages 8, UPS frame 4 |
| M2.5 heat-set insert | 17 | Jetson tray 4, Jetson frame 4, IMU 4, Nucleo 3, nose 2 |
| M2 heat-set insert | 3 | power board |
| M3x30 socket cap | 3 | deck to the tapped bulkhead 2, Nucleo spacer 1 |
| M3x30 countersunk | 2 | nose, replaces the 2 BFMC screws |
| M3x25 socket cap | 2 | deck front keel. M3x30 ends 1 mm from the driveshaft |
| M3x20 socket cap | 2 | rear saddle, head at the back |
| M3x12 socket cap | 18 | thumb screws 10, nose into the bumper holder 2, wedges 2, UPS 4 |
| M3x16 socket cap | 2 | front wedge, upper |
| M3x10 socket cap | 4 | wedges, lower |
| M3x8 socket cap | 8 | leg tops 2, Nucleo standoffs 2, camera backs 4 |
| M3x6 socket cap | 12 | post clamps 8, carriage clamps 4 |
| M3x8 countersunk | 4 | legs 2, IMU mount 2. Longer ones hit the motor |
| M2.5x6 | 11 | UPS frame 4, IMU 4, Nucleo 3 |
| M2.5x12 | 4 | Jetson |
| M2.5x8 | 2 | URM37 holder |
| M2x6 | 3 | power board |
| M3 hex nut | 24 | deck traps 10, clamps 12, IMU mount 2 |
| M3 nyloc nut | 7 | deck 2, Nucleo 1, nose 2, saddle 2 |
| M3 washer | 2 | nose, under the bottom plate |
| 1/4-20 x 1/4 in | 2 | camera tripod thread |
| Sleeve 3.2 x 5 x 4 | 4 | camera back screws |

Wedge screws per camera, lower 2 / upper 2: 0 deg x10/x10, 5 deg x10/x12, 10 deg x10/x16, 15 deg x10/x20, 20 deg x10/x22 (x20 + washer if you cannot find x22). For the second module plate add 2x M3x12 and 2 nuts.

## Mass and centre of mass, with electronics

| | Mass g | x | y | z mm |
|---|---|---|---|---|
| SolidWorks model, prints solid | 2747 | 0.2 | 0.5 | 73.8 |
| Prints at their real infill | 2623 | -0.1 | 0.6 | 72.8 |
| Plus receiver, relay and USB cables, minus screws counted twice | 2576 | 0.2 | 0.9 | 73.7 |
| Cloud estimate, rev 2, without the UPS | 2259 | 6.2 | 1.8 | 64.0 |

The Bosch chassis, plates and electronics use the estimated masses of the cloud table, so this is an estimate too. The Jetson (176 g), the UPS board (115 g) and its 3 cells (144 g) are added by hand, because SolidWorks gives a surface mesh no mass. The mass shown inside SolidWorks is therefore 435 g too low. Weigh the car and correct the numbers in `reference/masses.txt`.

## Overlaps found by SolidWorks

| mm3 | Parts | Why it is fine |
|---|---|---|
| 61.84 | D435i_A and HW_quarter20_tripod | screw thread, the camera model has no threaded holes |
| 61.84 | D435i_A and HW_quarter20_tripod | screw thread, the camera model has no threaded holes |
| 40.14 | RR27-TB-12_d435i_cradle and D435i_A | camera back rests on the plate (0.05 mm) |
| 40.14 | RR27-TB-12_d435i_cradle and D435i_A | camera back rests on the plate (0.05 mm) |
| 11.45 | D435i_A and HW_M3x8_SHCS | screw thread, the camera model has no threaded holes |
| 11.45 | D435i_A and HW_M3x8_SHCS | screw thread, the camera model has no threaded holes |
| 11.45 | D435i_A and HW_M3x8_SHCS | screw thread, the camera model has no threaded holes |
| 11.45 | D435i_A and HW_M3x8_SHCS | screw thread, the camera model has no threaded holes |
| 3.24 | BOSCH_bumper_holder and HW_M3x12_SHCS | screw cuts its thread in the 2.9 mm hole |
| 3.24 | BOSCH_bumper_holder and HW_M3x12_SHCS | screw cuts its thread in the 2.9 mm hole |
| 2.77 | HW_M3x30_CSK and HW_nyloc_M3 | screw in its nut. The two nose holes are 0.2 mm off in the car itself |
| 1.06 | BOSCH_rear_shock_tower and RR27-TB-09_rear_saddle | saddle clamps the tower (0.05 mm) |
| 1.01 | HW_M3x30_CSK and HW_nyloc_M3 | screw in its nut. The two nose holes are 0.2 mm off in the car itself |
| 0.63 | Nucleo_F401RE and HW_M25x6_SHCS | small screw head against the header edge, about 0.1 mm |
| 0.58 | D435i_A and HW_sleeve_32x5x4 | sleeve touches the camera back |
| 0.58 | D435i_A and HW_sleeve_32x5x4 | sleeve touches the camera back |
| 0.58 | D435i_A and HW_sleeve_32x5x4 | sleeve touches the camera back |
| 0.58 | D435i_A and HW_sleeve_32x5x4 | sleeve touches the camera back |
| 0.22 | BOSCH_rear_shock_tower and RR27-TB-09_rear_saddle | saddle clamps the tower (0.05 mm) |
| 0.21 | BOSCH_bumper_holder and HW_M3x30_CSK | screw touches the wall of its hole |
| 0.15 | HW_M3x30_CSK and HW_washer_M3 | screw touches the wall of its hole |
| 0.09 | EL_bosch_power_board and HW_M2x6_SHCS | screw head rests on the stand-in board |
| 0.06 | BOSCH_rear_shock_tower and HW_M3x20_SHCS | screw touches the wall of its hole |
| 0.03 | HW_M3x30_SHCS and HW_nyloc_M3 | screw in its nut |
| 0.01 | BOSCH_bottom_plate and HW_M3x30_CSK | screw touches the wall of its hole |
| 0.01 | BOSCH_upper_deck and HW_M3x30_SHCS | screw touches the wall of its hole |
| 0.01 | HW_M3x25_SHCS and HW_nyloc_M3 | screw in its nut |
| 0.01 | HW_M3x25_SHCS and HW_nyloc_M3 | screw in its nut |
| 0.00 | HW_M3x8_CSK and HW_nut_M3 | screw in its nut |

## What is native and what is not

- Native, with sketches and features: all TB mounts, the drill jig, the Bosch bottom plate, upper deck, bumper holder and rear shock tower, and all screws.
- Imported solids: Nucleo, D435i, BNO085. The Jetson Orin Nano kit and its UPS are surface meshes cut from the team's own car file, so their shape and place are the team's, but SolidWorks cannot test a mesh for overlaps. Their gaps were measured with `scripts/upsclash.py`: 1.3 mm to the rear camera slider is the smallest. The power board and URM37 are simple stand-ins.
- Wheels, suspension, motor, servo and battery are one reference mesh. SolidWorks cannot test a mesh for overlaps, so the mounts were tested against it with `scripts/compare.py`. Screws were tested the same way with `scripts/hwcheck.py`. The electronics were checked by their outer box and are clear.
- Holes are ordinary cuts tied to the dimension file, not Hole Wizard holes.
- Change a size: edit `RR27-TB_dimensions.txt`, open the part, rebuild. TB-12, TB-14 and some positions are sketch dimensions inside the part.

## Measure on the real car before printing

1. Bottom plate: slot positions and the edge distance at the 2 new holes.
2. Power board: the 3 hole positions.
3. Nucleo: length of the pins under the board (modelled 8.4 mm).
4. Jetson UPS: the 4 outer holes, 93 mm apart along the car, 51.25 mm across at one end and 44 mm at the other. Switch it off first.
5. Rear shock tower thickness (modelled 5 mm).
6. URM37: board 51 x 22 mm, round sensors 16.8 mm wide and 34.4 mm apart, 51.2 mm over both. The 4 holes 46 x 17 mm. Measure yours before printing TB-15.

