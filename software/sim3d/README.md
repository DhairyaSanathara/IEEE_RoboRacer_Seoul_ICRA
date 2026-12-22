# roboracer-sim3d

Fast 3D-terrain simulation, terrain-aware race stack and learned driver for the ICRA 2027
RoboRacer 3D race (non-planar off-road track, many-on-many, camera-first sensing).

Pure Python (numpy, scipy, numba, matplotlib). No GPU, no ROS. Runs on the team laptop.
It is the development and training sim. The organisers' Isaac Sim package
(`autowarefoundation/autoware_off-road_sim`) stays the final check and needs an RTX 4070+ PC.

## Quick start

```bash
pip install numpy scipy numba matplotlib pillow
python3 tools/evaluate3d.py --track rr3d_hall --driver stack3d            # 3 laps alone
python3 tools/evaluate3d.py --track rr3d_hall --scenario race4 --laps 5   # 4-car race, start last
python3 tools/evaluate3d.py --track gen3d_900 --driver ml                 # learned driver, unseen track
python3 tools/evaluate3d.py --suite all --gate                            # full tables -> results/summary3d.md
python3 tools/render3d.py --track rr3d_hall --scenario race4              # picture + video in videos/
python3 tools/train_bc3d.py --tracks 40 --dagger 3                        # retrain the learned driver
```

After any change to `rr3d/plan.py` or `rr3d/tracks.py` delete `results/cache/` (plans are cached).

## What is inside

| File | What it does |
|---|---|
| `rr3d/terrain.py` | Track + features (flat-top ramp, wave, jump, curb, hill, bank, rough patch, surface change) -> height map, slopes, curvature, grip map, edge distance |
| `rr3d/sim.py` | Car model: dynamic bicycle, tyre saturation, friction circle, slope gravity, load change over crests and dips, free flight and landing impact, wall / car / ramp-face / roll-over / hard-landing / off-course crashes. Camera-style elevation patch (field of view, occlusion behind crests, other cars). `Stress` = sensor, grip, delay and map errors |
| `rr3d/plan.py` | Lane choice around features, minimum-curvature line in the chosen corridor, 3D speed plan (grip, slope, crest lift-off, cross slope, jumps with take-off and landing check) |
| `rr3d/stack.py` | Race stack: terrain-matching pose correction, pure pursuit with cross-track term, slope feed-forward, friction budget, grip adaptation, opponent tracker with blind-spot memory, overtake / follow / yield / emergency brake |
| `rr3d/ml.py` | Learned driver: camera elevation patch + own motion -> steering, speed. No map, no localisation. numpy inference |
| `rr3d/tracks.py` | `rr3d_hall` (indoor, walls, ramps, turf: modelled on the organisers' `iv26` hall), `rr3d_pump` (outdoor pump track, open grass), `rr3d_wild` (mixed surfaces), `rr3d_gp` (F1-style 3D training circuit, see `rr3d/gp.py`), `gen3d_<seed>` random tracks |
| `tools/evaluate3d.py` | Single runs and the test suite (time trial, stress matrix, 4-car races) with release gates |
| `tools/train_bc3d.py` | Imitation learning (behaviour cloning + DAgger) on random tracks |
| `tools/render3d.py` | Shaded top-down pictures and videos |

Cars: `offroad10` (1/10: wheelbase 0.325 m, track 0.255 m, wheel radius 0.055 m, forward stereo camera 110 deg)
and `max5` (1/5 RoboRacer-Max: wheelbase 0.48 m, track 0.44 m, wheel radius 0.10 m, 360 deg 3D LiDAR).
Geometry is from the organisers' USD files. Mass, tyre and motor values are our estimates.

## RoboRacer GP training circuit (16 Dec 2026)

`rr3d/gp.py` builds `rr3d_gp`, a 129.6 m F1-style circuit with the organisers' ramp sizes. Export it for Gazebo,
planners and AutoDRIVE with `tools/export_gp_track.py --out ../sim2d-and-ros2/ros2_ws/src/roboracer_tracks3d`
and draw previews with `tools/render_gp_preview.py`. Design, how-to and test results:
`../sim2d-and-ros2/ros2_ws/src/roboracer_tracks3d/README.md`. Terrain gained a `kerb` feature (bevelled F1-style
rumble strip).

## Results

See `results/summary3d.md` (generated) and `models/bc3d_policy_training.json`.

## What this sim does not model

Suspension travel and pitch dynamics in the air, tyre-soil deformation, wheel-by-wheel contact, real camera
images (the camera is modelled as an elevation patch with noise and occlusion, not pixels), real visual
SLAM failure modes, motor heat and battery sag. Numbers from this sim rank ideas and catch logic errors.
They are not lap-time predictions for the real car. Confirm in Isaac Sim, then on the car.

## Move to the organiser simulator

The organiser sim publishes `/ego/odom`, `/ego/imu`, `/ego/point_cloud`, `/ego/rgb`, `/ego/gnss` and takes
`/ego/drive` (AckermannDriveStamped). `Stack3D.step(obs)` needs pose, speed, yaw rate, pitch, roll and a
car-frame elevation patch. A ROS 2 node that fills `obs` from odometry plus an elevation map
(`elevation_mapping_cupy`) and publishes the returned steering and speed is the whole bridge.
