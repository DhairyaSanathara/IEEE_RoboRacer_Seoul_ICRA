# RR27 print list v2

Printer: 0.4 mm nozzle, 0.2 mm layers. PETG 240/80 C, TPU 95A 225/50 C, slow. Every file is already turned the right way, flat side on the bed. Masses and times are rough.

## From print pack v1 (`cad/11_rr27-print-pack-v1`)

| Part | Use in this car |
|---|---|
| M-08a, M-08b nut rails | yes, 4 short and 2 long |
| M-09 thumb knobs | yes, or buy knurled M3 thumb screws |
| M-06 cable clip, M-07 antenna holder | yes |
| M-05 XT60 double holder | yes, 1 is placed at the front of the deck |
| M-01 Jetson tray | **no**, the board sits where the camera mast stands. Use M-33 |
| M-02, M-03, M-04 receiver, UBEC, relay trays | **no**, the three together are too big for the shelf in the box |

## 1. Print now (`1_print_now`), about 124 g, 7 hours

These only depend on boards with a maker model or on our own parts. Print M-34 first: it is small and shows if your holes come out right.

| Part | What it is | Material | Pieces | Size (mm) | On the bed | Walls | Infill | Supports | Screws | Inserts | Each |
|---|---|---|---|---|---|---|---|---|---|---|---|
| RR27-M-33 | Jetson Nano B01 tray | PETG | 1 | 80 x 140 x 8 | flat, bosses up | 5 | 40 % | no | 4x M2.5x6, 2 thumb screws M3x12, 2 dowels 3x8 | 4x M2.5 | 22 g, 70 min |
| RR27-M-35b | Nucleo F401RE tray, bosses 8 mm | PETG | 1 | 80 x 120 x 12 | flat, bosses up | 5 | 40 % | no | 3x M3x10 (the hole by the pin header: M2.5), 2 thumb screws, 2 dowels | 2x M3, 1x M2.5 | 21 g, 65 min |
| RR27-M-38b | Shelf over the FSESC with rim and ribs, 20 mm insert grid, lifts out as one unit | PETG | 1 | 119 x 119 x 8 | upside down, bosses up | 5 | 50 % | no | 3 thumb screws M3x12 and 1 flat-head M3 under the receiver tray | M3: 1 per module hole used, 16 for all modules | 51 g, 150 min |
| RR27-M-34 | Fan guard, shares the 4 fan screws | PETG | 1 | 40 x 40 x 2 | flat | 4 | 100 % | no | the 4 fan screws | - | 2 g, 10 min |
| RR27-M-36 | BNO085 mount, rigid on the camera bar right behind the front D435i, board level with the lens | PETG | 1 | 40 x 28 x 7 | flat, bosses up | 6 | 100 % | no | 2x M3x25 through the carbon bar, 4x M2.5x6 | 4x M2.5 (hole 3.4) | 5 g, 20 min |
| RR27-M-26e | Front D435i clamp plate, 2 screws into the bar, sleeves in the two camera holes | PETG | 1 | 86 x 36 x 4 | flat | 6 | 100 % | no | 2x M3x30 into the bar, 2x M3x8 into the camera | 2 metal sleeves 3.2 x 5 x 4 | 13 g, 45 min |
| RR27-M-12b | BFMC power board tray with side cheeks, board stands on edge on 3 M2 inserts and 4 rests | PETG | 1 | 86 x 84 x 20 | on its back plate, bosses up | 5 | 50 % | no | 2 thumb screws M3x12, 3x M2x6 | 3x M2 (hole 3.2) | 28 g, 75 min |

## 2. Measure first, then print (`2_measure_first`), about 57 g, 4 hours

The sizes come from listings. Measure your part. If it is within 0.3 mm, print. If not, send me the size.

| Part | What it is | Material | Pieces | Size (mm) | On the bed | Walls | Infill | Supports | Screws | Inserts | Each | Made for |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| RR27-M-39a | receiver tray | PETG | 1 | 40 x 80 x 3 | flat | 4 | 60 % | no | 2 thumb screws, shared with the bridge | - | 11 g, 35 min | receiver 47 x 26.2 x 15 mm |
| RR27-M-39b | receiver bridge | PETG | 1 | 70 x 16 x 9 | on its side | 4 | 100 % | no | - | - | 3 g, 10 min | receiver |
| RR27-M-40a | ubec tray | PETG | 1 | 20 x 80 x 3 | flat | 4 | 60 % | no | 2 thumb screws, shared with the bridge | - | 5 g, 20 min | UBEC 43 x 17 x 8 mm |
| RR27-M-40b | ubec bridge | PETG | 1 | 70 x 9 x 14 | on its side | 4 | 100 % | no | - | - | 3 g, 15 min | UBEC |
| RR27-M-41a | kill_relay tray | PETG | 1 | 20 x 80 x 3 | flat | 4 | 60 % | no | 2 thumb screws, shared with the bridge | - | 5 g, 20 min | kill relay 38 x 16 x 17 mm |
| RR27-M-41b | kill_relay bridge | PETG | 1 | 70 x 18 x 9 | on its side | 4 | 100 % | no | - | - | 3 g, 10 min | kill relay |
| RR27-M-42a | fuse tray | PETG | 2 | 20 x 60 x 3 | flat | 4 | 60 % | no | 2 thumb screws each, shared with the bridge | - | 4 g, 15 min | fuse holder 25 x 9 x 17 mm |
| RR27-M-42b | fuse bridge | PETG | 2 | 50 x 18 x 9 | on its side | 4 | 100 % | no | - | - | 2 g, 10 min | fuse holder |
| RR27-M-13a | voltage_sensor tray | PETG | 1 | 20 x 60 x 3 | flat | 4 | 60 % | no | 2 thumb screws, shared with the bridge | - | 4 g, 15 min | voltage sensor 28 x 14 x 11 mm |
| RR27-M-13b | voltage_sensor bridge | PETG | 1 | 50 x 12 x 9 | on its side | 4 | 100 % | no | - | - | 2 g, 10 min | voltage sensor |
| RR27-M-15 | URM37 bracket on the rear wall of the box, 2 M3 screws | PETG | 1 | 70 x 26 x 14 | flat, bosses up | 4 | 50 % | no | 2x M3x10, 4x M3x6 | 2x M3 | 6 g, 20 min | URM37: sensor centres 26 mm apart, board holes 45 x 16 mm |
| RR27-M-16 | Status LED bezel on the lid, 2 M3 screws | PETG | 1 | 38 x 58 x 3 | top face down | 4 | 100 % | no | 2x M3x8 | - | 3 g, 10 min | LED board 32 x 32 mm |

## 3. Wait (`3_wait`), about 115 g, 7 hours

These touch the real Slash chassis, which we have not measured.

| Part | What it is | Material | Pieces | Size (mm) | On the bed | Walls | Infill | Supports | Screws | Inserts | Each | Measure or wait for |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| RR27-M-27b | Visor round the rear camera, runs into the top of the box | PETG | 1 | 120 x 58 x 6 | flat back down | 4 | 60 % | no | the 2 bracket screws | - | 16 g, 50 min | print together with the signature box |
| RR27-M-37b | Corner guide for the FSESC, only locates, carries no load, bonded to the plate | PETG | 4 | 13 x 13 x 9 | flat | 4 | 100 % | no | glued to the aluminium plate | - | 0 g, 6 min | FSESC case 100 x 92 x 22.5 mm |
| RR27-M-17a | Hall sensor bracket S1 | PETG | 1 | 10 x 12 x 31 | standing, with brim | 5 | 100 % | no | glued to the tub | - | 1 g, 6 min | where the centre shaft runs in the tub |
| RR27-M-17b | Split magnet collar, same part twice, goes on without removing the shaft | PETG | 2 | 21 x 16 x 10 | split face down | 4 | 100 % | no | 2x M2.5x12 per pair | - | 3 g, 10 min | centre shaft diameter (8.0 assumed) |
| RR27-M-18a | Drive pack clamp | PETG | 1 | 59 x 23 x 36 | on its side | 5 | 60 % | yes | 2 thumb screws | 2x M3 in added blocks on the tub | 8 g, 30 min | battery bay of the tub, and the pack (138 x 46 x 37 mm) |
| RR27-M-18b | End stop behind the drive pack, hooks over the bay wall | PETG | 1 | 5 x 29 x 22 | on its side | 6 | 100 % | no | 2x M3x8 | - | 3 g, 15 min | battery bay wall of the tub |
| RR27-M-19 | Compute pack clamp | PETG | 1 | 41 x 10 x 32 | on its side | 5 | 60 % | yes | 2 thumb screws | 2x M3 in added blocks on the tub | 4 g, 15 min | battery bay, and the pack (105 x 34 x 24 mm) |
| RR27-M-20a | Soft pad between clamp and pack | TPU 95A | 2 | 24 x 30 x 1 | flat | 3 | 100 % | no | glued | - | 1 g, 10 min | goes with the battery clamps |
| RR27-M-20b | 3 mm end pad, drive pack | TPU 95A | 1 | 40 x 28 x 3 | flat | 3 | 100 % | no | glued | - | 4 g, 25 min | goes with the battery clamps |
| RR27-M-20c | 3 mm end pad, compute pack | TPU 95A | 1 | 30 x 20 x 3 | flat | 3 | 100 % | no | glued | - | 2 g, 15 min | goes with the battery clamps |
| RR27-M-24 | Bumper foam carrier, C beam with 3 ribs, 4 screws: 2 into the skid plate, 2 at y 60 into the Traxxas bumper | PETG | 1 | 192 x 47 x 14 | web down, flanges up | 6 | 100 % | no | 4x M3x12 | - | 45 g, 140 min | bolt holes of the Traxxas front bumper and skid plate |
| RR27-M-25a | Body post body_post_front: straddles the shock tower, magnet on top, no hole in the body | PETG | 2 | 19 x 24 x 16 | on its side | 5 | 60 % | no | 1x M3x8 | 1x M3 | 6 g, 20 min | thickness of the front shock tower (5 mm assumed) |
| RR27-M-25b | Body post body_post_rear: straddles the shock tower, magnet on top, no hole in the body | PETG | 2 | 19 x 22 x 16 | on its side | 5 | 60 % | no | 1x M3x8 | 1x M3 | 5 g, 20 min | thickness of the rear shock tower (5 mm assumed) |

## Never print these

| Part | Why |
|---|---|
| M-26b, M-26c camera mast and bar | carbon tube 20 x 20 x 2 |
| M-26a, M-26e mast foot and clamp block | aluminium 6061 |
| M-27a rear camera bracket | aluminium 6061 |
| M-37a FSESC plate | aluminium 6061, 2 mm: the case gets 60 to 85 C |
| M-31 deck | carbon plate, 3 mm |
