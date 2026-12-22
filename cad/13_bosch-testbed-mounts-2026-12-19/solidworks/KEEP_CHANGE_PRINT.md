# What to keep, what to print, what to buy

For the kit you printed from the 19 December files. The car is the BFMC 2026 car with its own Jetson and UPS. New on it are only the 2 D435i cameras, the URM37 and the mounts.

## What was missing in the older model

| Part of the BFMC 2026 car | Older model | Now |
|---|---|---|
| Jetson UPS, UPS Power Module C with 3 cells | left out, this was the mistake | in, cut from the team file `Final+Assembly.stl` |
| Jetson Orin Nano developer kit with fan and base | wrong board, a Jetson Nano B01 | in, cut from the same file |
| Bosch chassis, wheels, suspension, motor, servo, battery | in | in, all 268 pieces match the team file |
| Power board, Nucleo, IMU | in | in, on the new mounts |
| Old printed tower, camera arm, IMU tray, Nucleo plate, power board side mount, 4 body posts | replaced by the new mounts | still replaced |

## Keep, no change

TB-01, TB-02a, TB-02b, TB-03, TB-04, TB-05, TB-05s, TB-06, TB-07, TB-09, TB-10a, TB-10b, 2x TB-11, 2x TB-12, TB-13, the TB-14 wedges and the drill jig TB-J1.

The nose TB-07 is fine in both versions, with or without the thin bar across the front window. TB-15 and the URM37 clear the bar by more than 7 mm.

## Do not use

TB-08, the cap over the URM37. The real sensor is wider than the slot in the nose, so it can never go in there. Do not file the nose.

## Print these 3

| File | What it does | Print |
|---|---|---|
| `TB-15 URM37 holder` | Goes on the 2 screw points of the nose where TB-08 went. The URM37 sits on 4 pegs above the nose | Foot on the bed, 100 %, 4 walls, supports only inside the 2 windows if your printer needs them |
| `TB-16 UPS frame` | Goes on the 4 screw points of the Jetson tray TB-03. The UPS sits on its 4 posts | Flat side on the bed, 40 %, 4 walls, no supports |
| `TB-17 Jetson frame` | Goes on top of the UPS and carries the Jetson | Flat side on the bed, 40 %, 4 walls, no supports |

All PETG, under 55 g together. Two frames are needed because the battery holder of the UPS covers 2 of the 4 screw points of the tray.

## Change by hand

- Jetson base: open its 4 screw posts to 2.7 mm, so M2.5 screws go through. Take the board out of the base before drilling.

## Extra screws for these 3 parts

| Item | Qty | Where |
|---|---|---|
| M3x12 socket screw | 4 | through TB-17 and the UPS board into TB-16 |
| M2.5x12 socket screw | 4 | through the Jetson and its base into TB-17 |
| M3 heat-set insert | 4 | TB-16 |
| M2.5 heat-set insert | 4 | TB-17 |
| thin cable tie, 2.5 mm | 2 | URM37 |

The 4 M2.5x6 meant for the Jetson now hold TB-16. The 2 M2.5x8 meant for TB-08 now hold TB-15.

## Measure these on the real parts before printing

1. UPS, 4 outer holes: 93 mm apart along the car, 51.25 mm across on one side and 44 mm on the other.
2. UPS, from the underside of the board to the bottom of the battery holder: 21.8 mm or less.
3. URM37, its 4 small holes: 46 mm and 17 mm apart. This comes from the maker's picture, not from your board.

## Power

Switch the UPS off before you mount it. Connect the UPS to the Jetson with the same cable as on the car today. The spring contacts on the UPS do not reach the Jetson here, the same as in the old tower.
