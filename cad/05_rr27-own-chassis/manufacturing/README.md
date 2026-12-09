# RR27 own chassis: manufacturing package (rev A, 9 Dec 2026)

A plate chassis we manufacture, built around bought Traxxas Slash 4x4 VXL parts.
**We make:** CP01 bottom plate (carbon 3 mm), CP02 top deck (carbon, replaces the 6823 tie bars), CP03 motor mount (6061 milled, slotted for gear mesh, bearing seat), CP05 servo blocks x2 (6061), CP06 battery strap (carbon 2 mm), CP07 battery end stops x2 (printed PETG).
**We buy:** everything else from Traxxas (arms, hubs, diffs, shocks, steering, driveline, wheels) plus standoffs/screws (see the parts list).

Checked in the build container: every part is one solid; no clashes with the Slash parts (only the intended servo screws in the tapped holes); every hole keeps at least 2 mm of material to an edge; car envelope 540 x 298 x 186 mm (inside the ICRA 2027 size band).

## Folder
| Path | What |
|---|---|
| `fusion/RR27_Chassis/` | Fusion script (copy this folder to the new PC) |
| `step/` | STEP per part + assembly (master geometry for the manufacturer) |
| `dxf/` | DXF cut files for the carbon plates CP01, CP02, CP06 (layer CSK_NOTE = countersink size, do not cut) |
| `RR27_chassis_drawings.pdf` | Cover + one drawing per part: views, overall size, hole table, material, tolerances |
| `RR27_chassis_parts_list.xlsx` | Parts we make (with quote columns), bought hardware, Slash parts kept |
| `renders/` | Pictures of the chassis with and without the Slash parts |
| `source/` | Python that generates all of the above (design is in `rr27_chassis_design.py`) |

## Run on the high-end PC (Fusion)
1. Copy `fusion/RR27_Chassis` anywhere on the PC (keep `rr27_data.json` next to the `.py`).
2. Fusion > **Utilities > Scripts and Add-Ins** (Shift+S) > Scripts tab > **+** > pick the `RR27_Chassis` folder.
3. Select **RR27_Chassis** > **Run**. It makes a new design, builds our parts and the Slash reference parts,
   exports STEP + DXF to `Documents/../RR27_manufacturing_export` (your home folder), and saves the design as
   `roboraccer / RR27 own chassis - manufacturing`. A box shows the result and any errors (log in the export folder).
4. Settings at the top of the script: `BUILD_REFERENCE = False` builds only our 8 parts (fast), `PROJECT`, `DOCNAME`, `EXPORT_DIR`.

## Regenerate after a change (any PC with Python 3.10+)
```
pip install cadquery ezdxf matplotlib openpyxl
cd source
python build_check.py ../out     # STEP + clash check
python dfm_check.py               # hole-edge webs
python make_docs.py ../out        # DXF + PDF drawings
python make_xlsx.py ../out        # parts list
python make_data.py               # refresh fusion/RR27_Chassis/rr27_data.json
```

## Before sending to a manufacturer (VERIFY = measure on a real Slash)
Hole positions that meet Slash parts are estimated from Traxxas exploded views, so **rev A must not be cut yet**.
1. Skid/bulkhead screw holes (SKID in the design) and plate height PZ = 26.
2. Deck height DZ = 86 and the tie-bar hole pattern on both diff housings.
3. Motor shaft height 48 and spur position (motor mount CP03, bearing seat).
4. Servo tab spacing and height (CP05).
5. Battery size (default 139 x 47 x 26, 3S 5000).
6. Deck standoff length (57 mm is not stock: 55 mm + washer, or turned).
7. CP04 (slipper-shaft rear bearing support) is deliberately missing: design it after the transmission is measured.
Change the numbers in `source/rr27_chassis_design.py`, regenerate, check, then mark the revision B.
