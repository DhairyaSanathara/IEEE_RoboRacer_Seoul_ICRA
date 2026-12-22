# RR27 chassis: acrylic laser-cut pack v1 (12 Dec 2026)

Every flat plate of the RR27 chassis, from the same design as the Fusion car, as DXF for a laser cutter.
Units: mm, 1:1. Each file has 3 layers:

| Layer | Colour | Laser operation |
|---|---|---|
| CUT | red | cut through (outline, all holes and slots) |
| ENGRAVE_LINE | green | line engrave / score: the outline of what mounts there, plus a ring around holes that need a countersink |
| ENGRAVE_FILL | blue | fill engrave: the part name and the names of what mounts there |

Run the engraves first, then CUT, so the part doesn't move.

## Which file to send
- **Easiest: one thickness.** `sheets/RR27_acrylic_ALL-IN-3mm_sheet1.dxf` + `sheet2.dxf` = everything in 3 mm acrylic on two 600 x 400 sheets. The camera mast CP09 is in there twice: glue the two together to get the 6 mm mast.
- **Design thicknesses:** `sheets/RR27_acrylic_<t>mm_sheetN.dxf` (2, 3, 4, 6 mm).
- **Single parts:** `parts/<part>_<t>mm.dxf`, if the shop nests the parts itself.
- `RR27_acrylic_laser_preview.pdf`: preview of every sheet.

## Parts in the pack
CP01 bottom plate, CP02 top deck, CP08 electronics deck (Jetson carrier, Nucleo, camera HAT, mast feet marked), CP09 camera mast (cameras L/R marked), CP06 battery strap, CP11a-f signature box floor, top and 4 walls, CP12 IMU base, CP15 bumper plate.
Engraved footprints: Jetson Orin Nano carrier (real Waveshare holes 92 x 58), STM32 Nucleo (3 real holes), camera HAT, VESC 6, IMU, encoder, motor mount, servo blocks, battery stops, mast feet, power board, e-stop receiver, foam bumper.

## Notes for acrylic
- Kerf is not compensated. Holes come out about 0.1-0.2 mm bigger, which is fine for M2/M2.5/M3 screws.
- A laser can't countersink. Holes with a green ring need a countersink by hand with a countersink bit, or use button-head screws on the mock-up.
- CP12 holes (2.5 mm) are for an M3 hand tap.
- Acrylic is brittle. It's fine for a mock-up to place parts, but not for driving hard. For a stiffer bottom plate, cut CP01 in 5 mm: the holes stay the same.
- Not laser parts: CP03 motor mount, CP05 servo blocks, CP07 battery stops, CP10 mast feet, CP13 IMU cradle, CP14 encoder bracket (3D print them for the mock-up), and the CP11g corner posts (8 x 8 aluminium bar or printed).
- laser_dxf.py regenerates the pack from the design source (finalcar_revD/source).
