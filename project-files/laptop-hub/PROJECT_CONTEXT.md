# RoboRacer 2027: project context

Snapshot of the claude.ai project "IEEE - RoboRacer", written 2026-11-11 so Claude Code on this laptop
knows the whole project. Longer copies of the key docs are in `docs/` (see the index at the end).
When something here changes, update this file (and tell the team, since the cloud project keeps its own copy).

## Current status (updated 2026-12-09) — read this first

- **Target: ICRA 2027 RoboRacer race, Coex Seoul.** Official site live: https://icra2027-race.roboracer.ai .
  Only a 3D off-road (non-planar) track. Organiser car = "same 1/10 chassis, 2D LiDAR swapped for a 3D depth camera".
- Race days (site timeline, subject to change): 25 May on-site + practice, 26 practice, 27 qualifying time trials,
  28 head-to-head. Registration about 4 Feb to 18 Apr 2027; final only with an autonomous driving video + priced
  hardware list. Orientations 23 Mar and 20 Apr, 11:00 ET.
- General Rules v3.2026-draft (full text: `docs/roboracer-general-rules-3.2026-draft_as-posted-2026-12-08.txt`):
  width 266-326 mm, length 511-625 mm, height ≤400 mm, weight ≤5 kg, one motor ≤0.237 N·m, ≤4S, ≥5 cm soft front
  bumper, 12x12 cm signature box 10-30 cm high, LiDAR allowed not required, cameras unlimited, no GPS, ~$5,000 cost
  cap estimate. Time trial = fastest lap + consecutive clean laps. Crash victim that auto-stops at the side gets +1 m.
- Sensing decision: no LiDAR; ZED X Mini + 4 HC-SR04 ultrasonics (see `docs/how-we-win-icra2027-camera-ultrasonic.md`).
- **Open decision:** BFMC race car v1.1 (about 443 x 194 mm) is below the size bands. Develop on BFMC now; race via
  organiser exception, bodywork widening, or Traxxas 1/10. Latest date to order a new chassis: 1 Mar 2027.
- Plan, gap list, owners: `docs/master-status-and-plan-2026-12-09.md`. Sections below are the 2026-11-11 snapshot
  (LiDAR flat-track era) and are kept for history.

## Goal and team

- Build a RoboRacer (formerly F1TENTH) 1/10-scale autonomous race car **from scratch** and **win a 2027 event on
  the first attempt**. Target ≥1,000 hours of training/testing (plan budgets ~1,100 h, P0 started 9 Nov 2026,
  target race ~Oct 2027).
- 3-person team, led by Sd. Never write docs as if only one person works on the project (a role split for 3 is fine).
- Sd's priorities (2026-11-11): overtake rather than stop, minimum lap time, no wall or car contact, the car makes its
  own trajectory (no prescribed path), fast inference, learn from winning teams (ForzaETH), Gazebo videos.

## Competition and rules

- Website: https://roboracer.ai/ . Rules repo: github.com/f1tenth/roboracer_rules (ICRA 2025 rules are the latest
  published). **2027 rules and dates are not published yet**; when they are, diff them against bible Section 1.
- VTC 2026 draft rules: production cost limited to ~$5,000 from 2027.
- Dates: no 2027 race announced (checked 2026-11-07). ICRA 2027 is May 24-28 2027, Coex Seoul (registration opens
  ~Feb 2027). Past pattern: IFAC 2026 team registration Feb 1 to Aug 9, race Aug 24-27. ICRA 2026 Vienna June 1-5.
- Key vehicle rules the design covers: Traxxas Slash 4x4 chassis band, one motor ≤ stock Velineon 3500 kV, ≤4S
  battery, LiDAR ≤ UST-30LX, 8x12 cm transmitter spot in the front half with nothing on top (2.1.11), non-reflective
  LiDAR signature box ≥12x12 cm between 10 and 30 cm high, soft front bumper.
- Lessons from past events: ForzaETH (ETH Zurich) won German GP 2022 and ICRA 2023; LamarRacing had the fastest time
  trial at ICRA 2026 but finished 4th head to head, so racecraft matters as much as lap time. ICRA 2026 track had a
  bridge and deliberate barrier gaps.

## Car hardware (chassis package, 2026-11-10)

- Traxxas Slash 4x4 VXL, Hokuyo UST-10LX (270°, 40 Hz), Jetson Orin Nano Super dev kit (upgrade to Orin NX 16 GB),
  Trampa VESC 6 MkVI, 3S 5000 mAh LiPo + 12 V buck-boost, optional RealSense D435i. Car BOM ≈ $3.9k (estimates).
- 340x160 mm deck on 4x45 mm standoffs: LiDAR mast at the front, Jetson under a bridge whose top is the transmitter
  spot, VESC inside the rear LiDAR signature box (83 to 305 mm high). 13 original printed parts (P01 to P13), PETG.
- Car frame (origin on the ground under the rear axle, +X forward): wheelbase 0.324 m, LiDAR at x 0.302 z 0.133,
  camera x 0.319 z 0.18, IMU x 0.058 z 0.091, max steering 24°.
- **9 values are datasheet estimates marked `# VERIFY`** in `build_parts.py` (chassis standoff holes, LiDAR thread
  pattern and scan height, Jetson pattern, VESC and buck sizes, battery post spacing). Measure when parts arrive,
  re-run the CadQuery script. Print P03 (sensor mast) first as a fit test.
- Files live in the cloud project folder `roboracer-chassis/` (STL, STEP, DXF, BOM xlsx, CadQuery source).
  Details: `docs/chassis-README.md`.

## Software and simulation stack

- ROS 2 Jazzy + Gazebo Harmonic on Ubuntu 24.04. Packages: `roboracer_autonomy` (driver_node modes `race_stack`,
  `pure_pursuit`, `gap_follow`, `ml`; `ackermann_to_twist`; `race_monitor`; pure-numpy `core/`) and
  `roboracer_gazebo` (worlds, tracks, `sim.launch.py`, rviz). Tools: `make_tracks.py`, `gazebo_world.py`,
  `evaluate.py` (fast 2D sim, no ROS), `train_bc.py`, `make_video.py`.
- Tracks (own layouts, 1.6-2.2 m wide): `rr_oval` 41 m, `rr_hall_a` 57 m, `rr_technical` 85 m. Scenarios: time
  trial, `obstacles` (4 boxes), `race` (1v1), `race2` (1v2).
- **RaceStack** (default): min-curvature raceline + friction-limited speed profile, pure pursuit, and a predictive
  space-time sampling planner in the raceline frame (~135 candidate paths at 50 Hz, opponent pace model + alpha-beta
  speed filter, racecraft rules, closing-speed AEB). Gap-follow is the fallback if localisation is lost.
- **ML driver**: 109→128→128→2 MLP (108 LiDAR sectors + speed → steering, speed), behaviour cloning + DAgger in numpy.
  Laps its training tracks, crashes on unseen `rr_technical`.
- Full description: `docs/sim-README.md`, install guide `docs/INSTALL.md`.

## Results so far (2D sim only, nothing proven in Gazebo or on a real car yet)

- Time-trial best laps: oval 6.38 s, hall 7.70 s, technical 12.90 s.
- 1v1 vs a 65%-pace car: passes on all 3 tracks, 15 of 18 runs passed, 0 contact. 1v2 technical: contact in 2 of 6.
  Vs 75-85% pace it rarely passes (ForzaETH's published bar is 83%).
- Planner timing (Python, cloud CPU): 6.9 ms median clear track, 10 ms with cars; NN 0.17 ms. Scan-to-command latency
  not measured; target <30 ms, so planner inner loops should move to C++/numba before the Jetson.
- Full table: `docs/results-summary.md`; plan and analysis: `docs/how-we-win.md`.
- In progress in the cloud ("Make the car race-proof" thread, 2026-11-11): stress tests (noise, LiDAR dropout,
  latency, low grip, localisation error) added to `evaluate.py`; stack now survives 131/132 stress runs (was 91),
  1v1 contact-free in 36/36; working on 1v2 contact and passing 75-85% rivals, then ML generalisation.
  New code will arrive as an updated `roboracer-sim-code.tar.gz` in the project files.

## This laptop

- Ubuntu 24.04.5 (upgraded from 22.04 on 2026-11-11; declined the 26.04 offer), Ryzen 5 7520U, 14 GB RAM, AMD iGPU.
- Root partition is only 19 GB: `/opt/ros` is bind-mounted from `/home/opt-ros` (fstab). ROS 2 Jazzy + Gazebo 8.15.
- The Gazebo race sim runs without crashing (2026-11-11) thanks to local fixes: lidar visual name clash,
  node_runner shutdown, `timers` rename, `set +u` in the install script. **These fixes exist only on this laptop**,
  not yet in the cloud tarball, so merge carefully when new cloud code arrives (do not overwrite them).
- Open item: `race_monitor` reports a bogus first lap.

## Decisions made

- Classical race stack first (ForzaETH-style), ML only where it beats hand tuning; ML races only once it beats the
  planner on unseen tracks. ML roadmap: (1) track variety + DAgger, (2) residual on top of the planner,
  (3) PPO fine-tuning, (4) real-car data + Bayesian per-sector speed tuning.
- Map, raceline and speed profile are built from the car's own LiDAR before each race; planner makes its own path.
- Every planner parameter (grip, braking, steering lag, latency) must be measured on our own car (test table in
  `docs/how-we-win.md`), run in Gazebo first.
- All parts are original designs (neither ForzaETH nor the official build publishes printed parts).
- Docs are kept up to date in Sd's Google Drive (see links below), including an Ubuntu setup log of every install.

## Open next steps

1. Run race_stack in Gazebo here and record videos (1v1 hall, 1v2 technical), `ros2 bag record -a`.
2. Fix the `race_monitor` bogus first lap.
3. Push the laptop fixes back to the cloud project (or a git repo) so both copies match.
4. Fix 1v2 contact on technical; pass 75-85% pace rivals.
5. Move planner inner loops to C++/numba; measure scan-to-command latency.
6. ML iteration 1 (30+ generated tracks, domain randomisation, DAgger) until it laps unseen tracks.
7. Event-day routine: map track (slam_toolbox), compute raceline, slow safety lap within setup time.
8. Order hardware, measure the 9 VERIFY values, print P03 first, then real-car tests (steering map, grip, latency).
9. Watch for 2027 rules and dates; update the bible.

## Links

- Team bible (Claude Doc): https://claude.ai/artifact/BJZFcdf6J7ZdFvv2w3Q9Lz (copy: `docs/team-bible.md`)
- "RoboRacer: how we win" (plan): https://claude.ai/artifact/LzVYML4vbJxzhTnx1YY1ku (copy: `docs/how-we-win.md`)
- Sim setup doc: https://claude.ai/artifact/MWLzpTduKFeoQSXefknioP
- Google Drive folder "RoboRacer": https://drive.google.com/drive/folders/1nl92hCcU0z6I5Rw_f9yL-q0RfqgAsei2
  (Team Bible, How we win, Ubuntu setup log, Chassis/, Simulation/)
- Papers: ForzaETH race stack https://arxiv.org/abs/2403.11784 , Predictive Spliner https://arxiv.org/abs/2410.04868 ,
  LamarRacing https://arxiv.org/abs/2603.07126

## Hub files

`README.md` (index), `CHANGELOG.md` (sync log), `DECISIONS.md`, `cloud/` (mirror: chassis, sim-package,
archives, uploads), `docs/threads.md` (what each project thread did).

## docs/ index

| File | What |
|---|---|
| `docs/team-bible.md` | Full team bible: rules, BOM, architecture, perception, planning, control, sim, top teams, plan |
| `docs/how-we-win.md` | Strategy, 2D results, overtaking planner, latency, ML roadmap, real-car tests, rivals' mistakes |
| `docs/chassis-README.md` | Printed parts, measurements to take, print settings, assembly, rule checks |
| `docs/sim-README.md` | Simulation stack overview and commands |
| `docs/INSTALL.md` | Every application needed and how to install it |
| `docs/results-summary.md` | Last full 2D regression table |
| `docs/mount_positions_car_frame.csv` | Sensor positions in the car frame |
| `docs/threads.md` | Outcome of every project thread |
