# RR27 aero body shell, rev A (16 Dec 2026)

The aerodynamic shape definition for the ICRA 2027 car's body (Slash 4x4 Ultimate base, camera-only). It feeds the editable SolidWorks car; it is not the SolidWorks model itself.

Start with `RR27_aero_spec_sheet.pdf` (one page), then `RR27_aero_study.md` (full study: speeds, drag/lift/cooling numbers, trade-offs, checks), then `VERIFY_aero.md`.

| File | What |
|---|---|
| `RR27_aero_body_ALL.step` | All body parts in the car frame (origin ground / mid-wheelbase, x fwd, y left, z up, mm) |
| `RR27_AERO_01_main_body_OML.step` | Nose + high-nose cowl + cover + side pods + Jetson scoop, outer mould line (solid; shell 0.5 mm inward, bottom open) |
| `RR27_AERO_02_camera_pod_OML.step` | Camera pod with the two D435i windows |
| `RR27_AERO_03_pylon_NACA0025.step` | Pod pylon |
| `RR27_AERO_04_signature_box_OML_reference.step` | 126 x 126 box envelope the body is built around (reference) |
| `RR27_AERO_90_camera_keepout_REFERENCE.step` | Camera depth-view keep-out volume: nothing may enter it |
| `sections_sldcrv/*.sldcrv` | Every loft section as a SolidWorks "Curve Through XYZ Points" file |
| `RR27_aero_sections_3D.dxf` / `_2D_sheet.dxf` / `RR27_aero_stations.csv` | Same sections as 3D DXF, flat sheet and table |
| `aero_numbers.json`, `checks.json` | All computed numbers and clearance checks |
| `renders/` | 2D side/plan/front views with keep-out and tyre envelopes, 3D views over the cad/08 chassis |
| `source/` | Generators: edit the station tables in `aero_body.py`, then run `aero_body.py out`, `check.py out asm.pkl` (asm.pkl from `load_asm.py` on the cad/08 STEP), `aero_calc.py`, `export_sections.py`, `render.py`, `spec_sheet.py` + `pdf.js`, `mk_report.py` |
