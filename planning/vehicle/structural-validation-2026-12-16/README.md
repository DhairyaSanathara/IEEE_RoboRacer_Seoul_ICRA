# RR27 strength and load validation (16 Dec 2026)

Structural validation plan for the ICRA 2027 car (Traxxas Slash Ultimate running gear, our decks, 3D-printed modular mounts). Numbers come from the design-lead package of 16 Dec, which is the authority. Part geometry is the plan for the RR27-M SolidWorks mounts; every part gets re-checked when its SLDPRT exists.

| File | What it is |
|---|---|
| `RR27_Structural_Validation_2026-12-16.pdf` | 14-page report: load cases with derivations, materials and the layer problem, pass/fail for 31 parts and variants, SolidWorks Simulation how-to and traps, mount standard RR27-MS1, print settings, test plan, VERIFY list |
| `RR27_Structural_Validation_2026-12-16.xlsx` | Same content as a workbook. Inputs (yellow) feed live Load-case formulas. Sheet 6 "Quick check" is a live calculator for any new mount |
| `source/calc.py` | Load cases and part checks (python 3, no extra packages). Edit INPUTS or PARTS and run it |
| `source/content.py`, `source/mk_pack.py` | Report text and the generator. Run `python mk_pack.py OUTDIR` (the PDF step needs node + playwright) |

## Headline
- 21 pass, 1 marginal, 9 fail as planned; each failure has a fix.
- Camera pod: PETG gives about 129 Hz (150 needed). Use a 20x20 aluminium spine with printed clamps (431 Hz).
- FSESC tray: too hot for PETG (case 60-85 C). Use a 2 mm 6061 plate with 4 M3, and vent the box.
- Bumper carrier: a flat 3 mm plate fails. Use a ribbed C-beam with 4 screws.
- Box shelf: snap clips fail upside down. Use screws.
- Battery end stops: print them on their side, not standing up.
- Keep metal: motor mount CP03, mast foot CP10, box corner posts CP11g.
- Clamping: 0.4 N.m maximum into inserts, with 9 mm washers on plastic.
- Design loads: foam crash 50 g, hard crash 100 g on parts, 0.43 m landing 16 g, bottom-out 45 g, rollover 60 g upside down, cornering and braking 1.2-1.3 g, first mode at least 150 Hz for camera and IMU mounts.

## Aluminium vs carbon fibre (added 16 Dec 2026)
`aluminium-vs-carbon-fibre/`: a 6-page PDF and an xlsx comparing the two materials part by part on the same load cases, with mass and CG per build, material tests M1-M6 and the software to install. The engine is `source/matcmp.py` (it imports `../source/calc.py`).
Verdict:
- 7075-T6 3 mm bottom plate (tough, tappable, lowers the CG).
- CF for CP02, CP08, the box plates and the strap.
- 20x20 CF square-tube camera spine.
- 6061 for the motor mount, the VESC tray and all blocks.
The recommended build is +15 g on the CAD, with the CG 4.7 mm lower and rollover 1.24 g -> 1.30 g. All-aluminium would be 96 g over 5 kg.
