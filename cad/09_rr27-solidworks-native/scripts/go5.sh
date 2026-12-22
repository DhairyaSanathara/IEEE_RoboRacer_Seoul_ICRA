./CloseAll.exe > ../run32.txt 2>&1; ./Paint.exe RR27-M-16_status_led_bezel RR27-M-27b_rear_camera_visor >> ../run32.txt 2>&1; echo PAINT $? >> ../run32.txt
./Check.exe shots > ../run33.txt 2>&1; echo SHOTS $? >> ../run33.txt
./Check.exe fov > ../run34.txt 2>&1; echo FOV $? >> ../run34.txt
