# RR27 SolidWorks: where the work stands (17 Dec 2026)

The current car is `RR27_newcar.SLDASM` in this folder. Older versions are in `old/` on the laptop (the last one before this car: `old/2026-12-17_before_new_car`). `RR27_test_copy` holds only leftovers of trial versions now.

Done: car assembled with all mounts, 833 mates and none broken, 15 overlaps of 0.6 mm3 or less, both camera views clear, renders, STL and 3MF (`print/`), `MOUNTS.md`, Pack and Go zip.

Waiting for
1. Caliper sizes of the receiver, the UBEC and the kill relay. Then correct their models and the trays M-39, M-40, M-41 in `scripts/Parts_D.cs`.
2. A ruler check of the real power board against M-12: three holes and the plugs.
3. The weight of the real Slash chassis. The model weighs 5313 g and the limit is 5000 g.
4. Answers of the organisers: box 126 x 126 mm (rule 120), camera opening in the rear wall of the box.
5. The choice between this full-width body and the narrower cowl of the aero study.

Not done
- Baffle between the FSESC and the rear camera (idea of the aero study).
- Strength tests of the printed mounts, camera mast vibration, wiring, diff gears, sway bars.
- A STEP file of the whole car in one piece: SolidWorks did not finish it in 26 minutes. Use one STEP per sub-assembly (`scripts/StepSA.cs`).

To rebuild: `scripts/run.sh --boot` starts a separate SolidWorks, then BuildC17.exe for parts, `Asm.exe skel 1 2 4 3 top`, `Check.exe env clash`. After `Out.exe print`, rename `print` to `print_raw` and run `printpack.py ..`.
