# PRINT NOW - 17 Dec 2026

These 6 STLs are checked against the current SolidWorks car and are safe to print. Print them in this order. Every file is already laid flat in its print orientation, and none needs supports.

Settings: 0.4 mm nozzle, 0.2 mm layers. PETG at 240 C nozzle / 80 C bed. TPU 95A at 225 C / 50 C, slow (20-25 mm/s).

| # | File | Part | Material | Qty | Orientation | Walls | Infill | Supports | Inserts / hardware | Time each |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | RR27-M-08a_Deck-nut-rail-5-holes_PETG_x4.stl | Deck nut rail, 5 holes | PETG | 4 | flat, hex pockets up | 4 walls | 60% | no | 5x M3 nut per rail, epoxy | ~12 min |
| 2 | RR27-M-08b_Deck-nut-rail-8-holes_PETG_x2.stl | Deck nut rail, 8 holes | PETG | 2 | pockets up | 4 walls | 60% | no | 8x M3 nut per rail, epoxy | ~17 min |
| 3 | RR27-M-09_Thumb-knob-for-M3-SHCS_PETG_x16.stl | Thumb knob for M3 SHCS (makes any M3 x 12 a thumb screw) | PETG | 16 | head pocket up | 4 walls | 100% | no | press onto an M3x12 SHCS head | ~6 min |
| 4 | RR27-M-05_XT60-double-holder_PETG_x2.stl | XT60 double holder (pack / VESC / compute) | PETG | 2 | flat, foot down | 4 walls | 40% | no | 2x M3 per holder into the grid | ~25 min |
| 5 | RR27-M-06_Cable-clip-snap_TPU_x12.stl | Cable clip, snap (12 AWG pair / USB-C) | TPU 95A | 12 | flat, tab down | 3 walls | 100% | no | 1x M3x6 + washer each | ~9 min |
| 6 | RR27-M-07_Antenna-tube-holder_TPU_x1.stl | Antenna tube holder (2 tubes, 90 deg) | TPU 95A | 1 | flat, base down | 3 walls | 100% | no | 1x M3x6 | ~17 min |

Total: about 5.9 h.

Notes:
- Nut rails (M-08a x4, M-08b x2): press an M3 nut into each hex pocket and epoxy it. The rails glue under the carbon deck along the 20 mm grid rows, so screws go in from above.
- Thumb knobs (M-09 x16): press each one onto the head of an M3 x 12 socket-head screw.
- Antenna holder (M-07): use 3 mm antenna tubes.
- XT60 holder (M-05): if a socket is loose, add a drop of CA glue.

NOT in this folder yet: the receiver, UBEC and relay trays (waiting for your caliper sizes) and everything that touches the real Slash chassis.

## Added 17 Dec: IMU mounts (rigid, redesigned)

**For the new car print M-36 (below), not these.** M-10 needs 60 x 40 mm of free deck and the strip between the Jetson and the Nucleo is 20 mm wide (judged from the deck layout, not placed in the model). M-10 is still good for testing the IMU on a bench. M-11 fits round a 20 x 20 tube, but the front of the bar is taken by the camera. All PETG, 100% infill, 6 walls, no supports.

| # | File | Part | Qty | Orientation | Inserts | Screws / extras | Time | Mass |
|---|---|---|---|---|---|---|---|---|
| 7 | RR27-M-10_IMU-BNO085-rigid-deck-mount_PETG_x1.stl | IMU BNO085 rigid deck mount | 1 | flat, base down | 4x M2.5 heat-set (3.4 hole, 6 deep) | 4x M2.5x6 + 2x M3x12 thumb screws + 1 steel dowel 3x8 | ~45 min | ~12 g |
| 8 | RR27-M-11a_IMU-spine-clamp_PETG_x1.stl | IMU spine clamp, lower half (20x20 tube) | 1 | U opening up, flat bottom down | - | 2x M3 nut in the traps | ~53 min | ~15 g |
| 9 | RR27-M-11b_IMU-spine-clamp_PETG_x1.stl | IMU spine clamp, cap with BNO085 pad | 1 | flat, pad up | 4x M2.5 heat-set | 2x M3x30 SHCS + 4x M2.5x6 | ~39 min | ~10 g |

Why this is better than the BFMC mount:
- Rigid, with no foam or isolators. The team decided on 13 Dec that the IMU must move exactly with the camera.
- Keyed with one dowel and one slot, so it only goes back one way. Taking it off doesn't ruin the IMU calibration.
- The board sits on 4 brass M2.5 inserts, not on self-tapping screws into plastic.
- An engraved arrow shows IMU +X = car forward.
- The thumb screws sit clear of the board, so it comes off without tools.

## Added 17 Dec, from the SolidWorks car

Checked in the full car model for overlaps: M-12 and M-36 touch nothing. Strength is not tested yet. Times and masses are estimates. The STEP files are in the drawing position, the STL files in the print position. All PETG, 1 piece each, no supports, already turned for printing.

| # | File | Part | Walls | Infill | Inserts | Screws | Time | Mass |
|---|---|---|---|---|---|---|---|---|
| 10 | RR27-M-12_Power-board-tray | BFMC power board tray | 5 | 50% | 3x M2 (hole 3.2) | 3x M2x6, 2x M3x12 thumb screws | ~65 min | ~22 g |
| 11 | RR27-M-36_IMU-mount-on-camera-bar | IMU mount, behind the front camera | 6 | 100% | 4x M2.5 (hole 3.4) | 4x M2.5x6, 2x M3x25 | ~20 min | ~5 g |
| 12 | RR27-M-34_Jetson-fan-guard | Jetson fan guard, 40 mm fan | 4 | 100% | - | the 4 fan screws | ~10 min | ~2 g |
| 13 | RR27-M-33_Jetson-Nano-tray | Jetson Nano tray, 140 x 80 | 5 | 40% | 4x M2.5 | 4x M2.5x6, 2 thumb screws, 2 dowels | ~70 min | ~22 g |
| 14 | RR27-M-35_Nucleo-F401RE-tray | Nucleo tray | 5 | 40% | 2x M3, 1x M2.5 by the pin header | 2x M3x10, 1x M2.5x8, 2 thumb screws, 2 dowels | ~65 min | ~21 g |
| 15 | RR27-M-38_Box-shelf | Shelf in the signature box | 5 | 50% | M3 at each module screw | 2 thumb screws | ~125 min | ~40 g |
| 16 | RR27-M-26d_Front-camera-clamp | Front D435i clamp plate | 6 | 100% | - | 2x M3x30, 2x M3x8 | ~45 min | ~13 g |

**Power board.** Measured from our BFMC 2026 Inventor model: 80 x 57 mm, 2 mm thick, 30 mm tall at the switch. Three holes of 2.2 mm, at 4.1 / 28.9, 59.5 / 16 and 59.5 / 39 mm from the corner by the coils, away from the switch. The plugs are not in that model. **Before you print M-12, lay a ruler on the real board and check the three holes.**

What was wrong in BFMC, and what M-12 does:

| BFMC 2026 | M-12 |
|---|---|
| Board on 3 loose tubes, 5 mm wide and 25 mm long | 3 bosses that are part of the tray, with brass M2 inserts |
| 20 mm of board hangs free past the last screws, so it bends when you push a plug | 4 rests under the free edges |
| Cover holes 7 mm, capacitors 9.5 mm | No cover. The switch and all parts stay open to reach |
| Holes of board and cover are up to 0.2 mm apart | All three holes taken from the board itself |
| No strain relief | 6 pairs of cable tie slots |
| Screwed into the stack of boards | 2 thumb screws, the board stays on its tray |

M-12 stands upright on the shelf in the signature box. It also fits the 20 mm deck grid.
