# RoboRacer: how we win

Copy of the Claude Doc https://claude.ai/artifact/LzVYML4vbJxzhTnx1YY1ku as of 2026-11-11 (rev 11). The online doc is the source.

## Summary

We win the way the strongest teams already win: a fast, precise classical race stack first, with learning added where it beats hand tuning. ForzaETH (ETH Zurich) won the German GP 2022 and ICRA 2023 with a minimum-curvature raceline, a pure-pursuit-style controller and Frenet-frame overtaking. LamarRacing set the fastest time trial at ICRA 2026 but finished only 4th head to head. So both lap time and racecraft decide the result.

The car's planner was rebuilt so it overtakes instead of waiting. Each control step it draws about 135 possible paths, predicts where every other car will be at each moment (they brake for corners too), and drives the fastest path that stays clear in space and time. In the 2D simulator it passes a 65%-pace car on all three tracks with no contact across 6 random seeds, and its time-trial laps are unchanged.

The car still has to prove this in Gazebo on the laptop and then on the real track.

## Results in the 2D simulator

In a 1 v 1 against a car at 65% of our pace, the new planner passed in 15 of 18 runs and touched nothing in all 18. Every run is 3 laps from a standing start; "best lap" equal to the time-trial lap means we got past and drove free.

| Track | Time trial best lap (s) | Boxes on track, before → now (s) | 1 v 1: before | 1 v 1: now (6 seeds) | 1 v 2: now (6 seeds) |
|---|---|---|---|---|---|
| Oval, 41 m | 6.38 | 7.08 → 6.38 | stuck behind, 9.84 s laps | passed in 5 of 6, no contact | never passed, no contact |
| Hall, 57 m | 7.70 | 8.96 → 8.18 | stuck behind, 11.84 s laps | passed in 6 of 6, no contact | passed both in 6 of 6, no contact |
| Technical, 85 m | 12.90 | 13.82 → 13.34 | hit a wall | passed in 4 of 6, no contact | passed in 4 of 6, contact in 2 of 6 |

Against faster opponents it mostly stays behind safely: at 75% pace it passed only on the hall track, and at 85% it never passed. ForzaETH's best published planner passes cars at up to 83% of its own speed, so that is the bar to reach.

Caveats: the opponents are simple raceline followers that never move out of our way, and this is our own 2D simulator, not Gazebo.

## The driving stack

One classical stack, built from the parts that won races, with a neural net to be added on top once it earns its place. Everything feeds a single planner. The map, raceline and speed profile are built in the minutes before a race from the car's own LiDAR, so no path is given to us; the planner then makes its own path 50 times a second. If localisation is lost, a reactive gap-follow driver takes over until it recovers.

## How it overtakes instead of stopping

The car asks "which path gets me furthest down the track soonest without touching anything, now and in the next 2 to 3 seconds?". Stopping is only what happens when every path is worse than following.

1. **Its own path every step.** 15 sideways offsets from the raceline × 3 merge lengths × 3 ways to rejoin ≈ 135 candidate paths, rebuilt at 50 Hz. Each is clipped 0.20 m inside the walls and checked against the steering lock.
2. **A speed plan for each path.** Raceline speed, capped by the path's own curvature (friction 0.85), then braking and acceleration passes. That gives the time at which we reach every point.
3. **Where the others will be.** Each LiDAR cluster that is not a known wall is tracked, and a small filter estimates its speed. A moving car is assumed to keep its pace as a share of raceline speed, so the prediction brakes for corners. (A constant-speed guess made us attempt passes into braking zones.)
4. **Space and time check.** A path is blocked only if our car and theirs overlap at the same place at the same moment.
5. **Cost = lap time.** Time to the end of the horizon, plus small penalties for leaving the raceline, changing plan, or switching sides mid-pass. A blocked path costs the time spent following.
6. **Racecraft rules on top.** Side by side and the move fails while the other car is ahead: ease off and tuck in. Level or ahead: never brake into its path. A car beside us closes in sideways: drop back hard. The emergency brake reacts to closing speed, not distance alone.

The planning frame is the raceline itself, not the track centerline (the centerline frame folded over on the oval's hairpins; switching fixed oval overtaking and obstacle laps, oval boxes 7.96 → 6.38 s).

## Speed and responsiveness

The sensors and steering are the slow part: LiDAR scan every 25 ms (40 Hz); servo and motor take tens of ms.

| Step | Measured now | Target on the car |
|---|---|---|
| Neural net (features + network) | 0.17 ms median, 0.24 ms p95 | under 0.5 ms |
| Race planner, track clear | 6.9 ms median, 14 ms p95 | under 3 ms |
| Race planner, cars around | 10 ms median, 15 ms p95 | under 5 ms |
| New LiDAR scan arrives | every 25 ms | fixed by the sensor |
| Scan to drive command, end to end | not measured yet | under 30 ms |

Measured in Python on a 4-core cloud CPU over 1,500 steps of a 1 v 2 race. The Jetson is slower per core, so the planner's inner loops move to C++ (or numba) before the car runs (usually 5 to 10× faster). ForzaETH reported 6.4 ms perception latency. What makes the car respond sooner is a shorter scan-to-wheels chain: process each scan as it lands, publish the command straight away, tune servo and speed controller.

## The ML model: role and training

The network races only when it beats the classical planner on tracks it has never seen. Today: 109 → 128 → 128 → 2 network (108 LiDAR sectors plus speed in, steering and speed out), trained in numpy by copying the planner then DAgger (10 rounds, 58,524 samples). Laps its training tracks (oval 8.38 s, hall 9.98 s vs 6.38 / 7.70 s for the planner), crashes on the unseen technical track.

| Iteration | What changes | Pass before moving on |
|---|---|---|
| 1. Variety | 30+ generated tracks, widths 1.4-2.4 m, friction 0.6-1.0, LiDAR noise, 0-40 ms latency, boxes and cars; re-run DAgger with the new planner as teacher | laps 10 unseen tracks with no contact |
| 2. Residual | Network outputs a small correction on top of the planner (steering trim, speed scale per corner) | faster than the planner alone on unseen tracks, same contact rate |
| 3. Reinforcement learning | PPO (stable-baselines3) fine-tunes the residual in a fast vectorised sim; reward = progress minus wall proximity and contact | beats iteration 2 lap time by ≥2% across random tracks |
| 4. Real data | Train on logged real-car laps; tune per-sector speed scalers with Bayesian optimisation (as ForzaETH did) | lap time improves on the real track with no new incidents |

Learning also helps with rival prediction (Predictive Spliner used a Gaussian process) and grip estimation from the IMU. Each iteration is a separate run with its own saved model and evaluation table.

## Analysis and testing on the real car

Every number the planner uses must be measured on our own car. Run in this order, first in Gazebo.

| Test | How | What we learn | Pass mark |
|---|---|---|---|
| Vibration | IMU ≥200 Hz driving straight at 2, 4, 6 m/s; FFT | Chassis and LiDAR-mount resonances | No peak near the LiDAR scan rate; wall points within ±2 cm |
| Steering map | Command fixed angles, measure circle radius | True angle per command, L/R asymmetry | Error under 1° |
| Steering and motor lag | Step commands, log odometry and IMU | Delay and rise time | Model matches log within 10% |
| Grip | Constant-radius circle, speed up until it slides; repeat on event floor | Friction behind every corner speed | Raceline uses 90% of measured grip |
| Braking and acceleration | Full-throttle and full-brake runs | Speed profile limits | Measured limits in config |
| Speed sensing | Wheel-speed vs LiDAR motion at high speed | Wheel-slip error | Under 5%, or fused with IMU |
| Localisation | Known laps vs fixed markers | Drift and failures under slip | Under 10 cm, no jumps |
| Latency | Timestamp scan arrival and command output | Real scan-to-command delay | Under 30 ms |
| Heat and battery | 20-minute run, log Jetson clocks and voltage | Throttling and speed loss | No throttling; pace held |
| Racecraft | Second car on track, 50 passes | Real contact and pass rate | Zero contact in 50 runs |

## Mistakes other teams made, and what we do instead

| Mistake | Who / where | Our countermeasure |
|---|---|---|
| Cartographer localisation failed under wheel slip, car hit barrier | ForzaETH | Particle filter with slip-aware odometry; gap-follow fallback when confidence drops |
| ERPM velocity wrong when tyres slipped | ForzaETH | Fuse IMU and LiDAR motion; grip test on event floor |
| IMU drift corrupted the state estimate | ForzaETH | Calibrate at every start; bias estimation in the filter |
| Raceline optimiser ignored real grip | ForzaETH | Measured friction plus per-sector speed scalers tuned on real laps |
| Parked boxes mistaken for cars and vice versa | ForzaETH | Tracker with speed filter; under 0.8 m/s treated as static |
| Spline overtakes impossible on narrow tracks | ForzaETH | Every path checked against real lane width and steering lock |
| Fastest time trial at ICRA 2026, only 4th head to head | LamarRacing | Racecraft tested as hard as lap time: 1v1 and 1v2 suites |
| ICRA 2026 track had a bridge and deliberate barrier gaps | ICRA 2026 Vienna | Never steer toward "open space" alone; detection checked against the map, gaps mapped |
| AEB fired for a car driving away ahead | our own sim, fixed | Brake on closing speed |
| Assumed rivals keep constant speed | our own sim, fixed | Predict rivals braking for corners |

Sources: [ForzaETH race stack](https://arxiv.org/abs/2403.11784), [Predictive Spliner](https://arxiv.org/abs/2410.04868), [LamarRacing trajectory paper](https://arxiv.org/abs/2603.07126).

## Videos, and recording them in Gazebo

2D-sim clips are in `roboracer-sim/videos` in the cloud project files (05_stack_race, 07_stack_race_two_cars, 08_stack_oval_overtake, 04_stack_obstacles). Green lines = clear paths, red = would hit someone, magenta = driven path.

```bash
source ros2_ws/install/setup.bash
# 1 v 1 on the hall track, our car on the predictive planner
ros2 launch roboracer_gazebo sim.launch.py track:=rr_hall_a scenario:=race mode:=race_stack
# two opponents on the technical track
ros2 launch roboracer_gazebo sim.launch.py track:=rr_technical scenario:=race2 mode:=race_stack
# record every topic for replay and analysis
ros2 bag record -a -o hall_race_run1
```

Record the screen with Ubuntu's recorder (Ctrl+Shift+Alt+R) or OBS, Gazebo and RViz side by side.

## Limits and next steps

Nothing here has run in Gazebo or on a real car yet. Open gaps, in order:

- [ ] Run the stack in Gazebo on the laptop and record the clips
- [ ] Fix the 2-in-6 contact rate when passing two cars on the technical track
- [ ] Pass cars running at 75 to 85% of our pace (ForzaETH reaches 83%)
- [ ] Move the planner's inner loops to C++ and measure scan-to-command latency
- [ ] ML iteration 1: generated tracks plus DAgger, until it laps unseen tracks
- [ ] Event-day routine: map the track, compute the raceline, slow safety lap within the allowed setup time
- [ ] Real-car tests from the testing table, starting with steering map, grip and latency
