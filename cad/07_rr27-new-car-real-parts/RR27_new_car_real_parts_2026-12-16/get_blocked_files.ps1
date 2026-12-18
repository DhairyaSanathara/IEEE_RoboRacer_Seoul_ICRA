# Run on the laptop in PowerShell:  powershell -ExecutionPolicy Bypass -File get_blocked_files.ps1
# Downloads files the cloud could not reach into the matching part folders next to this script.
$ErrorActionPreference = "Continue"
$here = Split-Path -Parent $MyInvocation.MyCommand.Path
$d = Get-ChildItem "$here\parts" -Directory | Where-Object { $_.Name -like "RRP-060_*" } | Select-Object -First 1
New-Item -ItemType Directory -Force -Path "$($d.FullName)\1_CAD" | Out-Null
try { Invoke-WebRequest -Uri "https://github.com/Technulgy-LGNU/OpenSource-Mechanics/raw/HEAD/Team_Faabs/HBG%20v2023/OBG/Jetson/Jetson_Nano_Dev_Kit_3D_b01/Jetson_Nano_Dev_Kit_3D_b01.stp" -OutFile "$($d.FullName)\1_CAD\Jetson_Nano_Dev_Kit_3D_b01.stp" -UseBasicParsing; Write-Host "OK  RRP-060 Jetson_Nano_Dev_Kit_3D_b01.stp" } catch { Write-Host "FAIL RRP-060 Jetson_Nano_Dev_Kit_3D_b01.stp" }
$d = Get-ChildItem "$here\parts" -Directory | Where-Object { $_.Name -like "RRP-062_*" } | Select-Object -First 1
New-Item -ItemType Directory -Force -Path "$($d.FullName)\1_CAD" | Out-Null
try { Invoke-WebRequest -Uri "https://github.com/iko0725/SensorPerch/raw/HEAD/hardware/mechanical/Realsense/D435i_Solid.SLDPRT" -OutFile "$($d.FullName)\1_CAD\D435i_Solid.SLDPRT" -UseBasicParsing; Write-Host "OK  RRP-062 D435i_Solid.SLDPRT" } catch { Write-Host "FAIL RRP-062 D435i_Solid.SLDPRT" }
$d = Get-ChildItem "$here\parts" -Directory | Where-Object { $_.Name -like "RRP-062_*" } | Select-Object -First 1
New-Item -ItemType Directory -Force -Path "$($d.FullName)\1_CAD" | Out-Null
try { Invoke-WebRequest -Uri "https://github.com/DiScarlet/Drone/raw/HEAD/CAD/Components/Vision/RealSense_D435.SLDPRT" -OutFile "$($d.FullName)\1_CAD\RealSense_D435.SLDPRT" -UseBasicParsing; Write-Host "OK  RRP-062 RealSense_D435.SLDPRT" } catch { Write-Host "FAIL RRP-062 RealSense_D435.SLDPRT" }
$d = Get-ChildItem "$here\parts" -Directory | Where-Object { $_.Name -like "RRP-064_*" } | Select-Object -First 1
New-Item -ItemType Directory -Force -Path "$($d.FullName)\1_CAD" | Out-Null
try { Invoke-WebRequest -Uri "https://github.com/plus381-robotics/kicad-parts/raw/HEAD/3dmodels/NUCLEO-F401RE.step" -OutFile "$($d.FullName)\1_CAD\NUCLEO-F401RE.step" -UseBasicParsing; Write-Host "OK  RRP-064 NUCLEO-F401RE.step" } catch { Write-Host "FAIL RRP-064 NUCLEO-F401RE.step" }
$d = Get-ChildItem "$here\parts" -Directory | Where-Object { $_.Name -like "RRP-031_*" } | Select-Object -First 1
New-Item -ItemType Directory -Force -Path "$($d.FullName)\4_DATASHEETS" | Out-Null
try { Invoke-WebRequest -Uri "https://cdn.shopify.com/s/files/1/0024/8617/3749/files/TRA-3351R_manual.pdf" -OutFile "$($d.FullName)\4_DATASHEETS\TRA-3351R_manual.pdf" -UseBasicParsing; Write-Host "OK  RRP-031 TRA-3351R_manual.pdf" } catch { Write-Host "FAIL RRP-031 TRA-3351R_manual.pdf" }
$d = Get-ChildItem "$here\parts" -Directory | Where-Object { $_.Name -like "RRP-065_*" } | Select-Object -First 1
New-Item -ItemType Directory -Force -Path "$($d.FullName)\4_DATASHEETS" | Out-Null
try { Invoke-WebRequest -Uri "https://www.farnell.com/datasheets/3154558.pdf" -OutFile "$($d.FullName)\4_DATASHEETS\3154558.pdf" -UseBasicParsing; Write-Host "OK  RRP-065 3154558.pdf" } catch { Write-Host "FAIL RRP-065 3154558.pdf" }
$d = Get-ChildItem "$here\parts" -Directory | Where-Object { $_.Name -like "RRP-067_*" } | Select-Object -First 1
New-Item -ItemType Directory -Force -Path "$($d.FullName)\4_DATASHEETS" | Out-Null
try { Invoke-WebRequest -Uri "https://www.farnell.com/datasheets/3178383.pdf" -OutFile "$($d.FullName)\4_DATASHEETS\3178383.pdf" -UseBasicParsing; Write-Host "OK  RRP-067 3178383.pdf" } catch { Write-Host "FAIL RRP-067 3178383.pdf" }
$d = Get-ChildItem "$here\parts" -Directory | Where-Object { $_.Name -like "RRP-067_*" } | Select-Object -First 1
New-Item -ItemType Directory -Force -Path "$($d.FullName)\4_DATASHEETS" | Out-Null
try { Invoke-WebRequest -Uri "https://mm.digikey.com/Volume0/opasdata/d220001/medias/docus/6063/SEN0001.pdf" -OutFile "$($d.FullName)\4_DATASHEETS\SEN0001.pdf" -UseBasicParsing; Write-Host "OK  RRP-067 SEN0001.pdf" } catch { Write-Host "FAIL RRP-067 SEN0001.pdf" }
$d = Get-ChildItem "$here\parts" -Directory | Where-Object { $_.Name -like "RRP-068_*" } | Select-Object -First 1
New-Item -ItemType Directory -Force -Path "$($d.FullName)\4_DATASHEETS" | Out-Null
try { Invoke-WebRequest -Uri "https://www.rcscomponents.kiev.ua/datasheets/FS-IA10B-inf.pdf" -OutFile "$($d.FullName)\4_DATASHEETS\FS-IA10B-inf.pdf" -UseBasicParsing; Write-Host "OK  RRP-068 FS-IA10B-inf.pdf" } catch { Write-Host "FAIL RRP-068 FS-IA10B-inf.pdf" }
