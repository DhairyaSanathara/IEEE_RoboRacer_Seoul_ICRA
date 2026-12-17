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
