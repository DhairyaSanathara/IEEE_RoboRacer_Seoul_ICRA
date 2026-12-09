# Odysiix car adapted for RoboRacer ICRA 2027 (rev B, real geometry)

This is the team's own BFMC 2026 car (`Final+Assembly.stl`), **kept exactly as it is**, with only the parts that RoboRacer needs added on top.

- **The original parts are kept as they are.** All 2.4 million triangles of the BFMC STL are in the full assembly, unchanged and in their original positions. That includes the STM32 Nucleo, the Jetson and its heatsink, the PCBs, the camera, the motor, the tyres, the rims, the chassis tub, the printed parts and the screws.
- **New parts are modelled to their real sizes.**
  - The ZED X Mini is the organisers' own model of the camera, taken from `autoware_off-road_sim` (Apache-2.0).
  - The e-stop is a standard 22 mm mushroom-head switch.
  - The screws are modelled to ISO 10642 and ISO 7380.
- A collision check found **0 clashes** between the new parts and the BFMC parts (`collision_check.json`).
- The overall size is 435 x 194 x 202 mm, with the foam bumpers fitted.

The old simplified concept (rev A) is in `old_concept_v1/`. Do not use it.

## Files

| File | What it is |
|---|---|
| `RoboRacer_ICRA2027_FULL_ASSEMBLY_FUSION_frame.stl` | The whole car: your BFMC mesh plus all additions, in the coordinates of your Fusion model (121 MB) |
| `RR_additions_FUSION_frame.step` | Only the new solid parts, already placed in your Fusion coordinates. In Fusion, use **Insert > Insert Mesh / Upload** into your `Final Assembly` design and it lands in place |
| `N01_ZED_X_Mini_FUSION_frame.stl` | The ZED X Mini camera (a mesh, because the organisers' model is a mesh), placed in Fusion coordinates |
| `RR_additions_car_frame.step` | The same new parts in the car frame (origin on the ground at mid-wheelbase, X forward, Z up) |
| `new_parts_step/`, `new_parts_stl/` | One file per new part, for printing or cutting |
| `drawing/RoboRacer_ICRA2027_GA_drawing_revB.dxf` | General arrangement drawing made from the real meshes, with hidden lines removed. It has side, top, front and iso views, dimensions, part balloons and rule notes. Layers: `BFMC_ORIGINAL` (white) and `ROBORACER_NEW` (red) |
| `drawing/..._preview.png` | A picture of that drawing |
| `renders/` | Shaded renders: iso front-left, iso rear-right, side, front and top |
| `additions.json` | Every new part with its bounding box |
| `source/` | The scripts that rebuild everything (see the end of this file) |

**About DWG.** No DWG writer can run here. Open the DXF in AutoCAD, DraftSight or Fusion and do **Save As DWG**. It is the same drawing.

## What changed and why

| # | New part | Why (rule) |
|---|---|---|
| N01 | ZED X Mini stereo camera, 8° nose-down | The organisers' 1/10 off-road car uses this sensor, and 3D off-road needs depth and visual SLAM |
| N02 | PETG bracket, 4x M3 into the top of the existing BFMC camera holder | Mounts N01 without changing any BFMC part |
| N03 | 50 mm EVA foam front bumper, shaped to the BFMC sponge holder, 2 cable ties | Soft front bumper of at least 5 cm (rule from earlier RoboRacer races) |
| N04 | PETG rear bumper mount, 2x ISO 10642 M3x10 into the rear of the tub (drill 3.2 mm) | Carries N05 |
| N05 | 32 mm EVA rear foam | The rear bumper must be at least as high as the front one |
| N06 | PETG e-stop plate, slid over the 2 rear body posts | Easy-to-reach mounting for the e-stop |
| N07 | 22 mm latching mushroom e-stop, wired into the motor power line | Rule: a physical emergency stop |
| N08 | Wireless e-stop receiver with antenna | Rule: remote kill |
| N09 | Screws and cable ties | Fasteners for the parts above |

## Rule status (VERIFY)

The ICRA 2027 vehicle rules were **not published** as of 30 Nov 2026.

- The organisers' own 1/10 off-road RoboRacer car has a wheelbase of 240 mm, a track of 219 mm and a size of 343 x 270 mm.
- This car has a wheelbase of 231 mm and a track of 150.5 mm. It is the same size class, with a narrower track.
- The old flat-track size bands (454 to 654 mm long, 238 to 341 mm wide) are **not met**. Those bands were written for the Traxxas cars of the 2D races.
- A LiDAR signature box and a transmitter spot (2D-race rules) are not fitted. Add them if the 2027 rules keep them.
- Off-road wheels are optional. The organisers' car uses 102 mm wheels, and this car keeps the BFMC 64 mm tyres.

## Coordinates

The Fusion model is in mm with Y up and the front of the car at +X.

The car frame converts to the Fusion frame like this:

- X = x − 59.7
- Y = z − 17.43
- Z = 260.45 − y

## Rebuilding

Install the tools: `pip install cadquery trimesh scipy vtk ezdxf usd-core matplotlib`. Then run these:

```
python source/build_rr_from_bfmc.py ../Final+Assembly.stl ZED_PARTS.pkl OUT/
python source/render_rr.py OUT/_scene.pkl COMPS.pkl OUT/renders
python source/make_drawing_rr.py OUT/_scene.pkl OUT/drawing.dxf
```

The ZED X Mini mesh and the 3D-race reference car come from the organisers' `autoware_off-road_sim` repository, under the Apache License 2.0.
