# Team car: CAD recreation

> **Superseded (30 Nov 2026).** The team's real CAD is now in the project: `Final+Assembly.stl`, `Final+Assembly.dwg` and `bfmc-odysiix-original/` (the BFMC 2026 car by team Odysiix). Measured from the real STL, the car has a wheelbase of 231 mm, a track of 150.5 mm and 64 mm tyres. This recreation guessed sizes about 1.6x larger, so use the real files. The RoboRacer adaptation is in `../roboracer-icra2027-car/`.

A full 3D model of the team's RoboRacer car, rebuilt from **one screenshot** of the team's Fusion 360 model (the original CAD file is lost).

> **Every dimension is an estimate.** It was scaled from a single perspective picture, using the tyre diameter as the ruler. The layout, part count and look match the picture. The exact sizes and hole positions do not. Measure the real car (list below), change the numbers at the top of `source/build_car.py`, and re-run it. Every part moves and resizes with those numbers.

## What's here

| Path | What it is |
|---|---|
| `ASSEMBLY_team_car.step` | Full colored assembly, 109 named parts. Opens in Fusion 360, SolidWorks, Onshape and FreeCAD. |
| `step/` | One STEP per part type (68), each moved to the origin and sitting on Z=0. |
| `stl/` | STL for the 20 team-made parts (decks, box panels, tray, frame, mast, arm, bumper). |
| `parts_list.csv` | Every instance with its kind (team-made, bought, chassis kit, fastener), size and position in the car. |
| `renders/` | Views from the same angle as the screenshot, rear-left, side, front and top, plus a side-by-side comparison and a sheet of the team-made parts. |
| `source/build_car.py` | Parametric CadQuery model. `pip install cadquery` and then `python build_car.py`. |
| `source/render.py`, `source/parts_sheet.py` | Make the renders again (needs `vtk`, `trimesh`, `matplotlib`). |

Part prefixes: `W` wheels, `C` RC chassis kit, `B` team-built body, `F` front bumper, `E` electronics and sensors, `H` hardware (standoffs, M3 button-head screws).

Coordinates: origin on the ground at the middle of the wheelbase. +X is forward, +Y is left, +Z is up, and units are mm.

## How the car is laid out (as read from the picture)

1. **RC chassis:** a 1/10 4WD off-road chassis. It has monster-truck tyres with 5-spoke rims, front and rear diffs, A-arms, coil-over shocks, shock towers, a 540-size motor (its end shows below the middle deck), a blue steering servo and a wide curved front bumper.
2. **Lower box (dark grey):** sits between the wheels. The right side panel has two rocker switches and a grommet. The LiPo goes inside (hidden).
3. **Middle deck:** 150 mm wide and runs the full length. It carries the orange VESC and power boards, with black and white checker tape on the right front edge. A green board sits under it near the front wheel.
4. **Upper deck (beige):** the Jetson-class computer (carrier, heatsink and fan) and a black driver/IO board with red terminal blocks and relays. A black antenna with a loop stands at the front right.
5. **Rear wooden plate and tray:** a finger-jointed wooden box holding the green panel (battery or protoboard).
6. **Wooden roll frame:** two rear posts and two beams rising to the front crossbar. A dark camera mast rises at the front of the tray, and a wooden L-arm carries the sensor head (a cyan status ring, a ribbed pan joint, and a white housing with a black visor, tilted back 18°).

## Main estimated dimensions (MEASURE these)

| Parameter in `build_car.py` | Value used | Why it matters |
|---|---|---|
| `WHEEL_D`, `WHEEL_W` | 105 x 44 mm | Sets the scale of the whole model |
| `WB` wheelbase | 330 mm | Deck lengths, bumper position |
| `TRACK` (wheel centre to centre) | 240 mm | Arm and shock geometry |
| `CHASSIS_Z` (underside of chassis plate) | 24 mm | Ground clearance, standoff lengths |
| `MID_DECK_TOP` | 112 mm | Middle deck height, standoff length |
| `UP_DECK_BOT` | 162 mm | Upper deck and rear plate height |
| `DECK_HALF_W` | 75 mm (150 wide) | All deck widths |
| `BOX_X0`, `BOX_X1` | -105 / +20 mm | Lower box length (125 mm) |
| `POST_X`, `POST_Y`, `POST` | -200, ±68, 14 mm square | Roll frame footprint |
| `FRAME_TOP_REAR`, `FRAME_TOP_FRONT` | 315 / 395 mm | Frame height and beam slope |
| `MAST_X`, `CAM_X`, `CAM_JOINT_Z`, `CAM_TILT` | -15, 40, 425 mm, 18° | Camera position, which the URDF and sensor transforms need |
| `MOTOR_X`, `MOTOR_Z` | 28, 58 mm | Motor position |

Also measure these: deck and panel thickness (4 to 5 mm used), the standoff positions (the `standoff(...)` lists), the switch cut-out size, and the real sizes of the VESC, Jetson, driver board and sensor head. Those were drawn as simple stand-ins.

## Limits

- No hole patterns for mounting bought parts (Jetson, VESC, chassis screw holes) are modeled. Their positions are unknown, so add them once measured.
- The chassis kit parts (diffs, arms, shocks) are look-alikes, not the real kit geometry. If you know the kit model, its official CAD can replace the `C` parts.
- Where the picture hides something (the left side, inside the lower box, the bottom), the model makes a reasonable guess. The hidden LiPo is one example.
- This is the team's existing car. The separate printed-parts package in `laptop-hub/cloud/chassis/` is a different, Traxxas-based design.
