# RR27-TB mounts for the Bosch test car, native SolidWorks 2027

Open `RR27-TB_Bosch_testbed.SLDASM` for the whole car, or `SA_TB_mounts.SLDASM` for the mounts, cameras, electronics and screws only (faster).

| What | Where |
|---|---|
| Mounts, Bosch plates and screws as SolidWorks parts | `parts/` |
| Jetson, Nucleo, D435i, BNO085, URM37, power board | `bought/` |
| The rest of the Bosch car as one reference mesh | `reference/` |
| All shared sizes in one text file | `RR27-TB_dimensions.txt` |
| STLs to print, turned the right way, with settings | `PRINT_NOW/` |
| Drill drawing for the 2 new holes (print at 1:1) and one sheet per part | `drawings/` |
| Pictures | `renders/` |
| How to put it together: exploded view, parts table, one page per step | `drawings/RR27-TB_ASSEMBLY_GUIDE.pdf`, `HOW_TO_ASSEMBLE.md` |
| Check results, faults fixed, screw list, what to measure first | `CHECKS.md` |
| Everything in one zip | `RR27-TB_Bosch_testbed_PackAndGo.zip` |

See it come apart: ConfigurationManager, Default, double-click **Exploded View1**; right-click, Animate collapse shows the build order. `SA_TB_mounts` also has one display state per build step.

Change a size: edit `RR27-TB_dimensions.txt`, then open and rebuild. Keep the folders together, the assembly looks for its parts there. If you move things, use the zip.

Camera height: `CAM_F_Z` and `CAM_R_Z` in the dimension file. Camera tilt: pick another configuration (0, 5, 10, 15, 20 degrees) of `RR27-TB-14_pitch_wedge` in the assembly.

Frame: mm, origin on the ground at mid-wheelbase. In SolidWorks X is the car's left, Y is up, Z is forward.
