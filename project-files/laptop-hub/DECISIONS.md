# Decisions

Append new decisions at the bottom: date, decision, why.

| Date | Decision | Why |
|---|---|---|
| 2026-11-07 | Target a 2027 RoboRacer event, win on first attempt, ≥1,000 h of testing (plan ~1,100 h, race ~Oct 2027) | Team goal |
| 2026-11-07 | Docs never describe the work as one person's; 3-person role split | Sd's request |
| 2026-11-07 | Design to ICRA 2025 rules (latest published) and the VTC 2026 draft ~$5,000 cost cap; re-check when 2027 rules publish | 2027 rules not out |
| 2026-11-10 | Traxxas Slash 4x4 VXL, Hokuyo UST-10LX, Jetson Orin Nano Super (→ Orin NX 16 GB), VESC 6 MkVI, 3S LiPo, optional D435i | Rule-recommended chassis, ForzaETH-like layout, ~$3.9k |
| 2026-11-10 | All printed parts are original designs; deck laser-cut preferred, printed halves as backup | No public printed parts from winners |
| 2026-11-10 | ROS 2 Jazzy + Gazebo Harmonic on Ubuntu 24.04; fast 2D sim for tuning, Gazebo for final checks | LTS stack, standard F1TENTH topics |
| 2026-11-11 | Classical race stack first (min-curvature raceline, pure pursuit, predictive space-time sampling planner); ML only where it beats hand tuning | How ForzaETH won; LamarRacing lost head-to-head despite fastest lap |
| 2026-11-11 | Car builds its own map/raceline from LiDAR before the race and plans its own path at 50 Hz; gap-follow fallback | No prescribed path; robustness |
| 2026-11-11 | Overtake instead of stopping: cost = lap time, rivals predicted braking for corners, AEB on closing speed | Sd's priority |
| 2026-11-11 | ML roadmap: variety+DAgger → residual on planner → PPO → real-car data | Network races only once it beats the planner on unseen tracks |
| 2026-11-11 | Measure every planner parameter on our own car (grip, braking, lag, latency), Gazebo first | Winners' biggest losses came from assumed values |
| 2026-11-11 | Laptop upgraded to Ubuntu 24.04.5 (declined 26.04); /opt/ros bind-mounted from /home | Jazzy needs 24.04; root partition only 19 GB |
| 2026-11-11 | Project docs mirrored to Google Drive folder "RoboRacer"; Ubuntu setup log kept there | Sd's request |
| 2026-11-11 | `~/roboracer` is the laptop hub: `cloud/` read-only mirror, `roboracer-sim/` working copy | Sd's request |
| 2026-11-12 | Target is now the ICRA 2027 3D race (24-28 May 2027, Seoul): non-planar off-road track, many-on-many, RoboRacer-Max, visual SLAM | Only RoboRacer event listed for ICRA 2027; rules not published |
| 2026-11-12 | Hold all hardware purchases (Traxxas/Hokuyo BOM paused); code supports both the 1/10 off-road and the 1/5 Max car | Car scale and cost cap unknown until rules publish |
| 2026-11-12 | Camera-first sensing: visual-inertial SLAM + elevation map + terrain matching; 2D LiDAR no longer the main sensor | Organiser 1/10 off-road car has a stereo camera and no LiDAR |
| 2026-11-12 | `roboracer-sim3d` (own fast 3D terrain sim) for development and training; organiser Isaac Sim for final checks (needs RTX 4070+ PC) | Isaac Sim cannot run on the laptop |
| 2026-11-12 | Plan with 64 % of mapped grip; keep delay compensation on; side-slip steering correction off | Measured on 18 random tracks (see roboracer-sim3d results) |
| 2026-11-30 | No LiDAR: ZED X Mini front + 4 HC-SR04 ultrasonics on the STM32; race car v1.1 on the BFMC chassis | Team lead's call; organiser 3D car is camera-based |
| 2026-12-09 | Camera-first, no-LiDAR approach confirmed against the live rules (LiDAR allowed, not required) | roboracer.ai/3d: "swap the 2D LiDAR for a 3D depth camera" |
| 2026-12-09 | Develop on the BFMC car. Race chassis still open: A organiser exception, B bodywork widening, C Traxxas 1/10; decide by 1 Mar 2027 | General Rules v3.2026-draft size bands 266-326 x 511-625 mm; BFMC v1.1 is about 194 x 443 mm |
| 2026-12-09 | Register the day registration opens (about 4 Feb 2027); autonomous video + priced hardware list done by 15 Mar | Registration only final with both; closes about 18 Apr |
