# f1tenth GitHub organisation: all 57 repositories, what they are, how useful they are to us

Snapshot: 9 Dec 2026, from `gh api search/repositories q=org:f1tenth fork:true` (57 repos incl. forks). All except `edx-platform` (1.4 GB, irrelevant) were shallow-cloned and read. Machine-readable version: [`repo_catalog.csv`](repo_catalog.csv) (stars, licence, size, last push).

Usefulness scale: ★★★★★ = use now / watch weekly · ★★★★ = use in the build · ★★★ = reference · ★★ = maps/history only · ★ = ignore.

## The 10 to start with (for Saturday)
1. **icra2027_race**: our event. `event.json` holds the dates; `pages/competition_rules.md` and `faq.md` are still "To be announced". Pull it weekly.
2. **roboracer_rules** + the v3.2026-draft on the event site: the vehicle rules (size band, torque, signature box).
3. **icra2026_race** and **iros2026_race**: the two newest real events. Hardware lists, results, track maps, the bridge, 4-car race procedure.
4. **f1tenth_labs_openrepo** (+ lab templates 1-10): the team's training path. Lab 10 is exactly our "car vs barricade" camera task on a RealSense + Jetson.
5. **f1tenth_system** + **vesc** + **ackermann_mux**: the real-car software base (drivers, safety mux).
6. **f1tenth_gym** (dev-jax) + **f1tenth_gym_ros** (dev-jazzy) + **f1tenth_gym_jax**: official simulators.
7. **f1tenth_planning**: controllers/planners to borrow.
8. **f1tenth_doc**: the build manual (BOM, wiring, VESC set-up).
9. **f1tenth_powerboard_v10**: power distribution board (gerbers + manual).
10. **f1tenth_racetracks**: 22 scaled real circuits with racelines for testing.

## What past events tell us (ICRA 2026, Vienna, 29 published hardware lists)
Data: [`past_races/icra2026/icra2026_team_hardware.csv`](past_races/icra2026/icra2026_team_hardware.csv) (parsed from `icra2026_race/hardware_lists/*.csv` + `_data/teams.yaml`).

| Choice | Count (of 29) |
|---|---|
| Traxxas 1/10 chassis (Fiesta ST Rally 14, Slash 4x4 8, 4-Tec 1) | 23 |
| Other 1/10 (Redcat Blackout SC) | 1 |
| 1/8 cars (Serpent SRX8, XRAY XB8/GTXE, Hobao) | 5 (all in the Master cup) |
| Velineon 3500 motor | 18 |
| VESC-family ESC (Trampa VESC 6 MkVI/MkIII, Flipsky) | 22 |
| Hokuyo LiDAR (UST-10LX/20LX/30LX) | 22 |
| Intel NUC compute | 10 · Jetson Orin NX 6 · Orin Nano/Super 5 · Xavier 3 · other 5 |
| 3S drive pack | 19 · 4S 8 · 2S 2 |
| RealSense camera listed | 7 (D435i ×3, D455 ×2, L515, T265) |

Results highlights (from `teams_and_results.yaml`): Master cup winner **UNICORN_Racing** (Serpent 1/8, Livox Mid-360 3D LiDAR, NUC 14, best lap 15.94 s); Classic cup winner **VAUL 2** (Slash 4x4, Hobbywing 3652SD 3300 KV on 4S, VESC MK6, Orin Nano, Hokuyo; 18.69 s). Fastest lap overall: LAMARRacing 14.59 s (Hobao 1/8, 4S). UPenn: Fiesta + Orin Nano Super + SICK TiM, 16.18 s.

Lessons for us: the proven recipe is **Traxxas 1/10 + Velineon or 3300 KV sensored + VESC 6 + 4S**. For ICRA 2027 swap the 2D LiDAR for a stereo depth camera + IMU (organiser car, roboracer.ai/3d), so the compute must be Orin-class.

## Tracks and maps collected
Folder [`tracks_and_maps/`](tracks_and_maps/) (README there). Real competition tracks: ICRA 2026 classic + master (0.019 m/px; 17.4 × 16.4 m and 36.4 × 16.4 m), IROS 2026 design (~52 × 32 m hall), CPS-Week 2018 Porto, ESWeek 2018 Torino, Montreal 2019, Columbia 2019, Berlin, ICRA 2022 virtual (Silverstone, Sochi, Oschersleben + obstacle versions). Plus 22 scaled F1/DTM circuits with racelines (GPL-3.0) and lab maps (Levine, Stata, Vegas, Skirk).
ICRA 2026 also published a **bridge side profile and a bridge checker script** (first non-flat element: good warm-up for the 3D track).

## Full catalogue (sorted by usefulness)

| # | Repo | Category | What it is | Use (1-5) | Why / action | Licence | Last push |
|---|---|---|---|---|---|---|---|
| 1 | [f1tenth_system](https://github.com/f1tenth/f1tenth_system) | Car software | Official onboard drivers: f1tenth_stack, VESC, ackermann_mux, teleop, LiDAR drivers (ROS 2) | ★★★★★ | Base of our real-car software; adapt to camera-only | MIT | 2026-09-11 |
| 2 | [vesc](https://github.com/f1tenth/vesc) | Car software | ROS 1/2 VESC driver + ackermann/odom conversion (BSD-3) | ★★★★★ | Needed if we use a VESC (recommended) | BSD-3-Clause | 2026-09-11 |
| 3 | [f1tenth_lab10_template](https://github.com/f1tenth/f1tenth_lab10_template) | Course | Lab 10 Vision: v4l2, camera calibration, depth triangulation, RT-DETRv2 detector + TensorRT on Jetson with RealSense | ★★★★★ | Directly our perception task (car vs barricade) | MIT | 2026-11-20 |
| 4 | [f1tenth_labs_openrepo](https://github.com/f1tenth/f1tenth_labs_openrepo) | Course | Current 10 ROS 2 labs: ROS, AEB, wall follow, FTG, SLAM+PP, RRT, MPC, MPPI, RL (PPO), Vision (RealSense + TensorRT detector) | ★★★★★ | Team training plan: everyone does labs 1-5; lab 10 = our perception start | - | 2026-11-23 |
| 5 | [f1tenth_doc](https://github.com/f1tenth/f1tenth_doc) | Docs | Build documentation source: BOM, assembly, firmware, Autoware, power board | ★★★★★ | Build manual: hardware BOM, wiring, VESC setup | NOASSERTION | 2026-11-17 |
| 6 | [icra2027_race](https://github.com/f1tenth/icra2027_race) | Event: ICRA 2027 | Our event site source: event.json (dates), pages/competition_rules.md + faq.md (still TBA), teams.json | ★★★★★ | Watch it: git pull weekly; rules/dates appear here first | - | 2026-12-08 |
| 7 | [icra2026_race](https://github.com/f1tenth/icra2026_race) | Past event | ICRA 2026 Vienna: rules, results, 29 team hardware lists, 2 track maps (classic/master, 0.019 m/px), bridge profile + checker, Qualisys mocap lap | ★★★★★ | Best data on what winning teams use; maps for our sim; bridge = first non-flat element | NOASSERTION | 2026-11-10 |
| 8 | [iros2026_race](https://github.com/f1tenth/iros2026_race) | Past event | IROS 2026 Pittsburgh: competition rules (multi-car, 4 cars), track design over Indianapolis layout, orientation slides | ★★★★★ | Newest competition-rules format; 4-car race procedure likely reused at ICRA 2027 | NOASSERTION | 2026-11-13 |
| 9 | [f1tenth_planning](https://github.com/f1tenth/f1tenth_planning) | Planning | Central repo of planners/controllers: pure pursuit, LQR, MPC, graph-based, examples on Spielberg | ★★★★★ | Pull controllers into our stack; compare with ours | MIT | 2026-07-30 |
| 10 | [roboracer_rules](https://github.com/f1tenth/roboracer_rules) | Rules | Official general rules (Jekyll page). Oct 2025 version: Velineon-equivalent motor wording | ★★★★★ | Diff against the v3.2026-draft on the event site | - | 2026-09-17 |
| 11 | [f1tenth_gym](https://github.com/f1tenth/f1tenth_gym) | Simulator | Official 2D gym (Python), dev-jax branch is the official multi-agent sim for 2027 | ★★★★★ | Our 2D sim baseline; RL/planning experiments | MIT | 2026-09-04 |
| 12 | [f1tenth_gym_ros](https://github.com/f1tenth/f1tenth_gym_ros) | Simulator bridge | ROS 2 bridge for the gym (dev-jazzy branch), Docker, URDF + meshes of the car | ★★★★★ | Run our ROS 2 stack in sim; car meshes for CAD reference | MIT | 2026-09-24 |
| 13 | [ackermann_mux](https://github.com/f1tenth/ackermann_mux) | Car software (fork) | Priority multiplexer for Ackermann commands (teleop vs autonomy) | ★★★★ | Safety: joystick override/kill-switch path | Apache-2.0 | 2021-11-10 |
| 14 | [f1tenth_lab2_template](https://github.com/f1tenth/f1tenth_lab2_template) | Course | Lab 2 AEB (iTTC) template | ★★★★ | Safety node | MIT | 2026-09-25 |
| 15 | [f1tenth_lab5_template](https://github.com/f1tenth/f1tenth_lab5_template) | Course | Lab 5 SLAM (slam_toolbox) + particle filter + pure pursuit | ★★★★ | Mapping/localisation workflow | MIT | 2026-09-29 |
| 16 | [f1tenth_lab7_template](https://github.com/f1tenth/f1tenth_lab7_template) | Course | Lab 7 MPC (kinematic model, OSQP) | ★★★★ | Controller for racing | MIT | 2026-10-23 |
| 17 | [f1tenth_lab8_template](https://github.com/f1tenth/f1tenth_lab8_template) | Course | Lab 8 MPPI sampling MPC | ★★★★ | Terrain-aware control candidate | MIT | 2026-10-23 |
| 18 | [f1tenth_lab9_template](https://github.com/f1tenth/f1tenth_lab9_template) | Course | Lab 9 RL with PPO, sim-to-real, ONNX deploy | ★★★★ | Learned driver pipeline | MIT | 2026-11-13 |
| 19 | [f1tenth_coursekit](https://github.com/f1tenth/f1tenth_coursekit) | Docs | Course documentation source (lectures, assignments) = roboracer.ai/learn-new | ★★★★ | Lecture notes for the team | NOASSERTION | 2026-10-26 |
| 20 | [f1tenth_powerboard_v10](https://github.com/f1tenth/f1tenth_powerboard_v10) | Hardware | Power board v10.1: manual, Altium files, gerbers, mechanical drawing | ★★★★ | Power distribution for our car or copy its design | - | 2024-12-21 |
| 21 | [f1tenth_racetracks](https://github.com/f1tenth/f1tenth_racetracks) | Maps | 22 real circuits (F1/DTM) scaled 1:10 with centerline + raceline CSVs (GPL-3.0) | ★★★★ | Ready test tracks for our raceline optimiser and sim; licence GPL-3.0 | GPL-3.0 | 2023-07-09 |
| 22 | [f1tenth_gym_jax](https://github.com/f1tenth/f1tenth_gym_jax) | Simulator | JAX multi-agent gym, jittable, trained PPO models included | ★★★★ | Massively parallel RL training on GPU | MIT | 2026-05-28 |
| 23 | [roboracer-site](https://github.com/f1tenth/roboracer-site) | Website | Source of roboracer.ai incl. /3d page data (public/data/going3d.json), past races list, course content, assembly viewer of the F1TENTH car (URDF meshes) | ★★★★ | Check going3d.json for 3D simulator/stack/car news; past_races.json lists every event | - | 2026-12-07 |
| 24 | [teleop_tools](https://github.com/f1tenth/teleop_tools) | Car software (fork) | joy/key/mouse teleop | ★★★ | Manual driving stage (step 1 of our test flow) | - | 2025-02-10 |
| 25 | [ESweek2021_educationclassA3](https://github.com/f1tenth/ESweek2021_educationclassA3) | Course | ESWeek 2021 class: follow-the-gap, pure pursuit, graph-based planner (TUM) in gym | ★★★ | Quick algorithm demos | MIT | 2022-11-14 |
| 26 | [f1tenth_lab1_template](https://github.com/f1tenth/f1tenth_lab1_template) | Course | Lab 1 ROS 2 intro template | ★★★ | Onboarding | MIT | 2026-09-16 |
| 27 | [f1tenth_lab3_template](https://github.com/f1tenth/f1tenth_lab3_template) | Course | Lab 3 wall following (PID) | ★★★ | Onboarding | MIT | 2026-09-25 |
| 28 | [f1tenth_lab4_template](https://github.com/f1tenth/f1tenth_lab4_template) | Course | Lab 4 follow the gap | ★★★ | Reactive fallback | MIT | 2026-09-25 |
| 29 | [f1tenth_lab6_template](https://github.com/f1tenth/f1tenth_lab6_template) | Course | Lab 6 RRT motion planning | ★★★ | Overtaking planner ideas | MIT | 2026-10-22 |
| 30 | [roboracer_event_tools](https://github.com/f1tenth/roboracer_event_tools) | Event tooling | Organisers' toolkit: site builder, bracket, track designer, tube_layout (25 ft tubes) | ★★★ | Learn how tracks are drawn and how the bracket/scoring works; reuse track designer for our lab track | AGPL-3.0 | 2026-12-08 |
| 31 | [vesc_firmware](https://github.com/f1tenth/vesc_firmware) | Firmware | Custom VESC firmware files used in F1TENTH (VESC Tool 2.06/3.00) | ★★★ | Reference configs | - | 2022-02-25 |
| 32 | [vesc-firmware](https://github.com/f1tenth/vesc-firmware) | Firmware (fork) | VESC 6 firmware 5.02 + vesc6_upenn_foc.xml motor config | ★★★ | Starting motor config for Velineon on VESC 6 | - | 2021-01-13 |
| 33 | [particle_filter](https://github.com/f1tenth/particle_filter) | Localisation (fork) | Fast MCL particle filter with RangeLibc (2D LiDAR) | ★★★ | 2D track test car; not for camera-only 3D | - | 2026-12-02 |
| 34 | [iv2026_race](https://github.com/f1tenth/iv2026_race) | Past event | IV 2026 Detroit event site source: rules, resources, results | ★★★ | Rules/format history | NOASSERTION | 2026-08-10 |
| 35 | [AutonomousRacing_Literature](https://github.com/f1tenth/AutonomousRacing_Literature) | Research (fork) | Bib/CSV of autonomous racing papers (survey 2022) | ★★★ | Reading list | MIT | 2022-04-06 |
| 36 | [foxglove-onboard](https://github.com/f1tenth/foxglove-onboard) | Tools (fork) | Foxglove Studio telemetry how-to | ★★★ | Live telemetry dashboard | MIT | 2023-06-06 |
| 37 | [f1tenth_benchmark](https://github.com/f1tenth/f1tenth_benchmark) | Benchmark | 2024 benchmark harness draft (control tasks) | ★★ | Ideas for our evaluation scripts | MIT | 2024-05-03 |
| 38 | [f1tenth_docker_agent](https://github.com/f1tenth/f1tenth_docker_agent) | Competition infra | Docker agent template for virtual competitions | ★★ | Use if a sim qualifier is announced | MIT | 2021-08-28 |
| 39 | [f1tenth_scan_matching_template](https://github.com/f1tenth/f1tenth_scan_matching_template) | Course | Scan matching lab (PL-ICP) | ★★ | 2D only | MIT | 2025-01-30 |
| 40 | [f1tenth_labs](https://github.com/f1tenth/f1tenth_labs) | Course (legacy) | Old ROS1 labs + LaTeX handouts | ★★ | Use openrepo instead | - | 2023-02-03 |
| 41 | [hardware_improvements](https://github.com/f1tenth/hardware_improvements) | Hardware | Earlier power board designs (SMD/THT) | ★★ | Reference | MIT | 2023-02-15 |
| 42 | [range_libc](https://github.com/f1tenth/range_libc) | Localisation (fork) | Fast 2D ray casting (CDDT), C++/Python | ★★ | Dependency of particle_filter | NOASSERTION | 2026-12-02 |
| 43 | [F110CPSWeek2018](https://github.com/f1tenth/F110CPSWeek2018) | Past event | Porto 2018 GP: code from CTU, KAIST, KTH, SNU, UConn, Unimore, UVA | ★★ | Old ROS1 code; good to see diverse winning approaches | - | 2018-10-02 |
| 44 | [icra_2022_logs](https://github.com/f1tenth/icra_2022_logs) | Past event | ICRA 2022 virtual race head-to-head logs + replay; maps Silverstone/Sochi/Oschersleben (+obstacle variants) | ★★ | Maps for sim; logs show virtual-race behaviour | GPL-3.0 | 2022-05-18 |
| 45 | [vtc2026-race](https://github.com/f1tenth/vtc2026-race) | Past event | VTC 2026 event site source | ★★ | Format history only | NOASSERTION | 2026-07-29 |
| 46 | [roborace_publications](https://github.com/f1tenth/roborace_publications) | Research | Bibtex of RoboRacer publications | ★★ | Reading list | MIT | 2025-06-24 |
| 47 | [F1TENTH_SVL-Simulator](https://github.com/f1tenth/F1TENTH_SVL-Simulator) | Simulator | SVL/Unity 3D maps + sensor configs (incl. D435i) for the car | ★★ | SVL is discontinued; idea source for 3D sim sensors | MIT | 2021-11-17 |
| 48 | [f1tenth_simulator](https://github.com/f1tenth/f1tenth_simulator) | Simulator (archived) | Old ROS1 2D simulator; contains Porto/Torino/Columbia/Montreal race maps | ★★ | Use for maps only | - | 2022-01-05 |
| 49 | [f1tenth_baselines](https://github.com/f1tenth/f1tenth_baselines) | Benchmark | NeurIPS 2019 baselines for 3 benchmarks | ★ | Historical | - | 2020-05-15 |
| 50 | [f110_ros](https://github.com/f1tenth/f110_ros) | Course (archived) | 2019 ESE 680 skeleton code (ROS1) | ★ | Historical | - | 2020-03-04 |
| 51 | [vesc-release](https://github.com/f1tenth/vesc-release) | Firmware | Empty/placeholder | ★ | - | - | 2023-03-17 |
| 52 | [f1tenth_media](https://github.com/f1tenth/f1tenth_media) | Media | Banners/schedules 2020 | ★ | - | - | 2020-07-06 |
| 53 | [edx-platform](https://github.com/f1tenth/edx-platform) | Other (fork) | Open edX platform fork (1.4 GB) for online course | ★ | Not cloned; irrelevant | AGPL-3.0 | 2021-01-05 |
| 54 | [F110ESWeek2018](https://github.com/f1tenth/F110ESWeek2018) | Past event | Torino 2018 GP: team list/assets | ★ | Historical | - | 2018-10-08 |
| 55 | [iros_2021_logs](https://github.com/f1tenth/iros_2021_logs) | Past event | IROS 2021 head-to-head logs (rounds to final) | ★ | Historical | MIT | 2021-09-29 |
| 56 | [GoProROS](https://github.com/f1tenth/GoProROS) | Sensors | GoPro as ROS webcam | ★ | Not needed | MIT | 2025-03-05 |
| 57 | [f1tenth_gym_onboard](https://github.com/f1tenth/f1tenth_gym_onboard) | Simulator | 2020 Gym wrapper running on the car | ★ | Obsolete | - | 2020-03-26 |
## Licences (summary)
MIT: most labs, gym, gym_ros, gym_jax, planning, system, docker agent, SVL, GoProROS, powerboard repo text. BSD-3: vesc. Apache-2.0: ackermann_mux. GPL-3.0: f1tenth_racetracks, icra_2022_logs (copyleft: keep their maps in a separate folder if we ever publish code). AGPL-3.0: roboracer_event_tools. NOASSERTION/none: past event repos, roboracer-site, coursekit, doc, particle_filter, range_libc, roboracer_rules (all rights reserved by default: use for reference, do not redistribute publicly). Our knowledge base copies are for internal team use only.
