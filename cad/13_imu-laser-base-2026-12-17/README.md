# RR27 IMU base: laser-cut acrylic (17 Dec 2026)

A rigid acrylic base that bolts onto the car's 19 mm aluminium bracket (its 4 existing holes) and holds the BNO085 IMU flat and square. No foam and no standoffs, so the IMU moves with the car body (team decision 13 Dec: rigid IMU).

**Cut file:** `RR27_IMU_base_ALL_3mm_acrylic.dxf`: one 3 mm cast-acrylic sheet, 195 x 63 mm, units mm. Layer CUT (red) and ENGRAVE (blue). `..._CUT_ONLY.dxf` has no engraving. `per-part/` has each plate alone.

| Part | Qty | What it does |
|---|---|---|
| C1 test coupon | 1 | Cut first. Checks the bracket hole pattern before cutting the rest. |
| P1 base | 1 | Sits on the bracket; 4 bracket holes |
| P2a nut frame | 1 | Hex pockets hold 4 captive M3 nuts |
| P2b frame | 1 | Closes the nut pockets; the window gives room for the screw heads and IMU nuts |
| P3 IMU deck | 1 | IMU bolts here; removable; 2 snug holes relocate it the same way every time |

P1 + P2a + P2b are glued into one 9 mm block. All plates 31 x 53 mm, total 12 mm tall.

**Hardware:** 4x M3x10 button head + 4x M3 nylock (block to bracket), 4x M3x10 SHCS + 4x M3 nut (deck), 4x M2.5x6 + 4x M2.5 nut (IMU), acrylic solvent cement. No threadlocker on acrylic.

**VERIFY (measured from photos, about ±0.5 mm):** bracket 19.0 wide; top holes 13.0 apart, bottom holes 14.6 apart, rows 23.0 apart; IMU = Adafruit 4754. The plates stick out ~6 mm past each side of the bracket.

Other files: `RR27_IMU_base_drawing.pdf` (page 1 dimensions and hole coordinates, page 2 assembly section and steps, page 3 a 1:1 paper template), `RR27_IMU_base_stack_on_bracket.step` (3D, for SolidWorks), previews, `source/` (Python: `imu_base.py` makes the DXFs; change the numbers at the top and re-run).
