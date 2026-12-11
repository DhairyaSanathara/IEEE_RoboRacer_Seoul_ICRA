# RR27 final car, rev D: the makers' real 3D models (12 Dec 2026)

Rev C with my simple shapes of the bought boards swapped for the makers' own 3D files where they publish them.

## What is real now
| Part | Model | Source |
|---|---|---|
| Waveshare JETSON-ORIN-IO-BASE-B carrier | maker STEP (553 bodies) | Waveshare wiki 2D/3D file |
| Arducam OV9281 global-shutter camera for Jetson x2 | maker STEP (B0223) | Arducam product page / uctronics.com |
| ST NUCLEO-F401RE | rebuilt from ST's own board files (holes, headers, USB, MCUs at real positions) | st.com, mb1136_manufacturing.zip |
| Jetson Orin Nano module + heatsink | still my shape | NVIDIA STEP needs a developer sign-in |
| CamArray quad HAT, VESC 6, BMI088, Unitree L2 | still my shapes | makers do not publish 3D files |

## What changed because of the real files
- Jetson carrier holes are 92 x 58 (M2.5), not my 95 x 82.5 guess. The carrier stands on its own 6.5 mm base on CP08; M2.5 screws come up through CP08.
- The deck post under the carrier at (-28, 21) is now a flush countersunk M3 (CP08 hole countersunk from the top).
- Nucleo has 3 mounting holes (Arduino pattern), not 4: (-9.2, -36.2), (39.1, -37.4), (23.8, -88.24). M2.5 screws so the heads clear the headers.
- Camera hole pattern 34 x 34 confirmed. The module is a two-board stack (27 mm to the lens tip); 1.5 mm spacers to the mast, M2 screws from behind the mast.
- Jetson power cable rerouted along the left edge to the real DC-jack position.
- Envelope unchanged: L 598, W 298, H 310 mm. Clash check: 0 new clashes.

## Files
- Fusion: project roboraccer, design "RR27 final car rev D - real maker models".
- fusion/RR27_FullCar/: builder + data. To rebuild, copy maker_models/*.stp into fusion/RR27_FullCar/models/.
- step/, dxf/CP08.dxf: parts we make (CP08 holes changed). RR27_finalcar_revD_parts_list.xlsx has a new "Maker 3D models" sheet.
- renders/: pictures from Fusion.
