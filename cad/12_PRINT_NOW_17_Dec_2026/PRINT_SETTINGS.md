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

NOT in this folder yet: the Jetson tray, the receiver/UBEC/relay trays, camera parts, box parts and the bumper. They come once you send caliper sizes for the receiver, UBEC and relay, and once the camera rework is finished.

## Added 17 Dec: IMU mounts (rigid, redesigned)

Print ONE of these: M-10 for the car as it is today (on the deck), or M-11a + M-11b once the carbon camera spine exists. All PETG, 100% infill, 6 walls, no supports.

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

The power board tray (M-12) comes next, once its exact outline is read from the BFMC CAD.
