# RR27 print pack v1 - print list (16 Dec 2026)

> **STOP (checked against the SolidWorks car, 17 Dec):** print ONLY M-05, M-06, M-07, M-08a, M-08b, M-09.
> Do NOT print M-01 (Jetson tray sits where the front camera mast stands; the SolidWorks car has a 140 x 80 tray instead) or
> M-02/02b, M-03/03b, M-04/04b (all three do not fit together on the shelf in the 126 mm box). Already-printed ones are fine for bench tests.
> Before the final trays: measure L x W x H of the receiver, UBEC and kill relay (sources disagree, e.g. receiver 47 x 26 or 51 x 34).

Printer settings for all: 0.4 mm nozzle, 0.2 mm layers. PETG 240/80 C, TPU 95A 225/50 C slow (20-25 mm/s). Every part is already in its print orientation in the STL (flat face on the bed). No supports needed on any part.
These parts follow mount standard RR27-MS1: 20 mm deck grid, each module held by 2 thumb screws on a diagonal + 2 steel dowels 3 x 8, boards on heat-set inserts. They depend only on the bought parts, not on the camera/body rework, so they are safe to print now. Times and masses are rough slicer-free estimates.

| # | Part | Mat. | Qty | Size mm | Orientation | Walls | Infill | Supports | Inserts | Screws / extras | Time each | Mass each |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | **RR27-M-08a** Deck nut rail, 5 holes | PETG | 4 | 98 x 10 x 4 | flat, hex pockets up | 4 walls | 60% | no | - | 5x M3 nut per rail, epoxy | ~12 min | ~3 g |
| 2 | **RR27-M-08b** Deck nut rail, 8 holes | PETG | 2 | 158 x 10 x 4 | pockets up | 4 walls | 60% | no | - | 8x M3 nut per rail, epoxy | ~17 min | ~4 g |
| 3 | **RR27-M-09** Thumb knob for M3 SHCS (makes any M3 x 12 a thumb screw) | PETG | 16 | 12 x 12 x 6 | head pocket up | 4 walls | 100% | no | - | press onto an M3x12 SHCS head | ~6 min | ~1 g |
| 4 | **RR27-M-01** Jetson Nano B01 tray | PETG | 1 | 140 x 100 x 9 | flat, base down | 4 walls (6 at bosses) | 30% gyroid | no | 4x M2.5 heat-set (3.4 hole, 6 deep) | 4x M2.5x6 board screws, 2x M3 thumb screws, 2x steel dowel 3x8 | ~100 min | ~32 g |
| 5 | **RR27-M-02** Receiver FS-iA10B tray | PETG | 1 | 100 x 60 x 18 | flat, base down | 5 walls | 30% gyroid | no | 2x M3 heat-set | 2x M3x8 for the clamp bar, 2x M3 thumb screws, 2x dowel 3x8 | ~54 min | ~17 g |
| 6 | **RR27-M-02b** Receiver clamp bar | PETG | 1 | 69 x 10 x 4 | flat | 4 walls | 40% | no | - | (listed in M-02) | ~10 min | ~2 g |
| 7 | **RR27-M-03** UBEC 5V 7A tray | PETG | 1 | 80 x 40 x 13 | flat, base down | 5 walls | 30% gyroid | no | 2x M3 heat-set | 2x M3x8 clamp, 2x M3 thumb screws, 2x dowel 3x8 | ~31 min | ~9 g |
| 8 | **RR27-M-03b** UBEC clamp bar | PETG | 1 | 63 x 10 x 4 | flat | 4 walls | 40% | no | - | (listed in M-03) | ~10 min | ~2 g |
| 9 | **RR27-M-04** Kill relay 10A tray | PETG | 1 | 80 x 40 x 21 | flat, base down | 5 walls | 30% gyroid | no | 2x M3 heat-set | 2x M3x8 clamp, 2x M3 thumb screws, 2x dowel 3x8 | ~35 min | ~10 g |
| 10 | **RR27-M-04b** Relay clamp bar | PETG | 1 | 56 x 10 x 4 | flat | 4 walls | 40% | no | - | (listed in M-04) | ~9 min | ~2 g |
| 11 | **RR27-M-05** XT60 double holder (pack / VESC / compute) | PETG | 2 | 40 x 30 x 22 | flat, foot down | 4 walls | 40% | no | - | 2x M3 per holder into the grid | ~25 min | ~7 g |
| 12 | **RR27-M-06** Cable clip, snap (12 AWG pair / USB-C) | TPU 95A | 12 | 20 x 10 x 11 | flat, tab down | 3 walls | 100% | no | - | 1x M3x6 + washer each | ~9 min | ~1 g |
| 13 | **RR27-M-07** Antenna tube holder (2 tubes, 90 deg) | TPU 95A | 1 | 44 x 12 x 25 | flat, base down | 3 walls | 100% | no | - | 1x M3x6 | ~17 min | ~3 g |

Total for the whole pack: about 10.0 h of printing, about 131 g of filament.

Notes per part:
- RR27-M-08a: Glue under the CF deck along a grid row; screws go in from ABOVE (RR27-MS1).
- RR27-M-09: Use if you do not buy knurled thumb screws. 2 per tray.
- RR27-M-01: Holes 86 x 58 (NVIDIA B01). Bosses 6 mm tall give air under the carrier.
- RR27-M-02: Clamp bar M-02b holds it upside down (rollover rule).
- RR27-M-03: UBEC size 45 x 25 x 10 is from the listing (VERIFY with calipers before printing).
- RR27-M-04: Relay size from the listing (VERIFY).
- RR27-M-05: Socket pocket 16.1 x 8.5 for Amass XT60 (15.5 x 8). Glue sockets with a drop of CA if loose.
- RR27-M-06: 8 mm bore, 5 mm snap opening. Print a sheet of 12.
- RR27-M-07: For 3 mm antenna tubes; the two FS-iA10B aerials at 90 deg to each other, tips outside the box.

## Buy for this pack
- M3 brass heat-set inserts, 4.0 hole x 5.7 long: 10
- M2.5 heat-set inserts (for the Jetson tray): 4
- Steel dowel pins 3 x 8 mm: 8 (2 per tray)
- M3 x 12 socket head (with knobs M-09) or knurled M3 thumb screws: 8; plus small O-rings 3 x 1.5 to keep them captive: 8
- M3 x 8 socket head (clamp bars): 6; M3 x 6 (clips, holder): 14; M2.5 x 6: 4; M3 nuts for the rails: 36; 7 mm washers: 20; 5-minute epoxy for the nut rails

## DO NOT PRINT YET
| Part | Why |
|---|---|
| Camera spine / mast | Must be carbon 20x20x2 tube with 6061 clamp blocks (PETG reaches only ~129 Hz, 150 Hz needed) |
| Front camera pod, rear camera bracket, IMU mount | Still changing for the one-front / one-rear camera layout; the IMU rides rigidly on the front camera bracket |
| FSESC (VESC) tray | Must be a 2 mm 6061 plate: the case runs 60-85 C, PETG creeps |
| Motor mount CP03, servo blocks CP05, mast feet CP10, CP12/CP13, box corner posts CP11g | Aluminium 6061 by the load study |
| Front bumper carrier | Must be the ribbed C-beam design (flat plate fails); not final yet |
| Box shelf, signature box panels | Box layout is being reworked for the rear camera inside the box |
| Body quick-release posts, aero shell | Body shape still being finished |

## Still missing from this pack (coming next)
- Nucleo F401RE tray: hole positions to be checked against the ST drawing first
- Fuse-holder and voltage-sensor trays, status LED mount: sizes still VERIFY (measure the parts you bought)
- Battery end stops: wait until the first drive pack arrives and is measured
- Hall-sensor bracket and magnet collar: need the centre-shaft diameter measured

Files: stl/ (print), step/ (open in SolidWorks), print_pack.py (regenerates everything; change a number and rerun).
