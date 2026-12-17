# moves the finished car from RR27_test_copy into RR27_SW_native. Nothing is deleted: the old files go to old/2026-12-17_before_new_car
set -e
N=..; T=../../RR27_test_copy; O=$N/old/2026-12-17_before_new_car; [ ! -e $O ]; mkdir -p $O
rm -f $T/~\$* $T/parts/~\$* $T/bought/~\$*
for x in SA1_slash_rolling_chassis.SLDASM SA2_electronics.SLDASM SA3_aero_body.SLDASM parts bought pngs renders RR27_dimensions.txt; do [ -e $N/$x ] && mv $N/$x $O/; done
for x in RR27_newcar.SLDASM SA1_slash_rolling_chassis.SLDASM SA2_electronics.SLDASM SA3_aero_body.SLDASM SA4_mounts.SLDASM parts bought pngs renders print print_raw MOUNTS.md mounts.csv RR27_dimensions.txt RR27_newcar.step; do [ -e $T/$x ] && mv $T/$x $N/ || echo "missing $x"; done
echo PROMOTED
