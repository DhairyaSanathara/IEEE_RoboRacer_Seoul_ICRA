# BFMC 2026 car (team Odysiix): drawing datasheet, 21 Dec 2026

The team's previous car, drawn from its own Fusion CAD (Final+Assembly.stl, 2.4 M triangles). All sizes are read from the CAD.

| File | What |
|---|---|
| `BFMC_car_drawing_datasheet_2026-12-21.pdf` | 20 A3 sheets: cover + key data, GA 4 views at 1:2 dimensioned, iso + exploded, 4 sections, call-outs + height stack, parts list (48 part types), 12 part sheets (3 views + iso + sizes each), team Fusion designs, notes |
| `BFMC_car_sections_A-D.dxf` | Section outlines A-A (centre line), B-B (front axle), C-C (mid), D-D (rear axle), 1:1 mm |
| `views_png/` | Car views at 8 px/mm and an iso picture of every part |
| `parts_list.csv`, `key_dimensions.json` | Tables as data |
| `fusion_sketch_export/export_all_sketches.py` | Run in Fusion on "Final Assembly": writes every sketch as DXF + a CSV of all sketch dimensions |
| `source/` | Scripts that made this (VTK hidden-line render, trimesh sections) |

Frame: origin on the ground at mid-wheelbase on the centre line, +x forward, +y left, +z up, mm (same as RR27-TB kit).
Key numbers: L 348.7, W 193.6, H 149.5, WB 231.4, track 150.3 F / 150.9 R, tyre 63.8 x 34.4, ground clearance 23.7, Jetson board 117.0 above ground.

The original 2D sketches are only readable inside Fusion; run the export script to get them.
