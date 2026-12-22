./Asm.exe 2 4 top > ../run38.txt 2>&1; echo ASM $? >> ../run38.txt
./Check.exe env clash > ../run39.txt 2>&1; echo DONE >> ../run39.txt
./Check.exe shots > /dev/null 2>&1; echo SHOTS >> ../run39.txt
./CloseAll.exe > /dev/null 2>&1; timeout 300 ./Out.exe pack > ../run40.txt 2>&1; echo PACKED >> ../run40.txt
