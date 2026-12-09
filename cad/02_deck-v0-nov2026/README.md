# RoboRacer 2027 car: printed parts, deck and BOM

The car is a Traxxas Slash 4x4 (the chassis the RoboRacer rules recommend), with a Hokuyo UST-10LX LiDAR, a Jetson Orin dev-kit carrier (start with the Orin Nano module, then fit the Orin NX 16 GB), a Trampa VESC 6 MkVI and a 3S LiPo. ForzaETH, who won the German Grand Prix 2022 and the ICRA 2023 race, used the same layout: a stock Traxxas chassis with one plate on top carrying the autonomy parts (they used an Intel NUC instead of a Jetson). Neither ForzaETH nor the official RoboRacer build publishes 3D-printed parts. The official build uses a laser-cut deck, so every part here was designed from scratch for this layout.

## What is in this folder

| Path | What |
|---|---|
| `stl/` | 18 print-ready STL files (P01 to P13) |
| `step/` | The same parts as STEP for Fusion 360, SolidWorks or FreeCAD, plus `ASSEMBLY_upper_deck.step` with stand-in blocks for the bought parts |
| `dxf/P01_deck_one_piece_lasercut.dxf` | The deck as one piece for laser cutting (preferred) |
| `deck_drawing_top_view.pdf/.png` | Top view of the deck with every hole coordinate |
| `deck_holes.csv` | The same coordinates as a table |
| `mount_positions_car_frame.csv` | LiDAR, camera, IMU, transmitter-spot and box positions in the car frame, for the simulation URDF |
| `RoboRacer_BOM.xlsx` | Full BOM: car parts, every fastener, printed parts with filament estimate, tools, and the list of measurements to take |
| `preview_parts.png`, `preview_assembly.png` | Renders |
| `source/build_parts.py` | The parametric CAD (CadQuery). Change a number, re-run, and every file regenerates |

## The parts

| # | Part | Holds |
|---|---|---|
| P01 | Upper deck (laser-cut DXF, or 2 printed halves) | Everything; sits on 4 x 45 mm standoffs |
| P02 | Splice plate | Joins the two printed deck halves (printed deck only) |
| P03 | Sensor mast | UST-10LX at the front, plus a RealSense camera arm above it. The upright sits in the LiDAR's 90° rear blind zone, so it never blocks the scan |
| P04 x2 | Compute bridge legs | Side walls around the Jetson, with vents |
| P05 | Bridge top | The required 8 x 12 cm transmitter spot (rule 2.1.11), in the front half, with nothing on top |
| P06 | VESC tray | Strap-held VESC inside the signature box. The box is open at the top and bottom, so it works as a chimney |
| P07 | Buck-boost tray | 12 V converter for the Jetson and LiDAR |
| P08 | Switch panel | 16 mm power switch + 12 mm button, on the side so you can reach them |
| P09, P10 x4, P11 | LiDAR signature box | Base ring, 4 corner posts, top ring. You slide 4 mm Coroplast panels (117 x 219 mm) into the slots. The box is 121 mm wide at the panels and runs from 83 to 305 mm above the ground, which meets the ≥12 x 12 cm, 10 to 30 cm rule |
| P12 | Battery hold-down bar | Replaces the stock battery fork that the official build removes |
| P13 x6 | Cable clips | Under the deck, to keep wires off the centre driveshaft |

## Before you print: measure 9 things

Values marked `# VERIFY` in `build_parts.py` came from datasheets and typical figures, not from your hardware. When the parts arrive, measure each one with calipers, change the number and re-run. The **Measure before printing** tab in the BOM lists all nine. The two that matter most:

1. **The chassis standoff positions.** The deck has 20 mm slots at the 4 chassis standoffs, so ±10 mm of error still fits. Measure anyway: screw the 4 standoffs into the nerf-bar holes, then measure their centres from the chassis centreline.
2. **The UST-10LX bottom thread pattern and scan height.** The pocket locates the LiDAR on the mast. The scan height goes into the simulation.

Print P03 (sensor mast) first as a fit test. It is the part most likely to need a change.

## Print settings

PETG, 0.4 mm nozzle, 0.2 mm layers, 3 to 5 walls, 20 to 40 % gyroid. The orientation for each part is in the BOM. The full set is about 450 g of filament. Every part fits a 220 mm bed (the deck is split for printing). Melt the M3 heat-set inserts in with a soldering iron at about 245 °C.

Use ASA for the VESC tray if the VESC runs hot.

## Assembly order

1. Strip the Slash (official RoboRacer build, "Lower level chassis"): remove the ESC, the receiver box and the battery fork. Keep the servo and motor.
2. Screw 4 x M3 x 45 F-F standoffs into the nerf-bar holes with M3 x 10 screws and blue thread locker.
3. Melt the inserts into P03, P04, P10 (top and bottom of each post).
4. On the deck: Jetson standoffs, then the trays (P06, P07, P08) with M3 x 12 screws and nyloc nuts underneath, then the cable clips.
5. Bolt the bridge legs from under the deck. Fit the Jetson (ports facing the rear), then the bridge top.
6. Bolt the sensor mast from under the deck. Fit the LiDAR (2 x M3 x 8 from below) and the camera (1/4-20 screw).
7. Signature box: base ring and posts with 4 x M3 x 20 from under the deck, then slide in the panels and fit the top ring.
8. Lower the deck onto the standoffs (VESC to the rear) and fix it with 4 x M3 x 10 and washers.
9. Wire it as in the official guide: motor to VESC (A-white, B-yellow, C-blue), servo to VESC PPM, battery through the switch, the 12 V buck-boost to the Jetson and LiDAR (LiDAR **brown = +, blue = GND**).

## Rule checks this design covers (ICRA 2025 rules, latest published)

- Chassis: Traxxas Slash 4x4, inside the size band.
- Motor: stock Velineon 3500 kV, the rule maximum. Only one motor.
- Battery: one 3S pack on the motor (the limit is 4S).
- LiDAR: UST-10LX, below the UST-30LX limit.
- Transmitter spot: 90 x 132 mm, front half, nothing on top.
- LiDAR signature: ≥12 x 12 cm from 83 to 305 mm above the ground. The panels must not be reflective, so use matte Coroplast or cardboard.
- Bumpers: a soft front bumper (TRA7436 + 7437 + 7415X) is in the BOM. Check that the stock rear bumper is at least as high as the front one.
- 2027 rules are not published yet. When they are, re-check this list.

Sources: RoboRacer rules (github.com/f1tenth/roboracer_rules), official build docs (github.com/f1tenth/f1tenth_doc), ForzaETH Race Stack paper (arxiv.org/abs/2403.11784).
