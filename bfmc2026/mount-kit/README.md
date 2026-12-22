# RR-BF mount kit: BFMC electronics on the Reely Deathwatcher EVO (b23)

Fits the standard BFMC kit electronics onto the b23 car without drilling the car. Every position is taken from the b23 CAD
([Samarth030312/reelydeathwatchercad](https://github.com/Samarth030312/reelydeathwatchercad), `cad/solidworks/build/params.py` and `parts.py`).

**Frame used in every file:** the b23 car frame, in mm. X points right, Y points up (the ground is Y 0), and Z points rearward (the front axle is Z 0, the rear axle Z 260). Open `step/RR-BF_kit_ASSEMBLY_car-frame.step` together with `b23_Deathwatcher_EVO.step` from the b23 repo and the two line up with no moving.

![Exploded view](renders/06_exploded.png)

## Parts you make

| Part | What it does | Material, how to make | Mass |
|---|---|---|---|
| RR-BF-01 main deck | Carries the power board, Pi 5 and Nucleo. Underside at Y 88. Has a 10 mm M3 grid under the power board. | 3 mm acrylic, G10 or 5052 aluminium, laser cut from `RR-BF-01_main-deck_laser.dxf`, or printed in PETG | 120 g as acrylic |
| RR-BF-02 front tower bracket | Holds the front of the deck. Bolts on with the 2 front shock tower screws. | PETG | 5 g |
| RR-BF-03L / 03R rear tower tabs | Hold the rear corners of the deck. Bolt through the rear tower's body-post holes. | PETG | 2 g each |
| RR-BF-04 Nucleo tray | Holds the Nucleo by its edges, so it does not depend on the board's hole positions. 4 mm pads keep the pins underneath clear. | PETG | 14 g |
| RR-BF-05 IMU pad | Puts the IMU on the aluminium spine at the centre of mass. A key drops into the spine slot so it cannot turn. | PETG, 100 % infill | 2 g |
| RR-BF-06 camera mast | A hollow 20 × 20 tube that carries the camera ribbon. Its fork has an M3 pivot and an arc of lock holes from 5° to 35°. | PETG, printed upright | 16 g |
| RR-BF-07 camera head | Camera Module 3 Wide on 4 × M2 screws (21 × 12.5 mm pattern). | PETG | 4 g |
| RR-BF-08 battery strap bridge | Spreads the stock velcro strap over the 2S hard-case pack. | PETG | 2 g |

Print settings: PETG, 0.2 mm layers, 4 walls, 40 % gyroid, 240 °C / 80 °C. Print the IMU pad at 100 %. Print M3 holes marked 2.6 mm as they are and self-tap them, or open them to 4.0 mm for M3 heat-set inserts.

## Parts you buy

| Item | Qty | Use |
|---|---|---|
| M3 male-female hex standoff, 25 mm | 4 | lower half of each deck standoff (the male thread goes where the old upper-deck screw was) |
| M3 male-female hex standoff, 20 mm | 4 | upper half (25 + 20 + a 2 mm washer = 47 mm) |
| M3 × 8 button head | 4 | deck to standoffs |
| M3 × 20 socket head | 2 | front tower screws, now through RR-BF-02 |
| M3 × 16 + nyloc | 4 | rear tower tabs |
| M3 × 10 self-tapping or with an insert | 4 | deck into the front bracket and the rear tabs |
| M3 × 10 | 1 | IMU pad, in place of the spine side-ear screw |
| M3 × 12 + nut | 8 | Nucleo tray (4) and mast base (4) to the deck |
| M2.5 × 6 standoffs + screws | 4 + 8 | Raspberry Pi 5 |
| M2 × 6 + nuts | 4 | camera |
| M3 × 30 + nyloc, M3 × 25 pin | 1 + 1 | camera pivot and lock |
| 20 mm velcro strap | 1 | battery (the stock strap works) |

## Checks

| Check | Result | File |
|---|---|---|
| Clash against the b23 CAD and the motor and servo keep-out envelopes | 0 clashes. The 4 standoffs overlap only the screws they replace. | `clash_check.json` |
| Deck above tyre at full bump | 12 mm | |
| Highest point (camera) | about 235 mm, against the 300 mm limit | |
| Widest point (deck) | 140 mm, inside the 195 mm body width | |
| Mass and centre of mass, whole car with battery | 1966 g, centre of mass 45.2 mm high, 46.3 % on the front | `mass_cog.json` |

## VERIFY before cutting

1. The b23 hole positions come partly from photos (±1 mm). Check the 4 standoff points and the rear tower holes on the real car with a printed template first.
2. The BFMC power board is modelled as a 90 × 60 × 20 mm block. Measure the real board. The 10 mm grid should fit it.
3. The IMU pad has 2 pilot holes 19 mm apart along the car. Drill them to suit the board you get.
4. The motor and servo are not in the b23 CAD. I used envelopes for them: the motor as a 37 mm × 60 mm can, and the servo as a 22 × 42 × 44 mm block at its horn. Check by eye that the motor wires and the servo clear the battery.

## Regenerate

```bash
pip install cadquery==2.7.0 "cadquery-ocp>=7.8,<7.9" trimesh scipy vtk networkx
python source/build_kit.py out                                   # STEP, STL, DXF, parts.json
python source/check_kit.py <b23>/cad/neutral/b23_Deathwatcher_EVO.stl out
python source/mass_cog.py out
python source/render_kit.py <b23>/cad/neutral/b23_Deathwatcher_EVO.glb out out/renders
```

Change the layout at the top of `build_kit.py`: `DECK_Y`, `CAM_LENS_Y`, `CAM_PITCH`, and the `PB` / `PI` / `NU` board positions.
