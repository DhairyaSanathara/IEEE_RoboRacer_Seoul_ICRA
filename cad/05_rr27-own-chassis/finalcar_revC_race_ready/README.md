# RR27 final car, rev C (12 Dec 2026): race-ready, everything mounted

Rev C = rev B with every part actually mounted: real standoffs, screws, nuts, board screws, camera ribbons and the main wiring (battery lead, power board -> VESC, power board -> Jetson, 3 motor phase wires, STM32 signal harness). The race car is camera-only, as the lead planned. The LiDAR and rear cameras are a hidden optional set in Fusion: switch on the group "OPTIONAL (hidden) - LiDAR + rear cameras" in the browser to see them.

Changes from rev B:
- CP08 now sits on 4 standoffs. Three of them thread straight into the CP01-CP02 plate standoffs at (100,±20) and (-20,-20), because the front diff housing leaves no room for nuts under CP02. The fourth is at (-28,21) with a nylock.
- Mast base raised 1 mm to clear the deck screw heads.
- Nucleo moved 8 mm forward, clear of the deck post.

Checks (rev C): no clashes (only the intended servo screws), L 598 x W 298 x H 310 mm, about 3.88 kg as raced.

## What is on the car
| Area | What | Where |
|---|---|---|
| Front stereo | 2 x OV9281 1 MP global-shutter cameras (Arducam, hardware-synced). 120 mm baseline, optical centres 211 mm above the ground, facing straight ahead | On **CP09**, a one-piece 7075 T-mast, so the baseline cannot drift. Held by 2 foot blocks **CP10** on the deck |
| Camera sync | Arducam CamArray **quad** HAT: one CSI cable to the Jetson. The rear pair plugs in later | On the deck, in front of the mast |
| Compute | Jetson Orin Nano 8GB on the Waveshare carrier (103 x 90.5). The fan blows upward, ports face left | Electronics deck **CP08** (carbon, 10 mm above CP02), left |
| Low-level | STM32 Nucleo-64 F401RE (the team already has it). Handles servo, VESC, IMU (SPI), encoder and e-stop | CP08, right |
| IMU | BMI088 in a 7075 cradle **CP13** on 4 silicone isolators (about 100 Hz), on base **CP12**. The base is dowel-pinned to CP01, low and away from the motor, Jetson and VESC | 36 mm from the computed CG in plan view. The lever arm comes from the CAD, so the STM32 can compensate for it |
| Encoders | Motor ERPM from the VESC, plus a drivetrain encoder: a 32-pole magnet ring on the centre driveshaft and a quadrature hall board on bracket **CP14** | Bottom plate |
| Drive | VESC 6 MkVI (F1TENTH standard), held by zip ties through CP01 slots | Bottom plate, right |
| Power + e-stop | Power board (5 V for the Jetson, 12 V kept for the LiDAR) and an e-stop receiver, both inside the signature box. The box walls are plastic, so radio passes through. Power push-button on the box's rear face | Inside CP11 |
| Signature box | 120 x 120 mm outside. Walls run from 91 to 306 mm above the ground, so the box covers every height from 100 to 300 mm. Walls are matte white PVC foam, which gives a strong LiDAR return, on 4 aluminium corner posts with carbon floor and top | Rear, bolted to CP02 |
| LiDAR (reserved) | Unitree L2 space on the box top, 4 x M3 and a cable hole. Top of the car with the LiDAR is 373 mm | Not fitted, shown see-through |
| Rear cameras (reserved) | Rear bar plus 2 cameras on the box top/rear | Not fitted, shown see-through |
| Bumper | Soft EVA foam, 55 mm deep (the rule asks for at least 50 mm), on carbon plate **CP15** | Front |

## Checks (in the container, CadQuery)
- No clashes. The only overlaps are the intended servo screws in the tapped CP05 holes.
- Envelope as fitted is **L 598 x W 298 x H 308 mm**; with the reserved LiDAR, H is 373 mm. Rules: L 511-625, W 266-326, H at most 400.
- Mass estimate: **3.86 kg** as fitted, 4.18 kg with the reserved LiDAR and rear cameras. The limit is 5 kg. The parts we make weigh 1.13 kg. The CG is at about x -1, y 2, z 82 mm.
- Every hole keeps at least 2 mm of material to the next hole or edge.
- Clearance for wheel steering and bump was checked by hand. The front of the deck is narrowed to ±70 mm, and the cameras look over the wheels.

## Files
- `fusion/RR27_FullCar/`: Fusion script plus data. It builds our parts, the Slash reference parts and the electronics, exports a STEP for each part and a DXF for each flat part, then saves to `roboraccer / RR27 full car rev B - camera-only`.
- `step/`: STEP for each part we make, plus `RR27_full_car_revB_assembly.step`, which holds our parts and the electronics.
- `dxf/`: cut files for the carbon plates CP01, CP02, CP06, CP08, CP11a and CP11b.
- `RR27_fullcar_revB_drawings.pdf`: one page per part, with hole tables.
- `RR27_fullcar_revB_parts_list.xlsx`: parts we make, bought hardware, electronics and the Slash parts we keep.
- `renders/`, `source/`: pictures, and the Python that regenerates all of this. Run `full_check.py`, `make_docs_full.py`, `make_xlsx_full.py` and `make_data_full.py`.

## Still to confirm (VERIFY)
- Board hole patterns: Waveshare carrier, Nucleo, OV9281 board (34 x 34 assumed), CamArray HAT and Unitree L2.
- The front bumper mount holes, and every Slash interface hole (unchanged from rev A).
- That the CamArray quad HAT works with the Orin Nano carrier. Otherwise, use 2 CSI ports with an XVS/FSIN sync wire.
- With the organisers: whether the LiDAR may sit on top of the signature box, and whether white PVC foam counts as "LiDAR-visible".
- Camera tilt is 0°. If the lead wants a down-tilt, it can be added with shims under the foot blocks.
