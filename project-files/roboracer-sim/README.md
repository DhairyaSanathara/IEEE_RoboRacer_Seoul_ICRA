# RoboRacer simulation stack (Gazebo + fast 2D sim)

Everything we need to race a 1/10-scale autonomous car in simulation before the real car exists:
race tracks, a Gazebo model of **our** car (sensor positions from the chassis CAD), the driving
software, a lap-time / precision test, and a machine-learning driver with its training pipeline.
The driving code uses the standard F1TENTH/RoboRacer ROS 2 topics, so the same nodes later run on
the real car.

```
roboracer-sim/
├── scripts/install_ubuntu24.sh     one-shot install: ROS 2 Jazzy + Gazebo Harmonic + build
├── docs/INSTALL.md                 every application we need, why, and how to install it
├── tools/
│   ├── make_tracks.py              tracks -> raceline, speed profile, maps, Gazebo worlds
│   ├── gazebo_world.py             car model (SDF) + world + ros_gz_bridge config generator
│   ├── evaluate.py                 lap-time, stress and head-to-head tests with release gates (no ROS needed)
│   └── train_bc.py                 ML driver training: imitation + DAgger on random tracks (numpy only)
├── models/bc_policy.npz            trained ML driver v2 (ensemble; bc_policy_v1.npz = the first one)
├── results/                        test report + plots from the last run
└── ros2_ws/src/
    ├── roboracer_autonomy/         ROS 2 Python package (the "brain")
    │   └── roboracer_autonomy/
    │       ├── core/               pure-numpy algorithms, no ROS: track, raceline, controllers,
    │       │                       robust (pose fix, grip, trim, latency, wall guard), sim2d, metrics, ml
    │       ├── driver_node.py      scan + odom -> drive   (modes: race_stack, pure_pursuit,
    │       │                       gap_follow, ml)
    │       ├── ackermann_to_twist.py   Ackermann command -> Gazebo steering plugin
    │       └── race_monitor.py     lap timer, cross-track error, wall clearance, CSV report
    └── roboracer_gazebo/           worlds/, tracks/, launch/sim.launch.py, rviz/
```

## Quick start (Ubuntu 24.04)

```bash
bash scripts/install_ubuntu24.sh          # once, ~30 min
# new terminal:
ros2 launch roboracer_gazebo sim.launch.py                                   # time trial
ros2 launch roboracer_gazebo sim.launch.py track:=rr_technical scenario:=obstacles
ros2 launch roboracer_gazebo sim.launch.py scenario:=race                    # 1 v 1
ros2 launch roboracer_gazebo sim.launch.py mode:=gap_follow                  # no map needed
ros2 launch roboracer_gazebo sim.launch.py mode:=ml model_path:=$PWD/models/bc_policy.npz
ros2 launch roboracer_gazebo sim.launch.py autodrive:=false   # then drive yourself:
ros2 run teleop_twist_keyboard teleop_twist_keyboard --ros-args -r cmd_vel:=/ego/cmd_vel
```
Gazebo opens with the track and the car; the car starts driving after ~3 s. RViz shows the LiDAR,
the planned path, the track walls and the camera image. Lap times print in the terminal, and a
CSV report is written to `~/roboracer_results/` when you press Ctrl-C.

Gazebo slow? Run `gui:=false` (physics only, watch in RViz), or test in the 2D sim below first.

## Fast 2D test (any OS with Python 3, no ROS)

```bash
pip install numpy scipy pillow matplotlib pyyaml
python3 tools/evaluate.py --track rr_hall_a --driver race_stack --scenario time_trial --laps 5 --plot results/tt.png
python3 tools/evaluate.py --all          # full regression suite -> results/summary.md
```
The 2D sim runs 10-50x faster than real time (`pip install numba` makes the LiDAR ray casting
compiled; without it everything still works, slower), so use it for tuning and Gazebo for the final check.

## Robustness tests and release gates

```bash
python3 tools/evaluate.py --suite all --gate      # ~13 min on 4 cores -> results/robustness.md, exit code 1 if a gate fails
python3 tools/evaluate.py --suite stress --gate   # only the stress matrix
python3 tools/evaluate.py --suite race --gate     # only head-to-head (65 / 75 / 85 % rivals, 1v2, race under stress)
python3 tools/evaluate.py --track rr_hall_a --stress very_low_grip      # one condition
```
Stress conditions (`STRESSES` in `tools/evaluate.py`, each worse than we expect on the car):
LiDAR noise x3, LiDAR dropouts (15 % of beams + blind sectors), 20 % of scans lost, 80 ms latency,
grip -20 % and -33 %, localisation jitter + drift, wrong odometry gain + servo trim, crooked start,
and all of them at once. Gates: >= 97 % of stress runs finish clean, zero contact in any race,
every 65 %-pace rival passed. Run the gate before every change that goes on the car.

What keeps the car alive under those conditions (`core/robust.py`, used by RaceStack and the ML driver):

| problem on a real car | what the stack does |
|---|---|
| localisation jitters / drifts a few cm | `PoseRefiner`: aligns every scan with the map and corrects the pose; slows down if the scan stops fitting the map |
| floor has less grip than at home | `GripMonitor`: detects understeer from the IMU, estimates the real grip, scales all speeds |
| scan-to-wheel delay | `LatencyEstimator` measures it while driving; the planner starts from where the car will be |
| servo not centred | `TrimEstimator` learns the offset on straights |
| map / planner wrong about a wall | `WallGuard`: raw-LiDAR corridor check, steers away and slows |
| LiDAR beams with no return | filled from neighbours (`clean_ranges`), tracked objects coast through lost scans |
| nose against a box, every path blocked | backs up 0.5 m and plans again |
| box beside the apex of a narrow corner: no path at the normal margins | squeeze mode: threads the real gap at <= 2 m/s with reduced margins (`squeeze_wall_margin`, `squeeze_obst_margin`) |
| ML net stalls in front of a box dead centre | backs up, follow-the-gap picks a side for 2.5 s, then the net drives again |

Latest full run (2026-11-11, 3 seeds): race stack 198/198 stress runs clean and 45/45 races without contact;
ML driver 195/198. Before/after tables: `results/robustness.md`, `results/robustness_before.md`.
Compute per control step: `results/control_step_timing.json` (ML driver 0.39 ms, race stack 4-9 ms on one cloud core).

## Tracks

| track | length | what it tests |
|---|---|---|
| `rr_oval` | 41 m | first run, basic tuning |
| `rr_hall_a` | 57 m | long straight, hairpin, narrow S-section (event-hall style) |
| `rr_technical` | 85 m | many corners, narrow section, chicanes |
| `Spielberg`, `Monza`, ... | 250-400 m | 1:10 copies of real F1 circuits from f1tenth_racetracks (`--import`) |

The event-style tracks are our own layouts at RoboRacer scale (1.6-2.2 m wide corridors). Each
scenario exists as a Gazebo world: `<track>.sdf` (alone), `_race.sdf` (1v1), `_race2.sdf` (1v2),
`_obstacles.sdf` (4 boxes on the racing line). When we see the real event track we map it with
slam_toolbox, extract its centre line, and run `python3 tools/make_tracks.py --csv event.csv`.

## How the driving works

1. **Raceline** (`core/raceline.py`): minimum-curvature path inside the track (bounded least
   squares), then the fastest speed the tyres allow at every point from the friction circle
   `v = sqrt(mu*g/kappa)` with acceleration and braking passes.
2. **Pure pursuit** follows it: steer = atan(2 L sin(alpha) / Ld), lookahead grows with speed.
3. **RaceStack** (default) adds: LiDAR points not explained by the known walls = obstacles;
   they are clustered and tracked (speed along the track); if one is ahead we pick the side
   with room, blend into a passing lane, hold it alongside, then rejoin the raceline. If no
   side has room we follow at a safe gap (adaptive cruise). An emergency brake (time-to-
   collision on the car's own path) sits on top of every mode.
4. **Follow-the-gap** is the map-free fallback (and what the car uses if localisation is lost).
5. **ML driver**: an ensemble of small neural nets, LiDAR (108 sectors) + speed + yaw rate ->
   steering + speed, trained by copying RaceStack on dozens of random tracks and then DAgger (the
   net drives, the expert corrects), wrapped in the same robustness layer. See below.

## ML driver

```bash
python3 tools/train_bc.py                          # ~25 min on 4 cores: 40 random tracks + rr_oval + rr_hall_a
python3 tools/train_bc.py --report-only            # steering / speed error on held-out tracks
python3 tools/evaluate.py --suite unseen           # closed loop on rr_technical + 6 random tracks it never saw
python3 tools/evaluate.py --track gen_903 --driver ml      # any random track: gen_<seed>
```
Training randomises LiDAR noise, dropouts, lost scans, latency, grip, servo trim and start pose in
every rollout; the net sees the degraded observation while the expert labels the true state.
`rr_technical` and `gen_900..905` are never used for training (`HELD_OUT` in `tools/train_bc.py`).
Next step when the real car exists: add its recorded laps to the same dataset, then RL fine-tuning
(PPO) starting from this network.

## Car model

Geometry from `/mnt/project-files/roboracer-chassis/mount_positions_car_frame.csv` (origin on the
ground under the rear axle, +X forward): wheelbase 0.324 m, LiDAR (Hokuyo UST-10LX: 270 deg,
1080 beams, 40 Hz, 10 m) at x 0.302 z 0.133, RealSense D435i colour camera at x 0.319 z 0.18,
IMU at x 0.058 z 0.091, rear signature box up to 0.305 m. Max steering 24 deg. If the chassis
changes, edit the constants at the top of `tools/gazebo_world.py` and `CarParams` in
`core/controllers.py`, then re-run `tools/make_tracks.py`.
