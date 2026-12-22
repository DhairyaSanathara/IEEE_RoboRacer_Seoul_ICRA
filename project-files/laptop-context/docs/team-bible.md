# RoboRacer 2027 Team Bible

2026-11-07 · @Dhairya Sanathara

## 0. How to use this bible

The winning formula at RoboRacer is not one clever algorithm: it is a reliable car, an accurate map and localizer, a time-optimal racing line, a well-identified vehicle model, a controller that tracks that line at the limit, and an overtaking stack that passes the mandatory obstacle test at race speed. Every section below serves one of those six things.

This document runs from Phase 0 (nothing bought, nothing learned) to the podium at a 2027 event. It is written so that any one member can pick up any workstream and execute it alone, step by step. The three-person role split is in Section 11.

**How to read it**

1. Sections 1 and 12 (rules and safety) are mandatory reading for every member before touching the car.
2. Sections 2 to 8 are the engineering reference. Read them once end to end, then return to the one matching your current phase.
3. Section 9 is competitive intelligence on the teams that win and how to beat them.
4. Sections 10 and 11 are the learning roadmap and the week-by-week plan with the 1,000+ hour training and testing budget.
5. Section 13 is the race-week playbook. Print it.

**Confidence legend used throughout**

| Tag | Meaning |
|---|---|
| [RULE] | Quoted or paraphrased from an official RoboRacer rules page, with the edition named |
| [SOURCE] | From a paper, repository or team report that is linked |
| [VERIFY] | Likely true but changes between events, or could not be confirmed from an official page. Re-check against the rules of the exact 2027 event you enter |
| [RECOMMEND] | Our engineering recommendation, not a fact from a source |

**Source policy.** The rules change every event. Rules are published per event (for example the 24th competition at ICRA 2025, dated 2025-02-03) and the canonical ruleset lives in the [f1tenth/roboracer_rules](https://github.com/f1tenth/roboracer_rules) repository. Nothing in this bible replaces the rules page of the event you register for. When the 2027 rules are published, diff them against Section 1 line by line and update this document the same day.

**Naming.** F1TENTH was renamed RoboRacer in 2024 to 2025. GitHub organisations, documentation and papers still use "F1TENTH"; treat the two names as the same platform and community.

## 1. The competition: rules, inspection and what is uncertain

To win you must do three things in order: pass inspection on day one, score high in time trials (fast lap plus many consecutive clean laps), and survive a head-to-head bracket where reliability and a working overtake decide most races. The 2026 draft rules also announce a production-cost cap of about $5,000 starting in 2027, which shapes the whole hardware plan.

### 1.1 What RoboRacer is

RoboRacer (formerly F1TENTH) is an international autonomous racing competition for 1:10-scale cars, run by the Roboracer Foundation and usually co-located with IEEE conferences (ICRA, IROS, CDC, IV, VTC). Events are numbered; the 24th ran at ICRA 2025 in Atlanta, the 27th at ICRA 2026 in Vienna, the 30th at IEEE VTC2026-Fall in Boston (6 to 9 September 2026) and the 31st at IROS 2026 in Pittsburgh (27 to 30 September 2026). A virtual Sim Racing League runs alongside on the [AutoDrive Ecosystem](https://autodrive-ecosystem.github.io/competitions/roboracer-sim-racing-icra-2026/). [SOURCE: [VTC2026 site](https://vtc2026-race.roboracer.ai/), [IROS2026 site](https://iros2026-race.roboracer.ai/), [ForzaETH ICRA 2026 report](https://www.forzaeth.ch/blog/icra_26/)]

Scale of the field: ICRA 2024 had about 18 to 19 teams, ICRA 2025 had 25 teams, and ICRA 2026 had 36 teams and 183 participants on a 40 m by 20 m track with a bridge in the middle. Smaller events (VTC 2026 listed 7 teams) are a realistic place for a first podium. [SOURCE: [TU Wien report](https://www.tuwien.at/inf/scuderia-segfault/news-detail/autonomous-grand-prix-atlanta/), [ForzaETH blog](https://www.forzaeth.ch/blog/)]

**No 2027 event page was published as of 2026-11-07.** [VERIFY] Pick the target event as soon as roboracer.ai lists 2027 races; ICRA 2027 (typically May/June) and IROS 2027 (typically Sept/Oct) are the likely large events.

### 1.2 Vehicle rules: two editions side by side

The ruleset evolves. The table compares the published [ICRA 2025 rules (24th competition, dated 2025-02-03)](https://github.com/f1tenth/roboracer_rules) with the [VTC 2026 rules page ("Version 3.2026-draft")](https://vtc2026-race.roboracer.ai/rules.html). Design to the stricter of the two unless the 2027 rules say otherwise.

| Item | ICRA 2025 rule [RULE] | VTC 2026 draft rule [RULE] | Design target for 2027 [RECOMMEND] |
|---|---|---|---|
| Chassis | 1:10 Traxxas recommended; any chassis within 15% of Traxxas dims: 238 to 341 mm wide, 454 to 654 mm long; 2WD or 4WD | Width 296 mm ± 10% (about 266 to 326 mm), length 568 mm ± 10% (about 511 to 625 mm), height ≤ 400 mm, weight ≤ 5 kg; Traxxas TRA74054 / TRA6804R / TRA68086 recommended | Traxxas Slash 4x4 based, inside the 10% band, ≤ 4.5 kg with bumpers and box |
| Compute | Any unit that fits; all computation onboard | No limit; all computation during the race must be onboard | Jetson Orin NX 16 GB or Intel NUC class |
| LiDAR | Hokuyo UST-30LX or lower spec: 30 m range, 40 Hz, 0.125° | Planes and range not limited; scan rate ≤ 40 Hz; angular resolution ≥ 0.125° | Hokuyo UST-10LX (40 Hz, 0.25°) or UST-30LX |
| Camera | Mono and stereo allowed | Other sensors unrestricted but must be in the hardware list | Optional; do not depend on it for the core race |
| Motor | One brushless motor, Velineon 3500 kV or lower power/torque | Electric, single drivetrain motor, torque ≤ 0.237 N·m (100 A at 3500 RPM/V) + 10% | Velineon 3500 kV or a sensored equivalent at or below this torque |
| Battery | Motor powered by at most one 4S pack; capacity unlimited | Up to 4S LiPo for the motor; other batteries unlimited | 4S 5000+ mAh hard-case LiPo, separate compute battery optional |
| External localisation | Indoor GPS (e.g. Marvelmind) not allowed | GPS and similar indoor solutions not allowed (organisers may use them) | LiDAR + odometry + IMU only |
| Timing transmitter | 8 × 12 cm free spot on the front half, nothing on top | Not stated | Keep the spot anyway |
| Kill switch | Remote emergency stop must be demonstrated | Transmitter must have a kill switch | Hardware deadman on the joystick plus a software e-stop |
| Front bumper | Soft, ≥ 5 cm of soft material, must not fall off (e.g. TRA7436 + TRA7437 + TRA7415X) | Soft, ≥ 5 cm thick, must not fall off | Foam bumper, bolted, 6 cm |
| Rear bumper | At least as high as the front | Not stated | Fit one |
| LiDAR signature | Occupy ≥ 12 × 12 cm at every horizontal plane 10 to 30 cm above ground; usually a 12 × 12 × 20 cm non-reflective box at the back | Same, "at all times" | Matte cardboard or 3D-printed box, 13 × 13 × 21 cm |
| Cost | Not limited | Not limited now; "Starting from 2027, it will be limited to ~ 5000$" (current estimate) | Keep a priced BOM under $5,000 from day one |

**Uncertain items to re-check in the 2027 rules [VERIFY]:** how the $5,000 cap is counted (list price vs paid, whether spares and laptops count); whether the kV rule or the torque rule applies; whether a rear bumper and the transmitter spot remain; and the exact tire and "vehicle parameters" sections, which the VTC page has but our fetch did not detail.

### 1.3 Event format

**Qualification and inspection.** Registration requires a video of the car driving autonomously (ICRA 2025: at least 1 minute without human intervention). IROS 2026 also required a hardware list before the event. Inspection happens on day one; replacing motor, battery, LiDAR or chassis triggers re-inspection, and a spare car must also be inspected. [RULE ICRA 2025, IROS 2026 timeline]

**Practice.** ICRA 2025 had a day of 10-minute booked slots and a day of shared open practice (about 4 hours per group). A car left stationary on track for more than 5 minutes gets the team flagged; three flags is disqualification. A dedicated mapping slot is provided. [RULE ICRA 2025]

**Time trials.** Two heats by default, each about 5 minutes, with a practice hour between. You may reconfigure between heats and during a heat only while the car stands still. Scoring is points for rank in fastest lap plus points for rank in consecutive uninterrupted laps, summed; ties break on laps. Touching walls is not penalised; moving a wall ("crashing") costs the time to reset the car and repair the track. You must finish one clean lap to qualify at all. [RULE ICRA 2025, VTC 2026]

**Head-to-head.** Two cars on track (IROS 2026 described a 4-car knockout, so check per event). ICRA 2025: double-elimination seeded by time trials, then a Final Four single elimination; each race best of three rounds; first to 20 laps wins; side-by-side starts 30 cm apart, sides alternate. VTC 2026 lists both single elimination (up to three heats) and double elimination (single heat) and leaves the choice to the event. [RULE]

**Obstacle test.** ICRA 2025 required each team, before every head-to-head race, to pass an obstacle at race speed with unchanged race code; stopping does not count. Qualifying for head-to-head also required one lap around static and dynamic obstacles up to 35 × 32 × 30 cm. A team that fails may race only if it never overtakes. [RULE ICRA 2025] This makes a robust overtaking planner mandatory, not optional.

**Conduct.** No deliberate crowding or abnormal direction changes; yellow flag per warning, three warnings is disqualification. After a car-to-car crash the at-fault car restarts 2 m behind (3 m if the victim autonomously detected the crash and stopped on the side). No reconfiguration during a race except after a crash. Flags: checkered, red, yellow, black, green. [RULE ICRA 2025]

**People and conduct.** At most 4 team members inside the race space; one unique car per team; teams from one lab may not share code or hyperparameters at the event; no national flags. Top-3 teams are encouraged to open-source their code. [RULE ICRA 2025]

### 1.4 Track environment to design for

- Floors are flat and often reflective or dusty; LiDAR beams can bounce off the floor and depth cameras struggle. [RULE ICRA 2025]
- Borders are air ducts of about 33 cm diameter with gaps the LiDAR sees through; some sections deliberately have holes. [RULE ICRA 2025]
- Width is at least 120 cm (four car widths) everywhere, with choke points, hairpins, long straights and wide corners. [RULE ICRA 2025]
- Walls move when hit, so the map drifts during the day. Your localizer must tolerate it. [RULE ICRA 2025]
- Grip varies by venue: grippy carpet at IROS 2024, dusty low-friction floors at CDC 2024 and IV 2025, mixed concrete and carpet plus a bridge at ICRA 2026. [SOURCE: ForzaETH reports] Plan to re-identify tires on site.

### 1.5 Fees and logistics (2026 reference points)

- VTC 2026: $50 per team, conference access included; registration opened 6 April, closed with the video on 1 September for a 6 September event. [SOURCE: [VTC registration](https://vtc2026-race.roboracer.ai/registration.html)]
- IROS 2026: discounted conference rate of $300 per person with a code sent to registered teams; first 10 teams on site got a $500 subsidy. [SOURCE: [IROS registration](https://iros2026-race.roboracer.ai/registration.html)]
- Travel: LiPo batteries must fly in carry-on under airline watt-hour limits (Section 12). Budget for 4 people, a spare car's worth of parts and a pit kit.
- Community: the Roboracer-teams Slack is the official channel for each event; join it as soon as you register.

## 2. Vehicle hardware: bill of materials and build

Build the reference car first, not an exotic one: a Traxxas Slash 4x4 chassis, a Hokuyo UST-10LX, a VESC with built-in IMU, a Velineon 3500 motor on 4S, and an x86 or Jetson computer. This is essentially what the most successful open-source team races with, and their whole car came to about $5,000. [SOURCE: [ForzaETH paper, Sec. 3.1 and Table 1](https://arxiv.org/html/2403.11784v2)] Your advantage will come from tuning, tires and software, not from parts nobody else has.

### 2.1 What a podium car looks like (ForzaETH reference)

| Subsystem | ForzaETH part [SOURCE] | Notes |
|---|---|---|
| Chassis | Traxxas TRAX68086-4 (Slash 4x4), stripped to frame, axles, suspension, actuator, bumpers | Acrylic plate carries the autonomy parts |
| Suspension | Traxxas Rustler VXL aluminium shocks | Lower centre of gravity |
| Tires | ARRMA dBoots Hoons 42/100 2.9 Belted, "Gold" (siped) | Tires are a major lap-time lever |
| Computer | Intel NUC 10, Core i5-10210U, 32 GB RAM | No GPU needed for their stack |
| LiDAR | Hokuyo UST-10LX, 270°, 10 m, 40 Hz | Within all rule editions |
| Motor controller | Trampa VESC 6 MkIV with built-in IMU (Bosch BMI160, 50 Hz) | IMU used for yaw rate |
| Motor | Traxxas Velineon 3500 kV, about 300 W | The rule reference motor |
| Battery | Traxxas 2827X 5000 mAh LiPo | 4S max for the drive motor |
| Power | Murata UWE-12/10-Q12N-C board regulating 12 V for NUC and LiDAR | Isolates compute from motor transients |
| Extras | Arduino Micro driving an LED ring that shows the state-machine mode | Very useful for debugging at a glance |
| Cost | About $5,000 total | Right at the announced 2027 cap |

### 2.2 Recommended BOM for this team

Prices are approximate list prices in USD seen in 2025 to 2026 and must be re-quoted before ordering [VERIFY]. The official master BOM is a Google Sheet linked from the [RoboRacer build docs](https://github.com/f1tenth/f1tenth_doc/blob/main/getting_started/build_car/bom.rst); its current reference is a Traxxas Slash 4x4 Premium with an NVIDIA Jetson Xavier NX, with ROS 2 Humble on JetPack 5+. [SOURCE: f1tenth_doc]

| # | Item | Recommended part | Qty | Approx. USD [VERIFY] | Why |
|---|---|---|---|---|---|
| 1 | Chassis | Traxxas Slash 4x4 VXL or Ultimate (e.g. 68086-4) | 1 | 550 to 700 | Rule reference, huge spare parts supply |
| 2 | LiDAR | Hokuyo UST-10LX (Ethernet) | 1 | 1,200 to 1,400 (seen Nov 2026) ([Acroname](https://acroname.com/products/R359-UST-10LX.html), [RobotShop](https://www.robotshop.com/products/hokuyo-ust-10lx-h01-scanning-laser-rangefinder)) | 40 Hz, 0.25°, within rules; UST-30LX only if budget allows |
| 3 | Computer | Jetson Orin NX 16 GB on a carrier, or a used Intel NUC i5/i7 with 32 GB | 1 | 500 to 1,000 | Orin gives a GPU for learning and vision; NUC is simpler for ROS |
| 4 | Motor controller | VESC 6 MkVI (Trampa) or a VESC-firmware equivalent with IMU and servo output | 1 | 250 to 300 | Speed control, odometry, IMU |
| 5 | Motor | Velineon 3500 kV (stock with VXL) | 1 | included | Rule reference motor |
| 6 | Drive battery | 4S (14.8 V) hard-case LiPo, 5000 mAh+, EC5/XT90 | 3 | 100 to 150 each | One in car, one charging, one cooling |
| 7 | Power board | Isolated 12 V and 5 V DC-DC (e.g. official power board or Murata module) | 1 | 40 to 80 | Clean power for compute and LiDAR |
| 8 | Platform deck | Laser-cut acrylic or carbon plate, standoffs (official .dxf) | 1 | 30 to 80 | Mounts autonomy parts |
| 9 | Teleop | Logitech F710 wireless gamepad | 2 | 40 each | Deadman and manual drive |
| 10 | Wi-Fi | Dual-band USB or M.2 Wi-Fi plus a travel router for the pit | 1 | 80 | Telemetry only; never in the control loop |
| 11 | Bumper | Traxxas TRA7436 + TRA7437 + TRA7415X or 6 cm foam equivalent; rear bumper | 1 | 40 | Mandatory for practice and head-to-head |
| 12 | LiDAR box | 12 × 12 × 20 cm matte box (print or cardboard), bolted at rear | 2 | 10 | Mandatory LiDAR signature |
| 13 | Tires | 2 to 3 compounds of 2.8"/2.9" belted tires | 3 sets | 40 to 60 per set | Grip is surface-dependent; test on venue-like floors |
| 14 | Charger | Smart balance charger, LiPo bags, voltage checkers | 1 | 150 | Safety (Section 12) |
| 15 | Spares | Servo, spur and pinion gears, driveshafts, steering links, A-arms | kit | 200 | ForzaETH broke a servo and driveshaft in one CDC 2024 collision [SOURCE] |
| 16 | Optional | Intel RealSense D435i/D455 or a global-shutter mono camera | 1 | 300 to 450 | Vision research, VIO (ForzaETH's ROS 2 stack supports a D455 with Basalt VIO) [SOURCE] |

**Budget rule [RECOMMEND]:** keep a live spreadsheet of every part on the car with price paid and list price. If the ~$5,000 cap is confirmed for 2027, you must be able to show it at inspection. The car above lands around $3,000 to $4,000 depending on compute and LiDAR choice, leaving margin for a second car built from spares.

### 2.3 Build sequence (official guide, condensed)

The official build guide is in [f1tenth_doc/getting_started/build_car](https://github.com/f1tenth/f1tenth_doc/tree/main/getting_started/build_car). Order of work:

1. **Lower-level chassis.** Remove body, stock ESC and receiver (keep the servo), remove the battery hold-down, fit standoffs, mount the VESC, connect motor phases and the battery via the correct adapter. Use thread-locker on metal-to-metal screws. Tools: M5 hex key, M3 / M2.5 / M2 keys from the kit, T3 Torx.
2. **Autonomy elements.** Mount the power board, computer, LiDAR and Wi-Fi on the laser-cut platform deck.
3. **Upper-level chassis.** Fix the deck to the standoffs (three M3 × 10 mm screws), route LiDAR, USB and power cables. Keep every cable away from the driveshaft. [SOURCE]
4. **Wiring checks before first power.** On the Hokuyo cable, BROWN is power and BLUE is ground; reversing them destroys the LiDAR. On the servo PPM cable, brown is ground and goes to the servo's black wire. Reversing battery polarity can start a fire. [SOURCE: f1tenth_doc warnings]
5. **VESC firmware and configuration** (about 1 hour, wheels off the ground on a stand): install VESC Tool, flash the latest default firmware, enable servo output (App Settings, General, Write App Configuration), load the motor XML, run FOC detection, set open-loop hysteresis and time to 0.01, tune the speed PID with step responses between 2,000 and 10,000 RPM. [SOURCE: [firmware_vesc.rst](https://github.com/f1tenth/f1tenth_doc/blob/main/getting_started/firmware/firmware_vesc.rst)]
6. **Computer setup.** Flash JetPack via NVIDIA SDK Manager (Jetson) or Ubuntu 22.04 (NUC), install ROS 2 Humble, set udev rules, build the F1TENTH driver stack, configure the LiDAR IP. [SOURCE: f1tenth_doc]
7. **Manual driving, then odometry calibration** (`drive_manual`, `drive_calib_odom`): calibrate ERPM-to-speed gain and servo offset and gain until commanded and measured speed and curvature match.

### 2.4 Hardware upgrades that win races [RECOMMEND unless cited]

- **Tires and suspension first.** ForzaETH changed tires and shocks and runs on-site tire identification; low grip on dusty floors hurt them at CDC 2024 and IV 2025. [SOURCE] Test three compounds on a polished concrete or vinyl floor similar to convention centres.
- **Low, centred mass.** Mount the battery and computer as low as possible; target total mass 3.5 to 4.5 kg.
- **Rigid LiDAR mount.** Any flex shows up as localisation noise. Mount it level, as low as the 10 to 30 cm opponent detection band allows, with nothing blocking the 270° field of view.
- **Steering.** A faster, metal-gear servo reduces delay in the steering loop; identify its real response with a step test.
- **Status LEDs** for mode, localisation health and battery.
- **Kill switch you can trust.** Joystick deadman plus a software e-stop, both demonstrated at inspection.
- **Second car.** Build a second identical car by Phase 3 so testing continues when one is broken; only one may be on track at the event, and both must pass inspection. [RULE]

## 3. Software system architecture

Use a classical Sense–Think–Act pipeline on ROS 2 Humble, built so every module can be swapped and every message is logged. This is the shape every podium team we found uses: ForzaETH's open-source stack is organised exactly into state estimation, perception, planning, state machine, control and system identification packages. [SOURCE: [ForzaETH race_stack](https://github.com/ForzaETH/race_stack)] Learning-based components are add-ons on top, not the foundation.

[embedded: race stack architecture · 10 runtime nodes, 1 offline pipeline]

Scan and odometry feed localisation; the tracker and state machine decide the mode; the planner and controller produce a command that only reaches the VESC after the safety gate. The racing line and tire tables are computed offline during practice and loaded at launch.

### 3.1 Design principles [RECOMMEND]

1. **One process per concern, C++ for the hot path.** Localisation, opponent detection and the controller in C++ (or numba/JAX-free Python only if profiled under budget). ForzaETH used Python and C++ with C++ for latency-critical nodes. [SOURCE]
2. **Everything in the Frenet frame.** After localisation, convert pose to (s, d): progress along the racing line and lateral offset. Planner, tracker and state machine all reason in (s, d); this is how ForzaETH's stack works. [SOURCE: ForzaETH paper Sec. 3.4.1]
3. **Latency budget, end to end, under 30 ms** from scan timestamp to command. LiDAR runs at 40 Hz (25 ms period), so the stack must finish inside one scan. ForzaETH's perception took 6.39 ms. [SOURCE] Measure it with message timestamps, every run.
4. **Deterministic launch.** One launch file per mode: `mapping`, `planning`, `time_trial`, `head_to_head`, `sim`. Parameters in YAML per car and per track. ForzaETH's `stack_master` package is a good template. [SOURCE: [stack_master README](https://github.com/ForzaETH/race_stack/blob/ros2-humble/stack_master/README.md)]
5. **Containerise.** Build the stack in Docker for both laptop and car so "works on my machine" never happens. The ForzaETH stack ships a devcontainer and docker-compose file. [SOURCE]
6. **Middleware.** ForzaETH's ROS 2 branch runs `rmw_zenoh` to stream topics to a pit laptop. [SOURCE] Whatever you choose, the car must run fully without Wi-Fi; venue networks are unreliable (ForzaETH lost telemetry at ICRA 2024 and had network problems at ICRA 2026). [SOURCE]
7. **Fail safe.** A watchdog stops the car if the controller, localiser or LiDAR goes silent for more than 100 ms. The joystick deadman must be held for the car to move during testing.

### 3.2 Node list and rates [RECOMMEND, modelled on ForzaETH]

| Node | Input | Output | Rate | Language |
|---|---|---|---|---|
| `urg_node2` (Hokuyo driver) | Ethernet | `/scan` | 40 Hz | C++ (stock) |
| `vesc_driver` + `vesc_to_odom` | USB | `/odom` wheel, `/imu` | 50 Hz+ | C++ (stock) |
| `ekf_odom` (robot_localization) | wheel odom, IMU yaw rate | `/odom_filtered` | 50 Hz | C++ (stock) |
| `localizer` (particle filter or Cartographer) | `/scan`, `/odom_filtered`, map | `/pose` + Frenet (s, d) | 40 to 200 Hz | C++ |
| `opponent_tracker` | `/scan`, `/pose` | opponents in (s, v_s, d, v_d) | 40 Hz | C++ |
| `state_machine` | pose, opponents, health | mode: race / trail / overtake / reactive | 40 Hz | Python ok |
| `local_planner` | mode, opponents, raceline | local trajectory | 20 to 40 Hz | C++ |
| `controller` | pose, velocity, trajectory | `/drive` (speed, steering) | 40 to 100 Hz | C++ |
| `safety_gate` | `/drive`, `/scan`, joystick, watchdog | gated `/drive` to VESC | 100 Hz | C++ |
| `telemetry` | all | rosbag2 + live plots | n/a | Python |

### 3.3 Repositories and branching [RECOMMEND]

- One mono-repo, ROS 2 workspace layout, `main` always drivable. Feature branches merge only after passing the simulation regression (Section 8.4).
- Tag every version that runs on the real car (`car-2027-03-14-a`) and log which tag ran in each session.
- Keep `maps/`, `racelines/` and `sysid/` as versioned data folders, one sub-folder per track and date, the naming convention ForzaETH uses (`hangar_12_v0`). [SOURCE]

### 3.4 Build vs fork

Start by running the ForzaETH ROS 2 stack unchanged in simulation, then on the car. It is the most complete open-source podium stack. Note its own warnings: the paper's results came from the ROS 1 version, and the ROS 2 port is "significantly less tested" and lacks Bayesian optimisation, car-to-car sync, SynPF integration, scan alignment and system identification. [SOURCE: [README](https://github.com/ForzaETH/race_stack)] Those missing pieces are exactly where you can get ahead: port or rewrite them yourselves by Phase 3.

## 4. Perception: LiDAR first, camera second

Win with LiDAR. Every podium stack we found races on a 2D LiDAR, wheel odometry and an IMU; cameras appear in research (TUM, vision labs) but not in the core race loop of the winners. [SOURCE: ForzaETH paper; [TUM RoboRacer page](https://www.mos.ed.tum.de/en/avs/team/robots/roboracer/)] Build a rock-solid LiDAR pipeline first; treat vision as a Phase 4 research bet.

### 4.1 LiDAR fundamentals you must master

- A UST-10LX scan is about 1,081 ranges over 270° at 40 Hz (0.25° steps), 10 m nominal range. [SOURCE: [Acroname spec](https://acroname.com/products/R359-UST-10LX.html)] At 8 m/s the car moves 20 cm during one scan, so **motion distortion** matters: de-skew each beam using odometry if you push beyond about 6 m/s. [RECOMMEND]
- **Range artefacts:** reflective floors bounce beams; gaps between air ducts let beams escape the track; black or shiny surfaces return nothing. Filter: drop NaN/inf, clip to a max range, median filter 3 to 5 beams, and reject points below a minimum range (the car's own body). [RULE ICRA 2025 track notes + RECOMMEND]
- **Scan-plane tilt:** suspension pitch and roll tilt the LiDAR so it sees the floor under braking. UniBo Motorsport documents exactly this scan-plane alignment problem. [SOURCE: [UBM docs](https://ubm-driverless.github.io/ubm-docs)] Fix with a rigid level mount, stiffer springs, and rejecting returns that look like floor.

### 4.2 Reactive perception (labs and fallback)

These are the first algorithms you implement and the fallback your state machine uses when localisation fails. [SOURCE: [F1TENTH course kit](https://f1tenth-coursekit.readthedocs.io/)]

1. **Automatic Emergency Braking (AEB):** compute time-to-collision per beam, TTC = r / max(−ṙ, 0) where ṙ = −v cos θ; brake when the minimum TTC drops under a threshold. Keep AEB running underneath every racing mode during testing.
2. **Wall following:** PID on the distance to a wall estimated from two beams, with a look-ahead projection.
3. **Follow the Gap / Disparity Extender:** find the largest gap in a bubbled scan and steer toward its best point. Disparity Extender (used in UniBo's joystick-selectable controller set) extends obstacles by half the car width at every range disparity. [SOURCE: UBM docs] ForzaETH's Reactive state is a Follow-the-Gap fallback. [SOURCE]

### 4.3 Opponent detection and tracking (the head-to-head core)

Replicate ForzaETH's pipeline, which reached about 97% true-positive rate and 2% false-discovery rate, with 6.39 ms latency. [SOURCE: [ForzaETH paper, Sec. 5](https://arxiv.org/html/2403.11784v2)]

1. **Cluster** the scan with Adaptive Breakpoint Detection (break distance grows with range and beam angle).
2. **Remove the track boundaries:** transform points to Frenet (s, d), inflate the known boundaries, and drop points beyond the inflated d. Only points inside the drivable corridor can be cars or obstacles.
3. **Filter** clusters by minimum point count, fit a rectangle (L-shape fitting), and reject by size. The opponent's mandatory 12 × 12 cm box between 10 and 30 cm height is what you see. [RULE]
4. **Track** each object with a Kalman filter in Frenet state [s, v_s, d, v_d], using a motion model that assumes the opponent roughly follows the racing line. Classify static vs dynamic by voting on positional standard deviation. ForzaETH tracking: 0.17 m position RMSE, 0.49 m/s v_s RMSE on dynamic objects. [SOURCE]
5. **Predict** the opponent's future (s, d). ForzaETH's Predictive Spliner learns opponent behaviour with Gaussian Process regression and reported an 84.5% overtaking success rate, overtaking at up to 83.1% of its own speed, for 8.4 ms compute. [SOURCE: [arXiv 2410.04868](https://arxiv.org/abs/2410.04868), [code](https://github.com/ForzaETH/predictive-spliner)]

Known failure modes: identity switches mark moving cars as static and corrupt velocity; narrow tracks leave no feasible overtake. [SOURCE: ForzaETH paper] Mitigate with gating, track-management logic and conservative "trail" behaviour.

### 4.4 Camera and image processing (research track)

The official course has two vision lectures (classical and ML perception), a detection and pose-estimation lecture, a YOLO lecture and a perception lab. [SOURCE: course kit] Useful applications, in priority order [RECOMMEND]:

1. **Visual odometry or VIO** to estimate velocity when wheels slip. ForzaETH names optical flow as a future fix for slip and its ROS 2 stack can launch a RealSense D455 with Basalt VIO. [SOURCE]
2. **Opponent detection fusion:** a small YOLO-class detector on the Jetson GPU confirms LiDAR clusters, reducing false positives from track debris.
3. **Track-edge detection** for lane keeping when LiDAR geometry is ambiguous (long featureless straights).

Pipeline: global-shutter or RealSense camera at 60 Hz, intrinsic and extrinsic calibration (checkerboard + LiDAR-camera calibration), TensorRT-optimised model on the Orin, timestamps synchronised with the scan. Budget the latency: anything over 30 ms is too slow for the control loop and must only feed the planner.

### 4.5 Datasets and tools

- RoboRacer/F1TENTH LiDAR and vision datasets and TinyLidarNet are catalogued in the RoboRacer survey. [SOURCE: [arXiv 2506.15899](https://arxiv.org/abs/2506.15899)]
- TUM's 3D-LiDAR drivers and SLAM for RoboRacer: [TUM-AVS/RoboRacer-3DLiDAR](https://github.com/TUM-AVS/RoboRacer-3DLiDAR). [SOURCE] A 3D LiDAR must still respect the 40 Hz and 0.125° limits. [RULE VTC 2026]
- Record every session with rosbag2 so perception can be re-tuned offline on real data.

## 5. State estimation, mapping and localisation

Run two localisers and pick per venue: Cartographer when grip is good (5.4 cm RMSE in ForzaETH's motion-capture test) and a particle filter when wheels slip (about 20 cm RMSE but robust, and 30 to 50% cheaper on CPU). [SOURCE: [ForzaETH paper, Sec. 4.4](https://arxiv.org/html/2403.11784v2)] Localisation failure was ForzaETH's main problem at ICRA 2026, so this is where races are lost. [SOURCE: [ICRA 2026 report](https://www.forzaeth.ch/blog/icra_26/)]

### 5.1 Odometry and velocity estimation

- **Wheel odometry** from VESC ERPM: v = ERPM / gain, with gain calibrated by driving a measured straight. Steering angle from the commanded servo value via a calibrated offset and gain. [SOURCE: f1tenth_doc odometry calibration]
- **EKF fusion** with `robot_localization` in 2D mode at 50 Hz: inputs are wheel-odometry twist and IMU yaw rate and heading. ForzaETH excludes IMU linear acceleration (too noisy from vibration) and assumes zero lateral velocity when none is measured. Reported longitudinal velocity RMSE about 0.19 m/s. [SOURCE: ForzaETH paper Sec. 4]
- **Slip is the enemy.** ERPM overestimates speed under wheelspin and the IMU yaw bias drifts. [SOURCE] Upgrades: traction control in the VESC current limits, a slip-aware EKF that down-weights odometry when commanded and IMU-derived yaw rates disagree, and optical flow or VIO (Section 4.4). [RECOMMEND]

### 5.2 Mapping

1. Drive the car slowly by hand during the mapping slot (organisers provide one). [RULE ICRA 2025]
2. Build the occupancy grid with Cartographer (ForzaETH) or `slam_toolbox` (the course's Tutorial 5). [SOURCE]
3. Do two or three loops, clockwise and counter-clockwise, at 1 to 2 m/s, including close passes along walls with gaps.
4. Clean the map image: fill duct gaps so planners do not route through them, remove people and artefacts, optionally paint virtual walls. ForzaETH explicitly edits the saved PNG before planning. [SOURCE: stack_master README]
5. Version the map (`venue_day_vN`) and keep the raw bag so you can rebuild it.
6. Re-map after a big wall shift. Walls move a few centimetres every time someone crashes. [RULE]

### 5.3 Localisation options compared

| Method | How it works | Strengths | Weaknesses | Source |
|---|---|---|---|---|
| Cartographer (localisation-only mode) | Pose-graph SLAM with scan matching against the saved map, about 200 Hz | Best accuracy on good grip (5.35 cm RMSE) | Trusts odometry; drifts badly under slip; heavier CPU | [ForzaETH paper](https://arxiv.org/html/2403.11784v2) |
| SynPF (Monte Carlo localisation) | Particle filter with ray casting (RangeLibc), 50 Hz | Robust under wheel slip; 1.25 ms per update on CPU; tested to 7.6 m/s | Lower nominal accuracy (about 20 cm RMSE) | [arXiv 2401.07658](https://arxiv.org/abs/2401.07658), [ForzaETH particle_filter](https://github.com/ForzaETH/particle_filter) |
| MIT-style particle filter (`particle_filter`) | Classic MCL with GPU or CPU ray casting | Simple, well documented, used in the course | Needs tuning of motion and sensor models | course kit, f1tenth org |
| `slam_toolbox` localisation | Scan matching to a serialized pose graph | Easy to start | Not built for 8+ m/s | course kit |

The Stellenbosch/TUM benchmark found that a 200-particle filter lowered completion rates versus ground-truth pose, especially at high friction, and that MPCC was more sensitive to pose error than pure pursuit. [SOURCE: [arXiv 2402.18558](https://arxiv.org/abs/2402.18558)] Plan the controller so that it tolerates 10 to 20 cm of pose noise.

### 5.4 Particle filter tuning checklist [RECOMMEND]

1. Motion model noise scaled with speed and steering (more noise at high lateral acceleration).
2. Beam model with a likelihood field or ray casting; downsample to 60 to 120 beams; a "max range" and "short" component for gaps and opponents.
3. 2,000 to 4,000 particles; resample on low effective sample size, not every step.
4. Publish pose with a covariance and a health score; if the score drops, the state machine switches to Reactive (Follow-the-Gap) until it recovers. ForzaETH's state machine has exactly this Reactive fallback. [SOURCE]
5. Initialise from a known start pose on the grid; add a re-localisation service the pit can trigger while the car stands still.

### 5.5 Frenet conversion

Project the pose onto the racing line to get s (progress, wraps at lap length) and d (signed lateral offset, left positive). Use a spline-indexed nearest-point search seeded from the last s so it costs microseconds. Every downstream module consumes (s, d). [SOURCE: ForzaETH Sec. 3.4.1]

### 5.6 Special venue features

ICRA 2026 had a bridge in the middle of the track, and 3D structure confused 2D localisation. [SOURCE: ICRA 2026 report] Defences: mask map cells under or near overpasses, raise particle noise in those sectors, and rely on odometry briefly through them. Ask on the event Slack about the track early.

## 6. Racing line and trajectory planning

Compute the racing line offline with a minimum-curvature (then minimum-time) optimiser, give it a friction-aware velocity profile, and tune speed per sector. In the Stellenbosch/TUM benchmark, "optimisation and tracking" (a minimum-curvature line followed by pure pursuit) beat online MPCC, Follow-the-Gap and end-to-end RL on all four test maps. [SOURCE: [arXiv 2402.18558](https://arxiv.org/abs/2402.18558)] Online planning is then used only to leave the line for overtakes.

### 6.1 Global planner pipeline (ForzaETH, reproducible)

1. Binarise the occupancy grid, morphological opening, morphological skeleton to extract the centreline, Savitzky–Golay smoothing, watershed to get the left and right boundaries.
2. Run the **iterative minimum-curvature** optimisation of Heilmeier et al. (2020): a quadratic program over cubic-spline lateral offsets that minimises summed squared curvature within the boundaries minus a safety width (ForzaETH: car width 0.3 m, planning safety width 0.8 m).
3. Compute the **velocity profile** with a forward–backward solver: forward pass limited by acceleration, backward pass limited by braking, both inside the friction circle a_x² + a_y² ≤ (μg)² with a_y = v²κ.
4. Apply **sector speed scalers** in [0, 1] (default 0.5, 1 m blending between sectors), tuned by hand or with Bayesian optimisation (BayesOpt4ROS, Expected Improvement). Example from the ICRA 2022 track: [0.8, 0.9, 0.8, 0.9, 0.8, 1.0, 0.8].
5. Mark **overtaking sectors** where the planner may leave the line.

[SOURCE: [ForzaETH paper Sec. 6.2 and 6.5.1](https://arxiv.org/html/2403.11784v2); tool: [TUMFTM/global_racetrajectory_optimization](https://github.com/TUMFTM/global_racetrajectory_optimization)]

### 6.2 The maths you need

Curvature of a planar curve x(s), y(s):

```latex
\kappa = \frac{x' y'' - y' x''}{\left(x'^2 + y'^2\right)^{3/2}}
```

Minimum-curvature problem: choose lateral offsets α_i of each reference point along its normal so that the resulting spline minimises curvature:

```latex
\min_{\alpha} \sum_{i=1}^{N} \kappa_i(\alpha)^2 \quad \text{s.t.} \quad -w_{r,i} + \tfrac{w_{veh}}{2} \le \alpha_i \le w_{l,i} - \tfrac{w_{veh}}{2}
```

Velocity limit from lateral grip, then the forward–backward passes:

```latex
v_{max,i} = \sqrt{\frac{\mu g}{|\kappa_i|}}, \qquad v_{i+1} = \min\left(v_{max,i+1}, \sqrt{v_i^2 + 2\, a_{x,i}\, \Delta s}\right)
```

### 6.3 Minimum curvature vs minimum time vs alternatives

| Method | Idea | Pros | Cons | When to use |
|---|---|---|---|---|
| Minimum curvature (QP) | Smoothest line inside the bounds | Fast, robust, no vehicle model needed | Not exactly time-optimal; shortest-path effects ignored | First line on any new track, always as a fallback |
| Minimum time (NLP, point-mass or bicycle model) | Optimise lap time directly with a vehicle model and friction | Best lap times if the model is right | Slow, sensitive to model errors | After system identification, when lap time is the bottleneck |
| Shortest path / mixed | Trade curvature against length | Better on tight, short tracks | Tuning weight | Tight indoor tracks with hairpins |
| B-spline minimum curvature (Xue, Yue, Dolan) | Only control points as decision variables | 90% fewer variables, ms instead of s | Newer, less tested in racing | Fast re-planning on site [SOURCE: [arXiv 2309.09186](https://arxiv.org/abs/2309.09186)] |

ForzaETH notes that friction variation is not modelled in either planner and is handled through velocity scalers. [SOURCE] An improvement you can own: a friction map per sector, identified from logged lateral accelerations, fed into the velocity profile. TUM has published global planning with friction maps. [SOURCE: RoboRacer survey, [arXiv 2506.15899](https://arxiv.org/abs/2506.15899)]

### 6.4 Local planning and overtaking

| Planner | How it works | Evidence | Verdict [RECOMMEND] |
|---|---|---|---|
| Spliner (ForzaETH) | Third-order spline through points beside the opponent's apex, rejoining the racing line; side chosen by free space | Raced at multiple podiums [SOURCE] | Start here |
| Predictive Spliner | Spliner plus Gaussian-process opponent prediction | 84.5% success, +47.6% over previous best, 8.4 ms [SOURCE: [arXiv 2410.04868](https://arxiv.org/abs/2410.04868)] | Target for 2027 |
| Frenet lattice | Sample end states in (s, d, v), quintic polynomials, cost on deviation, jerk and collision | Standard in full-scale racing | Good alternative, more tuning |
| Graph-based (TUM style) | Offline lattice of the track, online search | Used in full-scale autonomous racing | Heavier to build |
| RRT / RRT* | Sampling in free space | Course lab 6 [SOURCE] | Learning only; too jerky for racing |
| MPC-based (MPCC) | Contouring control with obstacle constraints | Benchmarked, slower than optimisation + tracking [SOURCE] | Research option |

Spliner geometry from the ForzaETH paper: apex lateral position d_apex = d_opp ± ((w_opp + w_ego) / 2 + δ_apex), where δ_apex should be at least twice the sum of detector RMSE and average lateral tracking error; longitudinal spacing scales with α_v = 1 + min(v_s / v_max, 0.5); a spline is valid only if its maximum |d| stays inside the track half-width minus a margin. [SOURCE]

### 6.5 Behaviour state machine

Use ForzaETH's four-state machine as the base [SOURCE]:

| State | Enter when | Behaviour |
|---|---|---|
| Race (GB-free) | No opponent within the look-ahead window | Follow the global line at full sector speed |
| Trail | Opponent ahead, no valid overtake | Follow the line, hold a safe gap with a trailing speed controller |
| Overtake | A valid spline exists in an overtaking sector | Follow the local spline, then rejoin |
| Reactive | Localisation unhealthy or car off the line | Follow-the-Gap until localisation recovers |

Add two states for rule compliance [RECOMMEND]: **Recover** (after a crash: stop on the side autonomously, which earns a 1 m head start bonus under ICRA 2025 rules [RULE]) and **Defend-free** (never block or weave; deliberate crowding is penalised [RULE]). Show the state on LEDs as ForzaETH does.

### 6.6 Passing the mandatory obstacle test

The obstacle test is taken at race speed with unchanged race code, and stopping fails it. [RULE ICRA 2025] Rehearse it weekly in Phase 3 and 4: place a 35 × 32 × 30 cm cardboard box at 10 random positions, including at the apex of the fastest corner and at the exit of a hairpin, and require 10/10 clean passes before any event.

## 7. Control: pure pursuit to MAP to MPC, and lane keeping

Race with a model-aware pursuit controller (MAP) first, because it is what wins: MAP cut lateral tracking error four-fold versus a geometric controller, to 0.055 m at up to 11 m/s, and ForzaETH found it still faster than their RL controller at CDC 2024. [SOURCE: [arXiv 2209.04346](https://arxiv.org/abs/2209.04346), [CDC 2024 report](https://www.forzaeth.ch/blog/cdc_24/)] Build pure pursuit first to learn, MAP to race, and MPC or residual RL as the 2027 edge.

### 7.1 Vehicle models

**Kinematic bicycle** (good below roughly 4 to 5 m/s, no slip), state (x, y, ψ, v), wheelbase L (Slash 4x4 about 0.33 m [VERIFY on your car]):

```latex
\dot{x} = v\cos\psi, \quad \dot{y} = v\sin\psi, \quad \dot{\psi} = \frac{v}{L}\tan\delta, \quad \dot{v} = a
```

**Dynamic single-track** with tire forces (needed at the limit), lateral force from a Pacejka Magic Formula on slip angle α:

```latex
F_y = D \sin\left(C \arctan\left(B\alpha - E\left(B\alpha - \arctan(B\alpha)\right)\right)\right)
```

The F1TENTH simulators use a dynamic bicycle with linear or Pacejka tires. [SOURCE: ForzaETH paper] Identify B, C, D, E per tire and per floor (Section 7.5).

### 7.2 Pure pursuit (and adaptive look-ahead)

Pick a goal point at look-ahead distance L_d on the trajectory; with α the angle to it in the car frame:

```latex
\delta = \arctan\left(\frac{2 L \sin\alpha}{L_d}\right), \qquad L_d = \mathrm{clip}(k_v v + L_0,\ L_{min},\ L_{max})
```

Practical tuning [RECOMMEND]: L_0 ≈ 0.5 m, k_v ≈ 0.15 to 0.3 s; interpolate the goal point between waypoints; compensate actuation delay by projecting the pose forward by the measured latency (often 30 to 60 ms) before computing the goal point. Lecture 10 and Lab 5 of the course cover pure pursuit. [SOURCE: course kit]

### 7.3 Stanley and PID lane keeping

- **Stanley:** δ = ψ_e + arctan(k e / (v + k_s)), where ψ_e is heading error and e cross-track error at the front axle. Good at low speed, prone to oscillation at high speed without damping. [SOURCE: RoboRacer survey, control taxonomy]
- **PID wall or centre-line following** (Lab 3) is the simplest lane keeping: steer to hold a distance or keep d = 0. Use it as a test tool and a backup, not for racing.
- **Speed loop:** the VESC's internal PID converts commanded speed to ERPM; tune it on the stand (Section 2.3) and then on the floor with step tests.

### 7.4 MAP: Model- and Acceleration-based Pursuit

MAP keeps pure pursuit's look-ahead geometry but, instead of computing steering directly from geometry, computes the **required lateral acceleration** to reach the look-ahead point and converts it to a steering angle through a tire-model lookup table identified on the real car. [SOURCE: [arXiv 2209.04346](https://arxiv.org/abs/2209.04346)] Steps:

1. Required lateral acceleration a_y = 2 v² sin α / L_d (from the pure pursuit arc).
2. Look up steering angle δ = f(a_y, v) in the steering lookup table built from system identification (ForzaETH stores these in `system_identification/steering_lookup/cfg`). [SOURCE: race_stack]
3. Speed command from the trajectory, minus a trailing controller when behind an opponent.

The ROS 2 race stack lets you switch `ctrl_algo:=MAP` or `PP` at launch. [SOURCE: stack_master README]

### 7.5 System identification (the hidden weapon)

1. **Steady-state circles:** drive constant steering at increasing speeds; log yaw rate, speed and lateral acceleration from the IMU. Lateral acceleration a_y = v · r at steady state.
2. Fit the tire curve (linear region slope, peak μ) and build the δ(a_y, v) lookup table.
3. **Step and sine-sweep tests** of the steering servo for its delay and bandwidth; of the speed loop for acceleration and braking limits.
4. Repeat on every venue floor and every tire set. ForzaETH runs on-track tire identification and found dusty floors (CDC 2024, IV 2025) made it harder. [SOURCE: ForzaETH blog] Note that system identification is not yet in the ROS 2 port of their stack. [SOURCE: README] Owning a fast, automated on-site sys-ID procedure (under 20 minutes) is a direct competitive advantage.

### 7.6 Model Predictive Control

**MPC** solves, every 20 to 50 ms, a short-horizon optimal control problem over N steps (typically N = 10 to 30 at 0.02 to 0.05 s) with the vehicle model as constraint:

```latex
\min_{u_{0..N-1}} \sum_{k=0}^{N} \| x_k - x_k^{ref} \|_Q^2 + \sum_{k=0}^{N-1} \| u_k \|_R^2 + \| \Delta u_k \|_S^2 \quad \text{s.t.} \quad x_{k+1} = f(x_k, u_k),\ x_k \in \mathcal{X},\ u_k \in \mathcal{U}
```

- **Variants:** linear time-varying MPC on the kinematic model (Lab 7), MPCC (contouring control that maximises progress), and sampling-based **MPPI** (Lab 8, GPU-friendly on a Jetson). [SOURCE: course kit]
- **Solvers:** acados (with HPIPM), CasADi + IPOPT for prototyping, OSQP for linear MPC. [RECOMMEND]
- **Reality check:** in the benchmark, MPCC was slower than optimisation + tracking and more sensitive to pose error. [SOURCE: arXiv 2402.18558] MPC pays off when the model is well identified and localisation is clean; plan it as a Phase 4 upgrade, not the base.

### 7.7 Learning-based control on top of classical

- **RLPP (residual RL on pure pursuit):** up to 6.37% faster laps, closed the gap to the state of the art by more than 52%, and reduced the sim-to-real gap more than 8-fold versus plain RL, deployed zero-shot. [SOURCE: [arXiv 2501.17311](https://arxiv.org/abs/2501.17311), [code](https://github.com/forzaeth/rlpp)]
- **On-board RL (Soft Actor-Critic residual over a classical controller):** up to 11.5% lap-time reduction against the state of the art after only 20 minutes of on-car training. [SOURCE: [arXiv 2505.07321](https://arxiv.org/abs/2505.07321)]
- Pure end-to-end RL was the slowest method in the benchmark (for example 19.94 s vs 16.79 s on the AUT map). [SOURCE: arXiv 2402.18558] Use RL as a residual, never as the only controller.

### 7.8 Controller acceptance tests [RECOMMEND]

| Test | Pass criterion |
|---|---|
| Lateral error on raceline at 70% speed | RMS ≤ 0.10 m, max ≤ 0.25 m |
| Lateral error at 100% speed | RMS ≤ 0.15 m, no wall touches over 20 laps |
| Steering command smoothness | No oscillation above 3 Hz on straights |
| Latency, scan to command | ≤ 30 ms at p99 |
| Recovery from 0.5 m offset at 5 m/s | Back on line within 2 m of travel, no overshoot past 0.2 m |

## 8. Simulation and sim-to-real

Use simulation for logic, regression and opponent scenarios, and the real car for speed. ForzaETH states plainly that the sim-to-real gap is large and that their simulator is for debugging only. [SOURCE: [ForzaETH paper](https://arxiv.org/html/2403.11784v2)] Every lap-time claim must be proven on the car.

### 8.1 Simulators

| Simulator | What it is | Use it for | Link |
|---|---|---|---|
| F1TENTH Gym | Python gym environment, MIT licence, "under heavy development" | Fast algorithm prototyping, RL training, batch evaluation | [f1tenth/f1tenth_gym](https://github.com/f1tenth/f1tenth_gym) |
| F1TENTH Gym ROS | Containerised ROS 2 bridge for the gym | Running the full ROS stack against the gym | [f1tenth/f1tenth_gym_ros](https://github.com/f1tenth/f1tenth_gym_ros) |
| F1TENTH Gym JAX | JAX port | Massively parallel RL | [f1tenth/f1tenth_gym_jax](https://github.com/f1tenth/f1tenth_gym_jax) |
| ForzaETH f110_simulator | Modified F1TENTH simulator with dynamic bicycle and linear or Pacejka tires, opponent support | Testing the race stack, head-to-head scenarios | [race_stack/base_system](https://github.com/ForzaETH/race_stack) |
| AutoDRIVE | Digital twin of the RoboRacer car and tracks, official Sim Racing League platform | The virtual competition; photorealistic sensing | [AutoDRIVE RoboRacer league](https://autodrive-ecosystem.github.io/competitions/roboracer-sim-racing-icra-2026/) |
| TUM F1TENTH_Simulator | TUM's simulator | Alternative dynamics and tools | [TUM-AVS/F1TENTH_Simulator](https://github.com/TUM-AVS/F1TENTH_Simulator) |
| Others in the survey | CARLA, AWSIM, Gazebo, SVL, Learn-to-Race | Perception research | [arXiv 2506.15899](https://arxiv.org/abs/2506.15899) |

Track maps: [f1tenth/f1tenth_racetracks](https://github.com/f1tenth/f1tenth_racetracks) (real Formula 1 circuit layouts scaled down, with centrelines and racelines). Benchmarks: [BDEvan5/f1tenth_benchmarks](https://github.com/BDEvan5/f1tenth_benchmarks).

### 8.2 The Sim Racing League (a free practice event)

The virtual competition uses AutoDRIVE: a qualification race (laps on a practice track without hitting bounds) and a time-attack race on an unseen track, submitted as Docker containers. The ICRA 2026 edition ran registration from 23 February to 30 April with final results on 18 May 2026. [SOURCE: AutoDRIVE page] Enter the 2027 virtual league in Phase 2: it forces containerised, robust code and gives a ranking against real teams before you buy plane tickets.

### 8.3 Closing the sim-to-real gap [RECOMMEND, with sources]

1. **Identify the model, then simulate it.** Put your measured tire curve, steering delay, speed-loop response and mass into the simulator. Unidentified sims lie about the limit.
2. **Add latency and noise** that match logs: LiDAR noise, dropped beams, odometry slip, actuation delay.
3. **Domain randomisation** of friction (μ from 0.5 to 1.1), mass, delay; the RoboRacer survey covers domain randomisation and adaptation as the main sim-to-real tools. [SOURCE: arXiv 2506.15899]
4. **Residual learning:** learn only the correction on top of a classical controller; RLPP cut the sim-to-real gap more than 8-fold this way. [SOURCE: [arXiv 2501.17311](https://arxiv.org/abs/2501.17311)]
5. **Learn on the car:** ForzaETH trained a residual SAC policy on board in 20 minutes. [SOURCE: [arXiv 2505.07321](https://arxiv.org/abs/2505.07321)]
6. **Replay real logs** through the stack (rosbag2 playback) for perception and localisation regression; this is more faithful than any simulator.

### 8.4 Simulation regression suite (run on every merge) [RECOMMEND]

| Test | Pass |
|---|---|
| 10 laps on 5 maps, single car | 0 collisions, lap-time within 2% of baseline |
| Static obstacle at 10 random positions | 10/10 passes without stopping |
| Slower opponent (60%, 80%, 90% of our speed) | Overtake within 2 laps, 0 contacts |
| Localisation dropout for 1 s | Reactive mode engaged, no collision |
| Node crash (controller killed) | Car stops within 0.5 s |

### 8.5 Building your own test track

Mimic the competition: 33 cm air ducts or foam pool noodles for walls, deliberate gaps between sections, at least 1.2 m wide everywhere, a long straight, a hairpin, a chicane and a wide sweeper. [RULE ICRA 2025 track description] Lay it on a polished floor similar to a convention centre and also on carpet. Keep a tape measure layout so it can be rebuilt identically.

## 9. Top teams: who wins, what they use, how to beat them

The same handful of university teams fill the podiums (ETH Zurich's ForzaETH, University of Bologna's UniBo Motorsport, UNIST's UNICORN, TU Wien's Scuderia Segfault, Laval's VAUL, Poland's Dzik), and they win with classical stacks executed extremely well: minimum-curvature lines, identified tire models, MAP or tuned pursuit control and a reliable overtake. None of them wins on exotic hardware. Results are lost to localisation failures, network problems, crashes and broken parts far more than to raw pace.

### 9.1 Recent results we could verify (newest first)

| Event | Result | Source |
|---|---|---|
| 27th, ICRA 2026, Vienna (36 teams, 40 × 20 m track with a bridge) | ForzaETH (all-new student team) 3rd in time trials, 9th overall after network and mapping problems; winner not named in the source [VERIFY] | [ForzaETH](https://www.forzaeth.ch/blog/icra_26/) |
| 25th, IV 2025, Cluj-Napoca | ForzaETH 1st; dusty low-grip floor hurt system identification | [ForzaETH](https://www.forzaeth.ch/blog/iv_25/) |
| 24th, ICRA 2025, Atlanta (25 teams) | 1st UniBo Motorsport, 2nd UNICORN (UNIST), 3rd ForzaETH, 4th Scuderia Segfault (TU Wien; best lap 19.68 s, 30 clean laps in a heat) | [ForzaETH](https://www.forzaeth.ch/blog/icra_25/), [TU Wien](https://www.tuwien.at/inf/scuderia-segfault/news-detail/autonomous-grand-prix-atlanta/) |
| 22nd, CDC 2024, Milan | ForzaETH 4th, eliminated by UniBo Motorsport; their RL controller was still slower than MAP; a collision broke a servo and driveshaft [VERIFY winner] | [ForzaETH](https://www.forzaeth.ch/blog/cdc_24/) |
| 21st, IROS 2024, Abu Dhabi (6 teams, grippy carpet) | Time trials: Dzik Ultimate 6.6 s, ForzaETH 7.14 s (40 clean laps in 5 min), Scuderia Segfault 7.4 s; ForzaETH 3rd overall after losing to Segfault | [ForzaETH](https://www.forzaeth.ch/blog/iros_24/) |
| 15th, ICRA 2024, Yokohama (about 18 teams) | VAUL Blitz (Laval) qualified 1st and beat ForzaETH in the semi-final; ForzaETH 3rd, beating Scuderia Segfault | [ForzaETH](https://www.forzaeth.ch/blog/icra_24/) |
| ICRA 2023 and German GP 2022 | Won by ForzaETH's stack | [ForzaETH paper](https://arxiv.org/html/2403.11784v2) |

A Lamarr Institute news item reports "LamarRacer" winning "Best Performance Overall" at an ICRA RoboRacer event; we could not open the page to confirm the year. [VERIFY: [Lamarr news](https://lamarr-institute.org/news/lamarracer-wins-roboracer-competition/)]

### 9.2 Team profiles

| Team | Institution | What they use (as published) | Open source |
|---|---|---|---|
| ForzaETH | ETH Zurich, Center for Project-Based Learning | Traxxas + NUC + UST-10LX; EKF odometry; Cartographer or SynPF; min-curvature line with sector scalers and Bayesian optimisation; MAP controller; spliner and Predictive Spliner overtaking; on-track tire sys-ID; RL residual research (RLPP, on-board SAC) | [race_stack](https://github.com/ForzaETH/race_stack), [predictive-spliner](https://github.com/ForzaETH/predictive-spliner), [rlpp](https://github.com/forzaeth/rlpp) |
| UniBo Motorsport | University of Bologna | Traxxas Slash 4x4, Jetson, VESC, 12 V power board, 3S 5000 mAh LiPo; particle-filter style localisation (MIT launch file); raceline via a TUM-based script; joystick-selectable Disparity Extender, Pure Pursuit, Potential Field and "Potential Pursuit" controllers | [ubm-docs](https://ubm-driverless.github.io/ubm-docs), GitHub org [ubm-driverless](https://github.com/ubm-driverless) |
| UNICORN | UNIST (Korea) | Not found in public sources [VERIFY] | Not found |
| Scuderia Segfault | TU Wien | Raceline optimisation, friction-parameter identification, mapping, controller tuning; known for reliability (no crashes in heat 2 at ICRA 2025) | Not found |
| VAUL Blitz | Université Laval | Fastest qualifier at ICRA 2024; stack not published [VERIFY] | Not found |
| Dzik Ultimate | Poland | Fastest time-trial lap at IROS 2024 (6.6 s) [VERIFY institution] | Not found |
| TUM AVS | Technical University of Munich | Research focus on learning-based and differentiable stacks (MIND-Stack), foundation models, 3D LiDAR SLAM, benchmarks | [TUM-AVS on GitHub](https://github.com/TUM-AVS/RoboRacer-3DLiDAR) |

### 9.3 What the winners have in common

1. **A full pipeline that works every time** before any clever research. ForzaETH's 40 clean laps in 5 minutes at IROS 2024 scored as much as their lap time. [SOURCE]
2. **Track-day process:** map, clean the map, optimise the line, identify the tires, tune sector scalers, all within the practice day. ForzaETH and Segfault both list friction identification as core work. [SOURCE]
3. **Telemetry-driven tuning.** ForzaETH credits telemetry for the IV 2025 win and suffered when it was missing at ICRA 2024. [SOURCE]
4. **A tested overtake** that passes the obstacle check at race speed.
5. **Spares and repair skills** for overnight rebuilds. [SOURCE: CDC 2024]

### 9.4 How we beat them [RECOMMEND]

1. **Start from their best public code, then own the gaps.** Run ForzaETH's ROS 2 stack in Phase 1 and port what its README says is missing (SynPF, system identification, Bayesian optimisation, scan alignment) by Phase 3. Teams that only use the ROS 2 port lack these.
2. **Be the most reliable car in the room.** Time-trial points are half lap time and half consecutive laps. A car that does 35+ clean laps per heat banks top points even if it is the third fastest.
3. **Localisation that never dies.** Dual localiser with automatic switching, slip-aware odometry, Reactive fallback. This is exactly where ForzaETH lost ICRA 2026.
4. **Offline-first operations.** The car runs, logs and is tuned without venue Wi-Fi; telemetry over our own travel router.
5. **20-minute on-site system identification** and a friction map per sector, so we adapt to dusty or carpet floors faster than anyone.
6. **Predictive overtaking** (Predictive Spliner level) plus a trailing mode that never causes a penalty.
7. **Race the bracket, not the lap.** In head-to-head, being 2% slower but crash-free beats a faster car that collides; the at-fault car restarts 2 m behind and three warnings disqualify. [RULE]
8. **Practise the event itself.** Mock events every month in Phase 4 with the real time limits: 10-minute slots, 5-minute heats, setup changes only while stopped.
9. **Scout and log opponents.** During practice, film rivals, note their lap times and overtaking habits, and tune the trailing and overtake thresholds for the bracket.

## 10. Learning roadmap and resources

Follow the official 15-week RoboRacer course and its 10 labs as the spine, then read the race-stack papers in the order below. The course kit is free (CC BY-NC-SA 4.0) and offers 4-, 10- and 15-week paths. [SOURCE: [F1TENTH course kit](https://f1tenth-coursekit.readthedocs.io/)]

### 10.1 Prerequisites (weeks 1 to 4)

| Skill | Target level | Resource |
|---|---|---|
| Linux, bash, git, SSH, Docker | Daily use without notes | Any Linux command-line course; Docker docs |
| Python and modern C++ (17) | Write ROS 2 nodes in both | C++ Core Guidelines; "A Tour of C++" |
| ROS 2 Humble | Topics, services, params, launch, tf2, rosbag2 | [ROS 2 Humble tutorials](https://docs.ros.org/en/humble/Tutorials.html) |
| Linear algebra, probability | Rotations, covariance, Bayes rule | Course lectures 3 and 7 |
| Control basics | PID, Laplace, state space | Course lecture 4 |
| Optimisation | QPs, NLPs, CasADi | CasADi docs, Boyd & Vandenberghe (free PDF) |

### 10.2 The official course (spine)

| Module | Lectures | Lab |
|---|---|---|
| A. ROS, RoboRacer, simulator | Intro to autonomous driving; Automatic Emergency Braking; rigid body transforms | Lab 1 ROS 2, Lab 2 AEB |
| B. Reactive methods | PID; Follow the Gap; vehicle states and dynamics; car, battery and safety tutorial | Lab 3 Wall following, Lab 4 Follow the Gap |
| C. Mapping and localisation | Filtering; particle filter; graph SLAM; scan matching | Lab 5 SLAM and pure pursuit |
| D. Planning and control | Pure pursuit; RRT and spline local planning | Lab 6 Motion planning |
| E. Vision | Classical perception; ML perception | Lab 9 Perception and vision |
| F. Special topics | Detection and pose; YOLO; raceline optimisation; MPC; moral decision making | Lab 7 MPC, Lab 8 MPPI, Lab 10 RL |
| G. Grand Prix | Project demos; race prep; race | Races 1 to 3 |

[SOURCE: course kit] Lab repositories: [f1tenth/f1tenth_labs_openrepo](https://github.com/f1tenth/f1tenth_labs_openrepo). The course landing page is [roboracer.ai/learn](https://roboracer.ai/learn) (could not be opened from our research environment; the course kit mirrors its syllabus). Lecture videos are published by the RoboRacer/F1TENTH channel [VERIFY current playlist].

### 10.3 Reading list in order

1. Baumann et al., ForzaETH Race Stack, Journal of Field Robotics 2024. [arXiv 2403.11784](https://arxiv.org/abs/2403.11784) Read fully, twice.
2. Evans et al., Unifying F1TENTH Autonomous Racing: Survey, Methods and Benchmarks, 2024. [arXiv 2402.18558](https://arxiv.org/abs/2402.18558)
3. Charles, Maghsoumi, Fallah, Advancing Autonomous Racing: A Comprehensive Survey of the RoboRacer Platform, 2025. [arXiv 2506.15899](https://arxiv.org/abs/2506.15899)
4. Heilmeier et al., Minimum curvature trajectory planning and control for an autonomous race car, Vehicle System Dynamics 2020, with [TUMFTM/global_racetrajectory_optimization](https://github.com/TUMFTM/global_racetrajectory_optimization).
5. Becker et al., MAP controller, ICRA 2023. [arXiv 2209.04346](https://arxiv.org/abs/2209.04346)
6. Lim et al., Robustness Evaluation of Localization Techniques for Autonomous Racing (SynPF), 2024. [arXiv 2401.07658](https://arxiv.org/abs/2401.07658)
7. Baumann et al., Predictive Spliner, IEEE RA-L 2024. [arXiv 2410.04868](https://arxiv.org/abs/2410.04868)
8. Ghignone et al., RLPP residual RL, 2025. [arXiv 2501.17311](https://arxiv.org/abs/2501.17311)
9. Hildisch et al., Drive Fast, Learn Faster: On-Board RL, 2025. [arXiv 2505.07321](https://arxiv.org/abs/2505.07321)
10. Xue, Yue, Dolan, Spline-Based Minimum-Curvature Trajectory Optimization, 2023. [arXiv 2309.09186](https://arxiv.org/abs/2309.09186)
11. Betz et al., Autonomous Vehicles on the Edge: A Survey on Autonomous Vehicle Racing, IEEE OJ-ITS 2022. [arXiv 2202.07008](https://arxiv.org/abs/2202.07008)
12. Shihata et al., AROLA: a modular layered ROS 2 architecture for scaled racing, deployed at IV 2025. [arXiv 2602.02730](https://arxiv.org/abs/2602.02730)

### 10.4 Code to study

- [ForzaETH/race_stack](https://github.com/ForzaETH/race_stack) (ROS 2 Humble branch) and its [stack_master README](https://github.com/ForzaETH/race_stack/blob/ros2-humble/stack_master/README.md)
- [f1tenth/f1tenth_system](https://github.com/f1tenth/f1tenth_system), [f1tenth/vesc](https://github.com/f1tenth/vesc), [f1tenth_doc](https://github.com/f1tenth/f1tenth_doc)
- [f1tenth/f1tenth_planning](https://github.com/f1tenth/f1tenth_planning), [f1tenth/f1tenth_gym](https://github.com/f1tenth/f1tenth_gym)
- [ForzaETH/particle_filter](https://github.com/ForzaETH/particle_filter), RangeLibc
- [UniBo Motorsport docs](https://ubm-driverless.github.io/ubm-docs)
- [BDEvan5/f1tenth_benchmarks](https://github.com/BDEvan5/f1tenth_benchmarks)

### 10.5 Role-based depth [RECOMMEND]

Every member completes Modules A to D and Labs 1 to 6. Then each goes deep in one area:

| Role | Deep-dive topics | Owns |
|---|---|---|
| Vehicle and systems lead | VESC, power electronics, mechanical setup, tires, sys-ID, Linux and Docker, networking | Car, BOM, inspection, sys-ID tables, launch system |
| Perception and localisation lead | LiDAR processing, particle filters, Cartographer, EKF, opponent tracking, vision | Maps, localiser, tracker |
| Planning and control lead (team lead) | Raceline optimisation, MAP, MPC, overtaking, state machine, RL residuals | Raceline, controller, overtake, race strategy |

## 11. The plan: Phase 0 to the 2027 podium, with 1,100 hours of training and testing

The plan runs 48 weeks from 9 November 2026 to a target race in autumn 2027 (IROS 2027 is the likely candidate), with an optional warm-up race around mid-2027 (ICRA 2027 if dates and travel allow). Both dates are placeholders until the 2027 events are published [VERIFY]. It budgets 1,100 hours of hands-on training and testing (real-car driving, simulation, system identification and mock races), inside roughly 2,900 total team hours (about 20 hours per person per week). Each phase ends with a gate: do not start the next phase until the gate passes.

[embedded: phase plan · 6 phases, warm-up and target race]

Each bar is a phase; the diamonds are the races. If the 2027 calendar puts the target race earlier, compress P4, never P3: the overtaking and obstacle stack is mandatory for head-to-head.

### 11.1 The 1,100-hour training and testing budget

"Training and testing hours" counts team-hours spent driving the real car, running simulation campaigns, doing system identification and running mock races. Learning and coding time is extra.

| Phase | Real-car track hours | Simulation and regression hours | Sys-ID and data hours | Mock races and drills | Phase total |
|---|---|---|---|---|---|
| P0 Foundations (6 wk) | 0 | 60 | 0 | 0 | 60 |
| P1 Build and baseline (8 wk) | 60 | 60 | 20 | 0 | 140 |
| P2 Map, localise, raceline (8 wk) | 120 | 60 | 40 | 10 | 230 |
| P3 Head-to-head stack (8 wk) | 130 | 70 | 20 | 30 | 250 |
| P4 Performance push (10 wk) | 160 | 70 | 40 | 50 | 320 |
| P5 Freeze and race prep (8 wk) | 60 | 10 | 10 | 20 | 100 |
| **Total** | **530** | **330** | **130** | **110** | **1,100** |

Track hours mean the car is on the floor with at least one person running it; at about 6 hours per test day, 530 hours is roughly 90 test days, about two per week. Log every session (date, car, software tag, map, battery, tires, laps, best lap, incidents) in a shared tracker so the count is real, not estimated.

### 11.2 Weekly rhythm [RECOMMEND]

- **Monday:** 30-minute planning: last week's metrics, this week's goals per role.
- **Tuesday and Thursday evening:** 3-hour track sessions (one tuning, one reliability).
- **Saturday:** 6-hour long session: long runs, mock heats, sys-ID.
- **Daily:** merges only through the simulation regression suite (Section 8.4).
- **Friday:** 30-minute review of logs and the incident list; every crash gets a root cause and a fix owner.

### 11.3 Phase 0: Foundations (9 Nov to 20 Dec 2026)

Goal: everyone can write and debug ROS 2 nodes and drive a simulated car; the parts are ordered.

- [ ] Read Sections 1 and 12 of this bible; join the RoboRacer Slack; follow roboracer.ai for 2027 dates.
- [ ] Order the BOM (Section 2.2) in week 1; LiDAR and compute have the longest lead times.
- [ ] Course Modules A and B; Labs 1 to 4 in simulation (ROS 2, AEB, wall following, Follow the Gap).
- [ ] Set up the mono-repo, Docker images, CI with the simulation regression suite skeleton.
- [ ] Install and run ForzaETH race_stack in its simulator; drive time trials and head-to-head in sim.
- [ ] Build the home test track materials list and book a regular test space.

**Gate G0:** each member passes Labs 1 to 4 in sim; ForzaETH stack runs in sim; parts delivered.

### 11.4 Phase 1: Build and baseline (21 Dec 2026 to 14 Feb 2027)

- [ ] Build the car (Section 2.3), wiring checks signed by a second person.
- [ ] Flash and configure the VESC; tune the speed PID on the stand.
- [ ] Jetson/NUC setup, ROS 2 Humble, driver stack, teleop with deadman.
- [ ] Calibrate odometry (ERPM gain, servo offset and gain).
- [ ] AEB, wall following and Follow the Gap on the real car at walking pace, then 3 to 4 m/s.
- [ ] Course Module C; Lab 5 in sim.
- [ ] First data logging and telemetry over the pit router.

**Gate G1:** the car laps the home track autonomously for 5 minutes with no crash (this is already a valid qualification video); e-stop demonstrated.

### 11.5 Phase 2: Map, localise, raceline (15 Feb to 11 Apr 2027)

- [ ] Map the home track with Cartographer and with slam_toolbox; compare.
- [ ] Particle filter localisation tuned (Section 5.4); Cartographer localisation; health score.
- [ ] Global planner: min-curvature line and velocity profile (Section 6.1).
- [ ] Pure pursuit on the raceline; then MAP with a first steering lookup table from steady-state circles.
- [ ] Sector speed scalers; consecutive-lap drills.
- [ ] Course Module D; Labs 6 and 7.
- [ ] Enter the 2027 Sim Racing League if its calendar fits.

**Gate G2:** 20 consecutive clean laps on the raceline with peak speed of at least 5 m/s; localisation never lost in those runs.

### 11.6 Phase 3: Head-to-head stack (12 Apr to 6 Jun 2027)

- [ ] Opponent detection and tracking (Section 4.3) evaluated on logged bags with labelled opponents.
- [ ] Spliner overtaking and the state machine (Sections 6.4 and 6.5); Trail and Reactive modes.
- [ ] Build the second car (needed as a real opponent and as a spare).
- [ ] Obstacle drills: 35 × 32 × 30 cm box at 10 positions, weekly.
- [ ] Crash detection and autonomous stop-on-side recovery.
- [ ] Register for the warm-up event and submit its video and hardware list.

**Gate G3:** 10/10 obstacle passes at race speed without stopping; overtakes a car running at 80% of our pace within 2 laps in 8 of 10 trials; 0 penalties in 10 simulated races.

### 11.7 Phase 4: Performance push (7 Jun to 15 Aug 2027)

- [ ] Full system identification: tire curves on two floors and three tire sets; steering delay; braking limits.
- [ ] Minimum-time raceline with the identified model; friction map by sector.
- [ ] Bayesian optimisation of sector scalers on the car.
- [ ] Predictive overtaking (Gaussian-process opponent prediction) and tuned trailing.
- [ ] One research edge, chosen by measured gain: MPC/MPCC, residual RL (RLPP-style) or on-board SAC residual.
- [ ] Dual-localiser auto-switch and slip-aware EKF.
- [ ] Monthly full mock events with real time limits.

**Gate G4:** 35 or more clean laps in a 5-minute heat on the home track; best lap improved at least 10% over Gate G2; no localisation loss in 3 consecutive mock events.

### 11.8 Phase 5: Freeze and race prep (16 Aug 2027 to the race)

- [ ] Code freeze 3 weeks before the race; only bug fixes with a regression pass.
- [ ] Spares kit packed and inventoried (Section 13); second car fully race-ready and inspected against the rules.
- [ ] Rehearse the venue day plan: map in the slot, plan line in under 30 minutes, sys-ID in under 20 minutes.
- [ ] Travel plan, LiPo transport compliance, power adapters for the host country.

**Gate G5:** two complete mock event days in a row with no unplanned stop.

### 11.9 If one member must carry a workstream alone

Every phase above is written as a checklist that one person can run end to end. The order of priority, if time runs short, is: safety, then reliable single-car laps (Gate G2), then obstacle avoidance (Gate G3), then lap time. A reliable, legal car with a working overtake scores in both time-trial tables and survives the bracket; a fast car that crashes does neither.

## 12. Safety precautions

The two real dangers are LiPo fires and a 4 kg car at 10 m/s hitting a person. Every rule below exists to prevent one of them, and no lap time justifies breaking one. The organisers inspect cars specifically to check they are "not dangerous for the environment, opponents, and people". [RULE ICRA 2025]

### 12.1 LiPo batteries

From the official build documentation [SOURCE: [f1tenth_doc](https://github.com/f1tenth/f1tenth_doc)]:

- Always monitor charging, inside a fireproof LiPo bag, on a non-flammable surface clear of other objects.
- Never leave a battery connected to the car when not in use; it over-discharges and becomes unsafe to recharge.
- Unplug immediately on popping sounds, swelling, burning smell or smoke.
- Never short the leads; never plug in backwards (it destroys the VESC, power board and likely the computer, and can short).

Team additions [RECOMMEND]:

- Balance-charge only, at 1C or less, with a charger that has a cell-count check. Storage-charge (3.8 V per cell) any pack not used within 48 hours.
- Low-voltage cutoff in the VESC at 3.4 to 3.5 V per cell under load; a battery alarm on the balance lead.
- Label and number every pack; log cycles; retire packs that swell, get hot, or have more than 0.05 V cell imbalance at rest.
- Keep a metal ammo box or sand bucket and a Class D or ABC extinguisher next to the charging station; never charge unattended or overnight.
- **Flying:** in many jurisdictions LiPos must travel in carry-on, terminals protected, each in its own bag; packs at or under 100 Wh are usually allowed without airline approval. A 4S 5,000 mAh pack is about 74 Wh (14.8 V × 5 Ah). Check your airline and the country's rules before booking [VERIFY].

### 12.2 Driving and testing

- **Deadman always.** During testing, the car moves only while a joystick button is held; releasing it stops the car. Demonstrate the remote e-stop at inspection. [RULE]
- **One driver, one spotter.** The spotter watches the car, not the laptop, and calls "stop". The driver holds the deadman.
- **No people on track** while the car is armed; place and remove the car from outside the border. [RULE ICRA 2025] Same at home.
- **Speed ladder:** new code runs at 50%, then 70%, then 85%, then 100% of target speed, only after a clean run at the previous level.
- **Wheels up first:** every new firmware or controller is tested on a stand before the floor. [SOURCE: VESC guide]
- **Watchdog:** the safety gate stops the car if any critical node is silent for more than 100 ms.
- **AEB on** underneath every mode during development.
- **Eye protection** when working near spinning drivetrains; tie back hair and loose clothing; keep cables away from the driveshaft. [SOURCE: build guide]

### 12.3 Electrical

- Check polarity twice before first power: Hokuyo brown is power and blue is ground; servo PPM brown is ground. [SOURCE: build guide]
- Fuse the battery line; strain-relieve every connector; heat-shrink every joint.
- Disconnect the battery before any wiring change.

### 12.4 Lab and event conduct

- Keep a first-aid kit and the venue's emergency info in the pit box.
- At events, at most 4 members in the race space; follow steward flags immediately; remove a dead car from the track quickly, as a car stationary for more than 5 minutes in practice earns a flag. [RULE ICRA 2025]
- Do not intentionally hinder or crowd opponents; design the planner so it cannot. [RULE]

## 13. Race-week playbook

The event is won by process: arrive with a car that already passes inspection, map and plan in the first practice slot, and treat every heat as a rehearsed routine. Print this section.

### 13.1 Four weeks out

- [ ] Re-read the event's rules page and Slack; diff against Section 1; update this bible.
- [ ] Submit the autonomous-driving video and hardware list by the deadlines.
- [ ] Self-inspection against every vehicle rule: dimensions, mass, motor, 4S battery, LiDAR spec, soft front bumper ≥ 5 cm, rear bumper, 12 × 12 cm LiDAR box 10 to 30 cm, timing transmitter spot, kill switch, priced BOM.
- [ ] Book travel; confirm LiPo transport rules.

### 13.2 Pit kit

| Category | Contents |
|---|---|
| Spares | Servo, spur and pinion gears, driveshafts, steering links, A-arms, shock parts, wheels and 3 tire sets, LiDAR cable, USB cables, spare VESC if budget allows |
| Power | 4+ drive packs, charger, LiPo bags, ammo box, power strip, country adapters |
| Tools | Hex and Torx set, thread-locker, zip ties, soldering iron, heat-shrink, multimeter, tape, spare screws kit, label maker |
| Compute | Two pit laptops with the Docker image, a travel router, Ethernet cable, USB stick with the image and maps |
| Safety | Fire extinguisher if allowed, first-aid kit, eye protection |
| Track tools | Tape measure, cardboard obstacle 35 × 32 × 30 cm, spare LiDAR box |

### 13.3 Day-by-day (typical format)

1. **Arrival and inspection:** pass inspection in the morning; inspect the spare car too. [RULE]
2. **Mapping slot:** map at 1 to 2 m/s, two directions; clean the map; plan the line within 30 minutes; first slow laps.
3. **Regulated practice (10-minute slots):** sys-ID circles (20 minutes total across slots), then speed ladder to 85%.
4. **Open practice:** long runs for consecutive-lap reliability; obstacle drills; observe rivals.
5. **Time trials (two heats):** heat 1 targets consecutive laps at a safe 90% setting; between heats adjust from logs; heat 2 pushes the fastest lap. Remember that best lap and most laps can come from different heats. [RULE]
6. **Head-to-head:** before each race pass the obstacle check with race code unchanged; no reconfiguration during a race except after a crash. [RULE]

### 13.4 Heat routine (checklist)

- [ ] Fresh battery, voltage logged; tires cleaned.
- [ ] Software tag confirmed; launch file for the right mode and map.
- [ ] Localisation initialised and checked on the grid.
- [ ] Deadman and e-stop tested.
- [ ] Logging on.
- [ ] After the heat: save the bag, note laps and incidents, decide one change at most.

### 13.5 Head-to-head strategy

- Higher seed picks the start side in round 1; sides swap in round 2; a coin flip decides round 3. [RULE ICRA 2025] Pre-decide which side suits your line into turn 1.
- First to 20 laps wins (ICRA 2025 format). [RULE] A crash into a wall does not stop the race but costs time; a crash into the opponent can cost 2 m and a warning. Race cleanly.
- If you fail the obstacle check you may race only without overtaking. [RULE] This is a guaranteed loss against a faster car, so the obstacle test is your highest-priority rehearsal.

### 13.6 After every event

Write a public-quality race report within a week, as ForzaETH and TU Wien do: track, results, what broke, what to change. [SOURCE: [ForzaETH blog](https://www.forzaeth.ch/blog/)] Feed every lesson into the next phase plan. Top-3 teams are encouraged to open-source their code. [RULE]

## 14. Sources

All pages below were opened during research on 2026-11-07 unless marked. roboracer.ai/learn and the readthedocs build pages could not be opened from our environment; their content was taken from the official GitHub sources and the course kit mirror.

**Official rules and events**

- [f1tenth/roboracer_rules](https://github.com/f1tenth/roboracer_rules) (ICRA 2025 rules, 24th competition, dated 2025-02-03)
- [VTC2026 race site](https://vtc2026-race.roboracer.ai/), [rules](https://vtc2026-race.roboracer.ai/rules.html) ("Version 3.2026-draft"), [registration](https://vtc2026-race.roboracer.ai/registration.html), [timeline](https://vtc2026-race.roboracer.ai/timeline.html)
- [IROS2026 race site](https://iros2026-race.roboracer.ai/), [registration](https://iros2026-race.roboracer.ai/registration.html), [timeline](https://iros2026-race.roboracer.ai/timeline.html)
- [IEEE ICRA 2025 event page](https://2025.ieee-icra.org/event/the-24th-roboracer-autonomous-grand-prix-competition/)
- [AutoDRIVE RoboRacer Sim Racing League, ICRA 2026](https://autodrive-ecosystem.github.io/competitions/roboracer-sim-racing-icra-2026/)
- [roboracer.ai](https://roboracer.ai/) and [roboracer.ai/learn](https://roboracer.ai/learn) (not opened)

**Build and course**

- [f1tenth/f1tenth_doc](https://github.com/f1tenth/f1tenth_doc) (BOM page, build guide, VESC firmware, software setup)
- [F1TENTH course kit](https://f1tenth-coursekit.readthedocs.io/)
- [f1tenth GitHub organisation](https://github.com/f1tenth): f1tenth_gym, f1tenth_gym_ros, f1tenth_system, f1tenth_racetracks, f1tenth_planning, f1tenth_labs_openrepo, vesc

**Team reports**

- ForzaETH blog: [ICRA 2026](https://www.forzaeth.ch/blog/icra_26/), [IV 2025](https://www.forzaeth.ch/blog/iv_25/), [ICRA 2025](https://www.forzaeth.ch/blog/icra_25/), [CDC 2024](https://www.forzaeth.ch/blog/cdc_24/), [IROS 2024](https://www.forzaeth.ch/blog/iros_24/), [ICRA 2024](https://www.forzaeth.ch/blog/icra_24/)
- [TU Wien Scuderia Segfault, ICRA 2025](https://www.tuwien.at/inf/scuderia-segfault/news-detail/autonomous-grand-prix-atlanta/)
- [UniBo Motorsport docs](https://ubm-driverless.github.io/ubm-docs)
- [TUM AVS RoboRacer](https://www.mos.ed.tum.de/en/avs/team/robots/roboracer/)
- [Lamarr Institute news](https://lamarr-institute.org/news/lamarracer-wins-roboracer-competition/) (not opened)

**Papers**

- [ForzaETH Race Stack, arXiv 2403.11784](https://arxiv.org/abs/2403.11784) and [repo](https://github.com/ForzaETH/race_stack)
- [Unifying F1TENTH Autonomous Racing, arXiv 2402.18558](https://arxiv.org/abs/2402.18558)
- [Survey of the RoboRacer Platform, arXiv 2506.15899](https://arxiv.org/abs/2506.15899)
- [MAP controller, arXiv 2209.04346](https://arxiv.org/abs/2209.04346)
- [Localisation robustness / SynPF, arXiv 2401.07658](https://arxiv.org/abs/2401.07658)
- [Predictive Spliner, arXiv 2410.04868](https://arxiv.org/abs/2410.04868)
- [RLPP, arXiv 2501.17311](https://arxiv.org/abs/2501.17311)
- [On-Board RL, arXiv 2505.07321](https://arxiv.org/abs/2505.07321)
- [Spline-based minimum curvature, arXiv 2309.09186](https://arxiv.org/abs/2309.09186)
- [AROLA, arXiv 2602.02730](https://arxiv.org/abs/2602.02730)
- [Autonomous Vehicles on the Edge, arXiv 2202.07008](https://arxiv.org/abs/2202.07008) (not opened)
- Heilmeier et al. 2020, minimum curvature planning, via [TUMFTM/global_racetrajectory_optimization](https://github.com/TUMFTM/global_racetrajectory_optimization)

**Vendors (prices seen November 2026)**

- [Acroname, Hokuyo UST-10LX](https://acroname.com/products/R359-UST-10LX.html) ($1,200, on sale)
- [RobotShop, Hokuyo UST-10LX-H01](https://www.robotshop.com/products/hokuyo-ust-10lx-h01-scanning-laser-rangefinder) ($1,400)
- Other prices in Section 2.2 are approximate and must be re-quoted.

