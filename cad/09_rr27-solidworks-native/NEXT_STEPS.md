# RR27 SolidWorks: where the work stopped (16 Dec 2026)

Real folder: RR27_SW_native. Test copy: RR27_test_copy (set RR_ROOT and RR_PARTS to it, see scripts/all5.sh).

Done
- Car without the new mounts assembles in the test copy: all mates solved, 554 x 300.9 x 306.7 mm, 4869 g, 10 small overlaps (largest 8 mm3).
- The real folder has the corrected parts, but NO top assembly right now: RR27_newcar.SLDASM is in old/v1. SA2 has 10 broken mates. SA1 was built before the corrected chassis parts. Rebuild: Asm.exe skel 1 2 3 top (delete or move the old SA files first, only when nobody has them open).
- Mount designs are in scripts/Parts_D.cs, updated to the load results (aluminium camera mast, FSESC plate, rigid IMU, C-beam bumper carrier). Compiled as BuildC9.exe, NOT built yet with these changes.
- First batch of mounts (old design) is in RR27_test_copy/parts. Rebuild M-03, M-04, M-05 (failed feature). Delete M-06a/b/c, M-07a_fsesc_tray, M-07b_fsesc_clamp_bar.

To do
1. Build all parts of Parts_D.cs + CH_tub in the test copy (mounts.list is out of date, take the names from Parts_D.cs).
2. Asm.cs still has the OLD layout: no mounts, old board positions. New positions: Jetson origin 83 75 103, Nucleo 30 -49 106.5, BNO085 board centre x 83 y 0 z 210, FSESC centre x -99.5 z 97, deck pillars at (80,+-66) and (-100,+-66), drive pack x -15.5, fan x 39. Shelf top z 143. Add SA4_mounts.
3. Remove replaced parts: EL_deck, EL_camera_pylon, BX_shelf, EL_imu_mount, EL_hall_bracket, EL_magnet_collar, CH_battery_hold_down, BD_bumper_carrier, BD_body_post_rear, EL_standoff_*.
4. Clash, weight (limit 5000 g, tight), size, camera keep-out check.
5. Renders, STEP, STL/3MF into print/, MOUNTS.md, README, Pack and Go zip.
6. Push to GitHub: ask Sd first.
GROUND_CLEARANCE is only a note: parts are drawn at 22 mm. FSESC screw holes, Bosch board and voltage sensor sizes are guesses.
Not modelled: diff gears, sway bars, wiring.
