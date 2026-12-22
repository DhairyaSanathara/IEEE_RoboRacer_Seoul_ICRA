cd "$(dirname "$0")"; P=$(ls -d ../../team_repo/cad/07*/*/parts); while ! grep -q "BATCH DONE" ../run4.txt; do sleep 3; done
rm -f ../parts/BD_camera_canopy.SLDPRT ../parts/EL_camera_pylon.SLDPRT; LIM=200 bash run.sh BuildC3.exe BD_camera_canopy EL_camera_pylon
timeout 200 ./Import.exe "$(ls $P/RRP-062*/1_CAD/D435i_Solid.SLDPRT)" D435i_A
timeout 200 ./Import.exe "$(ls $P/RRP-062*/1_CAD/RealSense_D435.SLDPRT)" D435_B
timeout 200 ./Import.exe "$(ls $P/RRP-063*/1_CAD/Adafruit*.step)" BNO085_Adafruit_4754
timeout 100 ./Import.exe "$(ls $P/RRP-065*/1_CAD/TO-92*.step)" SS451A_TO92
timeout 700 ./Import.exe "$(ls $P/RRP-064*/1_CAD/NUCLEO-F401RE.step)" Nucleo_F401RE
timeout 1200 ./Import.exe "$(ls $P/RRP-060*/1_CAD/*b01.stp)" Jetson_Nano_B01
echo IMPORTS DONE
