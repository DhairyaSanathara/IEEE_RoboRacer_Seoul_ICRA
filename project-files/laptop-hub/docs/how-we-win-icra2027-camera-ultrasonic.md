# RoboRacer ICRA 2027: how we win (camera + ultrasonic car)

> **Update 9 Dec 2026:** the official race site and General Rules v3.2026-draft are live. Read `../master-plan/master-status-and-plan-2026-12-09.md` first. The camera-first approach stands; the BFMC chassis fails the posted size bands (platform decision pending); a 12x12 cm signature box is still required; registration about 4 Feb to 18 Apr 2027 needs an autonomous video and priced hardware list. Section 7's timeline is replaced by the master plan.


Written 30 Nov 2026. Replaces the LiDAR-based "how we win" plan for the ICRA 2027 race. Race: ICRA 2027, Coex Seoul, 24 to 28 May 2027 (about 25 weeks away).

## 1. The situation in one page

- **The race.** ICRA 2027 COMP 4 is "a new and more challenging 3D RoboRacer Race on a non-planar off-road racetrack", many-on-many, "using 3D visual SLAM sensing". Checked again today (page updated 19 Nov 2026): still no rules, dates, platform spec or registration. The competition website is "Coming Soon".
- **Our car (race car v1.1).** The team's BFMC (Odysiix) 4WD chassis, kept as it is, with 85 mm off-road wheels on the stock hubs, printed one-piece mounts, a ZED X Mini stereo depth camera at the front (8° nose-down, roll guards), 4 HC-SR04 ultrasonics (left, right, rear-left, rear-right) read by the STM32, a mushroom e-stop and a wireless e-stop. No LiDAR (team lead's decision).
- **Why this sensor set is a good bet, not a handicap.** The organisers' own 1/10 off-road car in their open-source sim (`roboracer_offroad.usd`) carries exactly a ZED X Mini and no LiDAR. The event text says "visual SLAM". At IV 2026 the Autoware stack, which is LiDAR-based, lost localisation on ramps and braked because it took the ramp slope for an obstacle. A planar 2D LiDAR is weak on this track anyway. Most rival teams come from flat F1TENTH stacks built around a 2D LiDAR. They will have to rebuild. We start camera-first.
- **What we give up.** We have no 360° view and no long, precise side ranges. The camera sees forward only (about 110° wide). The ultrasonics are slow (about 10 readings a second each), short-range (up to about 4 m, reliable to about 2 m) and wide-beamed (about 15°). So cars beside and behind us are seen late. The plan below is built around that gap.

**How we win, in one sentence:** finish every heat without losing localisation or touching anyone, on a car that never brakes for a slope, and be quick enough on the mapped raceline that clean driving wins the points the planar teams throw away.

### The five things that decide the race

1. **Localisation that survives ramps, jumps and turf.** The car uses ZED visual-inertial tracking, relocalises against a saved map, and is fused with wheel speed. It has a tested fallback for when tracking drops.
2. **Terrain awareness.** The car separates "the ground is tilted" from "there is something in the way" using the IMU gravity vector and a local height map. This is the exact failure that stopped Autoware.
3. **Safe racecraft with blind spots.** Opponents are tracked forward with the camera. Their tracks are carried through the blind spot with a prediction, and the side ultrasonics confirm. We never turn in toward a side we cannot vouch for.
4. **A pace plan based on measured grip.** The raceline and speed plan are computed from the mapped 3D track, with grip measured on our own turf and asphalt samples, at about 64% of peak in the sim today. We raise it only as the car proves it can.
5. **Reliability and event-day routine.** That means rehearsed mapping laps, spares, battery and thermal margins, and a car that has run thousands of logged laps before Seoul.

## 2. Perception

### 2.1 ZED X Mini: what it does for us

| Job | How | Rate target |
|---|---|---|
| Depth for obstacles and walls | ZED SDK depth, PERFORMANCE or NEURAL_LIGHT mode, about 960x600 (SVGA) | 30 to 60 Hz |
| Visual-inertial odometry | ZED positional tracking (VIO with built-in IMU) | 30 to 60 Hz pose, IMU about 200+ Hz |
| Track map and relocalisation | Spatial memory: save an `.area` file on mapping laps, load it on race laps | Relocalise within 1 s after a drop |
| Opponent detection | Depth clusters above the ground plane, plus a small RGB detector (YOLO-nano, TensorRT) once the depth method is working | 30 Hz |
| Ground and slope | Fit a local ground plane from depth, aligned with IMU gravity | Every frame |

Key rules:
- **Pick the lowest resolution that keeps depth good to about 5 m.** Stereo depth error grows with the square of the distance (the Mini has a 50 mm baseline). Beyond about 5 m, trust it only for "something is there", not for exact range. At 3 m/s, 5 m is 1.7 s of look-ahead, which is enough on an indoor track.
- **Measure the GPU budget first.** ZED depth, tracking and a detector together can saturate a Jetson Orin Nano. Measure the load in week 1, and drop the detector before dropping the frame rate.
- **Turn depth into a "virtual scan".** Convert the depth image to a 2D scan of obstacle range per bearing, after removing the ground (`depthimage_to_laserscan` style, with our own slope-aware ground removal). Our existing gap-follow, wall guard and ML input code then keep working with little change.

### 2.2 Terrain: never brake for a ramp

- Keep a 2.5D height map around the car (about 6 x 6 m, 5 cm cells), built from depth points placed with the VIO pose.
- **Traversable** means the slope is under about 25° and the step height is under the curb height (about 4 cm). It is never decided by "points above z = 0".
- **Obstacle** means a cell whose height rises more than about 8 cm above the local ground plane over a short distance, or anything moving.
- The ramp sizes from the organisers' `iv26` world go straight into the test set: a 0.17 m mini ramp, a 0.30 m jump, a 0.20 m wave, 0.04 m curbs, and a top-flat ramp 0.43 m high and 3.0 x 1.4 m.
- **Crest rule:** the car slows before a crest it cannot see over, using the speed planner we already have in `roboracer-sim3d`.

### 2.3 Ultrasonics: what they are and are not for

| Use | Yes or no |
|---|---|
| Side blind-spot check before moving across (overtakes, being passed) | **Yes, the main use** |
| Side wall proximity at low speed, in tight sections, and when parked on the grid | Yes |
| Rear check before reversing out of a stuck spot | Yes |
| Planning at race speed | **No.** They are too slow and too wide-beamed |
| Ranging on artificial turf, soft foam or steep angles | Unreliable: soft and angled surfaces swallow the echo |

Firmware rules (STM32):
- Fire the sensors one after another (about 25 ms each), so they don't hear each other. Timestamp every reading with the STM32 clock. Send `{id, range_mm, age_ms, valid}` to the Jetson over the existing serial link.
- Use a median of 3 readings, and reject anything above 3 m or that jumps more than 0.5 m in one reading.
- Use 5 V-tolerant pins or a 1k/2k divider on ECHO.
- Other cars may use 40 kHz sensors too. If the ranges look random during races with other cars, mark the sensor invalid rather than trusting it.

## 3. Localisation without LiDAR

**Main path:** ZED VIO → relocalise on the saved spatial map → fuse with wheel speed and IMU in an EKF (`robot_localization`) → give the race stack a position along the track (Frenet s, d).

| Layer | Purpose | Notes |
|---|---|---|
| Wheel speed (motor speed or encoder from the STM32) + IMU yaw rate | Short-term motion, works when the camera is blind | Slip check: if wheel speed and VIO speed differ by more than 15%, trust VIO and flag slip |
| ZED VIO | Main pose | Drifts slowly. Can jump or drop after a jump landing, under motion blur, on featureless floors, or in a sudden light change |
| Spatial-memory relocalisation | Removes drift and recovers after a drop | Map the track on slow laps at event setup, save the `.area` file, and load it for the race |
| Track-shape check | Catches wrong relocalisation | The pose must lie inside the mapped track and agree with the virtual-scan walls. If not, reject it |
| **Fallback driver** | Used while localisation is lost | Slope-aware gap follow on the virtual scan at reduced speed, until relocalised |

Things to test hard: landing after the 0.30 m jump; the car tilting on a wave; fast yaw in hairpins (blur); bright windows and spotlights; a shiny hall floor; other cars filling the camera view (dynamic objects corrupt VIO, so mask detected cars out of tracking if the SDK allows).

Targets on our test track: drift under 10 cm per lap after relocalisation; no pose jump over 20 cm; recovery within 1 s after a drop; 100 laps with no "lost" event at race pace.

## 4. Planning and control

- **Global (before the race):** map the track on slow laps. From the map, extract the drivable corridor and the height and grip along it. Compute a minimum-curvature raceline and a 3D speed plan (slopes, crests, landings) with `roboracer-sim3d/plan.py`, which already does this. Start at grip fraction 0.64, which was the safe value in the sim, and raise it in steps with real data.
- **Local (every control step, 50 Hz):** keep the existing lane-sampling planner (about 135 candidate paths, a space-and-time check against predicted rivals, cost = lap time). Two changes for this sensor set:
  - **Blind-spot rule:** a candidate path that moves sideways toward a side is allowed only if (a) no tracked rival is predicted there, and (b) that side's ultrasonic has been valid and clear (more than 0.6 m) for the last 200 ms. Otherwise the path costs as much as following.
  - **Rival memory:** a rival seen by the camera that leaves the field of view keeps a predicted track for up to 2 s (constant share of raceline speed, which we already use). The side ultrasonic confirms or kills it.
- **Being passed:** hold our line, which is predictable, legal and safe. Do not defend by weaving: we cannot see the attacker well enough.
- **Control:** pure pursuit with speed-dependent look-ahead and latency compensation (it must stay on: in the sim, removing it caused 13 crashes in 20 random tracks against 1 in 20). Measure the real camera-to-wheels delay and set the compensation from it. Expect 50 to 80 ms end to end, more than with a LiDAR.
- **Safety layer (independent of the planner):** emergency brake on closing speed from the depth view; side ultrasonic under 0.15 m stops any steering toward that side; and the STM32 cuts the throttle if the Jetson heartbeat stops for 100 ms (and on the e-stop).

## 5. Learning: where ML earns its place

Keep the classical stack as the racer. Add learning only where it beats hand tuning on tracks it has not seen:

1. **Retrain the map-free learned driver on this sensor set.** Inputs: the virtual scan limited to the camera's field of view, the 4 ultrasonic values (with their age), speed, and IMU pitch and roll. Use it as the fallback driver and as a residual on speed.
2. **Grip and slip estimation** from the IMU and from wheel speed vs VIO.
3. **Per-sector speed scalers** tuned on real logged laps (as ForzaETH did).
4. **RL fine-tuning** only after items 1 to 3 work, and only in a sim that has the camera and ultrasonic model.

## 6. Simulation and sim-to-real

- **Our own 3D sim (`roboracer-sim3d`) gets a sensor model for this car** before anything else in software: a forward depth cone (about 110°, 0.3 to 8 m, error growing with distance squared, 30 Hz, 40 to 80 ms delay), 4 ultrasonic beams (15° cone, 10 Hz each in sequence, dropouts on turf), VIO with drift and drop-outs after landings, and relocalisation jumps. Then re-run the whole gate suite with this sensor set and report the before and after honestly.
- **Organiser sim (Isaac Sim + ZED X Mini car):** this is the closest thing to the real event and already models our camera. It needs an RTX 4070-class PC. This is still the biggest gap in our test kit; borrow time on a lab PC if buying is not possible.
- **Gazebo on the laptop:** use it for ROS plumbing, launch files and logging. It is not useful for camera realism.
- **Real-world test track (the most important sim-to-real tool):** plywood ramps at the organisers' sizes (0.17 m mini, 0.30 m jump, 0.20 m wave), 4 cm curbs, a 2 m artificial turf patch, and cardboard or foam walls. Set it up in a corridor or hall with mixed lighting.
- **Every run is logged** (rosbag: camera, depth, IMU, ultrasonics, wheel speed, commands). Replay bags through new code before driving it.

## 7. Testing timeline to the race

Dates are Monday to Sunday. Team: 3 people. Assume about 30 to 40 hours a week between you.

| Weeks | Dates | Goal | Exit test |
|---|---|---|---|
| 1-2 | 30 Nov - 13 Dec | **Bring-up.** ZED X Mini running on the Jetson (ZED SDK + capture card). STM32 ultrasonic firmware. Wheel speed. Rosbag logging. Print one rim and check steering lock. Email the organisers | Camera, IMU, ultrasonics and wheel speed all logged in one bag with good timestamps. GPU load measured |
| 3-6 | 14 Dec - 10 Jan | **Perception and localisation v0.** Virtual scan with ground removal, 2.5D height map, VIO + EKF, map and relocalise on the test loop. Sensor model added to sim3d and gates re-run | Push the car by hand over all ramp types: no false obstacles, drift under 10 cm per lap |
| 7-10 | 11 Jan - 7 Feb | **First autonomy.** Slope-aware gap follow at 1 to 2 m/s, then raceline + pure pursuit. System identification: steering map, motor and steering delay, grip on turf and floor, braking | 20 clean autonomous laps with ramps. Delay and grip numbers in the config |
| 11-16 | 8 Feb - 21 Mar | **Speed and terrain.** Jumps and landings, relocalise after drops, raise grip fraction in steps. Second car on track (remote-controlled by a teammate) for passing tests. **Rules are likely to appear around now: diff them and re-plan within a week** | 100 laps without a lost localisation. 30 passes of a slower car with no contact |
| 17-21 | 22 Mar - 25 Apr | **Race prep.** Many-on-many tests (2 to 3 other cars, even slow RC cars), lighting changes, a rehearsal of the event-day routine (map, plan, safety lap, race) within the setup time we expect, a 20-minute heat run for heat and battery | Full rehearsal done twice with no fixes needed in between |
| 22-24 | 26 Apr - 16 May | **Freeze and pack.** Only bug fixes. Spares (servo, motor, rims, ultrasonics, cables, a second camera cable). LiPo shipping and flight rules for Korea. Paperwork and team description | Car and spares packed. Code tagged |
| 25 | 24-28 May | **Race** | |

## 8. Risks and what we do about them

| Risk | Likelihood | Impact | What we do |
|---|---|---|---|
| Rules require the RoboRacer-Max (1/5) platform, a minimum size, or a LiDAR | Medium | High | Email the organisers this week. Keep the software independent of the car (topics like the organiser sim: `/ego/drive`, `/ego/odom`...). The BFMC car (wheelbase 231 mm) is close to the organisers' 1/10 off-road car (wheelbase 240 mm, track 219 mm), but its track is 150 mm |
| Visual tracking drops after jumps, in blur or in poor light | High | High | Relocalisation, wheel and IMU fusion, gap-follow fallback, a crest and jump speed limit, and tests in bad light |
| Jetson GPU overloaded (depth + tracking + detector) | Medium | High | Measure in week 1. Drop the detector first, then lower the resolution. Move the planner's inner loops to C++ or numba |
| Blind spot: contact while being passed or overtaking | Medium | High | Blind-spot rule, rival memory, hold the line when attacked, and 30+ real pass tests |
| Ultrasonics noisy on turf or upset by other cars' sensors | Medium | Low | Use them only for gating and low-speed safety. Mark them invalid when readings look random |
| Bigger wheels overheat the motor or lose torque on ramps | Medium | Medium | Log motor temperature and fit a smaller pinion if it runs hot. Test the steepest ramp at a standing start |
| Rollover on a landing breaks the camera | Low to medium | High | Roll guards (already in M1), spare camera cable, landing speed limit, and land with the wheels straight |
| Not enough real testing hours | High | High | The test track goes up in week 2. Every session is logged. One person owns testing |
| No GPU PC for the organiser sim | High | Medium | Use our own sim3d with the new sensor model. Borrow a lab GPU |

## 9. What to do this week (30 Nov - 6 Dec)

1. **Email the organisers** (competition@icra2027.kr): ask for the rules date, whether teams may build their own 1/10 off-road car or must use RoboRacer-Max, whether LiDAR is required, and the track type (indoor hall or outdoor).
2. **Confirm the compute and camera link:** which Jetson is on the car (the deck fits an Orin Nano carrier), and order the ZED X Mini with a ZED Link capture card that supports that Jetson.
3. **STM32 ultrasonic firmware:** sequential firing, median filter, timestamped serial messages. Bench-test on a wall, on turf and on an angled board.
4. **Print one 85 mm rim**, fit it on the hub, and check full steering lock and the battery limiter.
5. **Set up logging:** one launch file that records every sensor into a bag. Add a STM32 heartbeat watchdog that cuts the throttle.
6. **Start building the test track:** one 0.17 m ramp, one 0.30 m jump and a 2 m turf patch.
7. **Software (I can do this in the cloud):** add the camera and ultrasonic sensor model to `roboracer-sim3d`, retrain the learned driver on it, re-run the gates, and report the result.

## 10. Decisions and open questions

- **Decided:** no LiDAR (team lead). Front sensing: ZED X Mini. Side and rear: 4 HC-SR04 sensors on the STM32. Chassis: BFMC with 85 mm wheels (race car v1.1).
- **Open:** the official rules and platform; which Jetson is fitted; the motor and ESC limits with the bigger wheels; whether a GPU PC can be found for Isaac Sim.

Sources: ICRA 2027 competitions page (2027.ieee-icra.org/program/competitions, checked 30 Nov 2026); Autoware off-road sim (github.com/autowarefoundation/autoware_off-road_sim) and Off-road WG minutes #6898 and #7101; our own sim results in `roboracer-sim3d/results/summary3d.md`; race car v1.1 README.
