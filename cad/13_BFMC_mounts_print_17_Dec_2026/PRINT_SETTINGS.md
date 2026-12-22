# BFMC car mounts: print sheet (17 Dec 2026)

Shapes come from the team's own BFMC 2026 CAD (team Odysiix), "Final Assembly" export of 12 Dec 2026. Nothing was redrawn or resized. Each file is one closed body in mm, already turned for the print bed (Z up). The meshes were checked; the parts were not sliced or test printed here.

Bed size needed: 160 x 120 mm or larger, 90 mm high.

Settings for all: PETG, 0.4 mm nozzle, 0.2 mm layers, 240 C nozzle, 80 C bed. Times and weights are rough estimates, per piece. Your slicer's figure is the right one.

## A. Team-made mounts: print these first

| File | Holds | Qty | Size mm | On the bed | Supports | Walls / infill | Time | Weight |
|---|---|---|---|---|---|---|---|---|
| A1 Jetson and camera deck ("Final Mount") | Jetson on the top deck, RealSense camera on the arm | 1 | 143 x 109 x 83 | lower deck down | **Yes, tree**, under the top deck and the camera arm | 4 / 40% | 6 to 9 h | ~98 g + supports |
| A2 Power board tray | Bosch power board | 1 | 86 x 63 x 11 | floor down | No | 4 / 40% | ~1 h | ~20 g |
| A3 Power board post, 25 mm | lifts the tray | 2 | 5 x 5 x 25 | standing, 5 mm brim | No | solid | ~5 min | <1 g |
| A4 STM32 post, 20 mm | lifts the Nucleo board | 2 | 5 x 5 x 20 | standing, 5 mm brim | No | solid | ~5 min | <1 g |
| A5 IMU tray | BNO085 board | 1 | 31 x 31 x 7.5 | floor down | No | 4 / 40% | ~15 min | ~4 g |

A1: the small caps on the top deck have walls of about 0.7 mm. Turn on "detect thin walls" (or Arachne walls) and check in the preview that they are there.

## B. Chassis plastic: only if you need a spare

The photos of the real car show factory-moulded black plastic for most of these. The CAD has the same parts, so they can be printed as replacements. Print one and test the fit before printing more.

| File | Qty | Size mm | On the bed | Supports | Walls / infill | Time | Weight |
|---|---|---|---|---|---|---|---|
| B1 Battery holder | 1 | 158 x 47 x 25 | flat side down, tabs up | No | 4 / 40% | ~1 h | ~19 g |
| B2 Battery limiter | 2 | 54 x 36 x 27 | back wall down | Under the round post | 4 / 60% | ~25 min | ~8 g |
| B3 Servo fixing | 2 | 24 x 21 x 7 | flat | No | 4 / 100% | ~12 min | ~3 g |
| B4 Body post, front | 2 | 62 x 8 x 8 | lying down, brim | Yes | solid | ~12 min | ~2 g |
| B5 Body post, back | 2 | 65 x 11 x 8 | lying down, brim | Yes | solid | ~12 min | ~3 g |
| B6 Bumper holder (sponge_holder) | 1 | 83 x 39 x 22 | posts up | Yes, under the plate | 4 / 60% | ~40 min | ~9 g |
| B7 Rear suspension pole connector | 1 | 100 x 33 x 5 | flat | No | 5 / 100% | ~25 min | ~7 g |
| B8 Rear gear cover | 1 | 88 x 21 x 15 | flat face down | No | 4 / 60% | ~20 min | ~5 g |

B4 and B5 lie down so the layers run along the post. Standing up they would snap easily.

## Left out on purpose

- Chassis plate and the long connecting plate: metal on the real car.
- Screws, hex spacers (M2 6 mm, M3 10 mm), drive shaft, steering links, wheels and the bought suspension parts.
- Front bumper: foam.
- The two gear cover sleeves: 4 mm wide with walls too thin for a 0.4 mm nozzle.
