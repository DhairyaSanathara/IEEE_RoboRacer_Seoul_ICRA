# RoboRacer 2027 — project context

## Goal
Our IEEE student team is entering the **RoboRacer** autonomous racing competition (https://roboracer.ai/,
formerly F1TENTH) in **2027**. We are building a 1/10-scale autonomous car **from scratch** and aim to
win on the first attempt. Until the real car exists, all driving software is developed and tested in
simulation, using the standard F1TENTH/RoboRacer ROS 2 topics so the same nodes later run on the car.

## Full project context (imported)
@PROJECT_CONTEXT.md

`PROJECT_CONTEXT.md` summarises the whole claude.ai project (goal, rules, team, chassis, sim stack, results,
decisions, next steps). Longer copies of the key docs are in `docs/` (team bible, how-we-win plan, chassis
README, sim README, INSTALL, results summary, sensor positions). Read those on demand, not every session.

## Hub layout and rules
`~/roboracer` is the project hub (index in `README.md`). `cloud/` is a read-only mirror of the cloud project
files: never edit it, it is overwritten on sync. `roboracer-sim/` is the working copy with the laptop-only fixes:
edit and run code there. Record every important change or sync as a dated entry at the top of `CHANGELOG.md`,
and new decisions at the bottom of `DECISIONS.md`. When new code arrives in `cloud/archives/`, merge it into
`roboracer-sim/` without losing the local Gazebo fixes listed under Setup status.

## Where things are
- `~/roboracer/roboracer-sim/` — simulation + driving stack (start with its `README.md`)
  - `docs/INSTALL.md` — every application we need and why; step-by-step install
  - `scripts/install_ubuntu24.sh` — one-shot install of ROS 2 Jazzy + Gazebo Harmonic + build
  - `tools/` — `make_tracks.py` (tracks, raceline, worlds), `gazebo_world.py` (car SDF + bridge),
    `evaluate.py` (fast 2D sim, no ROS), `train_bc.py` (imitation-learning driver)
  - `ros2_ws/src/roboracer_autonomy/` — driver node (modes: race_stack, pure_pursuit, gap_follow, ml),
    pure-numpy core (track, raceline, controllers, sim2d, metrics, ml), race_monitor
  - `ros2_ws/src/roboracer_gazebo/` — worlds, tracks, `launch/sim.launch.py`, rviz config
  - `models/bc_policy.npz` — trained ML driver; `results/summary.md` — last regression test
- Google Drive project folder id: `1nl92hCcU0z6I5Rw_f9yL-q0RfqgAsei2`
- Drive setup log (Google Doc) id: `1Q5iZjBboof58yGPaCdUU1aUd3n42RYmDRrW4VK3Q9Zs` — add one entry per
  finished setup step: date, what, command, result, problem/fix.
- Code came from the project library file `roboracer-sim-code.tar.gz` (sha256
  4de58c208c40b2c62168bf0cb1053e745fa39ac89a7e2181a0fbe1c04459d855), version with the overtaking planner.

## Stack decisions
- Ubuntu **24.04**, ROS 2 **Jazzy** (LTS to 2029), Gazebo **Harmonic** (gz-sim 8) via `ros-jazzy-ros-gz`.
- Python 3 + numpy/scipy/Pillow/matplotlib for planning, control, ML and tests.
- Fast 2D sim (`tools/evaluate.py`) for tuning; Gazebo for the final check.
- Real car will run Ubuntu on a Jetson; driving code stays ROS 2 topic-compatible (`/ego/scan`,
  `/ego/odom`, `/ego/drive`, `/ego/camera/image_raw`, `/ego/imu`).

## This laptop (checked 2026-11-11)
- Ubuntu **24.04.5** (upgraded from 22.04 on 2026-11-11), ROS 2 Jazzy, Gazebo Sim 8.15, GNOME on Wayland.
- AMD Ryzen 5 7520U (8 threads), 14 GiB RAM, AMD Radeon integrated GPU (Mesa 25.2, no NVIDIA), ~57 GB free on /home.
- `sudo` needs the owner to type the password, so give them the exact command to run themselves.
- Integrated GPU: if Gazebo lags, launch with `gui:=false` and watch in RViz.
- Do **not** set `LIBGL_ALWAYS_SOFTWARE=1`: Gazebo's ogre2 renderer then segfaults in Mesa
  (`driCreateNewScreen3`). `sim.launch.py` unsets it and sets `QT_QPA_PLATFORM=xcb` on Wayland.

## Setup status
1. Machine checked — done (2026-11-11).
2. Sim code copied to `~/roboracer/roboracer-sim`, checksum verified — done (2026-11-11).
3. Install ROS 2 Jazzy + Gazebo Harmonic: done (upgraded to 24.04, then `scripts/install_ubuntu24.sh`).
4. Build: `source /opt/ros/jazzy/setup.bash && python3 tools/make_tracks.py && cd ros2_ws && colcon build --symlink-install && source install/setup.bash`. Done.
5. Gazebo test: `ros2 launch roboracer_gazebo sim.launch.py track:=rr_hall_a scenario:=race mode:=race_stack`.
   Runs without crashing as of 2026-11-11 (gz sim 8.15.0, all `/ego/*` topics up). Fixes made that day:
   the car SDF had a visual and the gpu_lidar sensor both named `lidar` (render-scene name clash,
   which segfaulted Ogre2GpuRays), so the visual is now `lidar_visual`. The nodes now shut down through
   `roboracer_autonomy/node_runner.py` so they can publish and log after Ctrl-C. The install script
   now uses `set +u` around `source setup.bash`.

## Next steps
- Log steps 3–5 in the Drive setup log.
- race_monitor reported a bogus first lap (0.040 s, min wall -1231 cm) right after the start in Gazebo,
  probably because the start line or the lap timer is armed at spawn. Investigate in `core/metrics.py`.
- Meanwhile the 2D sim works without ROS:
  `pip install numpy scipy pillow matplotlib pyyaml && python3 tools/evaluate.py --all`
- Later: tune race_stack overtaking (race2 scenario), slam_toolbox for real-track mapping, car hardware.
