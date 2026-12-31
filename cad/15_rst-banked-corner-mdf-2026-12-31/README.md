# 15 · RST banked corner kit, laser-cut MDF (rev A, 31 Dec 2026)

A press-fit, laser-cut 6 mm MDF banked corner for the r-series car (stock Traxxas Slash 4X4 VXL Ultimate, r0).
12 modules make a 180° hairpin; 6 make a 90° corner. No screws, no glue: half-laps, tenons, tabs, jigsaw knobs,
bow-tie keys and 8 mm dowels.

**Build manual:** [MANUAL.md](MANUAL.md) (also as [PDF](MANUAL_banked_corner_kit.pdf); editable Claude Doc:
https://claude.ai/artifact/RBwSy7EUnTwBZuMHmcqiDt).

**Cut it step by step:** [step_by_step/](step_by_step/) has one zip with every DXF numbered in build order
(STEP01 fit test, STEP02 keys, STEP03-08 a drivable 90° corner, STEP09 six C modules, STEP10 lay out the 180°)
and a 19-page guide PDF: what to cut, what comes off each sheet, what to build and check before the next step.
84 cuts in all (36 for the 90° corner). Regenerate with `python source/stepkit.py <build output>`.

![180° hairpin](renders/01_hairpin_180.png)

## Key numbers

| Item | Value |
| --- | --- |
| Full bank | 12.0° (team spec, cap 15°; official RoboRacer sim off-road loop banks up to 8°) |
| Ramps | 45° of arc at each end, half-cosine profile: zero crease anywhere (a straight ramp left a 7° crease) |
| Deck | 0.98 m wide on the slope, inner edge R 1210 mm (on the floor), outer edge R 2190 mm |
| Lane centre | R 1700 mm = 1.77 × r0 full-lock radius 0.96 m |
| Outer edge height | 214 mm deck top at the joints (208 mm underside) |
| Guard wall | 50 mm above the deck |
| Module | 15° of arc; types T1 (0→3°), T2 (3→9°), T3 (9→12°), C (12°). Exit modules = same parts turned over |
| Material | 6 mm MDF, 600 × 400 mm sheets (bed assumed), kerf 0.15 mm compensated |
| Full 180° set | 73 sheets (packed), 246.6 m cut, 22 dowels Ø8×20, 33 keys, 8 printed lead-in ramps, 52 kg |

## Files

| Path | What |
| --- | --- |
| `step_by_step/` | ordered cut kit (zip) + step-by-step guide PDF |
| `dxf_sheets/HAIRPIN_180_ALL/` | 73 nested sheets: one complete 180° hairpin incl. keys (cheapest) |
| `dxf_sheets/T1`, `T2`, `T3`, `C`, `KEYS`, `00_TEST` | per-module sets (4/6/7/8 sheets), keys sheet, fit-test sheet |
| `dxf_parts/<module>/` | every part alone |
| `print_stl/` | lead-in ramp (print 8) |
| `model/` | GLB/STL per module + `corner_180deg_hairpin.glb` |
| `drawings/` | set-out plan (PDF/PNG), bank profile, `setout_table.csv` |
| `renders/` | manual pictures |
| `report.json`, `parts_table.csv` | all check results, every part with size, mass, cut length |
| `source/` | generator (Python): `params.py` holds every number |

DXF: R2000, mm, layers CUT (red), ENGRAVE (blue, single-line part names, can be switched off), SHEET (outline, do not cut).

## Regenerate (other MDF thickness, bed, fits)

```
pip install shapely ezdxf numpy scipy matplotlib trimesh mapbox_earcut manifold3d rtree triangle networkx vtk
cd source
# edit params.py: T (measured MDF), KERF, SLOT_TRIM (from the test sheet), SHEET (bed), DOWEL_HOLE
python build.py ../out                      # DXFs, sheets, 3D, checks -> out/report.json  (~4 min)
xvfb-run -a python render.py ../out/renders # pictures (VTK)
python drawings.py ../out/drawings          # set-out plan + bank profile
```

## Checks (from report.json)

- every part fits 590 × 390 usable bed
- deck development: C panels exact (cones), transition panels ≤ 0.09 % strain, edge error ≤ 0.005 mm
- 3D interference: only the designed half-lap press fits (7–59 mm³); none across the 11 module joints (deck seam mesh slivers ≤ 12 mm³ only)
- deck step/crease at every joint incl. floor→T1: 0.0 mm / 0.0°
- r0 drive-through on 5 lanes (R 1.4–2.0 m): clearance ≥ 18 mm (lowest point 24 mm), grade ≤ 9.4°, wheel warp ≤ 20.7 mm (shock travel 24–30 mm)
- deck cell under a 3 g bump of a 5 kg car on one wheel: 0.27 mm, 1.96 MPa, safety factor 15
- banked corner speed at R 1.7 m, μ 0.786: 4.47 m/s vs 3.62 m/s flat (+23.5 %)

## Track research (31 Dec 2026)

- No new track drawing exists yet in the team org repos or Drive; the old BST1 track is dropped.
- roboracer.ai/3d: ICRA 2027 (Seoul, 24–28 May 2027) is a non-planar off-road race with "climbs, drops and banked
  turns"; competition rules still "to be announced".
- Official sim f1tenth/roboracer_sim, track `offroad_3d`: bank up to 8° varying smoothly, half width 1.55 m.

## Open points

- Place the kit on the new track once a layout exists.
- Confirm laser bed size and measured MDF thickness, then regenerate if they differ.
- Inner deck edge is a 6 mm step to the floor (printed edge ramps possible).
- T1/T1' are very low: part of the deck rests on the floor; free wall end at J0/J12.
