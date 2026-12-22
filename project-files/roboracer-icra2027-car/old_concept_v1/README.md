# RoboRacer ICRA 2027 car (team Odysiix)

This is the team's **BFMC 2026 car** adapted to IEEE RoboRacer for the **ICRA 2027 3D off-road race in Seoul (24 to 28 May 2027)**.

## Files

| File | What it is |
|---|---|
| `RoboRacer_ICRA2027_GA_drawing.dxf` | 2D general-arrangement drawing: side, top and front views, dimensions, rule envelopes, change list, rule check and title block. It opens in AutoCAD, Fusion 360, DraftSight and LibreCAD. Use **Save As > DWG** to get the .dwg. |
| `RoboRacer_ICRA2027_3D_model.dxf` | The same car as 3D meshes in DXF. Each part is on its own layer and has its color. |
| `ASSEMBLY_roboracer_icra2027.step` | Full colored 3D assembly with 81 parts. It opens in Fusion, SolidWorks, Onshape and FreeCAD. |
| `step/`, `stl/` | One STEP per part type (43 types), and STL files for the parts the team makes (bumpers, mounts, decks, cover, hoop, signature box). |
| `parts_list.csv` | Every part, its size, its position, and a note on whether it was kept, changed or is new, and why. |
| `renders/` | 3D views of the car and a preview of the drawing. |
| `source/` | `build_roboracer.py` is the parametric model (`pip install cadquery`). `make_drawing.py` makes both DXFs. `render.py` makes the renders. |

**Why DXF and not DWG:** DWG is a closed Autodesk format. This cloud workspace has no DWG writer, and building the open-source one from source was blocked here. DXF is the open twin of DWG and keeps every layer, dimension and line. To get the DWG, open the DXF in AutoCAD or Fusion and Save As DWG. That takes 10 seconds. Claude can also do the conversion on Sd's laptop.

## Real BFMC car (measured from `Final+Assembly.stl`)

Wheelbase 231 mm, track 150.5 mm (centre to centre), tyres 64 x 35 mm. The car is 349 long, 194 wide and 149 mm high. It is 4WD with a centre shaft, has a two-level electronics stack with a 100 x 80 compute board at about 125 mm, a front camera, and a hard curved front bumper.

## What changed versus the BFMC car, and why

| # | Change | Why |
|---|---|---|
| 1 | **Chassis: 1/10 4WD off-road.** Wheelbase 325, track 255, tyres 110 x 45 (Traxxas Slash 4x4 class). | The BFMC car is far below RoboRacer size bands: it is 349 long against a minimum of 454 to 511, and 194 wide against a minimum of 238 to 266. 325/255/110 matches the organisers' own 1/10 off-road sim car. |
| 2 | **Ground clearance** of 34 mm plus a 4 mm skid plate, and long-travel oil shocks. | The track is non-planar off-road: ramps up to 0.43 m, kerbs and turf in the organisers' IV 2026 track. The BFMC car is low and built for on-road driving. |
| 3 | **Soft 60 mm foam front bumper** plus a rear foam bumper at the same height. | RoboRacer rules require a soft front bumper at least 5 cm thick that cannot fall off. The ICRA 2025 rules also require a rear bumper. BFMC used a hard printed bumper. |
| 4 | **3D LiDAR on top of an aluminium roll hoop, and a stereo camera** pitched 12° down. | ICRA 2027 names "3D visual SLAM sensing" and many-on-many racing. The hoop protects the electronics if the car rolls over on a ramp. It is the team's wooden-frame idea, made stronger. |
| 5 | **VESC with IMU** replaces the BFMC motor driver. Added an IMU near the centre of gravity and a 4S hard-case LiPo low in the tub. | VESC is the RoboRacer standard and gives ERPM odometry. 4S is the drive-battery maximum. The battery sits low for stability on ramps. |
| 6 | **Wireless e-stop receiver, a red on-board e-stop and a status LED bar.** | Rules require a remote kill switch that is demonstrated at inspection. |
| 7 | **LiDAR signature box** 120 x 120 x 200 at the rear (100 to 300 mm above ground), and an **80 x 120 transmitter spot** kept clear on the front half. | These are rules for the classic 2D race. They are kept until the 2027 rules say otherwise. |
| 8 | **Vented splash cover** over the electronics. The BFMC compute board is reused. | It keeps turf fibres and dust out of the electronics. |

## Rule check

The ICRA 2027 page (checked 30 Nov 2026, page last changed 19 Nov 2026) still has no vehicle rules. The competition website says "Coming Soon". The check below uses the **ICRA 2025 rules** and the **VTC 2026 draft**. Do it again when the COMP 4 rules come out.

| Item | Car | Limit | Status |
|---|---|---|---|
| Length | 592 | 511 to 625 (VTC 2026), 454 to 654 (ICRA 2025) | OK |
| Width | 300 | 266 to 326 (VTC), 238 to 341 (ICRA 2025) | OK |
| Height | 373 | 400 max (VTC) | OK |
| Mass | about 3.6 to 4.2 kg (estimate) | 5 kg max (VTC) | Weigh it |
| Front bumper | soft, 60 mm | soft, at least 50 mm | OK |
| Drive battery | 4S | 4S max | OK |
| Kill switch | wireless plus on-board | required | OK |
| LiDAR signature, transmitter spot | fitted | 2D-race rules | OK, may not apply to the 3D race |

**Rules I could not confirm:**
- **Platform.** ICRA 2027 says the race uses the "RoboRacer-Max reference platform". In the organisers' sim, that is a **1/5-scale** car (wheelbase 480, track 440, wheel radius 100) with an Ouster 3D LiDAR, a RealSense D455 and Fixposition GNSS. If organisers make that car mandatory, this 1/10 design is only a test car. In mid-2026 the organisers raced the 1/10 off-road car indoors because 1/5 was "too big and too fast indoors", so 1/10 is the likely indoor choice. It is still not confirmed.
- **3D LiDAR.** The old rules limit LiDAR to 40 Hz scan and an angular-resolution figure written for 2D LiDARs. It is not known whether that limit applies to 3D LiDARs.
- **GNSS.** The old rules ban GNSS and indoor GPS. The RoboRacer-Max sim car carries GNSS. Status unknown.
- **Cost cap.** About $5,000 was announced "from 2027". The cap is unconfirmed, and so is how it will be counted.

## Assumed parts to check with datasheets (VERIFY in the source)

- Livox Mid-360 class LiDAR (65 x 65).
- ZED X Mini class stereo camera (95 x 33 x 37).
- VESC 6 (70 x 42 x 16).
- 4S hard-case LiPo (155 x 47 x 40).
- Chassis numbers for the exact kit you buy.
