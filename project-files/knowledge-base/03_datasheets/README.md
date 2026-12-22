# 03 Datasheets and component specs

Original maker PDFs are in `pdfs/` (downloaded 9 Dec 2026 through Sd's Chrome, because the cloud build machine cannot reach maker sites). The tables below are our extract; **the PDF wins if they disagree**. "VERIFY" = not found in a primary source, measure or check before cutting parts.

Related: [`motor_torque_rule_check.md`](motor_torque_rule_check.md) (the 0.237 N·m rule and our motors).

| Folder | Files |
|---|---|
| `pdfs/motor_esc/` | Hobbywing QuicRun Fusion SE manual (image-only PDF) + leaflet; Traxxas Velineon 3500 (3351R) instructions + rebuild sheet (KC2326); F1TENTH Powerboard v10.1 user manual (from f1tenth/f1tenth_powerboard_v10) |
| `pdfs/compute/` | Jetson Nano module datasheet DA-09366 v1.2; Jetson Nano Developer Kit user guide; Jetson Orin Nano series modules datasheet DS-11105 v1.7; Jetson Orin Nano Dev Kit carrier board spec SP-11324 v1.1 (mechanical drawings p.29-30) |
| `pdfs/camera/` | RealSense D400 series datasheet (Mar 2026, rev 017) |
| `pdfs/mcu_stm32/` | NUCLEO-F401RE data brief; Nucleo-64 user manual UM1724 (MB1136); STM32F401RE datasheet; STM32F401 reference manual RM0368 |
| `pdfs/chassis_traxxas/` | Slash 4x4 VXL 68086-4 owner's manual EN (+ES); Slash 4x4 brushless 68454-4 owner's manual EN; Slash 4x4 VXL 68286-4 exploded-view parts sheet and box sheet; Slash 4x4 68054-1 exploded-view parts sheet |

Not downloaded (could not be fetched): Trampa VESC 6 MkVI datasheet (Trampa product page is gone; specs below come from the Trampa data table quoted by fallman.tech), Jetson Orin Nano module official NVIDIA mechanical design guide (behind NVIDIA login).

---

## Hobbywing QuicRun Fusion SE (motor + ESC in one), 1800 KV  — what the team has
Source: hobbywing.com/en/products/quicrunfusionse (spec table, read 9 Dec 2026) + `pdfs/motor_esc/hobbywing_quicrun_fusion_se_*`.

| Item | Value |
|---|---|
| Part numbers | 1800 KV = 30404317, 1200 KV = 30404318 |
| Type | 1/10 rock-crawler power system, brushless, sensored FOC, motor and ESC integrated, IP67 |
| Cont./peak current | 40 A / 120 A |
| Input | 2-3S LiPo / 6-9 cell NiMH (**no 4S**) |
| BEC | 6 V / 7.4 V @ 4 A (6 A peak); 7.4 V only on 3S |
| Motor size | Ø36 mm × 58.1 mm (540-size can) |
| Shaft | 3.175 mm (1/8"), 16.5 mm exposed |
| Poles | 4 |
| Wires / connector | 14 AWG 200 mm red + black, XT60 |
| Programming | SET button or LED program box only; no firmware upgrade, no telemetry port |
| Weight | 201 g incl. wires |
| Torque rule | **Fails** the ICRA 2027 rule by the organisers' own formula, see torque check |

## Traxxas Velineon 3500 (3351R) — rule reference motor, stock in Slash 4x4 VXL
Source: `pdfs/motor_esc/traxxas_velineon_3500_3351R_manual.pdf`; Traxxas 6804R product page (beta.traxxas.com).

| Item | Value |
|---|---|
| Type | Sensorless brushless, 4-pole (VERIFY pole count), sintered NdFeB magnets |
| KV | 3500 RPM/V |
| Size | Ø36 mm × 56.1 mm can (manual); 77 mm overall incl. shaft (Traxxas page) |
| Shaft | 3.175 mm (1/8") per community (Traxxas page says "3 mm"; VERIFY with calipers before ordering pinions: 32P pinions for Slash are 1/8" bore) |
| Weight | 248 g (manual) / 262 g (Traxxas page, incl. wires) |
| Mount | 2 × M3 flat-head 3×8 mm (part 3931) into motor plate; motor face bolt circle 25 mm (540 standard, VERIFY) |
| Wires | 12 AWG, 3.5 mm bullet connectors (3342) |
| Rebuild | bearings 5×11×4 mm ×2 (kit 3352R) |
| Max cells in Slash | 3S with VXL-3s ESC; teams run 4S with a VESC (8 of 29 ICRA 2026 lists use 4S) |

## VESC 6 MkVI (Trampa) — recommended ESC
Source: Trampa data table as quoted on fallman.tech/vesc-6-controller (primary page offline). VERIFY on the unit's label.

| Item | VESC 6 MkVI | VESC 6 MkVI HP |
|---|---|---|
| Voltage | 11.1-60 V (3S-12S) | 11.1-60 V |
| Motor current cont./peak | 80 A / 150 A | 100 A / 200 A |
| Current sensing | 3 phase shunts | 3 phase shunts |
| Interfaces | USB, CAN, UART, PPM, SWD, hall/encoder port (VESC 6 standard) | same |
| ROS 2 driver | f1tenth/vesc (BSD-3) | |
| Why it matters | Programmable motor and battery current limits → lets us cap torque and show it to the organisers; odometry from ERPM; servo output for steering | |

## NVIDIA Jetson Nano (team has one) vs Jetson Orin Nano
Sources: `pdfs/compute/*`.

| Item | Jetson Nano (DA-09366) | Jetson Orin Nano 8GB (DS-11105) |
|---|---|---|
| CPU | 4× Cortex-A57 @ 1.43 GHz | 6× Cortex-A78AE |
| GPU | 128-core Maxwell | 1024-core Ampere, 32 tensor cores |
| AI perf | ~0.47 TFLOPS FP16 (NVIDIA marketing, not in DS) | 40 TOPS sparse INT8 (67 TOPS MAXN_SUPER), 20 dense |
| RAM | 4 GB LPDDR4 25.6 GB/s | 8 GB 128-bit LPDDR5 |
| Storage | 16 GB eMMC (module) / microSD (devkit) | NVMe via M.2 (devkit) |
| Power modes | 5 W / 10 W | 7 W / 15 W / 25 W (MAXN_SUPER) |
| Module | 69.6 × 45 mm, 260-pin SO-DIMM | 69.6 × 45 mm, 260-pin SO-DIMM (same form factor) |
| Devkit carrier | 100 × 80 mm board; 5 V 4 A barrel (J25, needs J48 jumper) or 5 V 2 A micro-USB | 100.00 × 79.00 mm board, 1.57 mm PCB; devkit 103.0 × 90.5 × 34.8 mm; 0.175 kg; DC jack 5.5×2.5 mm (19 V supply in box) |
| Carrier mounting holes | 4 holes, pattern **86 × 58 mm**, M2.5 (matches F1TENTH deck "TX2/Orin" holes Ø2.75); VERIFY | same 86 × 58 mm pattern (VERIFY) |
| Software | JetPack 4.6 / Ubuntu 18.04 only: **no ROS 2 Jazzy/Humble binaries**, needs Docker | JetPack 6 / Ubuntu 22.04: ROS 2 Humble native, Jazzy in Docker |
| ICRA 2026 use | 0 teams | 5 of 29 teams (Orin Nano/Super); 6 Orin NX; 10 Intel NUC |

Verdict for the meeting: the Nano is fine for bench work and the BFMC test car, but for the race car buy an **Orin Nano Super Dev Kit** (or Orin NX). The 3D race is camera-only; stereo depth + VIO + a segmentation net will not fit a 2019 Nano.

## Intel RealSense D435 / D435i (team has a D435)
Source: `pdfs/camera/realsense_D400_series_datasheet_Mar2026.pdf` (table numbers given).

| Item | Value |
|---|---|
| Depth tech | Active IR stereo, global-shutter depth imagers |
| Baseline | 50 mm (Table 3-49) |
| Depth FOV | 87° × 58° (H×V) (Table 3-49) |
| RGB | OV2740, 1920×1080, rolling shutter, 69° × 42° FOV; 6/15/30 fps (Tables 3-18, 4-2) |
| Depth modes | 1280×720 @ 6/15/30; 848×480 and smaller @ up to 90 fps (Table 4-2) |
| Min-Z | 280 mm at 1280×720 (Table 4-12) |
| Range | ~0.2 m to >3 m (lighting-dependent) |
| Accuracy | ±2 % at ≤2 m, 80 % ROI (Table 4-15) |
| IMU | **D435i only**: BMI055, accel 62.5/250 Hz, gyro 200/400 Hz (Table 4-25). Plain D435 has **no IMU** → VIO needs an external IMU |
| Interface | USB-C (USB 3.1 Gen 1) |
| Power | ~3.4 W max operating (Table 7-8) |
| Size / weight | 90 × 25 × 25 mm; 75 g (Table 3-52) |
| Mounting | 1× ¼-20 UNC tripod hole (bottom); 2× M3 on back, torque 0.4 N·m (Fig. 10-9). M3 spacing 45 mm, depth ~3 mm per community drawings: **VERIFY on the drawing p.139 / calipers** |
| Optical origin | left imager is 17.5 mm from the ¼-20 centreline (Table 4-20) |
| Temperature | 0-35 °C ambient powered |
| Lab 10 note (f1tenth_lab10_template) | fastest RGB at 60 Hz is 960×540 |

## STM32 Nucleo-F401RE (team has one)
Sources: `pdfs/mcu_stm32/*`.

| Item | Value |
|---|---|
| MCU | STM32F401RET6: Cortex-M4F @ 84 MHz, 512 KB flash, 96 KB SRAM (datasheet) |
| Board | MB1136 Nucleo-64; Arduino Uno V3 headers (CN5/6/8/9, **3.3 V I/O, not 5 V tolerant on all pins**), ST morpho CN7/CN10 |
| Debugger | on-board ST-LINK/V2-1 (SWD + virtual COM port) |
| VCP | USART2 PA2 (TX) / PA3 (RX) via SB13/SB14 |
| Power | USB 5 V (≤300 mA with JP1 off), VIN 7-12 V (800 mA at 7 V, 250 mA at 9-12 V), E5V 4.75-5.25 V, or 3.3 V external |
| User I/O | LD2 on PA5, B1 on PC13 |
| Clocks | HSE 8 MHz from ST-LINK MCO; LSE 32.768 kHz |
| Board size | 82.5 × 70 mm (ST mechanical drawing, VERIFY in UM1724 fig.) |
| Role in our car | low-level: PWM to steering servo, reads wheel encoders / ultrasonics / RC receiver, talks to Jetson over UART or micro-ROS. If we use a VESC, the VESC already does motor control and servo PWM, so the STM32 becomes the sensor + safety (kill-switch) board |
| Toolchain | STM32CubeIDE / CubeMX (HAL), micro-ROS for STM32 exists |

## Traxxas Slash 4x4 (VXL 68086-4 / 68386-4, Platinum 6804R)
See `04_design_reference/design_reference.md` §2 for the full dimension and part-number table.
