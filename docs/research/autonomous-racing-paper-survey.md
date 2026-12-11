# Autonomous racing research papers: survey for RoboRacer ICRA 2027

Compiled 11 Dec 2026 for the team's ICRA 2027 RoboRacer entry (Seoul, May 2027: 1/10 car, depth/stereo camera, non-planar track with ramps and turf, head-to-head racing).

How to read this: 91 entries in 12 topics (87 papers, tools and datasets, plus 4 books and reading lists). Each entry gives the year, a link, a short brief, and why it matters for our car. Papers marked ⭐ are must-reads: the ones every member should read first (15 in total). Years for arXiv-only papers come from the arXiv number (for example 2602 = Feb 2026). Briefs for papers from 2024 to 2026 were checked against the paper page; older classics are summarised from the well-known published versions.

## Reading order for the team (start here)

1. ⭐ Unifying F1TENTH Autonomous Racing survey (1.1) – the map of the whole field at our scale.
2. ⭐ RoboRacer platform survey 2025 (1.2) – newest overview, includes the RoboRacer rename era.
3. ⭐ ForzaETH Race Stack (2.1) – the most complete open-source winning stack on our exact car class.
4. ⭐ Minimum curvature raceline (4.1) – the raceline tool almost every team uses.
5. ⭐ MAP controller (5.3) and Pure Pursuit (5.1) – what to drive with first.
6. ⭐ Predictive Spliner (6.4) – how the winners overtake.
7. ⭐ Nonplanar MPC (9.1), Online 3D raceline planning (4.4), Verti-Wheelers (9.4) – the 3D/off-road part of ICRA 2027.
8. ⭐ ORB-SLAM3 (3.6) and TerrainNet (8.5) – camera-only localisation and terrain from stereo.
9. ⭐ Learning-based system ID in under a minute (7.2) – how to get a tyre model fast.
10. ⭐ RLPP residual RL (10.4) and On learning racing policies with RL (10.3) – the most practical learning-based options.

Role split suggestion: perception/localisation member reads sections 3 and 8; planning/control member reads 4, 5, 6, 7; learning member reads 10 and 11; hardware member reads 1, 2 and 9 (for what the car must survive).

---

## 1. Surveys and overviews

**1.1 ⭐ Unifying F1TENTH Autonomous Racing: Survey, Methods and Benchmarks** (2024) – Evans, Trumpp, Caccamo, Jahncke, Betz, Jordaan, Engelbrecht. https://arxiv.org/abs/2402.18558
Brief: Reviews the F1TENTH literature by the classic pipeline (perception, planning, control) plus end-to-end learning, and releases an open benchmark repository comparing the main methods on the same maps. Shows which methods are actually used on real cars versus only in simulation.
Why for us: the best single entry point to our exact car class; use its taxonomy to divide work among team members and its benchmark code to compare our own controllers.

**1.2 ⭐ Advancing Autonomous Racing: A Comprehensive Survey of the RoboRacer (F1TENTH) Platform** (2025). https://arxiv.org/abs/2506.15899
Brief: Up-to-date survey of the RoboRacer platform: hardware, software stacks, competitions, education use and research trends to 2025, including multi-agent racing and learning methods.
Why for us: the most recent survey under the new RoboRacer name; good for checking what changed since the 2024 survey and what top teams run today.

**1.3 Autonomous Vehicles on the Edge: A Survey on Autonomous Vehicle Racing** (2022) – Betz et al. https://arxiv.org/abs/2202.07008
Brief: Broad survey across all scales (1/43 RC to Roborace and Indy Autonomous Challenge), covering perception, localisation, planning, control and simulation for racing at the limits of handling.
Why for us: explains the full-scale ideas (gg-diagrams, friction maps, tube MPC) that the 1/10 winners have since borrowed.

**1.4 F1TENTH: An Open-source Evaluation Environment for Continuous Control and Reinforcement Learning** (2020) – O'Kelly et al. https://proceedings.mlr.press/v123/o-kelly20a.html
Brief: Introduces the F1TENTH platform, the f1tenth_gym simulator and the NeurIPS 2019 competition setup.
Why for us: the reference for the gym simulator our 2D sim stack is built on.

**1.5 Teaching Autonomous Systems Hands-On: Leveraging Modular Small-Scale Hardware in the Robotics Classroom** (2022) – Betz, Zheng, Mangharam et al. https://arxiv.org/abs/2209.11181
Brief: Describes the F1TENTH course, labs and hardware design used at Penn, TUM and other universities.
Why for us: the course labs (already in our knowledge base) follow this paper; a good onboarding path for new members.

**1.6 AROLA: A Modular Layered Architecture for Scaled Autonomous Racing** (2026) – Shihata, Abdelazim, Hussein. https://arxiv.org/abs/2602.02730
Brief: Splits a RoboRacer stack into eight swappable ROS 2 layers and adds "Race Monitor", a ROS 2 tool that logs lap times, tracking error and CPU load. A Pure Pursuit configuration placed third at RoboRacer IV 2025.
Why for us: a clean template for structuring our ROS 2 code so the camera stack, planner and controller can be swapped; Race Monitor solves our own bogus-lap-count problem.

## 2. Full race stacks from winning teams

**2.1 ⭐ ForzaETH Race Stack: Scaled Autonomous Head-to-Head Racing on Fully Commercial off-the-Shelf Hardware** (2024, Journal of Field Robotics) – Baumann, Ghignone, Kühne, et al., ETH Zurich. https://arxiv.org/abs/2403.11784 · code https://github.com/ForzaETH/race_stack
Brief: Full open-source stack that won several F1TENTH races: Cartographer/SynPF localisation, minimum-curvature raceline, MAP controller, opponent detection and tracking, spline-based overtaking, state machine. Documents everything that broke on real hardware and how they fixed it.
Why for us: the closest thing to a blueprint. Copy the architecture and the state machine; replace the LiDAR front-end with our depth-camera "virtual scan".

**2.2 Trajectory Planning and Control near the Limits: an Open Experimental Benchmark on the RoboRacer Platform** (2026) – Piccinini, Zambiasi, Mungiello, Piazza, Jahncke, Betz (TUM). https://arxiv.org/abs/2605.19881
Brief: Open benchmark of raceline generation, Pure Pursuit and clothoid trackers, online velocity replanning and a model-structured neural steering network on two indoor tracks. Velocity replanning gave about 8.3% faster laps and removed crashes.
Why for us: ready-made numbers and code to compare our controller against; online velocity replanning is a cheap win.

**2.3 TUM Autonomous Motorsport: An Autonomous Racing Software for the Indy Autonomous Challenge** (2022/2023) – Betz et al. https://arxiv.org/abs/2205.15979
Brief: Full-scale race stack (Dallara at over 270 km/h): localisation, perception, prediction, planning and control, plus the testing process.
Why for us: model for our test flow (SIL to HIL to track) and for software safety layers.

**2.4 Head-to-Head Autonomous Racing at the Limits of Handling in the A2RL Challenge** (2026) – Hoffmann, Sagmeister et al., TUM. https://arxiv.org/abs/2602.08571
Brief: How TUM won the first Abu Dhabi A2RL: a spatial grip map (GripMap), sampling-based local planner, tube MPC, stability control and redundancy. Lists the five things that made the difference.
Why for us: the GripMap idea maps directly to our turf/plain-floor friction patches.

**2.5 Indy Autonomous Challenge: Autonomous Race Cars at the Handling Limits** (2022) – Wischnewski et al. https://arxiv.org/abs/2202.03807
Brief: TUM's control and state-estimation design for the IAC: dynamic-model MPC, robust state estimation, and the steps to go from simulation to 270 km/h.
Why for us: state estimation chapter is a good reference for our wheel/IMU/VIO EKF.

**2.6 AMZ Driverless: The Full Autonomous Racing System** (2020, JFR) – Kabzan et al. https://arxiv.org/abs/1905.05150
Brief: Formula Student driverless car from ETH: stereo and LiDAR cone detection, SLAM, MPCC control, and lessons from several seasons.
Why for us: one of the best write-ups of a camera-based racing perception pipeline, and of the MPCC controller.

**2.7 er.autopilot 1.0: The Full Autonomous Stack for Oval Racing at High Speeds** (2023) – Raji et al. https://arxiv.org/abs/2310.18112
Brief: Unimore/PoliMi stack for the IAC with overtaking strategy and opponent handling on ovals.
Why for us: a second full-scale reference for multi-car strategy and race state machines.

**2.8 AutoRally: An Open Platform for Aggressive Autonomous Driving** (2019, IEEE Control Systems) – Goldfain et al. https://arxiv.org/abs/1806.00678
Brief: Georgia Tech 1/5-scale off-road rally platform: hardware, sensors, simulator and MPPI driving on a dirt track at high speed.
Why for us: the original small off-road racing platform; their hardware lessons (robust chassis, compute enclosure) apply to a bumpy ICRA track.

## 3. Localisation and SLAM

**3.1 Robustness Evaluation of Localization Techniques for Autonomous Racing** (2024) – Lim, Ghignone et al., ETH. https://arxiv.org/abs/2401.07658
Brief: Compares Cartographer and particle filters on F1TENTH and proposes SynPF, a particle filter that stays accurate when wheel odometry is bad (wheel slip at the limit).
Why for us: shows how slip ruins odometry; our VIO-based approach must handle the same issue.

**3.2 CDDT: Fast Approximate 2D Ray Casting for Accelerated Localization** (2018) – Walsh, Karaman (MIT). https://arxiv.org/abs/1705.01167
Brief: Fast ray casting that makes a Monte Carlo particle filter run in real time on embedded hardware (the "particle_filter"/range_libc package).
Why for us: fallback 2D localiser on our depth-derived virtual scan if VIO fails.

**3.3 Real-Time Loop Closure in 2D LIDAR SLAM (Cartographer)** (2016) – Hess et al., Google. https://research.google/pubs/real-time-loop-closure-in-2d-lidar-slam/
Brief: The Cartographer SLAM algorithm used by most F1TENTH teams to build the track map.
Why for us: we can still run it on a camera virtual scan for mapping on flat sections.

**3.4 PoseINN: Realtime Visual-based Pose Regression and Localization with Invertible Neural Networks** (2024). https://arxiv.org/abs/2404.13288
Brief: Learns a camera-image to pose mapping for a known track using invertible networks, giving fast localisation with uncertainty on an F1TENTH car.
Why for us: one of very few camera-only localisation papers at our scale; useful as a relocalisation fallback.

**3.5 Optimizing Real-Time Performances for Timed-Loop Racing under F1TENTH** (2022). https://arxiv.org/abs/2212.04549
Brief: Studies latency and real-time scheduling of the localisation-planning-control loop on F1TENTH compute.
Why for us: our compute (Jetson) is tight; this shows where latency hides.

**3.6 ⭐ ORB-SLAM3: An Accurate Open-Source Library for Visual, Visual-Inertial and Multi-Map SLAM** (2021, T-RO) – Campos et al. https://arxiv.org/abs/2007.11898
Brief: Feature-based visual and visual-inertial SLAM for mono, stereo and RGB-D cameras, with multi-map relocalisation.
Why for us: a strong baseline for camera localisation with the D435/ZED; works in 3D, so ramps do not break it as they break 2D scan matching.

**3.7 VINS-Mono: A Robust and Versatile Monocular Visual-Inertial State Estimator** (2018, T-RO) – Qin, Li, Shen. https://arxiv.org/abs/1708.03852
Brief: Tightly-coupled optimisation-based visual-inertial odometry with loop closure; VINS-Fusion extends it to stereo.
Why for us: alternative VIO; needs an IMU, which the plain D435 lacks (use the STM32 IMU or a D435i).

**3.8 Kimera: an Open-Source Library for Real-Time Metric-Semantic Localization and Mapping** (2020) – Rosinol et al., MIT. https://arxiv.org/abs/1910.02490
Brief: Stereo VIO plus 3D mesh and semantic mapping in real time.
Why for us: a reference for building a 3D track mesh from stereo, the basis of a 2.5D height map.

**3.9 Stereo DSO: Large-Scale Direct Sparse Visual Odometry with Stereo Cameras** (2017) – Wang, Schwörer, Cremers. https://arxiv.org/abs/1708.07878
Brief: Direct (photometric) stereo VO that works on low-texture surfaces better than feature methods.
Why for us: indoor halls can have plain floors and walls; direct methods are a backup when features are scarce.

**3.10 3D Lane Detection with Odometry for High-Speed Vehicle Racing** (2026) – Atekha, Subosits, Greiff (Toyota Research). https://arxiv.org/abs/2607.14248
Brief: 250,000-image racing dataset and a ~300 Hz multi-camera 3D lane detector fused with inertial data.
Why for us: shows that camera-based track-boundary detection can be fast enough for racing; ideas transfer to detecting track walls/edges.

## 4. Raceline and trajectory optimisation

**4.1 ⭐ Minimum Curvature Trajectory Planning and Control for an Autonomous Race Car** (2020, Vehicle System Dynamics) – Heilmeier et al., TUM. https://doi.org/10.1080/00423114.2019.1631455 · code https://github.com/TUMFTM/global_racetrajectory_optimization
Brief: Computes a raceline by minimising curvature with a quadratic program, then a velocity profile from a gg-diagram. Fast and robust.
Why for us: the raceline tool used by ForzaETH and most F1TENTH teams; we should use it from day one.

**4.2 Time-Optimal Trajectory Planning for a Race Car Considering Variable Tyre-Road Friction Coefficients** (2021, VSD) – Christ, Wischnewski, Heilmeier, Lohmann. https://doi.org/10.1080/00423114.2019.1704804
Brief: Minimum-time raceline with a friction map that changes along the track.
Why for us: exactly our case if the track mixes floor and turf.

**4.3 Optimization-Based Autonomous Racing of 1:43 Scale RC Cars** (2015) – Liniger, Domahidi, Morari. https://arxiv.org/abs/1711.07300
Brief: Introduces MPCC (model predictive contouring control) and a hierarchical planner that race tiny RC cars in real time.
Why for us: the foundation of MPCC, used by many F1TENTH winners.

**4.4 ⭐ Online Time-Optimal Trajectory Planning on Three-Dimensional Race Tracks** (2023) – Rowold, Ögretmen, Kasolowsky, Lohmann (TUM). https://arxiv.org/abs/2304.10954
Brief: Extends raceline planning to tracks with banking and slope using a 3D track model and a gg-diagram that depends on the vertical load.
Why for us: ICRA 2027 has ramps; this is the maths for planning speed over them.

**4.5 Sampling-Based Motion Planning with Online Racing Line Generation for Autonomous Driving on Three-Dimensional Race Tracks** (2024) – Ögretmen et al., TUM. https://arxiv.org/abs/2403.18643
Brief: Sampling-based local planner for 3D tracks that regenerates the racing line online and handles opponents.
Why for us: a practical 3D local planner design to imitate.

**4.6 Hierarchical Time-Optimal Planning for Multi-Vehicle Racing** (2023). https://arxiv.org/abs/2309.06768
Brief: Combines a long-horizon time-optimal planner with a short-horizon interactive planner for racing among several cars.
Why for us: "many-on-many" racing at ICRA 2027 needs this kind of hierarchy.

**4.7 BayesRace: Learning to Race Autonomously Using Prior Experience** (2020, CoRL) – Jain et al., Penn. https://arxiv.org/abs/2005.04755
Brief: Uses Bayesian optimisation to compute racelines and learns model mismatch with Gaussian processes, needing very little data.
Why for us: from Penn's xLab (RoboRacer organisers); a data-light way to refine our raceline.

## 5. Path tracking and control

**5.1 ⭐ Implementation of the Pure Pursuit Path Tracking Algorithm** (1992) – Coulter, CMU. https://www.ri.cmu.edu/publications/implementation-of-the-pure-pursuit-path-tracking-algorithm/
Brief: The geometric tracker: steer toward a look-ahead point on the path.
Why for us: the first controller every F1TENTH team uses; ours too.

**5.2 Autonomous Automobile Trajectory Tracking for Off-Road Driving (Stanley controller)** (2007) – Hoffmann, Tomlin, Montemerlo, Thrun. https://doi.org/10.23919/ACC.2007.4282788
Brief: The front-axle cross-track controller that won the DARPA Grand Challenge.
Why for us: a second simple tracker; works better than Pure Pursuit at low speed and was designed for off-road.

**5.3 ⭐ Model- and Acceleration-based Pursuit Controller for High-Performance Autonomous Racing (MAP)** (2023, ICRA) – Becker et al., ETH. https://arxiv.org/abs/2209.04346
Brief: Pure Pursuit variant that converts the desired lateral acceleration into a steering angle with a tyre model, removing the cutting of corners at speed.
Why for us: the controller in the ForzaETH stack; big lap-time gain for little extra complexity.

**5.4 Learning-Based Model Predictive Control for Autonomous Racing** (2019, RA-L) – Kabzan, Hewing, Liniger, Zeilinger. https://doi.org/10.1109/LRA.2019.2926677
Brief: MPCC with a Gaussian-process correction learned while driving, so the car gets faster lap by lap.
Why for us: how to make MPC robust when our tyre model is wrong.

**5.5 Cautious Model Predictive Control Using Gaussian Process Regression** (2019, T-CST) – Hewing, Kabzan, Zeilinger. https://arxiv.org/abs/1705.10702
Brief: Uses GP uncertainty to keep MPC safe while learning the dynamics; tested on 1:43 cars.
Why for us: background for the GP-MPC approach used in 5.4 and 9.1.

**5.6 Learning How to Autonomously Race a Car: a Predictive Control Approach (LMPC)** (2019) – Rosolia, Borrelli. https://arxiv.org/abs/1901.08184
Brief: Learning MPC uses data from previous laps to improve lap time while guaranteeing safety.
Why for us: improves time trials lap by lap; good for qualifying runs.

**5.7 Aggressive Driving with Model Predictive Path Integral Control (MPPI)** (2016, ICRA) – Williams et al., Georgia Tech. https://doi.org/10.1109/ICRA.2016.7487277
Brief: Sampling-based MPC run on a GPU, controlling the AutoRally car at the limits on dirt.
Why for us: MPPI is the standard for off-road and non-planar driving (see 9.1, 9.3); it handles non-smooth costs like "don't hit the ramp edge".

**5.8 Dynamic Lookahead Distance via Reinforcement Learning-Based Pure Pursuit** (2026) – Elgouhary, El-Wakeel. https://arxiv.org/abs/2603.28625
Brief: PPO picks the Pure Pursuit look-ahead online from speed and upcoming curvature; zero-shot transfer to unseen tracks and a real 1/10 car.
Why for us: a low-risk way to tune Pure Pursuit automatically.

**5.9 A Follow-the-Gap Approach for Obstacle Avoidance** (2012, Robotics and Autonomous Systems) – Sezer, Gokasan. https://doi.org/10.1016/j.robot.2012.05.021
Brief: Reactive method that drives toward the largest gap in the range scan.
Why for us: the simplest safe fallback controller, and a common sim opponent.

## 6. Head-to-head racing, overtaking and game theory

**6.1 A Noncooperative Game Approach to Autonomous Racing** (2019, T-CST) – Liniger, Lygeros. https://arxiv.org/abs/1712.03913
Brief: Formulates two-car racing as a game (Stackelberg and Nash) and shows blocking and overtaking emerge from it.
Why for us: the theory behind defending and attacking.

**6.2 Hierarchical Control for Head-to-Head Autonomous Racing** (2022) – Thakkar et al. https://arxiv.org/abs/2202.12861
Brief: High-level discrete game planner (with Monte Carlo tree search) plus low-level MPC or RL controller; follows realistic racing rules.
Why for us: a practical architecture for racing rules like "no blocking twice".

**6.3 Real-Time Game-Theoretic Motion Planning in Autonomous Racing using Near-Potential Function** (2024) – Kalaria, Maheshwari, Sastry (UC Berkeley). https://arxiv.org/abs/2412.08855
Brief: Learns a potential function offline so an approximate Nash equilibrium can be computed in real time for three-car races.
Why for us: one of the few multi-car (more than two) game methods that runs in real time.

**6.4 ⭐ Predictive Spliner: Data-Driven Overtaking in Autonomous Racing Using Opponent Trajectory Prediction** (2024) – Baumann, Ghignone et al., ETH. https://arxiv.org/abs/2410.04868
Brief: Learns the opponent's line with a Gaussian process from one lap, predicts where you would collide, and plans a spline overtake around it. 84.5% overtaking success on real 1/10 cars.
Why for us: proven on our car class at ICRA/IROS 2024; the baseline for our overtaking.

**6.5 M-Predictive Spliner (multi-opponent)** (2025) – ETH. https://arxiv.org/abs/2506.16301
Brief: Extends Predictive Spliner to several opponents at once.
Why for us: ICRA 2027 is many-on-many.

**6.6 FSDP: Fast and Safe Data-Driven Overtaking Trajectory Planning for Head-to-Head Autonomous Racing** (2025) – Hu et al. (Zhejiang/ETH). https://arxiv.org/abs/2503.06075
Brief: Sparse-GP opponent prediction plus a two-stage QP/MPC in the Frenet frame; about 9% more successful overtakes than Predictive Spliner and faster to compute.
Why for us: the next step up from 6.4.

**6.7 Topo-Gap: Robust Spatiotemporal Motion Planning for Multi-Agent Autonomous Racing** (2026) – Zhang, Hu et al. https://arxiv.org/abs/2603.09188
Brief: Predicts several opponents with parallel sparse GPs, picks a gap with hysteresis so the car doesn't dither, and tracks with a fast LTV-MPC.
Why for us: multi-opponent gap selection is exactly the decision we need in traffic.

**6.8 Accelerating Real-World Overtaking in F1TENTH Racing Employing Reinforcement Learning** (2025) – Steiner et al. https://arxiv.org/abs/2510.26040
Brief: TD3 agent trained against Follow-the-Gap opponents; 87% real-world overtaking success, but slower top speed.
Why for us: shows RL can learn overtaking that transfers to the real car; good for a learned "attack mode".

**6.9 Autonomous Overtaking Trajectory Optimization using RL and Opponent Pose Estimation** (2026) – Cihlar et al. https://arxiv.org/abs/2603.27207
Brief: PPO overtaking agent; the opponent's position comes from YOLOv8 on a RealSense D435 plus LiDAR, fused in an unscented Kalman filter.
Why for us: uses the same D435 camera we have; a direct reference for camera-based opponent tracking.

**6.10 Towards Robust Velocity and Position Estimation of Opponents for Autonomous Racing Using Low-Power Radar** (2023) – ETH. https://arxiv.org/abs/2309.01647
Brief: Small radar to measure opponents' speed and position on an F1TENTH car.
Why for us: cheap extra sensor for rear/side opponent detection if rules allow; complements our ultrasonic blind-spot plan.

## 7. Vehicle dynamics, system identification and state estimation

**7.1 CommonRoad: Vehicle Models (single-track, multi-body)** (2020) – Althoff, Koschi, Manzinger (TUM). https://gitlab.lrz.de/tum-cps/commonroad-vehicle-models
Brief: Documented kinematic and dynamic single-track models used by f1tenth_gym and most planners.
Why for us: the model equations our sim and MPC should share.

**7.2 ⭐ Learning-Based On-Track System Identification for Scaled Autonomous Racing in Under a Minute** (2024, RA-L) – Dikici, Ghignone et al., ETH. https://arxiv.org/abs/2411.17508
Brief: Fits a Pacejka tyre model from under a minute of driving by learning residual dynamics and then fitting the model in simulation.
Why for us: we will race on an unknown floor and turf; this gets a tyre model at the venue during practice.

**7.3 Vision-Augmented On-Track System Identification for Autonomous Racing** (2026) – Wu, Hu et al. https://arxiv.org/abs/2603.09399
Brief: Estimates road friction from images (MobileNetV3) as a prior, then refines tyre parameters with a neural residual model.
Why for us: camera-based friction guess fits our turf patches.

**7.4 Dynamics Modeling using Visual Terrain Features for High-Speed Off-Road Driving** (2024) – Gibson et al. (Georgia Tech / JPL). https://arxiv.org/abs/2412.00581
Brief: Adds DINOv2 image features to a dynamics model so it predicts how terrain changes handling; 10% lower error on DARPA RACER data.
Why for us: shows camera features help the dynamics model, not only perception.

## 8. Perception with cameras and terrain mapping

**8.1 Depth Anything V2** (2024) – Yang et al. https://arxiv.org/abs/2406.09414
Brief: Strong monocular depth foundation model with small variants that run on edge GPUs.
Why for us: fills holes in D435 depth (dark, shiny or far surfaces) and gives depth from a rear mono camera.

**8.2 FoundationStereo: Zero-Shot Stereo Matching** (2025) – Wen et al., NVIDIA. https://arxiv.org/abs/2501.09898
Brief: Stereo matching network that generalises to new scenes without fine-tuning.
Why for us: better depth from a stereo pair than built-in block matching, if the Orin can run a small version.

**8.3 Lift, Splat, Shoot: Encoding Images from Arbitrary Camera Rigs by Lifting to 3D** (2020) – Philion, Fidler (NVIDIA). https://arxiv.org/abs/2008.05711
Brief: The standard way to turn camera images into a bird's-eye-view grid.
Why for us: the basis of camera-only occupancy/height maps.

**8.4 Elevation Mapping for Locomotion and Navigation using GPU** (2022) – Miki et al., ETH. https://arxiv.org/abs/2204.12876 · code https://github.com/leggedrobotics/elevation_mapping_cupy
Brief: Real-time GPU 2.5D elevation mapping from depth sensors with traversability layers.
Why for us: the exact tool for our "ramps are not obstacles" height map.

**8.5 ⭐ TerrainNet: Visual Modeling of Complex Terrain for High-speed, Off-road Navigation** (2023, RSS) – Meng et al., UW. https://arxiv.org/abs/2303.15771
Brief: Camera-only network (stereo depth completion + BEV) that predicts terrain semantics and a multi-layer elevation map in real time.
Why for us: the strongest evidence that cameras alone can map rough terrain for fast driving.

**8.6 RoadRunner: Learning Traversability Estimation for Autonomous Off-road Driving** (2024) – Frey et al. (JPL/ETH). https://arxiv.org/abs/2402.19341
Brief: Predicts traversability and elevation from cameras and LiDAR, trained self-supervised from the X-Racer stack; 4x lower latency.
Why for us: shows how to get training labels for free from your own logs.

**8.7 RoadRunner M&M: Multi-range Multi-resolution Traversability Maps** (2024) – Patel et al. https://arxiv.org/abs/2409.10940
Brief: Extends RoadRunner to near and far maps at different resolutions, up to about 100 m.
Why for us: the near/far split matches our need: fine near-car map for ramps, coarse far map for planning.

**8.8 YOLO object detection (Ultralytics YOLOv8/v11)** (2023–2024). https://docs.ultralytics.com/
Brief: Real-time detectors with TensorRT export for Jetson.
Why for us: the practical choice for detecting opponent cars and barriers in the camera image (see 6.9).

**8.9 Robust Multimodal Perception Stack for High-Speed Autonomous Racecars** (2025) – UC Berkeley EECS tech report EECS-2025-110. https://www2.eecs.berkeley.edu/Pubs/TechRpts/2025/EECS-2025-110.html
Brief: Berkeley's perception stack for full-scale autonomous racing, fusing camera, LiDAR and radar.
Why for us: a reference for sensor fusion and failure handling in a racing perception stack.

## 9. Non-planar, 3D and off-road driving (key for ICRA 2027)

**9.1 ⭐ Nonplanar Model Predictive Control for Autonomous Vehicles with Recursive Sparse Gaussian Process Dynamics** (2026) – Amine, Puri, Le, Mangharam (UPenn xLab). https://arxiv.org/abs/2602.16206 · https://xlab.upenn.edu/nonplanar-racing/
Brief: Single-track model plus an online sparse-GP correction driven by terrain roll and pitch, used in MPPI. On 3D tracks in Isaac Sim with an F1TENTH-based car, it reduced cross-track error and stayed on track where the plain model failed.
Why for us: from the RoboRacer organisers' lab and aimed at exactly the 3D race; read it before designing our controller.

**9.2 Model Predictive Control for Aggressive Driving Over Uneven Terrain** (2023) – Han et al., UW. https://arxiv.org/abs/2311.12284
Brief: Physics-based rollover and ditch-crossing constraints inside MPPI; up to 22% faster off-road courses while staying safe.
Why for us: rollover constraints matter for a light 1/10 car on ramps.

**9.3 Learning Terrain-Aware Kinodynamic Model for Off-Road Rally Driving with MPPI** (2023, RA-L) – Lee, Kim, Mun, Lee (Agency for Defense Development, Korea). https://arxiv.org/abs/2305.00676
Brief: Neural model predicts 6-DoF motion from an elevation map; MPPI cost penalises unstable motion and hard ground impacts.
Why for us: terrain-aware MPPI recipe; Korean group, useful contact for the Seoul event.

**9.4 ⭐ Toward Wheeled Mobility on Vertically Challenging Terrain: Platforms, Datasets, and Algorithms (Verti-Wheelers)** (2023/2024) – Datar, Pan, Nazeri, Xiao (George Mason). https://arxiv.org/abs/2303.00998
Brief: Two 1/10-scale RC-based robots built for rock crawling, a dataset, and learned and classical planners for steep terrain.
Why for us: same scale as our car on non-planar terrain; their hardware choices (locking diffs, low gearing, suspension) inform our chassis.

**9.5 Learning to Model and Plan for Wheeled Mobility on Vertically Challenging Terrain** (2023) – Datar et al. https://arxiv.org/abs/2306.11611
Brief: Learns a 6-DoF motion model from elevation maps and plans with it on a 1/10 robot.
Why for us: a small-scale version of 9.3 we could reproduce.

**9.6 Reinforcement Learning for Wheeled Mobility on Vertically Challenging Terrain** (2024) – Xu, Pan, Xiao. https://arxiv.org/abs/2409.02383
Brief: PPO in a Chrono-based simulator with a terrain curriculum and roll/pitch penalties; transferred to a real Verti-4-Wheeler.
Why for us: a curriculum recipe for training our learned driver on ramps.

**9.7 VertiSelector: Automatic Curriculum Learning for Wheeled Mobility on Vertically Challenging Terrain** (2024) – Xiao group. https://arxiv.org/abs/2409.17469
Brief: Selects training terrains automatically to learn faster.
Why for us: speeds up training of an RL driver over our ramp set.

**9.8 Learning When to Jump for Off-road Navigation (Motion-aware Traversability)** (2026) – Zhao et al., Buffalo. https://arxiv.org/abs/2602.00877
Brief: Terrain cost becomes a function of speed, so MPPI can choose to jump a ditch at speed; tested on a 1/5-scale robot.
Why for us: the ICRA hall has a jump ramp; this tells you when going faster is safer.

**9.9 TRAIL: Off-Road Navigation via Implicit Neural Representation of Terrain Traversability** (2025) – Jia, Li, How (MIT). https://arxiv.org/abs/2511.18183
Brief: Neural field of terrain shape and bumpiness whose gradients optimise path and speed together.
Why for us: path-and-speed optimisation over bumps; more advanced, for later.

**9.10 Terrain-Aware Kinodynamic Planning with Efficiently Adaptive State Lattices** (2023/2025) – Damm et al. https://arxiv.org/abs/2504.17889
Brief: Lattice planner with speed and acceleration limits that depend on terrain roll and pitch.
Why for us: an alternative planner if sampling MPC is too heavy for the Jetson.

**9.11 TartanDrive: A Large-Scale Dataset for Learning Off-Road Dynamics Models** (2022) – Triest et al., CMU. https://arxiv.org/abs/2205.01791
Brief: 200,000 off-road interactions with cameras, LiDAR, IMU and vehicle state for learning dynamics.
Why for us: pretraining data for a terrain-aware dynamics model.

## 10. Learning-based racing (RL and imitation)

**10.1 Outracing Champion Gran Turismo Drivers with Deep Reinforcement Learning (GT Sophy)** (2022, Nature) – Wurman et al., Sony AI. https://doi.org/10.1038/s41586-021-04357-7
Brief: RL agent beat the world's best Gran Turismo drivers in head-to-head races while following racing etiquette.
Why for us: shows how to shape rewards for fair, fast, multi-car racing.

**10.2 A Champion-level Vision-based RL Agent for Competitive Racing in Gran Turismo 7** (2025) – Lee et al., Sony AI. https://arxiv.org/abs/2504.09021
Brief: Same level as GT Sophy but using only onboard camera images; asymmetric actor-critic (critic sees full state only in training).
Why for us: the training trick (privileged critic) for a camera-only learned driver.

**10.3 ⭐ On Learning Racing Policies with Reinforcement Learning** (2025) – Czechmanowski, Węgrzynowski, Kicki, Walas (Poznan). https://arxiv.org/abs/2504.02420
Brief: Sim-only RL with domain randomisation and actuator modelling beat an MPC baseline and an expert human on a real F1TENTH car.
Why for us: the clearest recipe for sim-to-real RL at our scale.

**10.4 ⭐ RLPP: A Residual Method for Zero-Shot Real-World Autonomous Racing on Scaled Platforms** (2025) – Ghignone et al., ETH. https://arxiv.org/abs/2501.17311
Brief: RL adds a learned correction on top of Pure Pursuit; 6.4% faster laps and zero-shot transfer to the real car.
Why for us: lowest-risk way to add learning: the classic controller still works if the network misbehaves.

**10.5 Drive Fast, Learn Faster: On-Board RL for High Performance Autonomous Racing** (2025) – Hildisch, Ghignone et al., ETH. https://arxiv.org/abs/2505.07321
Brief: Residual SAC trained directly on the real car in about 20 minutes, up to 11.5% faster than the best classic controller.
Why for us: we could tune at the venue during practice sessions.

**10.6 Efficient Real-World Autonomous Racing via Attenuated Residual Policy Optimization** (2026) – Trumpp, Hoornaert, Theile, Caccamo (TUM). https://arxiv.org/abs/2603.12960
Brief: Starts as residual RL and fades out the base controller during training, ending with a standalone policy; 3.5 ms inference, 12% faster than Stanley on a real RoboRacer.
Why for us: fast inference fits Jetson limits.

**10.7 Continual-RL for Generalization in Autonomous Racing on the RoboRacer Platform** (2026, ICRA) – Siegert, Ghignone, Magno (ETH). https://arxiv.org/abs/2607.24320
Brief: Pretrains a general policy on many tracks, then fine-tunes in 15 minutes on an unseen, slippery track and beats MAP and MPC.
Why for us: ICRA tracks are unseen until the event; this is the adaptation recipe.

**10.8 High-speed Autonomous Racing using Trajectory-aided Deep Reinforcement Learning** (2023, RA-L) – Evans, Engelbrecht, Jordaan (Stellenbosch). https://arxiv.org/abs/2306.07003
Brief: Rewards the agent for following a reference raceline, which makes RL training stable at high speed in f1tenth_gym.
Why for us: reward design we can reuse in our sim.

**10.9 Latent Imagination Facilitates Zero-Shot Transfer in Autonomous Racing (Dreamer)** (2022, ICRA) – Brunnbauer et al., TU Wien. https://arxiv.org/abs/2103.04909
Brief: Model-based RL (Dreamer) trained in sim transferred zero-shot to a real F1TENTH car.
Why for us: model-based alternative needing less data.

**10.10 Champion-level Drone Racing using Deep Reinforcement Learning (Swift)** (2023, Nature) – Kaufmann et al., UZH. https://doi.org/10.1038/s41586-023-06419-4
Brief: Camera-plus-IMU drone beat human world champions; residual models fitted from real data closed the sim-to-real gap.
Why for us: the best example of camera-based racing at the limit; its residual sim-correction idea applies to our sim.

**10.11 Domain Randomization for Transferring Deep Neural Networks from Simulation to the Real World** (2017) – Tobin et al. https://arxiv.org/abs/1703.06907
Brief: Randomising sim visuals and physics so policies transfer to reality.
Why for us: the basic sim-to-real tool for both perception and control.

## 11. Simulation and test infrastructure

**11.1 RoboRacer Arena: Specification-Driven Track Construction for Autonomous Racing** (2026) – Clement, Poks, Bartocci (TU Wien). https://arxiv.org/abs/2608.23040
Brief: Turns text specs into validated track maps and Isaac Sim worlds (130 reference tracks); a policy trained there ran 10 laps on a real RoboRacer.
Why for us: a fast way to generate many training tracks, including unseen-track tests.

**11.2 Autoware Off-road / Racing simulator** (2026, software) – Autoware Foundation. https://github.com/autowarefoundation/autoware_off-road_sim
Brief: Isaac Sim worlds for the RoboRacer off-road format with the 1/10 off-road car (ZED X Mini) and ramp/turf hall track.
Why for us: closest available model of the ICRA 2027 track (needs an RTX 4070+ PC).

## 12. Older but foundational

**12.1 Probabilistic Robotics** (2005, book) – Thrun, Burgard, Fox. Particle filters, EKFs, SLAM basics behind sections 3 and 7.

**12.2 Vehicle Dynamics and Control** (2012, book) – Rajamani. Bicycle models, tyre models, lateral control behind sections 5 and 7.

**12.3 Tire and Vehicle Dynamics** (2012, book) – Pacejka. The "Magic Formula" tyre model used in 5.3 and 7.2.

**12.4 F1TENTH/RoboRacer AutonomousRacing_Literature list** – https://github.com/f1tenth/AutonomousRacing_Literature. Bibliography of over 200 racing papers up to 2022 (also in our knowledge base). Use it to go deeper on any topic above.

---

## What this means for our plan (short)

- Start from the ForzaETH stack (2.1) and ETH's later papers (5.3, 6.4, 7.2, 10.4): they are open-source, proven at ICRA/IROS, and on our car class.
- For the 3D track, the organisers' own lab is working on nonplanar MPC with MPPI (9.1). Expect the winning approach to be MPPI plus a learned terrain correction plus a 2.5D height map (8.4).
- Camera-only localisation at our scale is rare in the literature (3.4, 6.9). That is both our risk and our chance to stand out: test ORB-SLAM3/ZED VIO on ramps early.
- Learning: residual RL on top of a classic controller (10.4, 10.5, 10.7) is the safest way to use RL in a real race.
