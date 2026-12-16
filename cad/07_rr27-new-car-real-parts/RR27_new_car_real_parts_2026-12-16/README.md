# RR27 new car - real parts collection (16 Dec 2026)

Data collection for the new car that replaces the BFMC 2026 car: every part that goes into it, with the best real CAD that exists, its datasheet numbers and what still has to be measured. This feeds the precise SolidWorks assembly.

Base car: Traxxas Slash 4x4 VXL Ultimate 68277-4 (RRP-001, already in the Drive Parts Library). Electronics from the 15 Dec final purchase list: Jetson Nano, 2x RealSense D435i, BNO085, Nucleo-F401RE, Flipsky FSESC 6.7 PRO, SS451A hall switches, URM37, FlySky FS-iA10B, Bosch BFMC power board.

## What is in this folder

- `RR27_new_car_parts_list_2026-12-16.xlsx`: the numbered parts list (sheet "Parts list"), CAD quality key, VERIFY sheet.
- `parts/RRP-NNN_<name>/`: one folder per part, with `1_CAD/` (STEP / STL / DAE) and `PART.md` (part number, maker, link, dimensions, mass, CAD quality, bounding box of every CAD file, what to verify).
- `VERIFY_list.md`: what to measure on the real parts, most important first.
- `LAPTOP_DOWNLOADS.md` + `get_blocked_files.ps1`: files the cloud could not reach (maker sites, Git LFS); one PowerShell run on the laptop puts them in the right folders.
- `parts_list.json`, `source/`: the data and scripts that built all of this (rerun `build.py` after measuring).

## Numbers

- 95 part lines (RRP-002 to RRP-096), in 7 subsystems.
- CAD quality: A maker's CAD or our design file 10, B 3rd-party model of the real part 3, C our model from datasheet numbers 13, S standard part (ISO) 21, D no CAD exists 48.
- 69 lines on the VERIFY list.

## The honest gap

Traxxas publishes no CAD for any Slash part, and none exists on GitHub (searched 16 Dec 2026). Those 40-odd parts are quality D: their geometry has to come from calipers on the real car, starting from our estimated Fusion model "RR27 Traxxas Slash 4x4 VXL detailed chassis" and the Traxxas exploded views in Drive RRP-001. Everything we bolt on (electronics, batteries, fasteners, our own plates) now has a real or datasheet-sized model.

## How to use in SolidWorks

1. Open STEP files directly (File > Open > STEP); STL/DAE meshes import as graphics bodies for reference only.
2. For fasteners, SolidWorks Toolbox (ISO) gives threaded versions of the same sizes; the STEP files here are thread-less ISO envelopes.
3. Start the assembly from the chassis datum: origin on the ground at mid-wheelbase, X forward, Y left, Z up (same frame as our earlier Fusion models).

## Parts by subsystem

### 1 Chassis & body

| ID | Part | PN | Qty | CAD |
|---|---|---|---|---|
| RRP-002 | Chassis (LCG tub) | 7422 | 1 | D |
| RRP-003 | Bulkhead, front | 7430X | 1 | D |
| RRP-004 | Bulkhead, rear | 7429 | 1 | D |
| RRP-005 | Bulkhead tie bars, front + rear (aluminium) | 6823 | 1 | D |
| RRP-006 | Shock tower, front | 6839 (Ultimate may ship 6839X alu) | 1 | D |
| RRP-007 | Shock tower, rear | 6838 | 1 | D |
| RRP-008 | Skid plate, front | 7437 | 1 | D |
| RRP-009 | Bumper, front + support | 6835X | 1 | D |
| RRP-010 | Bumper, rear + mount | 6836X | 1 | D |
| RRP-011 | Nerf bars (2) | 7423 | 1 | D |
| RRP-012 | Battery hold-down + retainers | 7426 (7426X tall option) | 1 | D |
| RRP-013 | Receiver box (sealed) | 7424 | 1 | D |
| RRP-014 | Body mount front / rear (clipless) | 6976 / 10125 | 1 | D |
| RRP-015 | Body latches + latch mounts | 6967 / 6966 | 1 | D |
| RRP-016 | Body, Slash 4x4 green (painted) | 6932-GRN | 1 | D |

### 2 Suspension & steering

| ID | Part | PN | Qty | CAD |
|---|---|---|---|---|
| RRP-017 | Suspension arms (front/rear, L+R) | 3655 (colour) | 4 | D |
| RRP-018 | Suspension pin set (front + rear) | 6834 | 1 | D |
| RRP-019 | Caster blocks (C-hubs), aluminium | 6832X | 2 | D |
| RRP-020 | Steering blocks, aluminium | 6837X | 2 | D |
| RRP-021 | Rear stub-axle carriers, aluminium | 1952X | 2 | D |
| RRP-022 | Camber links front, 7075 tubes | 3643X | 2 | D |
| RRP-023 | Camber links rear, 7075 tubes | 3644X | 2 | D |
| RRP-024 | Toe links, 7075 tubes | 6742X | 2 | D |
| RRP-025 | GTR shocks, front (long) and rear (xx-long), hard-anodised | GTR long / xx-long (7466X bodies) | 4 | D |
| RRP-026 | Springs, GTR long 0.892 (front) / xx-long 1.004 (rear) | 7448 / 7449 | 2 | D |
| RRP-027 | Sway bar kit front + rear, links | 6898 / 6895 / 6897 | 1 | D |
| RRP-028 | Steering bellcranks / servo saver / drag link | 6845X (+ 6845A alu drag link) | 1 | D |
| RRP-029 | Steering linkage (servo to bellcrank) | 7438 | 1 | D |
| RRP-030 | Steering servo, digital high-speed, metal gear, waterproof | 2075R | 1 | C |

### 3 Drivetrain

| ID | Part | PN | Qty | CAD |
|---|---|---|---|---|
| RRP-031 | Brushless motor Velineon 3500 kV (sensorless) | 3351R | 1 | C |
| RRP-032 | Pinion 15T 32P hardened (stock) | 3945X | 1 | D |
| RRP-033 | Spur gear 54T 0.8 module (centre diff) | 3956R | 1 | D |
| RRP-034 | Centre differential, complete | 6814 (Ultimate: centre diff, no slipper) | 1 | D |
| RRP-035 | Motor mount 6061 + motor plate | 7460R / 7490 | 1 | D |
| RRP-036 | Gear cover / wire retainer | 7477 | 1 | D |
| RRP-037 | Centre driveshafts, front and rear | 6855 (front, 6061) + rear centre shaft | 2 | D |
| RRP-038 | Differential, front (13/37) | 6788 | 1 | D |
| RRP-039 | Differential, rear (13/37) | 6789 | 1 | D |
| RRP-040 | CV driveshafts, steel-spline, front / rear | 6851R / 6852R | 4 | D |
| RRP-041 | Stub axles front / rear, steel-spline CV | 6754 / 6753 | 4 | D |
| RRP-042 | 12 mm hex wheel hubs + axle pins | 1654 | 4 | D |
| RRP-043 | Wheel nuts M4 flanged serrated | 1747R (alu) / 3647 (steel) | 4 | S |
| RRP-044 | Wheels + tyres, SCT 2.2/3.0, 12 mm hex (race: Louise Maglev mounted) | L-T3145SBTR (race) / stock BFGoodrich | 4 | D |
| RRP-045 | Ball bearings 5x11x4 (wheels) | 5116 | 8 | S |
| RRP-046 | Ball bearings 10x15x4 / 12x18x4 / 6x12x4 / 8x16x5 / 5x8x2.5 (diffs, steering) | 5119 / 5120 / 5117 / 5118 / 5114 | 1 | S |

### 4 Power & motor control

| ID | Part | PN | Qty | CAD |
|---|---|---|---|---|
| RRP-047 | VESC motor controller FSESC 6.7 PRO, aluminium case + anti-spark switch | FSESC 6.7 PRO | 1 | C |
| RRP-048 | Stock ESC VXL-3s (fallback, not fitted in race) | 3355R | 1 | D |
| RRP-049 | Drive battery 3S 5200 mAh 45C hard case | Bonka 3S 5200 45C | 1 | C |
| RRP-050 | Compute battery 3S 2500 mAh 3C | Pro-Range 3S 2500 3C (TX pack) | 1 | C |
| RRP-051 | Bosch BFMC power board (compute rail) | BFMC kit power board | 1 | D |
| RRP-052 | UBEC 5 V 7 A (servo supply) | UBEC-5V/7A | 1 | C |
| RRP-053 | RC relay switch 10 A (kill chain layer 3) | 10A RC relay PWM | 1 | C |
| RRP-054 | Blade fuse holder (medium/ATO, PCB) + 5 A fuse | Littelfuse 0287005 + holder | 2 | C |
| RRP-055 | XT60 connectors (pack, VESC, compute) | XT60 M/F | 6 | B |
| RRP-056 | Bullet connectors 3.5 mm (motor leads) | GC3510-F | 6 | D |
| RRP-057 | Battery voltage sensor 0-25 V | 25V voltage sensor module | 1 | C |
| RRP-058 | Wire 12 AWG (drive) / 17 AWG (compute) | RDNAC010140 / 17AWG | 1 | D |
| RRP-059 | LiPo straps 30 cm | Pro-Range strap | 3 | D |

### 5 Compute & sensors

| ID | Part | PN | Qty | CAD |
|---|---|---|---|---|
| RRP-060 | NVIDIA Jetson Nano Developer Kit B01 (carrier P3449 + module P3448 + heatsink) | 945-13450-0000-100 | 1 | B |
| RRP-061 | Cooling fan 5 V 40 x 40 x 20 (Jetson) | 4020 5V | 1 | C |
| RRP-062 | Intel RealSense D435i depth camera | 82635DSD435IMP | 2 | A |
| RRP-063 | IMU BNO085 breakout (Adafruit 4754 assumed) | Adafruit 4754 | 1 | A |
| RRP-064 | STM32 Nucleo-64 F401RE (MB1136) | NUCLEO-F401RE | 1 | B |
| RRP-065 | Hall switch Honeywell SS451A (wheel speed S1, S2) | SS451A | 2 | A |
| RRP-066 | Neodymium disc magnets 6 x 2 mm | N35 6x2 | 8 | S |
| RRP-067 | Ultrasonic sensor DFRobot URM37 V5.0 | SEN0001 | 1 | C |
| RRP-068 | RC receiver FlySky FS-iA10B | FS-iA10B | 1 | C |
| RRP-069 | Status LED WS2812B 4x4 module | WS2812B 4x4 | 1 | C |
| RRP-070 | microSD 512 GB (in Jetson) | SanDisk Ultra GO 512 GB | 1 | S |
| RRP-071 | USB cables: D435i USB-C (x2), STM32 Mini-B (ferrite) | - | 3 | D |

### 6 Parts we design

| ID | Part | PN | Qty | CAD |
|---|---|---|---|---|
| RRP-072 | Electronics deck (acrylic / CF plate) | CP08 (rev C/D) | 1 | A |
| RRP-073 | Camera mast (2x D435i) | CP09 (rev C) | 1 | A |
| RRP-074 | Mast foot blocks | CP10a/b | 2 | A |
| RRP-075 | Signature box 12 x 12 cm (rule) | CP11 (rev C) | 1 | A |
| RRP-076 | IMU base + cradle | CP12 / CP13 | 1 | A |
| RRP-077 | Hall sensor bracket (S1) | CP14 | 1 | A |
| RRP-078 | Soft front bumper, EVA 50 mm (rule: >= 5 cm) | CP15 | 1 | A |
| RRP-079 | Magnet collar for front centre shaft (S1), PETG | new | 1 | D |
| RRP-080 | URM37 rear bracket | new | 1 | D |

### 7 Fasteners (we add)

| ID | Part | PN | Qty | CAD |
|---|---|---|---|---|
| RRP-081 | Socket head cap screw ISO 4762 M2.5 x 6 | ISO 4762 | - | S |
| RRP-082 | Socket head cap screw ISO 4762 M2.5 x 8 | ISO 4762 | - | S |
| RRP-083 | Socket head cap screw ISO 4762 M2.5 x 10 | ISO 4762 | - | S |
| RRP-084 | Socket head cap screw ISO 4762 M3 x 8 | ISO 4762 | - | S |
| RRP-085 | Socket head cap screw ISO 4762 M3 x 10 | ISO 4762 | - | S |
| RRP-086 | Socket head cap screw ISO 4762 M3 x 12 | ISO 4762 | - | S |
| RRP-087 | Socket head cap screw ISO 4762 M3 x 16 | ISO 4762 | - | S |
| RRP-088 | Socket head cap screw ISO 4762 M3 x 20 | ISO 4762 | - | S |
| RRP-089 | Socket head cap screw ISO 4762 M3 x 25 | ISO 4762 | - | S |
| RRP-090 | Countersunk screw ISO 10642 M3 x 10 (deck) | ISO 10642 | - | S |
| RRP-091 | Button head ISO 7380 M3 x 6/8/10/12 (Traxxas-style) | ISO 7380 | - | S |
| RRP-092 | Nyloc nut ISO 10511 M3 / M4 | ISO 10511 | - | S |
| RRP-093 | Hex nut ISO 4032 M2.5 / M3 | ISO 4032 | - | S |
| RRP-094 | Washer ISO 7089 M2.5 / M3 | ISO 7089 | - | S |
| RRP-095 | Hex standoff M3 male-female 10 / 15 / 20 (brass, 5.5 AF) | M3 brass pillar | - | S |
| RRP-096 | Heat-set insert M3 (and M2.5) | brass knurled | - | S |

## Sources and licences

- Intel D435 mesh: IntelRealSense/realsense-ros (Apache-2.0). D435 solid: robotont/robotont-mechanics. Jetson Nano mesh: ros-mobile-robots/robot_component_models (BSD-3-Clause, built from NVIDIA datasheets; provenance page included). Jetson simplified STEP: StefansAI/JetCar. BNO085: adafruit/Adafruit_CAD_Parts (MIT) and Eidon-AI/eidon-tracker. XT60: OpenHornet / opatiny (KiCad-derived). TO-92: KiCad packages3D. VESC-6 board reference: UCSD ECE148 team repo. Nucleo-64 enclosure: AntoninPvr/dev-board-enclosures.
- Our own: CP08-CP15 rev C STEP (project files rr27-chassis/finalcar_revC), all datasheet envelopes and ISO standard parts (source/gen_parts.py).
- Traxxas data: official 68277-4 parts list (Drive RRP-001/4_DATASHEETS), traxxas.com spec page (568 x 296 x 193 mm, WB 324, 2.28 kg, servo 2075R, battery bay 165 x 49.5 x 23/25 mm).
