# Files the cloud could not download

The cloud session can only reach GitHub, PyPI and a few other hosts. Maker sites (Traxxas, Intel, NVIDIA, ST, Flipsky, Robu, Farnell) are blocked, and GitHub files stored with Git LFS are refused. These need one run on the laptop.

## Automatic: run `get_blocked_files.ps1` (in this folder) on the laptop

| Part | File | URL | Goes to |
|---|---|---|---|
| RRP-060 | Jetson_Nano_Dev_Kit_3D_b01.stp (NVIDIA official STEP, copy on GitHub, LFS) | https://github.com/Technulgy-LGNU/OpenSource-Mechanics/raw/HEAD/Team_Faabs/HBG%20v2023/OBG/Jetson/Jetson_Nano_Dev_Kit_3D_b01/Jetson_Nano_Dev_Kit_3D_b01.stp | 1_CAD |
| RRP-062 | D435i_Solid.SLDPRT (SolidWorks part, LFS) | https://github.com/iko0725/SensorPerch/raw/HEAD/hardware/mechanical/Realsense/D435i_Solid.SLDPRT | 1_CAD |
| RRP-062 | RealSense_D435.SLDPRT (SolidWorks part, LFS) | https://github.com/DiScarlet/Drone/raw/HEAD/CAD/Components/Vision/RealSense_D435.SLDPRT | 1_CAD |
| RRP-064 | NUCLEO-F401RE.step (21 MB, LFS) | https://github.com/plus381-robotics/kicad-parts/raw/HEAD/3dmodels/NUCLEO-F401RE.step | 1_CAD |
| RRP-031 | TRA-3351R_manual.pdf (Velineon 3500 instructions) | https://cdn.shopify.com/s/files/1/0024/8617/3749/files/TRA-3351R_manual.pdf | 4_DATASHEETS |
| RRP-065 | SS451A datasheet (Honeywell, Farnell copy) | https://www.farnell.com/datasheets/3154558.pdf | 4_DATASHEETS |
| RRP-067 | URM37 datasheet (DFRobot SEN0001, Farnell copy) | https://www.farnell.com/datasheets/3178383.pdf | 4_DATASHEETS |
| RRP-067 | URM37 datasheet (DigiKey copy) | https://mm.digikey.com/Volume0/opasdata/d220001/medias/docus/6063/SEN0001.pdf | 4_DATASHEETS |
| RRP-068 | FS-iA10B info sheet | https://www.rcscomponents.kiev.ua/datasheets/FS-IA10B-inf.pdf | 4_DATASHEETS |

## By hand in a browser (sign-in or button needed)

| Part | File | Page | Where on the page |
|---|---|---|---|
| RRP-062 | Intel D435/D435i STEP + D400 datasheet | https://www.intel.com/content/www/us/en/products/sku/190004/intel-realsense-depth-camera-d435i/downloads.html | Intel page; pick "CAD file" and "datasheet" |
| RRP-060 | NVIDIA Jetson Nano Developer Kit 3D model (needs NVIDIA developer login) | https://developer.nvidia.com/embedded/downloads | search "Jetson Nano Developer Kit 3D" |
| RRP-064 | ST NUCLEO-F401RE 3D model + UM1724 | https://www.st.com/en/evaluation-tools/nucleo-f401re.html | tab "CAD Resources" |
| RRP-047 | Flipsky FSESC 6.7 PRO case drawing (image on product page) | https://flipsky.net/products/fs-esc-6-6 | save the dimension picture |
| RRP-001 | Traxxas 68277-4 owner manual + exploded views (already partly in Drive RRP-001) | https://traxxas.com/slash-4x4-vxl-ultimate-68277-4 | "Support" tab |
| RRP-030 | Traxxas 2075R servo page | https://traxxas.com/ | search 2075R |
