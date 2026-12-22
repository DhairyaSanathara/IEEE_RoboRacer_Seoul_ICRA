# RR27-TB Bosch test car: print pack (19 Dec 2026, from the SolidWorks build)

All the files here come from the native SolidWorks assembly (`RR27-TB_Bosch_testbed.SLDASM`). Every part was checked in the assembly on the Bosch car: no clashes, 495 mates with none broken, height 191 mm. Do not use the older cloud STL zips; they are marked SUPERSEDED.
PETG for everything, no supports. Settings for each part are in `PRINT_SETTINGS.md`.

**20 Dec 2026: TB-07 changed.** The ultrasonic sensor could not slide into the older one, a bar across the top front was in the way. Print the TB-07 in this pack, or cut that bar out of an older print.

## 1. Print now (they do not depend on a measurement): about 15 h

| Part | Qty | What it is |
|---|---|---|
| TB-J1 drill jig | 1 | **Print this first.** Drill the 2 new holes with it (drawing: `RR27-TB_drill_holes.pdf`) |
| TB-02a, TB-02b right legs | 1 + 1 | Deck to bottom plate |
| TB-01 main deck | 1 | Longest print, about 5.5 h |
| TB-06 IMU mount | 1 | BNO085 at the centre of mass |
| TB-05s Nucleo spacer | 1 | Or a bought M3 x 20 standoff |
| TB-10a post 140 mm (front), TB-10b post 100 mm (rear) | 1 + 1 | Camera posts |
| TB-11 camera carriage | 2 | **Print TB-11, TB-12 and TB-14 together as one set; they only fit each other** |
| TB-12 D435i cradle | 2 | |
| TB-14 pitch wedges 0/5/10/15/20 deg | 2 of each | At minimum, 10 deg (front) and 5 deg (rear) |
| TB-13 module plate | 2 | Receiver, kill relay, voltage sensor. One of the two is a spare |

## 2. Measure first, then print: about 7.5 h

| Part | Measure this on the real car first | Value in the model |
|---|---|---|
| TB-03 Jetson tray | Which Jetson you have, its 4 hole positions, which side the ports are on | Nano B01, 86 x 58, ports to the right |
| TB-04 power board tray | The 3 power board holes, with a caliper | From the team CAD |
| TB-05 Nucleo tray | How far the pins stick out under the Nucleo | 8.4 mm |
| TB-07 nose + TB-08 URM37 cap | URM37 board size, and whether the foam bumper sits lower than the transducers | 51 x 22 mm |
| TB-09 rear saddle | Rear shock tower thickness | 5 mm |

If a value is different, send it and the part gets updated in SolidWorks.

## 3. Optional
TB-10c, a 220 mm post, for camera heights up to 200 mm at the rear. Above 185 mm at the front, use a 20x20x1.5 aluminium tube instead (a printed post is too floppy at that height).

## 4. Buy (about 20 % spare is sensible)

| Item | Qty |
|---|---|
| M3 heat-set insert 4.0 x 5.7 | 12 |
| M2.5 heat-set insert | 13 |
| M2 heat-set insert | 3 |
| M3x30 socket cap | 3 |
| M3x30 countersunk | 2 |
| M3x25 socket cap | 2 |
| M3x20 socket cap | 2 (+2 for 15 deg upper wedge screws) |
| M3x16 socket cap | 2 |
| M3x12 socket cap | 14 |
| M3x10 socket cap | 4 |
| M3x8 socket cap | 8 |
| M3x6 socket cap | 12 |
| M3x8 countersunk | 4 |
| M2.5x6 | 11 |
| M2.5x8 | 2 |
| M2x6 | 3 |
| M3 hex nut | 24 |
| M3 nyloc nut | 7 |
| M3 washer | 2 |
| 1/4-20 x 1/4 in screw (camera tripod thread) | 2 |
| Metal sleeve 3.2 x 5 x 4 | 4 |
| Optional: 20x20x1.5 aluminium square tube | 300 mm |

Wedge screws per camera, lower 2 / upper 2: 0 deg M3x10/M3x10, 5 deg x10/x12, 10 deg x10/x16, 15 deg x10/x20, 20 deg x10/x22 (or x20 with a washer).
Tools: soldering iron for the inserts, 2.0 and 3.2 mm drills, a 90 deg countersink, hex keys.

## 5. Make or do on the car
1. Remove: the BFMC tower, the Jetson standoffs, the Waveshare UPS, the old camera holder, the front and rear body posts, the old IMU tray, the outboard power board mount and the Nucleo plate. **Keep** the two 20 mm standoffs on the front arrow plate.
2. Drill 2 holes in the bottom plate, right edge (`RR27-TB_drill_holes.pdf`, jig TB-J1). Nothing gets drilled in the spine.
3. When assembling: fit the left IMU nut before the battery goes in (only 0.2 mm of room). Bolt each cradle to its carriage before the camera goes on. Drop the clamp nuts into their pockets before the posts go in.

Pictures of the finished car are in `pictures/`.
