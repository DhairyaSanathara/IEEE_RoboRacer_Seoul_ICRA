# RR27 car, native SolidWorks

Open `RR27_newcar.SLDASM` (SolidWorks 2027). Every part of ours has its own sketches and feature tree. Numbers live in `RR27_dimensions.txt`; change one there and rebuild (Ctrl+Q). Maker models (Jetson, D435i, Nucleo, BNO085, SS451A) are imported bodies without a feature tree.

| Sub-assembly | What is in it |
|---|---|
| SA1_slash_rolling_chassis | Traxxas Slash 4x4 chassis, suspension, drive, steering |
| SA2_electronics | boards, batteries, FSESC, sensors, rear camera cable |
| SA3_aero_body | body, camera nose, signature box, rear camera bracket and visor, bumpers |
| SA4_mounts | all mounts, thumb screws, dowels, nuts. See `MOUNTS.md` |

Other folders: `print/` STL and 3MF, `renders/` pictures, `scripts/` the C# code that built the parts. `step/` has one STEP per sub-assembly, they share one origin.

## Checks on this version

| Check | Result | Limit |
|---|---|---|
| Length | 554.0 mm | 511 to 625 |
| Width | 300.9 mm | 266 to 326 |
| Height | 306.9 mm | 400 |
| Model weight | **5313 g, over** | 5000 |
| Overlaps | 15, largest 0.6 mm3 | - |
| Broken mates | 0 of 833 | - |
| Front bumper foam | 51.7 mm deep | 50 |
| Box walls | 95 to 300.5 mm | 100 to 300 |
| Front camera view | no part of the car in view | 87 x 58 degrees |
| Rear camera view | clear, nearest part at 43.5 degrees | 87 x 58 degrees |

## Weight

The chassis in the model weighs 2616 g, with motor and servo. The team parts list says the complete Slash weighs 2280 g without battery, and that includes a body, speed controller and receiver that we do not use. So the model chassis is at least 340 g too heavy, because those parts are estimates and mostly solid. Corrected for that, the car is at most 4975 g, before wiring. Wiring is not modelled; 150 g is a guess, which gives 5125 g at most. **Weigh the real rolling chassis first**, this decides everything.

Differential gears and sway bars are not modelled. They are already inside the 2280 g.

Heaviest parts we can choose: FSESC 380 g, drive pack 370 g, motor 262 g, compute pack 190 g, signature box 165 g, deck 151 g, cameras 144 g, body 113 g.
If the real car is too heavy: FSESC without its aluminium case, a smaller drive pack (3S 4000), one pack for both jobs instead of two, box walls 1.2 mm.

## Real, estimated or guessed

- Maker models: Jetson Nano, D435i, Nucleo F401RE, BNO085, SS451A.
- From datasheets: FSESC case, batteries, receiver, UBEC, relay, URM37, fan.
- **Estimated, measure the real Slash:** every chassis, suspension and drive part. No maker CAD exists.
- From our BFMC 2026 CAD: power board 80 x 57 x 30, three 2.2 mm holes. The plugs are not in that model, so check them on the real board.
- **Guessed:** voltage sensor 28 x 14, screw holes in the FSESC case.
- Every part has a VERIFY line in its custom properties.

## Good to know

- `GROUND_CLEARANCE` is a note only. The car is drawn at 22 mm. Traxxas quotes 47 mm, and the suspension points would have to move with it.
- The box is 126 x 126 mm outside. The rule says 120, ask the organisers. The rear camera looks through an opening in the rear wall, also ask.
- The rear camera sits inside the box with its glass flush with the visor. Its bracket has dowels, but the box wall is thin, so check the calibration after a crash.
- The body is a full-width car shell. The aero study (`cad/10_rr27-aero-body`) uses a narrower open-wheel cowl. They are two different designs and the team has to choose one.
- The D435i plug needs a right-angle USB-C connector: 20 mm of room beside the camera.
- Carbon parts use a material from the SolidWorks library that is a bit denser than real plate, so they weigh slightly less in reality.
- The IMU mounts M-10 and M-11 in `cad/12_PRINT_NOW_17_Dec_2026` are not used in this car. It uses M-36.
- Four parts have a rev b shape in SolidWorks. The part files keep their old names; the print files are M-12b, M-35b, M-38b, and M-26e for `RR27-M-26d_d435i_clamp`. (`RR27-M-26e_mast_clamp_block` is a different part, aluminium.)
- Not checked: camera mast vibration, strength, magnet force, battery swap time.
