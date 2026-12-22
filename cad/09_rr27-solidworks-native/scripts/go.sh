bash run.sh BuildC13.exe $L > ../run21.txt 2>&1
./CloseAll.exe > ../run22.txt; ./Asm.exe skel 1 2 4 3 top >> ../run22.txt 2>&1; echo ASM $? >> ../run22.txt; ./Check.exe clash env > ../run23.txt 2>&1; ./Check.exe shots > ../run24.txt 2>&1; ./Check.exe fov > ../run25.txt 2>&1; echo CHAIN DONE >> ../run25.txt
