# Report 3 research notes: market parts, organiser hardware, and the team's BFMC repos

Compiled 2026-12-12. Every fact has a source URL. Estimates are tagged **INFERRED**. Numbers are copied exactly from the source. Prices are retailer listings on the fetch date, in the listed currency, and may be sale or discontinued prices.

---

## 0. Official RoboRacer ICRA 2027 rules (checked against the brief)

Source: https://icra2027-race.roboracer.ai/rules.html (labelled "draft 3.2026")

- Size: width 296 mm ±10%, length 568 mm ±10%, height ≤400 mm. Measured on the fully equipped car; the height limit holds at all times, including under spring compression.
  - **INFERRED** arithmetic: width 266.4–325.6 mm, length 511.2–624.8 mm. The nominal 568 × 296 mm is exactly the Traxxas Slash 4x4 length and width (see §5).
- Mass ≤5 kg, fully equipped.
- Chassis: no extra limits. Recommended: Traxxas 1:10 (TRA74054, TRA6804R, TRA68086).
- Bumper: front, ≥5 cm thick, soft, cannot fall off. Example parts: TRA7436 + TRA7437 + TRA7415X.
- Tyres: no limits, but sanding and traction compounds are banned.
- Drivetrain: no limits; 2WD and 4WD both allowed.
- Motor: electric, one motor driving the drivetrain. Torque ≤0.237 N·m "(100A @ 3500RPM/V)" +10%. Recommended: Velineon 3500.
- Battery: up to 4S LiPo for the drive motor. Batteries for other loads are unlimited.
- ESC: no limits. Recommended: VESC.
- Remote kill-switch is mandatory.
- Compute: no limits, but all race computation must run onboard. Recommended: Jetson Xavier/Orin, Intel NUC.
- LiDAR: scan ≤40 Hz, angular resolution ≥0.125°. Recommended: Hokuyo UST-30LX/UST-10LX. **LiDAR is not mandatory.** Cameras: no limits.
- No GPS or external localisation.
- Cost cap: none for now. From 2027 it is planned at about US$5,000 (current estimate), at undiscounted retail prices, including custom parts.
- LiDAR-detectable box: the car must fill a 12 × 12 cm square at every horizontal plane 10–30 cm above the ground, usually a 12 × 12 × 20 cm cardboard box at the back.
- Track: the general rules say slopes, banks, surface changes and open walls are optional features. The competition-rules page says the track is "To be announced" (https://icra2027-race.roboracer.ai/competition_rules.html). **The "3D off-road" description in the brief is not confirmed by any published organiser page I found.**
- Event: May 24–28, 2027, COEX, Seoul. Solo time trial to qualify, then head-to-head races (https://icra2027-race.roboracer.ai/). The race-resources page calls it the "32nd RoboRacer Autonomous Racing Competition" (https://icra2027-race.roboracer.ai/race_resources.html).

**Torque-limit interpretation (INFERRED).** The ideal SI torque constant is Kt = 60/(2π·KV) = 9.549/KV N·m/A. For 3500 KV that gives 0.002728 N·m/A, so 100 A gives 0.2728 N·m, not 0.237. The rules' figure implies Kt·KV = 0.237/100 × 3500 ≈ 8.30, which looks like the common "8.3/KV" practical rule of thumb. Ask the organisers which convention scrutineering uses.

---

## 1. Team repos: BFMC 2026 "OdyssiX"

Both repos cloned over HTTPS into /tmp/r3/clones/bfmc/{brain,embedded}. Nothing from them was executed.
- https://github.com/Samarth030312/BoschFutureMobilityChallenge2026-Brain
- https://github.com/Samarth030312/BoschFutureMobilityChallenge2026-Embedded

### Architecture

| Layer | What runs there | Source (file in repo) |
|---|---|---|
| Jetson Orin Nano: Ubuntu 22.04 / JetPack 6.x, ROS 2 Humble, rmw_cyclonedds_cpp, ROS_DOMAIN_ID 42 | Perception, planning, control, fusion, safety supervision, operator UI; all C++, built with colcon | Brain README.md |
| Docker "drivers" container on the Jetson | realsense2_camera and the micro-ROS agent on /dev/ttyACM0 at 460 800 baud. Autonomy runs natively, outside the container. | Brain README.md, docker/docker-compose.yml |
| STM32F401RE Nucleo (Cortex-M4F at 84 MHz, FreeRTOS 10.3.1, one task `microROSTask`) | BNO085 IMU read at 100 Hz, micro-ROS client, PWM to servo and ESC, 500 ms deadman | Embedded README.md, docs/ |

- **Link:** micro-ROS / XRCE-DDS over USART2 at 460 800 baud. On the Nucleo it goes through the ST-LINK USB virtual COM, so the Jetson sees /dev/ttyACM0. There is no custom byte protocol; ROS 2 topics cross the link. (Brain README; Embedded README; brain/docs/hardware/hardware_overview.md)
- **Topics:** the STM32 publishes `/microros/imu_raw` at about 100 Hz and subscribes to `/control/command`. (Embedded README)
- **Command message:** `bfmc_msgs/ControlCommand` = `float32 steering_angle, float32 throttle, float32 brake`. (brain/bfmc_msgs/msg/ControlCommand.msg)
- **Brain packages:** perception (image_preprocessor_cpp, lane_geometry_cpp, free_space_cpp, object_detection_cpp with a TensorRT YOLOv8n FP16 engine, object_tracker_cpp); planning (behavior, global and local planners, mission supervisor, trajectory_generator); control (trajectory_controller, an NMPC, plus a teleop bridge); fusion (ekf_localization, drift_estimator, tf2_publisher, vehicle_state); safety (watchdog, e-stop, supervisor, state machine); system (UI server, health monitor, telemetry, v2x bridge). (Brain README)

### Sensors

- Intel RealSense D435i over USB 3.0: colour and depth at 15 Hz (docker/realsense_params.yaml). Its built-in IMU is not used.
- BNO085 IMU on I²C at 400 kHz, Rotation Vector report 0x05, about 100 Hz.
- A front ultrasonic driver is built but not in the deployed launch.
- **No wheel encoder:** "Encoder input (no wheel speed feedback)" is listed as not implemented (embedded/hardware/system_connections.md:151). The EKF carries IMU-only odometry, and map = odom is a static identity (brain/docs/tradeoffs/tradeoffs.md).
- Camera TF: x = 0.235 m, z = 0.155 m from base_link. (hardware_overview.md)

### Actuation and hardware configuration

From embedded/docs/subsystems/control/README.md and engineering_constants.md:

- **PWM:** TIM2 at 50 Hz with a 1 µs counter (prescaler 83, period 19999). CH1 on PA0 drives the steering servo; CH2 on PA1 drives the ESC. Range 1000–2000 µs, neutral 1500 µs.
- **Steering mapping:** `pwm = 1500 − angle_rad × 1000`, clamped to 1000–2000. Positive angle steers right.
- **ESC mapping (bench-calibrated for their Quicrun ESC):**
  - Forward: `1443 − throttle × 443`, floor 1000. Forward is the *lower* pulse.
  - Brake/reverse: `1527 + brake × 473`, ceiling 2000.
  - The ESC deadband is about 1444–1526 µs.
  - Note: hardware_overview.md says "forward up to 1700 µs", which contradicts the firmware.
- **Deadman:** neutral if no command has arrived since boot or the last command is more than 500 ms old. The Jetson supervisor's `cmd_stale_s` is about 0.25 s. Cortex-M fault handlers also return the PWM to neutral.
- **Limits on the Jetson side:**
  - trajectory_controller: wheelbase L = 0.26 m, delta_max = 0.436 rad (25°), v_max = 1.2 m/s, a_max = 1.2 m/s², steer_rate_lim = 1.5, max_throttle 0.25, abs_max_throttle 0.35, max_brake 0.45. Negative throttle is never sent (no reverse). (control/trajectory_controller/include/.../trajectory_controller_node.hpp)
  - race_day.launch.py: abs_max_throttle 0.35, abs_max_brake 0.5. Finals speed table in m/s: city 0.30, highway 0.55, turn 0.22, roundabout 0.18, crosswalk 0.12, parking 0.12.
  - manual_drive.launch.py: max_steer_rad 0.436, max_speed_mps 0.50.
  - The EKF uses MAX_VEL = 2.0.
- **Power:** the docs say a 3S LiPo (11.1 V) feeds the ESC and the Jetson (through a DC-DC "if needed"), the ESC BEC gives 5 V to the servo, and the Nucleo runs from USB (embedded/hardware/system_connections.md). hardware_overview.md instead calls it a "12 V battery" with a 5 V buck.
- **Mechanical:** "BFMC reference 1/10-scale platform", Ackermann steering, single BLDC with a Quicrun ESC driving the rear axle (hardware_overview.md). Exact part numbers are explicitly out of scope.

### Reuse for a ROS 2 race stack (INFERRED assessment)

**Directly reusable**
- The STM32 micro-ROS firmware pattern: IMU, PWM, deadman, fault-safe neutral.
- The Docker drivers plus native autonomy split.
- The ControlCommand → PWM bridge, if a hobby ESC is kept. With a VESC you would use the standard `vesc_driver` / ackermann path instead (the F1TENTH convention).
- The safety supervisor, watchdog and lifecycle structure.
- The NMPC trajectory controller (kinematic bicycle). It needs the new wheelbase (0.324 m for a Slash-class car) and new delta/v/a limits. v_max of 1.2 m/s is far below race pace.
- The TensorRT detection pipeline (opponent detection), the EKF skeleton, telemetry and the UI.

**Not reusable**
- Lane-geometry perception, the behaviour FSM, intersection/roundabout/parking/V2X logic, and the global path graph. These are city-course logic.

**Gaps to fill**
- Wheel or motor speed feedback: VESC ERPM or an encoder. IMU-only odometry will not hold up at race speed.
- Camera-based localisation and mapping (no LiDAR).
- Higher-rate camera: 15 Hz is too slow for racing.
- ESC current/torque limiting for rule compliance (§3).

---

## 2. Reely "Deathwaver Evo": this is the **Reely Deathwatcher EVO**, item FS53113CEI

No product called "Deathwaver" turned up in searches. FS53113CEI resolves to the Reely Deathwatcher EVO:

- manuals.plus lists "REELY FS53113CEI On-Road Chassis, 4WD", 1:10, ARR, aluminium chassis, pivot-ball front suspension, hydraulic shocks, item weight 800 g. The attached Conrad documents are item **1406735**, "Deathwatcher EVO 4WD ARR". (https://manuals.plus/asin/B01FO41EVK ; https://manuals.plus/asin/B01FO41EVK.pdf)
- Conrad manual 1406735 (ARR chassis), technical data (https://asset.conrad.com/media10/add/160267/c1/-/GL/001406735ML02/001406735ML02-GL.pdf ; same data in https://www.manualslib.de/manual/343500/Reely-Deathwatcher-Evo.html?page=55):
  - **4WD via cardan (shaft) drive**, with differentials in the front and rear axles. The diff type (gear, ball or spool) is not stated.
  - Independent double-wishbone suspension; adjustable oil shocks with coil springs; ball bearings.
  - Adjustable front toe and front/rear camber; mechanical lowering.
  - **L × W 365 × 190 mm without body; wheelbase 260 mm.**
  - **Weight 800 g** without motor, ESC, servo, receiver, battery, body and wheels.
  - Battery: 2S LiPo 7.4 V hardcase or 6-cell NiMH. Servo: standard size, about 20.5 × 40.5 mm.
- Brushless RTR version, Deathwatcher EVO BL 4WD RtR (https://www.manualslib.de/manual/359868/Reely-Reely-Deathwatcher-Evo-Bl-4Wd-Rtr.html?page=61):
  - **L × W × H 420 × 195 × 135 mm; wheelbase 260 mm; ground clearance 10 mm; about 1275 g without battery.**
  - Tyres 26 × 64 mm; diffs front and rear; adjustable oil shocks.
- **Not published in any source found:** track width, gear ratio (the manual only says to change pinion or spur), chassis plate thickness or alloy, and arm/tower materials. "Aluminium chassis" is the only material stated.
- Price of the 1:10 on-road chassis on digitec: CHF 73.95 (https://www.digitec.ch/en/s1/product/reely-onroad-chassis-110-rc-modella-rtr-ready-to-run-rc-car-8477972). The page shows no specs, so the match to 1406735 is **INFERRED**.
- **Rule fit (INFERRED):**
  - It is a 1:10 **on-road touring car**.
  - Its 190–195 mm width is below the 266.4 mm minimum, and its 365–420 mm length is below the 511.2 mm minimum.
  - 10 mm ground clearance is unusable on slopes or off-road.
  - Wheelbase 260 mm matches the BFMC controller's L = 0.26 m. It is plausibly the BFMC reference platform: the brain repo uses 0.26 m.

---

## 3. Hobbywing QuicRun Fusion SE 1800KV (HW30404317)

**Specs.** Sources: https://www.hobbywing.com/en/products/quicrunfusionse ; leaflet https://cdn.shopify.com/s/files/1/0109/9702/files/QuicRun_Fusion_SE_Leafiet_ENs.pdf ; https://lindinger.at/en/CARS-BOATS/CAR-TRUCK-POWERPLANTS/Motor-Combos/HOBBYWING-Quicrun-Fusion-SE-for-Rock-Crawler-1800kV/9794440

- Integrated motor and ESC, FOC, sensored, for **1/10 rock crawlers**.
- KV **1800** (30404317); a 1200 KV version is 30404318.
- Current **40 A continuous / 120 A peak** (Hobbywing page).
- Input 2–3S LiPo or 6–9 cell NiMH. **4S is not supported.**
- BEC 6 V or 7.4 V at **4 A continuous, 6 A peak**, switch-mode. 7.4 V works only on 3S.
- **Weight 201 g** including wires.
- Size Ø36 × 58.1 mm (540 can). Shaft 3.175 mm, 16.5 mm exposed. 4 poles.
- 14 AWG, 200 mm leads, XT60. IP67.

**Programming**
- LED Program Box: supported. Separate program port, switch-selectable.
- Not supported: SET button, LCD G2 box, LCD PRO, OTA programmer, firmware upgrade.
- Listed settings: drag brake force (8 levels), drag brake rate (9 levels), "smart torque output" (only in RPM/throttle-matching mode), BEC voltage.
- **No current limit, punch or max-forward-force setting is published** in any source found.
- A manuals.plus page titled "QUICRUN Fusion SE" lists 80 A peak, 5 V/2 A BEC and "HW Link app". It contradicts Hobbywing's own page and looks like a generic template, so treat it as unreliable (https://manuals.plus/m/f233772de8a3ab65890e3e8c8c8be3b2d2529e3828e73fafc947c81735499356).

**Other facts**
- Price €84.99 at Lindinger. The LED program card is €13.99 on sale, €14.99 regular.
- Recommended gearing: **not published**. It is a crawler system.

**Torque estimate (INFERRED)**
- Ideal Kt = 9.549/1800 = **0.005305 N·m/A**. Using the rules' apparent 8.30/KV convention: 0.004611 N·m/A.
- At 40 A continuous: 0.212 N·m ideal, 0.184 N·m by the rules' convention. Under 0.2607.
- At 120 A peak: **0.637 N·m** ideal, 0.553 N·m by the rules' convention. **About 2.1–2.4× the 0.2607 N·m cap.**
- Current that reaches 0.2607 N·m: **49.1 A** ideal, 56.5 A by the rules' convention.
- The Fusion SE has no published current limit, so compliance cannot be shown by configuration. A VESC with a separate sensored or sensorless motor allows an exact motor-current limit (e.g. about 49 A for 1800 KV, or about 95 A for 3500 KV ideal).
- No-load speed at 3S 11.1 V: 1800 × 11.1 = 19,980 rpm. At 2S 7.4 V: 13,320 rpm. Low for racing compared with 3500 KV.

**Use in BFMC:** the embedded repo only says "Quicrun ESC (specific model bench-tested by team)". The exact model is not named in the repo.

---

## 4. Servo "DS3017 / DL3017"

- It is the **SRT DL3017 LV digital servo**, not a DSServo product:
  - **17.0 kg·cm at 6.0 V** (15.5 kg·cm at 4.8 V).
  - **0.15 s/60° at 6.0 V** (0.17 s/60° at 4.8 V), no load.
  - Voltage 4.8–6.0 V. Weight 56.0 g. Size 40.7 × 20.5 × 39.5 mm. Metal gears.
  - Price £14.39 (RRP £15.99).
  - Source: https://wheelspinmodels.co.uk/i/srt-dl3017-lv-digital-servo-372826/
- No "DS3017" from DSSERVO/DSPower was found. The DS3218/DS3235 family are 20–35 kg robot servos (DS3235 datasheet: https://hajim.rochester.edu/me/sites/kelley/me240/DS3235-270_datasheet.pdf).
- **INFERRED:** "LV" means the 7.4 V Fusion SE BEC setting must not be used with it. Use the 6 V setting.

---

## 5. Organiser-recommended hardware and prices

### Rule-recommended chassis

| Part no. | Model | L × W × H (mm) | Wheelbase | Track | Clearance | Weight | Motor / ESC | Ratio | Price | Source |
|---|---|---|---|---|---|---|---|---|---|---|
| TRA68086-4 (current 68386-4) | Slash 4x4 VXL | 568 × 296 × 193 | 324 mm | 296 mm | 72 mm | 2.64 kg | Velineon 3500 / VXL-3s | 11.82:1 internal, 32 pitch | 68086-4: AUD $783.97 (discontinued) | https://traxxas.com/slash-4x4-vxl-68386-4 ; https://hobbiesdirect.com.au/products/traxxas-110-slash-4x4-electric-brushless-rc-sct-no-battery-68086-4-14703 |
| TRA6804R | Slash 4x4 Platinum (Low-CG monocoque) | 568 × 296 | 324 mm | 296 mm | – | 2.28 kg | Velineon 3500 / VXL-3s | 11.82:1 | not listed | https://beta.traxxas.com/6804r-slash-4x4-platinum |
| TRA74054-4 | Ford Fiesta ST Rally (brushed) | 535 × – × 206 | 324 mm | 281 mm | 21 mm | 2.77 kg | Titan 12T 550 / XL-5 | 19.69 overall, 48 pitch | $269.95 (discontinued) | https://www.amainhobbies.com/traxxas-ford-fiesta-st-rtr-1-10-4wd-rally-car-tra74054-4/p696016 |
| TRA74276-4 | Fiesta ST Rally VXL | 535 × 281 × 206 | 324 mm | 281 mm | 21 mm | 2.77 kg | Velineon 3500 / VXL-3s | 19.69:1 internal | $429.95 (F1TENTH BOM) | https://traxxas.com/ford-fiesta-st-rally-vxl-74276-4 |

Notes on the table:
- Slash 4x4 VXL accepts 2S/3S LiPo; Traxxas quotes 60+ mph with optional gearing on 3S.
- The 74276-4 battery compartment is 165 × 50 × 23/26 mm and accepts 2S–3S.
- **INFERRED:** both Fiestas (281 mm wide, 535 mm long) are inside the size window. 21 mm clearance is marginal on rough ground.

### Motor
Velineon 3500 (TRA3351/3351R):
- 3500 KV sensorless, Ø36 × 56.1 mm, 248 g, 12 AWG, 3.5 mm bullets (https://cdn.shopify.com/s/files/1/0024/8617/3749/files/TRA-3351R_manual.pdf).
- 10-turn; $72.99, listed as discontinued at AMain (https://www.amainhobbies.com/traxxas-velineon-3500-brushless-motor-10t-3500kv-tra3351/p19229).

### F1TENTH/RoboRacer master BOM
Source: https://docs.google.com/spreadsheets/d/1WT-UdjLTnyrb7CvHcuCxKLnRIN8DWroQ/edit (linked from https://f1tenth.readthedocs.io/en/main/getting_started/build_car/bom.html)

- Fiesta ST Rally VXL $429.95
- 2× Zeee 3S 6000 mAh LiPo $89.99
- Jetson Orin Nano Super (SparkFun 22098) $249.00
- Hokuyo 10LX $1,200.00
- Powerboard (Ambimat) $125.00
- **VESC 6 MkVI (Trampa) $249.75**
- RealSense D435i (optional) $334.00
- Laser-cut deck $20
- McMaster standoffs (94868A009/013/190)
- **Sheet total $3,022.29.** The line items actually sum to $3,220.13.

The build-docs page itself says the build is based on the Slash 4x4 Premium with a Xavier NX, and that the TX2/Fiesta setup is deprecated. The lower-chassis guide removes the XL-5 ESC, the receiver box and the nerf bars, and adds M3 standoffs (https://f1tenth.readthedocs.io/en/main/getting_started/build_car/lower_level_chassis.html).

**INFERRED:** dropping the $1,200 Hokuyo (no LiDAR) frees about 24% of the planned $5,000 cap.

### Bumper parts named in the rules
- TRA7436 foam body bumper for the Rally: 195 mm wide, 23 mm high, CAD 7.98 (https://bigboyswithcooltoys.ca/products/tra7436-body-bumper-foam).
- TRA7437 front skid plate / foam bumper mount for Rally/Slash 4x4: $6.00 (https://nankinhobby.com/products/tra7437-front-skid-plate-foam-bumper-mount-for-rally-slash-4x4).
- **INFERRED:** the 23 mm height means stacking or a custom foam block is needed to reach the ≥5 cm thickness.

### Batteries
- Traxxas 2872X 3S 11.1 V 5000 mAh 25C: $79.95 (list $83.99) (https://vortexhobbies.com/traxxas-5000mah-111v-25c-lipo-tra2872x-p-143943.html).
- 2S 5800 mAh 2843X: listing found (https://www.walmart.com/ip/44494313); price not captured.
- 4S 14.8 V 5000 mAh 2889X: listing found (https://www.walmart.com/ip/Traxxas-2889X-14-8V-5000mAh-4-Cell-LiPo-Long-Battery/241227018).

---

## 6. Structural parts for a custom chassis (Slash 4x4 family)

| Part | Traxxas no. | Price | Notes | Source |
|---|---|---|---|---|
| Suspension arms L/R (front or rear) | TRA3655X | $10 (out of stock) | Hardened plastic, 100 × 45 × 11.5 mm; fits Slash 4x4, Rustler/Stampede 4x4, Rally | https://rcsuperstore.com/traxxas-suspension-arms-for-slash-4x4-stampede-rustler-rally-xo-1 |
| Steering blocks L/R, 6061-T6 aluminium | TRA6837R | $26.95 (list $30.00) | – | https://vortexhobbies.com/traxxas-steering-blocks-6061-aluminum-left-right-tra6837r-p-68887.html |
| Caster blocks, aluminium | TRA6832X | listing only | – | https://www.walmart.com/ip/TRA6832X-Traxxas-Caster-Blocks-Aluminum-Blue-4X4-TRA6832X/37287779 |
| Front diff, complete (Pro-Built) | TRA6788 | $34.95 | 13/37 ring and pinion, steel gears, 30k oil; fits 74054-4, 68086-4, 68077-4 and others; VXL only | https://atlantahobby.com/products/diff-front-complete-4x4-6789 |
| Front diff housings | TRA6881 | listing only | – | https://vortexhobbies.com/traxxas-housings-differential-front-tra6881-p-814.html |
| HD front driveshaft (1) | TRA6851X | $10.00 | Fits Rally, Slash 4x4 Ultimate, Stampede 4x4 | https://www.adrenalinercracing.com/products/traxxas-heavy-duty-front-driveshaft-assembly |
| HD rear driveshaft (1) | TRA6852X | $10.00 | – | https://www.adrenalinercracing.com/products/traxxas-6852x-hd-rear-driveshaft-assembly |
| Steel-spline CV front (2) | TRA6851R | listing only | – | https://hobby-city.com.au/products/traxxas-6851r-2x-driveshafts-front-steel-spline-constant-velocity |
| GTR long shocks, hard-anodised, PTFE, TiN shafts (pair, no springs) | TRA7461X | $36.95 | Fits Slash/Rustler/Stampede/Hoss 4x4 | https://atlantahobby.com/products/shocks-gtr-long-hard-anodized-ptfe-coated-bodies-with-tin-shafts-assembled-2-without-springs |
| Suspension pin set | TRA6834 | listing only | – | https://www.bigboyswithcooltoys.ca/products/tra6834-suspension-pin-set-complete-front-and-rear |
| Chassis, Slash 4x4 (moulded) | TRA6822 | $20.00 | – | https://nankinhobby.com/products/tra6822-chassis-for-slash-4x4 |
| Low-CG chassis conversion kit | TRA7421 | $68.00 (eBay; other listings $72–75) | – | https://www.ebay.com/p/Traxxas-Chassis-Conversion-Kit-Low-CG-Slash-4x4-Tra7421/691268882 |
| GPM 6061-T6 motor plate for Slash 4x4 LCG | – | US$8.01 | – | https://www.ebay.com/itm/404751069123 |
| Aftermarket arms (RPM) | RPM80702 / RPM80704 | listing only | – | https://vortexhobbies.com/rpm-front-rear-arms-for-traxxas-slash-4x4-and-rustler-4x4-blac-rpm80702-p-40073.html |

- The $10 driveshaft prices look low and may be placeholder or clearance listings. Verify before quoting.
- Full aftermarket aluminium or carbon *main* chassis plates for the Slash 4x4: none with a verified price found in this session. **INFERRED:** if needed, design and cut one (§7).

### VESC options

| Option | Voltage | Current | Other specs | Price | Source |
|---|---|---|---|---|---|
| Trampa VESC 6 MkVI | 11.1–60 V (3S–12S) | 80 A continuous / 150 A peak | 3-phase shunts | $249.75 (F1TENTH BOM) | https://fallman.tech/vesc-6-controller |
| Flipsky Mini FSESC6.7 PRO 70A | 14–60 V (rated 4–13S, safe 4–12S) | 70 A continuous / 200 A instantaneous | 5 V/1 A BEC; 67 × 39 × 18.7 mm; 130 g; Flipsky advises staying on factory FW 5.2 | $57.00 (regular $87.00) | https://flipsky.net/products/mini-fsesc6-7-pro-70a |
| Flipsky Mini FSESC4.20 50A | 8–60 V (3–13S) | 50 A continuous / 150 A peak | 67 × 39 × 18.3 mm; 80 g | $72.00 (regular $85.00) | https://flipsky.net/products/mini-fsesc4-20-50a-with-anodized-heat-sink |

**INFERRED:**
- None of these is listed for 2S. A VESC build implies a 3S or 4S drive pack. The FSESC6.7 PRO needs 4S.
- A VESC's motor-current limit is the practical way to enforce the 0.2607 N·m cap.

### Jetson Orin Nano power

- The dev kit ships with a **19 V supply**. The default power mode is "typically 25W", with MAXN SUPER selectable (https://docs.nvidia.com/jetson/orin-nano-devkit/user-guide/latest/quick_start.html).
- Forum answer: any supply "in the range of 9v ~ 20v" (https://forums.developer.nvidia.com/t/orin-nano-dev-kit-input-voltage/251158). The poster is not labelled as NVIDIA staff.
- **INFERRED:** a 3S pack (9.6–12.6 V) or 4S pack (12.8–16.8 V) is inside 9–20 V, but a regulated rail is safer against sag and spikes. A 2S pack (6–8.4 V) needs a boost.

**Converters and power boards**
- DFRobot DFR0946 buck-boost: 6–35 V in, 1.0–33 V out, 5 A out (7 A max in), 90% efficient at 12 V → 19 V/2.5 A, $8.90 (https://www.dfrobot.com/product-2539.html).
- Open-source F1TENTH power board (CTU/CIIRC, A. Pivard):
  - Dual 3S inputs with LM74700 ideal-diode OR-ing.
  - Direct battery output to the VESC (tested at 40 A).
  - TPS51386 5 V/8 A USB rail.
  - TPS25980 e-fuse, 5 A limit, on the 12 V Jetson rail.
  - About half the cost of the original board.
  - Source: https://antoninpvr.github.io/hardware/f1tenth_powerboard
- The original F1TENTH power board (Ambimat) is $125 (BOM above).

---

## 7. Composite manufacturing feasibility (university level, India)

### Cutting cured CF plate
- **Laser cutting is not suitable for cured epoxy CF:**
  - "epoxy is harder to cut than carbon", giving a large heat-affected zone.
  - Laser-cut uncured prepreg "will simply not cure well at the edges".
  - The toxicity of epoxies applies to cured CF.
  - Source: https://xometry.com/resources/sheet/types-of-bad-materials-for-laser-cutting
  - Cured epoxy composites are "not standard jobs for a general-purpose CO₂ cutter" (https://www.mimowork.com/news/co2-laser-materials-to-avoid).
- **CNC router:**
  - Solid-carbide down-cut diamond-pattern, compression, or insert bits.
  - Conductive dust can short CNC electronics; use a P100 respirator, extraction at the cutter, and a HEPA vacuum. No compressed air. Misting or wet cutting optional.
  - Fixture with a vacuum table or tape; take shallow passes.
  - Source: https://global.toolstoday.com/learn/cutting-carbon-fiber-on-a-cnc-tips-safety-bit-selection
  - Easy Composites cuts CF on a Stepcraft 2/840 benchtop router. They say most desktop CNCs hold about ±0.1 mm with a good setup; use a drag knife for raw prepreg; water mist or submerged cutting works well (https://www.easycomposites.co.uk/learning/cutting-carbon-fibre-sheet-on-a-desktop-cnc).
- **Waterjet:** works as an outsourced option. Indian listings range ₹50–₹14,000 per sq ft and ₹3,200–₹4,500 per hour, mostly quoted for metal (https://m.indiamart.com/impcat/waterjet-cutting-services.html).

### Sheet prices
- India (IndiaMART, wide spread):
  - 3 mm: ₹2,600 for 500 × 1000 mm (New Delhi); ₹6,450 for 1500 × 600 mm (Satara); ₹2,680 per piece (Ahmedabad).
  - 2 mm: ₹4,500 for 500 × 500 mm (New Delhi).
  - 4 mm: ₹2,850 for 500 × 500 mm.
  - Source: https://m.indiamart.com/impcat/carbon-fiber-sheet.html
  - Quality and layup are unverified.
- US benchmark, DragonPlate EconomyPlate 3 mm (1/8"), 0/90 twill epoxy:
  - 12 × 12": $96.58 (https://dragonplate.com/economyplate-solid-carbon-fiber-sheet-3mm-x-12-x-12)
  - 24 × 48": $542.60 (https://dragonplate.com/economyplate-solid-carbon-fiber-sheet-3mm-x-24-x-48-2)

### Making your own laminate
- **Wet layup plus vacuum bagging:** Easy Composites starter kit is £70.00 ex VAT, or £312.50 with the EC4 pump (£242.50) (https://www.easycomposites.co.uk/vacuum-bagging-starter-kit).
- **Prepreg (XC110, out of autoclave):**
  - Kit £192.50 ex VAT.
  - Needs an oven holding 120 °C with a vacuum port.
  - Freezer storage at −18 °C; 12-month freezer life; 30-day out-life at 20 °C.
  - Ambient cure is not viable.
  - Source: https://www.easycomposites.co.uk/prepreg-carbon-fibre-starter-kit
- Indian vacuum-pump and consumables suppliers exist (e.g. https://m.indiamart.com/cf-composits/vacuum-pump.html), but prices were not captured.

### Feasibility (INFERRED)
- Buying cured CF plate and CNC-routing or waterjetting it is the realistic path for a 4-person team.
- Wet layup with vacuum bagging is feasible for non-critical covers or decks with a pump costing about ₹20–30k (INFERRED, not sourced).
- Prepreg needs a temperature-controlled oven and a freezer, which is a lab-level investment.
- 6061/7075 aluminium plate cut by waterjet or CNC is a lower-risk alternative for the main plate.
