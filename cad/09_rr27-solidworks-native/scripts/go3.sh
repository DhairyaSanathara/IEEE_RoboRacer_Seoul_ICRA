bash run.sh BuildC16.exe RR27-M-36_imu_rigid_mount > ../run31.txt 2>&1
rm -rf ../../RR27_test_copy/print; ./Out.exe print > ../run30.txt 2>&1; echo EXPORT DONE >> ../run30.txt; ./CloseAll.exe > /dev/null
./Asm.exe skel 1 2 4 3 top > ../run27.txt 2>&1; echo ASM $? >> ../run27.txt; ./Check.exe env clash > ../run28.txt 2>&1; ./Check.exe shots > /dev/null 2>&1; echo CHAIN DONE >> ../run28.txt
