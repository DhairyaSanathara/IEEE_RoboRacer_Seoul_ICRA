# RR27 fresh start: Traxxas Slash 4x4 VXL Ultimate, simulation first

21 Dec 2026 · prepared for Sd (Vehicle Engineer) · status: DRAFT for review · live version: https://claude.ai/artifact/TrURuSEwUZ7Ed7FxZok7Y9

**What this is.** A clean restart. The only target car is the **Traxxas Slash 4x4 VXL Ultimate (68277-4)**. The BFMC 2026 car is used only as a loose reference. No 3D printing and no physical build in this phase. Every component figure below comes from the maker's page or datasheet (linked). Anything not confirmed by a primary source is marked **VERIFY** or **est.** so nobody has to defend a guessed number in front of the lead.

**How to read it.** Part 1 is the rule box we must fit. Part 2 is the component data. Part 3 is the LiDAR vs two-camera comparison. Part 4 frames the open vehicle questions (chassis, material, CoG). Part 5 is the test-then-build loop for the HPC. Part 6 is what you need to do before anything runs.

---

## Part 0. Two things that changed since the last plan

1. **The organisers' own 3D simulator is now public.** roboracer.ai/3d says the "Reference Simulator is available now", with hilly terrain and a live depth camera. The code is [github.com/f1tenth/roboracer_sim](https://github.com/f1tenth/roboracer_sim) (MIT). It is **MuJoCo / MJX (JAX)**, not Gazebo. It has five tracks (`flat_debug`, `repaired_terrain`, `offroad_3d` with elevation, banking and mixed surfaces, `rock_garden`, `rock_garden_v2`), a car with front steering and four suspension joints, actions `[steering, target_speed]`, PPO and SAC training, and GPU-batched vision (needs a CUDA 13 capable NVIDIA driver). This is the best tool we have for HPC permutation sweeps, because it runs thousands of cars in parallel on a GPU.
2. **The Slash Ultimate's official size equals the rule's nominal size exactly.** Traxxas lists 568 mm long and 296 mm wide ([traxxas.com 68277-4](https://traxxas.com/slash-4x4-vxl-ultimate-68277-4)). The rule is 568 ±10% by 296 ±10%. So the stock chassis already fits. We only have to keep everything we add inside 511-625 mm by 266-326 mm by 400 mm.

The competition-specific rules (track, surface, width, features) are still **"To be announced"** on the [event site](https://icra2027-race.roboracer.ai/competition_rules) as of today. The general rules (v3.2026-draft) are unchanged since 8 Dec.

---

## Part 1. The rule box (General Rules v3.2026-draft)

| Rule | Limit | What it means for the Slash Ultimate |
|---|---|---|
| Width | 296 mm ±10% (266-326) | Stock 296 mm. Body, bumper and mounts must stay under 326. |
| Length | 568 mm ±10% (511-625) | Stock 568 mm. Front foam bumper adds length: keep total ≤ 625. |
| Height | ≤ 400 mm, at all times | Camera mast + signature box must stay under 400 even at full droop. |
| Weight | ≤ 5 kg, fully equipped | Stock 2.28 kg without battery ([Traxxas](https://traxxas.com/slash-4x4-vxl-ultimate-68277-4)), leaving ~2.7 kg for battery, compute, sensors, box, bumper. |
| Motor | One motor, ≤ 0.237 N·m (100 A @ 3500 RPM/V) + 10% | Velineon 3500 is the rules' own recommended motor. |
| Drive battery | ≤ 4S LiPo | Extra batteries for other components are **not limited** (separate compute pack is legal). |
| ESC | No limits (VESC recommended) | |
| Kill switch | Remote, immediate | Must work in every power state. |
| Compute | Onboard only | |
| LiDAR | Allowed: ≤ 40 Hz, angular resolution ≥ 0.125° | Not banned by the rules. |
| Camera | No limits, mono and stereo allowed | |
| GPS / external localisation | Not allowed | |
| Front bumper | Soft, ≥ 5 cm thick, must never fall off | Example parts TRA7436 + 7437 + 7415X. |
| Signature box | 12×12 cm square at every height 10-30 cm, LiDAR-perceivable | Usually a 12×12×20 cm box at the back. |
| Cost | ~US$5,000 cap "from 2027" (estimate) | Retail, no discounts, plus custom-part quotes. |
| Track note | "Due to the car tilting, the sensors might see over the track borders or see the floor." | Important for the LiDAR question below. |

Source: rules text as posted 8 Dec 2026, saved at `master-plan/roboracer-general-rules-3.2026-draft_as-posted-2026-12-08.txt`.

**Torque check, worked out.** An ideal motor's torque constant is Kt = 60 / (2π·Kv). For 3500 Kv that is 0.00273 N·m/A. The cap with +10% is 0.261 N·m, which is about **95 A of motor current**. With a VESC we can set the motor current limit (for example 90 A) and print the setting as proof at inspection. The stock VXL-3s ESC has no adjustable limit, so with it we rely on the motor being the recommended one.

---

## Part 2. Component data (sourced)

### 2.1 Base car: Traxxas Slash 4x4 VXL Ultimate 68277-4

From [traxxas.com](https://traxxas.com/slash-4x4-vxl-ultimate-68277-4):

| Item | Value |
|---|---|
| Length / width / height | 568 / 296 / 193 mm |
| Wheelbase / track | 324 / 296 mm |
| Weight | 2.28 kg (no battery) |
| Ground clearance | 47 mm (centre) |
| Motor | Velineon 3500, sensorless brushless, 3500 Kv, 3.5 mm bullets |
| ESC | VXL-3s, sensorless, waterproof, 12 AWG |
| Servo | 2075R digital, metal gear, waterproof (torque/speed: **VERIFY**, not on the page) |
| Gearing | 11.82:1 internal ratio, 32 pitch |
| Battery bay | 165 × 49.5 × 23 mm (25 mm also listed): 2-3S LiPo or 6-7 cell NiMH |
| Shocks | GTR, PTFE-coated aluminium bodies, TiN shafts |
| Diffs | Sealed, silicone-filled, hardened steel bevel gears |
| Chassis | "Low-CG reinforced monocoque". **Material not named** by Traxxas (generally a moulded composite: VERIFY with Traxxas parts list). Hubs, steering and caster blocks, wheel nuts are 6061-T6 aluminium. |
| Tyres | BFGoodrich Mud-Terrain T/A replica, S1 compound |

### 2.2 Compute: NVIDIA Jetson Orin Nano Super Developer Kit (8 GB)

| Item | Value | Source |
|---|---|---|
| AI performance | 67 TOPS INT8 sparse / 33 dense (Super mode) | [NVIDIA JetPack 6.2 blog](https://developer.nvidia.com/blog/nvidia-jetpack-6-2-brings-super-mode-to-nvidia-jetson-orin-nano-and-jetson-orin-nx-modules) |
| GPU / CPU | 1024 CUDA, 32 Tensor cores @ 1020 MHz; 6× A78 @ 1.7 GHz | same |
| Memory bandwidth | 102 GB/s | same |
| Power modes | 7 W to 25 W, plus MAXN SUPER (uncapped) | same, [dev-kit guide](https://docs.nvidia.com/jetson/orin-nano-devkit/user-guide/latest/) |
| Power input | DC jack 5.5 × 2.5 mm, **9-20 V** | [hardware layout](https://docs.nvidia.com/jetson/orin-nano-devkit/user-guide/latest/hardware_layout.html), [NVIDIA forum](https://forums.developer.nvidia.com/t/jetson-orin-nano-input-voltage/298625) |
| USB | 4× USB 3.2 Type-A 10 Gbps (each dual stack limited to 3 A), 1× USB-C data only | hardware layout |
| Cameras | 2× 22-pin MIPI CSI (CAM0 x2, CAM1 x2/x4) | hardware layout |
| Storage | M.2 Key-M 2280 (PCIe 3.0 x4) + 2230 (x2) | hardware layout |
| Price | US$249 | [CNX Software](https://www.cnx-software.com/2024/12/18/249-nvidia-jetson-orin-nano-super-developer-kit-targets-generative-ai-applications-at-the-edge/) |

Notes. The team's old **Jetson Nano** cannot run JetPack 6 / ROS 2 Jazzy natively, so it is bench-only. The step-up is the **Orin NX 16 GB** module (157 TOPS sparse, 2× the CPU, plus DLA) on the same carrier, if perception load in simulation shows the Nano is too slow. Decide this from the compute-load test (T-07 below), not now.

### 2.3 Microcontroller: STM32 Nucleo-F401RE (owned)

From [st.com STM32F401RE](https://www.st.com/en/microcontrollers-microprocessors/stm32f401re.html): Cortex-M4F at 84 MHz, 512 KB flash, 96 KB SRAM, up to six 16-bit + two 32-bit timers, 3 USARTs, 4 SPI, 3 I2C, one 12-bit ADC, USB 2.0 FS OTG.

Role (unbiased): it is **enough** for servo PWM, wheel-speed capture, ultrasonic UART, battery voltage ADC and a hard safety watchdog (throttle to neutral if the Jetson goes silent). Honest point: if we fit a VESC, the VESC already does motor control, gives speed from ERPM, and can even drive the servo (the F1TENTH reference car has no MCU). Keeping the STM32 is still worth it because the watchdog is independent of Linux and the team already has BFMC STM32 code.

### 2.4 Motor: Traxxas Velineon 3500 (stock, 3351R)

Kv 3500, sensorless, 540 can Ø36 × 56.1 mm, 248 g, 3.5 mm bullets, bearings 5×11×4 mm. Traxxas publishes **no current rating and no shaft size** (measure the shaft). Source: Traxxas 3351R instruction sheet, saved in `motor-datasheets-2026-12-19/`. It is the rules' recommended motor, so it is legal by definition.

### 2.5 ESC: stock VXL-3s vs a VESC

| | Stock VXL-3s | VESC (e.g. Flipsky FSESC 6.7 PRO, Trampa VESC 6) |
|---|---|---|
| Cost | Included | ~US$94 (Flipsky, per 15 Dec list); Trampa: **VERIFY** |
| Speed feedback | None | ERPM → motor speed → wheel speed (through the 11.82:1 ratio). Could replace the hall sensors, or back them up |
| Current / torque limit | Fixed | Settable: printable proof for the torque rule |
| Telemetry | None | Voltage, current, temperature, duty over UART/CAN/USB |
| Control | PWM only | Current, duty, speed and braking control; FOC |
| Rules | OK | "Recommended: VESC" |
| Known issue | | Flipsky 6.7 PRO: product page says 8-60 V, manual says 14-60 V (4S+). **Ask Flipsky before running on 3S, or plan a 4S drive pack.** |

Recommendation: VESC, for the speed feedback and the torque-limit proof. Simulate both (the stock ESC as "no speed feedback" case).

### 2.6 Drive battery

Rule: ≤ 4S LiPo. The battery bay is 165 × 49.5 × 23-25 mm. 3S (11.1 V nominal) is the stock design point. 4S raises top speed by ~33% at the same Kv but also raises heat and current. Pack mass and voltage are sweep variables (Part 5). Exact pack: **pick after the sweep**.

### 2.7 Power distribution and UPS

Two isolated domains, joined at one ground point:

1. **Drive:** drive LiPo → VESC → motor. Servo from VESC BEC or a dedicated servo BEC (the 2075R draw needs **VERIFY**).
2. **Compute:** its own battery → Jetson (9-20 V direct) + 5 V buck for STM32 and sensors. Cameras on Jetson USB 3.

Why isolate: motor current spikes sag the drive pack. If the Jetson shares it, a hard acceleration can brown it out mid-lap.

**UPS: yes or no.** The candidate is the Waveshare UPS Power Module (C): US$24.99, 115 g, 3× 21700 cells in series (not included), input 15-19 V, output = input when plugged in, otherwise battery voltage 9-12.6 V, I2C battery monitoring (INA219), over-charge/discharge/current/short/reverse protection ([wiki](https://www.waveshare.com/wiki/UPS_Power_Module_(C)), [product page](https://www.waveshare.com/product/ai/ups-power-module-c.htm)).

- A UPS **in series with the drive pack** (BFMC style) is the wrong job on this car: it adds mass and a conversion stage to protect against a problem that a separate compute battery removes anyway.
- A UPS used **as the compute battery** is useful: the Jetson stays up in the pits while you swap drive packs and while it charges from the 19 V adapter, and you get battery % on I2C.
- **Risk:** its output falls to 9 V at empty, which is exactly the Orin's lower limit (9 V). Set a software shutdown at ~10 V and check it on the bench.

**Provisional answer: YES, as the compute power source, not as a backup on the drive pack.** Final after the power-budget test (T-08). Nobody on the team should buy it before that test.

The existing BFMC/Bosch power board: use only after its input voltage range and current rating are confirmed from its schematic (**VERIFY**).

### 2.8 IMU

| | BNO085 (owned) | Bosch BMI088 |
|---|---|---|
| Type | 9-axis with on-chip fusion (quaternion, linear accel, gravity) | 6-axis raw, no fusion |
| Range / noise | not on Adafruit page (**VERIFY** in CEVA datasheet) | accel ±3-24 g, 175 µg/√Hz; gyro ±125-2000 °/s, 0.014 °/s/√Hz |
| Rate | | ODR 12.5 Hz - 2 kHz |
| Interfaces | I2C (quirky, Adafruit notes protocol violations; STM32F4 works), UART-RVC | SPI, I2C, 4 interrupts |
| Made for | AR/VR orientation | "Optimised for drones and robotics", vibration robust |
| Sources | [Adafruit](https://learn.adafruit.com/adafruit-9-dof-orientation-imu-fusion-breakout-bno085/overview) | [Bosch](https://www.bosch-sensortec.com/products/motion-sensors/imus/bmi088/) |

Both D435i cameras also carry an IMU. Recommendation: BMI088 near the CoG for the state estimator (raw data at high rate, vibration robust), BNO085 kept as heading reference and spare. Decide with the estimator test (T-05), where IMU noise models are swept.

### 2.9 Ultrasonic: DFRobot URM37 V5 (one owned)

From [DFRobot wiki SEN0001](https://wiki.dfrobot.com/SEN0001): 3.3-5.5 V, 20 mA, 2-800 cm, 1 cm resolution, 1% accuracy, measuring period **< 100 ms** (so ≤ 10 Hz), temperature compensated, UART/PWM/analog/switch outputs, 22 × 51 mm, ~25 g.

Honest role: at 5 m/s the car moves 0.5 m between readings. It cannot help racing. It is useful for low-speed safety, the start grid, reversing and the "stop at the side after a crash" bonus. One sensor is enough.

### 2.10 Cameras: 2× Intel RealSense D435i (owned) vs alternatives

| | RealSense D435i | Stereolabs ZED X Mini |
|---|---|---|
| Baseline | 50 mm | 50 mm |
| Depth range | ideal 0.3-3 m, min-Z 20 cm, accuracy < 2% at 2 m | 0.1-8 m (2.2 mm lens), 0.15-12 m (4 mm) |
| Depth FOV | 87° × 58° | up to 110° × 80° (2.2 mm) |
| Resolution / fps | depth up to 1280×720, up to 90 fps (848×480 @ 90) | 2× 1920×1200 @ 60, 2× 960×600 @ 120 |
| Shutter | global (depth imagers) | global, synchronised |
| IMU | yes | 400 Hz, ±12 g, ±1000 °/s |
| Link / power | USB 3, ~3.5 W (700 mA @ 5 V, D435 datasheet) | GMSL2 (needs a capture card), power over coax |
| Mass / size | 72 g, 90 × 25 × 25 mm | 151 g, 93.6 × 31.8 × 36.7 mm, IP67 |
| Price | US$399 | **VERIFY** |
| Jetson | any (USB) | datasheet lists AGX Orin / Orin NX / Xavier: **Orin Nano support VERIFY** |
| Sources | [RealSense](https://realsenseai.com/products/depth-camera-d435i/), [D400 datasheet](https://www.mouser.com/pdfdocs/Intel_D400_Series_Datasheet.pdf) | [ZED X datasheet](https://www.mouser.com/datasheet/2/1520/StereoLabs_ZED_X_Datasheet-3401328.pdf) |

**Depth error grows with distance squared.** Δz ≈ z² · Δd / (f · B). For a D435i at 848 px wide (f ≈ 447 px), B = 50 mm and an assumed 0.08 px sub-pixel error: ~1.4 cm at 2 m, ~3.2 cm at 3 m, ~13 cm at 6 m. At 5 m/s, 3 m of good depth is only 0.6 s of look-ahead. This is the single biggest limit of the camera-only car, and simulation must test it (T-03, T-04).

Owned layout to test first: one D435i forward (perception, VIO), one D435i rear or side (opponents behind, defending). The rear camera's value is a sweep variable, not a given.

---

## Part 3. LiDAR vs two stereo cameras (unbiased)

The team lead decided on no LiDAR earlier. This section does not assume that decision; it scores both sides against the rules and the 3D track.

### Candidates

| Option | Key data | Source |
|---|---|---|
| A. 2× D435i (owned) | above | above |
| B. 2D LiDAR, Hokuyo UST-10LX | 270°, 0.25° (H01 variant 0.125°), 40 Hz (25 ms), 0.06-10 m (4 m at 10% reflectance), ±40 mm, 10-30 V, 130 g, Ethernet, ~£1,280 | [Hokuyo](https://www.hokuyo-aut.jp/search/single.php?serial=167), [Active Robots](https://www.active-robots.com/ust-10lx.html) |
| C. 3D LiDAR, Unitree L2 | 360° × 96°, 64k pts/s effective, 0.05 m min, 30 m @ 90%, ≤ 2 cm, IMU, 10 W, 230 g, US$419 | [Unitree](https://www.unitree.com/L2) |
| D. 3D LiDAR, Livox Mid-360 | 360° × (-7° to +52°), 200k pts/s, 10 Hz, 0.1 m blind zone, 40 m @ 10%, IMU, 6.5 W, 265 g, 9-27 V, Ethernet, US$749 launch price | [Livox specs](https://www.livoxtech.com/mid-360/specs), [Livox launch](https://www.livoxtech.com/news/mid360_launch) |

### Scoring against what decides this race

| Criterion | Stereo cameras | 2D LiDAR | 3D LiDAR |
|---|---|---|---|
| Legal? | Yes, no limits | Yes (UST-10LX 40 Hz, 0.25° ✓) | Yes (10 Hz ✓) |
| Matches organiser reference car + simulator | **Yes** (both use a stereo depth camera) | No | No (no LiDAR model in the official sim: we would write one) |
| Works on climbs, drops, banking | Yes, sees the 3D surface | **Weak:** a single plane hits the floor going up and sees over walls going down (the rules warn about this) | **Strong** |
| Range accuracy at 5-10 m | Poor (error ∝ z²) | Good to ~10 m on white, 4 m on dark | Good (≤ 2 cm, 30-40 m) |
| Lighting / glare / texture-less surfaces | Sensitive | Immune | Immune |
| Detecting opponents (signature box is designed for LiDAR) | Needs a detector; colour helps | Very good on the box, flat only | Very good |
| Track edge / surface type / colour | **Yes** | No | Intensity only |
| Compute load on Orin Nano | High (stereo, VIO, detection) | Low | Medium (point clouds) |
| Mass / power | 2 × 72 g, ~7 W | 130 g, ~2 W | 230-265 g, 6.5-10 W |
| Cost | Owned (US$798 retail) | ~£1,280 | US$419-749 |
| Team readiness | Owned now, BFMC experience | None | None |

### Verdict

- **2D LiDAR is the wrong sensor for a non-planar track.** It is cheap to rule out: on slopes it measures the ground or the sky. Drop it.
- **The real contest is stereo cameras vs a 3D LiDAR.** A 3D LiDAR wins on geometry, range and lighting. Cameras win on rules alignment, cost, colour, and the fact that the organisers' simulator and reference stack are built around them.
- **Recommendation:** car 1 runs the **two D435i cameras as the primary sensors**, because they are owned, legal, and match the official simulator. But we do **not** decide by opinion: the sweep in Part 5 runs camera-only, camera + Unitree L2, and camera + Mid-360 side by side on the same tracks, and compares lap time, clean-lap count, opponent detection range and failure count. We reserve a mount, 10 W and an Ethernet port for an L2 until the gate on **31 Jan 2027**. If the data shows the 3D LiDAR gains more than an agreed margin (proposal: 5% lap time or 30% fewer failures), we bring it to the lead with the numbers.

---

## Part 4. Open vehicle questions (framed, not answered yet)

Each question gets a test in Part 5 that answers it. Nothing gets bought or made until its test says so.

### Q1. Keep the stock Slash chassis or change it?

- **Option 1 - keep the stock monocoque** (default). It already matches the rule's nominal size exactly, it is designed around the drivetrain, spares are everywhere, and Traxxas calls it "low-CG".
- **Option 2 - aftermarket aluminium or carbon chassis** for the Slash 4x4. Stiffer, sometimes lower; costs money and may change suspension geometry.
- **Option 3 - our own plate chassis** using Slash hard parts. Most freedom, most risk, most work.

What decides it: T-10 (FEA stiffness and strength of stock vs alternatives under our load cases) and T-02 (lap time and stability sensitivity to chassis stiffness and CoG). **Change only if the simulated gain is real and larger than the risk.** For car 1 the starting assumption is keep.

### Q1a. The chassis split: keep, reinforce, or make new in 6061

You asked for the bifurcation before anything is final. There are three real paths. They are not either/or forever: this is an iterative process, and all three go into the simulation as permutations of the same car. Path A is the baseline every other result is compared against.

| | **Path A: keep the stock Slash chassis** | **Path B: stock chassis + our 6061 parts on top** | **Path C: new 6061-T6 plate chassis** |
|---|---|---|---|
| What it is | Stock monocoque as delivered; only our electronics deck, mast, box and bumper are added | Stock monocoque kept; we add a 6061 electronics deck, a chassis brace and the mast base, bolted to existing holes | Our own flat 6061 bottom plate (and a top deck) replaces the monocoque; all Traxxas running gear bolts to it |
| Kept from the Slash | Everything | Everything | Bulkheads, diffs, transmission, centre shafts, suspension arms, hubs, steering, shocks and towers, wheels, motor, servo, battery hold-down idea |
| Made by us | Deck (simplest), mast, box, bumper mount | Deck, brace, mast base, box, bumper mount | Bottom plate, top deck, motor and servo mounts, bulkhead interface plates, battery tray, plus everything in B |
| What it improves | Nothing; the reference | Stiffness, cleaner electronics layout, a little CoG control | Full control of CoG height and mass placement, stiffness, packaging; can lower everything |
| Risks | Electronics packaging may push CoG up | Small; holes and fits must be measured | Biggest: every hole is an interface, geometry errors change suspension behaviour, needs drawings and a machinist, slowest |
| Repair at the race | Traxxas spares anywhere | Same as A | Only our own spares |
| Cost / time | Lowest / fastest | Low / fast | Highest / slowest (machining, iterations) |
| Sim tests that decide it | Baseline for T-02, T-10 | T-02 (CoG, stiffness), T-10, T-11 | T-02 must show a clear lap-time or stability gain, T-10 must show it is at least as strong |

**6061-T6 data** for the FEA ([Wikipedia, 6061 aluminium alloy](https://en.wikipedia.org/wiki/6061_aluminium_alloy)): density 2.70 g/cm³, E ≈ 69 GPa, yield ≥ 240 MPa (typical 270), UTS ≥ 290 MPa (typical 310), fatigue ~97 MPa at 5×10⁸ cycles, and **welding drops nearby strength by ~40%** (design 165 MPa near a weld). So any 6061 part should be machined and bolted, not welded. For comparison runs we also put carbon fibre plate and the stock composite in the same FEA (their data from the actual supplier sheets once chosen).

**Recommended order (iterative):**
1. Now: model Path A exactly from official data (twin v0). Run all component and placement sweeps on it.
2. Run Path B and Path C as variants in the same sweeps (stiffer frame, lower deck, different mass positions). Same tracks, same seeds, same scoring.
3. Gate G3 (14 Feb): pick the path whose gain beats its risk, with numbers. My expectation, to be proven or disproven by the sims: **A or B for car 1**, C only if the CoG gain is large. If C wins, it becomes car 2 while car 1 races on B.

**How the car divides into subsystems** (each one gets its own folder, model, tests and owner):

| # | Subsystem | Parts | Source of truth |
|---|---|---|---|
| 1 | Chassis and structure | monocoque or plate, braces, deck, mast, box, bumper | Path A/B/C above |
| 2 | Suspension and steering | arms, shocks, springs, towers, hubs, servo, linkages | Traxxas parts + measured rates |
| 3 | Driveline | motor, pinion/spur, transmission, centre shafts, diffs, CVDs | Traxxas + Velineon sheet |
| 4 | Wheels and tyres | wheels, tyres, inserts | Traxxas; tyre friction from tests |
| 5 | Power | drive LiPo, compute battery/UPS, VESC, BECs, wiring, kill switch | Part 2.5-2.7 |
| 6 | Compute and control | Jetson Orin Nano, STM32, USB hub, storage, cooling | Part 2.2-2.3 |
| 7 | Sensors | 2× D435i, IMU, URM37, wheel speed, battery voltage, (LiDAR slot) | Part 2.8-2.10, Part 3 |
| 8 | Software | perception, estimation, planning, control, safety | Simulation stack |

### Q3a. Weight balance and placement study

This is the job you described: list every item with its mass, put it somewhere, compute CoG and axle loads, check rollover and the 5 kg limit, then let the sweep move things around to find the best layout. Starting mass list (sourced where marked, **est.** where not):

| Item | Mass | Source |
|---|---|---|
| Slash Ultimate rolling chassis incl. motor, ESC, servo, no battery | 2,280 g | Traxxas |
| Drive LiPo 3S (size within 165 × 49.5 × 25 mm) | ~350-450 g | est., depends on pack |
| Jetson Orin Nano dev kit with heatsink/fan | ~250-350 g | est., weigh it |
| 2× RealSense D435i | 144 g | RealSense / Intel datasheet (72 g each) |
| VESC (Flipsky 6.7 PRO, alu case) replacing the VXL-3s | 380 g (stock ESC removed: weigh it) | Flipsky page |
| UPS (C) board + 3× 21700 cells | 115 g + ~200 g | Waveshare (board); cells est. |
| STM32 Nucleo-F401RE | ~30-40 g | est. |
| IMU, URM37 (25 g), wiring, connectors | ~150-250 g | DFRobot for URM37; rest est. |
| Deck, mast, signature box, foam bumper | ~300-600 g | depends on Path and material |
| **Estimated total** | **~4.2-4.8 kg** | must stay ≤ 5 kg with margin |

The model computes, for every layout: total mass, CoG (x, y, z), front/rear and left/right axle loads, rollover threshold a = g·(t/2)/h, pitch stability on landings, and moment of inertia (yaw response). Variables: battery x position, compute pack position, deck height, mast height and camera positions, box position. The sweep picks the layout with the best lap time that also keeps rollover margin and the 5 kg limit.

### Q2. Which material for what?

| Part | Candidates | Driven by |
|---|---|---|
| Electronics deck | 6061-T6 aluminium, carbon fibre plate, glass-fibre G10, acrylic | Stiffness (camera vibration), mass, crash loads, cost |
| Camera mast | aluminium tube, carbon tube | First natural frequency must stay well above wheel and motor excitation; deflection under 5 g |
| Signature box | cardboard (rule example), corrugated plastic, foam board | Must stay LiDAR-perceivable and light |
| Front bumper | EVA foam, closed-cell PE foam | ≥ 5 cm, must not fall off, energy absorbed |

What decides it: T-10 (static, crash), T-11 (modal), mass in T-02. ANSYS Mechanical with the real material data sheets.

### Q3. How do we improve CoG / CoM?

What we know: rollover starts when lateral acceleration reaches roughly a = g · (t/2) / h, where t is the track at the tyre contact centres and h the CoG height. With t ≈ 250 mm (296 mm outside width minus the tyre, **est.**): h = 80 mm → 1.56 g, h = 100 mm → 1.25 g, h = 120 mm → 1.04 g. A camera mast and a deck add height; the battery and the compute pack are the heaviest movable masses.

What we must find: the stock CoG (measure when the car arrives: four scales for corner weights, then a tilt test for height), and then the best placement of battery, compute, cameras and box. What decides it: T-02 sweep over battery position, deck height, mast height and component placement, scored on lap time, rollover margin on banked turns and landing stability after drops.

### Q4. Other open items

- Steering servo torque and speed (2075R: **VERIFY**), and whether it is fast enough at race speed.
- Tyre choice for the actual surface (unknown until competition rules).
- Gearing (pinion) for 3S vs 4S.

---

## Part 5. Test-then-build loop on the HPC

The rule is simple: **simulate → decide → only then make**. Each loop:

1. **Model** the component or subsystem from datasheet numbers (this document).
2. **Sweep** the variables on the HPC (permutations, see below).
3. **Score** against pass criteria written before the run.
4. **Decide** at a gate, with the numbers in a one-page result sheet.
5. **Validate** later on the bench with the real part. If the bench disagrees with the model, fix the model first, then re-run.

### 5.1 Tool for each job

| Job | Tool | Why |
|---|---|---|
| Learned driver, perception-in-the-loop, mass sweeps of thousands of cars | **Official roboracer_sim** (MuJoCo / MJX, JAX, GPU) | It is the organisers' simulator, batched on GPU, MIT licence |
| Full software stack (ROS 2 nodes, camera drivers, estimator, planner, STM32 bridge) | **Gazebo Harmonic + ROS 2 Jazzy** | The real code runs unchanged; your laptop already has Jazzy + Gazebo 8 |
| Suspension, CoG, landings, rollover in more detail (optional) | Project Chrono (open source, headless, HPC-friendly) or MuJoCo | Better tyre / suspension models; runs in batch |
| Chassis, deck, mast strength and stiffness; drop and crash | **ANSYS Mechanical** (static, modal, transient); LS-DYNA if licensed | Real FEA with material data |
| Cooling of Jetson / VESC in the body (optional) | Ansys Fluent or Icepak | Only if T-08 shows heat is a problem |
| Power budget and battery life | Python model (from datasheets) | Cheap, fast |
| Mass, CoG, axle loads, inertia for every layout | Python model (from the mass list, Q3a), feeds the simulators | Thousands of layouts per second |
| 3D models, meshes, renders, track building | **Blender** (you have it installed): clean and simplify CAD meshes for MuJoCo/Gazebo collision and visual models, build custom 3D tracks and terrain, render the car for reports. Not a physics validator: physics results come from the simulators and ANSYS | Free, scriptable in Python, runs headless on the HPC too |

### 5.2 The test list

| ID | Test | Tool | Answers |
|---|---|---|---|
| T-01 | Digital twin v0 of the stock Ultimate from official dims and masses; check it drives like the real car (once it arrives) | MuJoCo + Gazebo | Baseline for everything else |
| T-02 | Vehicle dynamics sweep: CoG height and position, battery position, deck and mast height, mass, springs/damping, tyre friction, gearing, 3S/4S, motor current limit | roboracer_sim (+ Chrono) | Q1, Q3, battery, gearing |
| T-03 | Sensor-suite sweep: 1 or 2 D435i, positions and pitch, ZED X Mini, + Unitree L2, + Mid-360 | roboracer_sim (depth) + Gazebo (LiDAR models) | Part 3 decision |
| T-04 | Perception robustness: lighting, texture, dust, camera noise, frame drops, latency 30-120 ms | Gazebo + roboracer_sim | Is camera-only safe enough? |
| T-05 | State estimation: VIO + IMU + wheel speed, IMU choice (BNO085 / BMI088 noise models), hall vs VESC ERPM | Gazebo / ROS 2 bags | IMU, speed sensing |
| T-06 | Head-to-head with 2-4 cars: detection range, overtakes, crashes | Gazebo multi-agent | Rear camera value, 3D LiDAR value |
| T-07 | Compute load: run the stack on an emulated Orin Nano budget, then on the real Orin | Gazebo + Orin bench | Orin Nano vs Orin NX |
| T-08 | Power budget: Jetson mode, cameras, sensors, servo, VESC; runtime per pack; brownout margins | Python | UPS yes/no, battery sizes |
| T-09 | Fault injection: camera unplug, Jetson freeze, STM32 watchdog, kill switch, low battery | Gazebo + bench | Safety chain works |
| T-10 | FEA: stock chassis vs alternatives, deck and mast materials, under 5 g bump, 3 g landing, 30 km/h frontal hit (load cases to be agreed) | ANSYS Mechanical | Q1, Q2 |
| T-11 | Modal: camera mast and deck natural frequencies vs motor and wheel excitation | ANSYS Mechanical | Q2, depth image quality |

### 5.3 How the permutations run (so the HPC is used well)

A full factorial blows up fast: 10 variables × 4 levels each = over a million runs. So we run it in stages:

1. **Screening:** Latin-hypercube or fractional-factorial design over all variables, ~2,000-5,000 runs, to find which variables matter.
2. **Sensitivity:** Sobol indices on the screening data. Keep the 3-5 variables that explain most of the lap-time and failure variance.
3. **Full factorial** on those few variables only (e.g. 4 variables × 5 levels = 625 configurations × 10 random seeds × 3 tracks ≈ 19,000 runs). Batched MJX on one GPU node runs this in hours (to be measured on the actual HPC).
4. **Robustness:** Monte Carlo on the best 5 configurations: friction ±20%, mass ±5%, sensor noise and latency, random opponents.
5. **Gate:** one-page result per decision.

Every run writes the same record: config hash, seed, track, lap times, clean consecutive laps, wall contacts, rollovers, max roll/pitch, opponent detection range, compute load, energy used. One results table, so any decision can be traced back to the runs behind it.

Jobs are packaged as containers (Apptainer/Singularity on most HPCs) so the same image runs on the laptop, the cloud and the HPC. Sweep configs live in the repo as YAML, one file per test.

### 5.4 Gates (dates fit registration ~4 Feb and the video + priced hardware list by mid-March)

| Gate | Date | Decides |
|---|---|---|
| G0 | 31 Dec 2026 | HPC access works, containers build, T-01 twin drives in both simulators |
| G1 | 17 Jan 2027 | T-02 / T-08 done: battery, gearing, CoG targets, UPS yes/no |
| G2 | 31 Jan 2027 | T-03 to T-07 done: final sensor suite (LiDAR or not), Orin Nano vs NX, IMU. **BOM v1 frozen** |
| G3 | 14 Feb 2027 | T-10 / T-11 done: chassis keep/change, deck + mast material. Then (and only then) make parts |
| G4 | early Mar 2027 | Full-stack SIL + bench HIL pass → record the autonomous video |

---

## Part 6. What you need to do before anything runs

**Nothing runs on the HPC until Sd says go.** Sd first settles the plan with the team, so the car is built by the team, not by one assistant. This is the checklist to have ready when that happens.

### 6.1 HPC (blockers)

1. **How I reach it.** Tell me which of these works at the university:
   - (best) Claude Code installed on an HPC login node, started as a Remote Control session, or
   - SSH from your laptop to the HPC (then I drive it through your laptop): I need the hostname, whether a VPN is needed, and that your SSH key login works from the laptop.
2. **Permission** from the HPC admin for automated job submission by an AI agent on your account, and any rules on data and licences.
3. **Specs:** scheduler (SLURM or PBS?), partitions, GPU model and count per node, NVIDIA driver version (the official simulator's vision needs a **CUDA 13** capable driver), CPU cores and RAM per node, wall-time limit, storage quota and scratch path.
4. **Software:** are containers allowed (Apptainer/Singularity)? Is internet open on login and compute nodes (pip, GitHub, Docker Hub)? Python 3.13 available or installable?
5. **Licensed tools:** ANSYS version and products (Mechanical, LS-DYNA, Fluent/Icepak), licence server, whether batch (non-GUI) runs are allowed, how many licence seats. Same for MATLAB if available.

### 6.2 Decisions only you or the lead can make

1. Agree the pass criteria (e.g. the 5% lap time / 30% failure threshold for adding a 3D LiDAR).
2. Agree the load cases for FEA (bump g, landing g, crash speed).
3. Whether the Flipsky VESC question goes to Flipsky now (3S vs 4S).

### 6.3 When the car arrives (measuring, not building)

Weigh it, measure corner weights and CoG height, caliper the motor shaft and mounting points, measure spring rates and suspension travel. These numbers calibrate the twin (T-01). Without them every sim result carries a "model only" warning.

---

## Appendix A. Things marked VERIFY (keep this list short and closed)

1. Slash chassis material (Traxxas parts list).
2. 2075R servo torque, speed and current.
3. Velineon shaft diameter (measure) and safe continuous current.
4. Flipsky FSESC 6.7 PRO minimum voltage (8 V or 14 V).
5. Trampa VESC 6 current price and specs (product page did not load).
6. ZED X Mini on Orin Nano (capture card support) and price.
7. BNO085 noise and rate figures (CEVA datasheet).
8. BFMC/Bosch power board input range and current rating.
9. Competition rules (track, surface, width, features): still "To be announced".

## Appendix B. Sources

- Rules: [General rules as posted](https://icra2027-race.roboracer.ai) (saved copy in repo `planning/master-plan/`), [competition rules page](https://icra2027-race.roboracer.ai/competition_rules), [roboracer.ai/3d](https://roboracer.ai/3d), [official simulator](https://github.com/f1tenth/roboracer_sim)
- Car: [Traxxas 68277-4](https://traxxas.com/slash-4x4-vxl-ultimate-68277-4)
- Compute: [NVIDIA JetPack 6.2 Super mode](https://developer.nvidia.com/blog/nvidia-jetpack-6-2-brings-super-mode-to-nvidia-jetson-orin-nano-and-jetson-orin-nx-modules), [Orin Nano dev kit guide](https://docs.nvidia.com/jetson/orin-nano-devkit/user-guide/latest/), [hardware layout](https://docs.nvidia.com/jetson/orin-nano-devkit/user-guide/latest/hardware_layout.html), [input voltage thread](https://forums.developer.nvidia.com/t/jetson-orin-nano-input-voltage/298625), [price](https://www.cnx-software.com/2024/12/18/249-nvidia-jetson-orin-nano-super-developer-kit-targets-generative-ai-applications-at-the-edge/)
- MCU: [ST STM32F401RE](https://www.st.com/en/microcontrollers-microprocessors/stm32f401re.html)
- UPS: [Waveshare UPS (C) wiki](https://www.waveshare.com/wiki/UPS_Power_Module_(C)), [product](https://www.waveshare.com/product/ai/ups-power-module-c.htm)
- IMU: [Adafruit BNO085](https://learn.adafruit.com/adafruit-9-dof-orientation-imu-fusion-breakout-bno085/overview), [Bosch BMI088](https://www.bosch-sensortec.com/products/motion-sensors/imus/bmi088/)
- Ultrasonic: [DFRobot URM37](https://wiki.dfrobot.com/SEN0001)
- Cameras: [RealSense D435i](https://realsenseai.com/products/depth-camera-d435i/), [Intel D400 datasheet](https://www.mouser.com/pdfdocs/Intel_D400_Series_Datasheet.pdf), [ZED X / X Mini datasheet](https://www.mouser.com/datasheet/2/1520/StereoLabs_ZED_X_Datasheet-3401328.pdf)
- LiDAR: [Hokuyo UST-10LX](https://www.hokuyo-aut.jp/search/single.php?serial=167), [Active Robots price](https://www.active-robots.com/ust-10lx.html), [Unitree L2](https://www.unitree.com/L2), [Livox Mid-360 specs](https://www.livoxtech.com/mid-360/specs), [Mid-360 launch price](https://www.livoxtech.com/news/mid360_launch)
- Motor / ESC: Traxxas 3351R sheet and Flipsky manuals, repo `vehicle-kb/` and project files `motor-datasheets-2026-12-19/`
