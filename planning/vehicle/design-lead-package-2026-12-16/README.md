# RR27 race car: design-lead package (16 Dec 2026)

The engineering package around the ICRA 2027 car (Traxxas Slash 4x4 Ultimate running gear on our rev D plates, camera-only, Jetson Nano B01 + STM32). The CAD threads take their dimensions from sheet 1 of the workbook.

| File | What |
|---|---|
| `RR27_Design_Lead_Package_2026-12-16.xlsx` | Live workbook, 9 sheets: README, 1 Master dims (73, formulas), 2 Interfaces (27), 3 Mass + CG (46 lines, type measured masses, totals/CG/rollover update), 4 Packaging (service, thermal, mass-reduction options), 5 Wiring + power (25 wires, fuses, kill chain, grounding, 5 V budget), 6 Rules (33 lines), 7 VERIFY (98 checks in 8 stations), 8 Conflicts (18) |
| `RR27_Design_Lead_Dossier_2026-12-16.pdf` | 19-page printable dossier of the same, with layout, mass, sensitivity and power/kill block diagrams |
| `source/` | Generators. `massdump.json` = per-part mass and centre of mass from re-running the 16 Dec assembly (`cad/08`) with cadquery; `holes.json` = every hole of the rev D plates |

## Headline numbers (estimates until the VERIFY list is done)
- Mass 4,722 g nominal incl. a 150 g body-shell allowance (limit 5,000), range 4,126-5,548 g: **weight at risk**.
- CG x -7, y -1, z 92 mm; 48 % front; rollover 1.24 g with a 253 mm contact track (1.04 g if the chassis sits at Traxxas's 47 mm clearance).
- Envelope 598 x 298 x 311 mm (margins 27 / 28 / 89).
- Signature box 120.0 x 120.0: zero margin, make it 126. VESC sealed in the box: vent it or move it. No free Jetson USB port. 5 V budget at the 4 A barrel limit.

## Rebuild
`python mk_xlsx.py out/X.xlsx` (then recalc), `python figs.py out/fig`, `python mk_pdf.py out` (needs node + playwright). `massdump.json` came from `run_dump.py` = the 16 Dec `rr27_newcar_asm.py` stopped after the placement step.
