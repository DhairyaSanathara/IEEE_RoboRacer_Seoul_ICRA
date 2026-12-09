# 3D stack test results

Generated 2026-11-12 00:09 by tools/evaluate3d.py. Fast 3D sim (rr3d), not Isaac Sim.

## Time trial, 3 laps alone (clean conditions)

| car | track | driver | result | laps | best lap s | flights | hardest landing m/s | off track s |
|---|---|---|---|---|---|---|---|---|
| offroad10 | gen3d_900 | flat | cliff / ramp face | 0 | - | 0 | 0.00 | 0.0 |
| offroad10 | gen3d_900 | ml | ok | 3 | 13.20 | 11 | 1.46 | 0.0 |
| offroad10 | gen3d_900 | stack3d | ok | 3 | 12.90 | 12 | 0.99 | 0.0 |
| offroad10 | gen3d_901 | flat | hard landing | 0 | - | 1 | 3.47 | 0.0 |
| offroad10 | gen3d_901 | ml | ok | 3 | 13.12 | 0 | 0.00 | 0.0 |
| offroad10 | gen3d_901 | stack3d | hit wall | 1 | 12.46 | 0 | 0.00 | 0.0 |
| offroad10 | gen3d_902 | flat | hit wall | 0 | - | 0 | 0.00 | 0.0 |
| offroad10 | gen3d_902 | ml | ok | 3 | 17.32 | 0 | 0.29 | 0.0 |
| offroad10 | gen3d_902 | stack3d | ok | 3 | 14.68 | 3 | 1.09 | 0.0 |
| offroad10 | rr3d_hall | flat | hit wall | 0 | - | 1 | 3.02 | 0.0 |
| offroad10 | rr3d_hall | ml | ok | 3 | 14.42 | 6 | 1.19 | 0.0 |
| offroad10 | rr3d_hall | stack3d | ok | 3 | 12.46 | 6 | 1.38 | 0.0 |
| offroad10 | rr3d_pump | flat | hard landing | 0 | - | 5 | 3.33 | 0.0 |
| offroad10 | rr3d_pump | ml | ok | 3 | 19.62 | 0 | 0.00 | 0.0 |
| offroad10 | rr3d_pump | stack3d | ok | 3 | 16.26 | 0 | 0.00 | 0.9 |
| offroad10 | rr3d_wild | flat | hard landing | 0 | - | 2 | 5.28 | 0.0 |
| offroad10 | rr3d_wild | ml | cliff / ramp face | 0 | - | 2 | 1.27 | 0.0 |
| offroad10 | rr3d_wild | stack3d | ok | 3 | 21.66 | 0 | 0.00 | 0.0 |

## Stress conditions, 2 laps alone: runs finished without a crash

| condition | offroad10 ml | offroad10 stack3d |
|---|---|---|
| low_grip | 6/9 | 7/9 |
| very_low_grip | 5/9 | 3/9 |
| slam_drift | 7/9 | 9/9 |
| camera_bad | 6/9 | 9/9 |
| latency_80ms | 8/9 | 6/9 |
| ramps_moved | 7/9 | 6/9 |
| odom_trim | 7/9 | 7/9 |
| everything | 6/9 | 6/9 |
| total | **52/72** | **53/72** |

Failures:

- offroad10 stack3d rr3d_hall very_low_grip seed 0: hit wall after 0.14 laps
- offroad10 stack3d rr3d_hall very_low_grip seed 1: hit wall after 0.17 laps
- offroad10 stack3d rr3d_hall very_low_grip seed 2: hit wall after 0.17 laps
- offroad10 ml rr3d_hall camera_bad seed 1: cliff / ramp face after 0.87 laps
- offroad10 stack3d rr3d_hall latency_80ms seed 0: hit wall after 0.42 laps
- offroad10 stack3d rr3d_hall latency_80ms seed 1: hit wall after 0.28 laps
- offroad10 stack3d rr3d_hall latency_80ms seed 2: hit wall after 1.09 laps
- offroad10 stack3d rr3d_hall odom_trim seed 0: hit wall after 1.00 laps
- offroad10 stack3d rr3d_hall odom_trim seed 1: hit wall after 1.01 laps
- offroad10 stack3d rr3d_hall everything seed 0: hit wall after 0.64 laps
- offroad10 stack3d rr3d_hall everything seed 1: hit wall after 1.06 laps
- offroad10 stack3d rr3d_hall everything seed 2: hit wall after 1.05 laps
- offroad10 stack3d rr3d_pump very_low_grip seed 0: left the course after 1.07 laps
- offroad10 ml rr3d_pump very_low_grip seed 1: ok after -1.44 laps
- offroad10 ml rr3d_wild low_grip seed 0: left the course after 0.25 laps
- offroad10 stack3d rr3d_wild low_grip seed 1: left the course after 0.90 laps
- offroad10 ml rr3d_wild low_grip seed 1: left the course after 1.25 laps
- offroad10 stack3d rr3d_wild low_grip seed 2: left the course after 0.98 laps
- offroad10 ml rr3d_wild low_grip seed 2: left the course after 0.25 laps
- offroad10 stack3d rr3d_wild very_low_grip seed 0: left the course after 1.98 laps
- offroad10 ml rr3d_wild very_low_grip seed 0: stuck after 0.25 laps
- offroad10 ml rr3d_wild very_low_grip seed 1: stuck after 0.25 laps
- offroad10 stack3d rr3d_wild very_low_grip seed 2: left the course after 1.84 laps
- offroad10 ml rr3d_wild very_low_grip seed 2: stuck after 1.25 laps
- offroad10 ml rr3d_wild slam_drift seed 1: left the course after 0.26 laps
- offroad10 ml rr3d_wild slam_drift seed 2: left the course after 0.26 laps
- offroad10 ml rr3d_wild camera_bad seed 0: left the course after 0.26 laps
- offroad10 ml rr3d_wild camera_bad seed 1: left the course after 0.25 laps
- offroad10 ml rr3d_wild latency_80ms seed 0: left the course after 0.26 laps
- offroad10 stack3d rr3d_wild ramps_moved seed 0: stuck after 0.18 laps
- offroad10 ml rr3d_wild ramps_moved seed 0: left the course after 0.26 laps
- offroad10 stack3d rr3d_wild ramps_moved seed 1: stuck after 0.18 laps
- offroad10 stack3d rr3d_wild ramps_moved seed 2: stuck after 0.18 laps
- offroad10 ml rr3d_wild ramps_moved seed 2: left the course after 0.26 laps
- offroad10 ml rr3d_wild odom_trim seed 0: left the course after 0.57 laps
- offroad10 ml rr3d_wild odom_trim seed 1: left the course after 0.57 laps
- offroad10 ml rr3d_wild everything seed 0: left the course after 0.58 laps
- offroad10 ml rr3d_wild everything seed 1: left the course after 0.57 laps
- offroad10 ml rr3d_wild everything seed 2: stuck after 1.25 laps

## 4-car race: start last behind cars at 85 / 75 / 65 % pace, 5 laps

| car | driver | conditions | races | finished | no contact | cars passed (of 3 per race) | closest approach m |
|---|---|---|---|---|---|---|---|
| offroad10 | stack3d | nominal | 9 | 5 | 8 | 6/27 | 0.48 |
| offroad10 | stack3d | everything | 9 | 3 | 8 | 2/27 | 0.63 |

Per race:

- offroad10 stack3d rr3d_hall nominal seed 0: ok, 5 laps, passed 1/3, opponents out 0
- offroad10 stack3d rr3d_hall everything seed 0: hit wall, 1 laps, passed 1/3, opponents out 0
- offroad10 stack3d rr3d_hall nominal seed 1: ok, 5 laps, passed 1/3, opponents out 0
- offroad10 stack3d rr3d_hall everything seed 1: hit wall, 4 laps, passed 1/3, opponents out 0
- offroad10 stack3d rr3d_hall nominal seed 2: hit wall, 2 laps, passed 1/3, opponents out 0
- offroad10 stack3d rr3d_hall everything seed 2: ok, 5 laps, passed 0/3, opponents out 0
- offroad10 stack3d rr3d_pump nominal seed 0: ok, 5 laps, passed 1/3, opponents out 0
- offroad10 stack3d rr3d_pump everything seed 0: hit car, 4 laps, passed 0/3, opponents out 1
- offroad10 stack3d rr3d_pump nominal seed 1: ok, 5 laps, passed 1/3, opponents out 0
- offroad10 stack3d rr3d_pump everything seed 1: ok, 5 laps, passed 0/3, opponents out 0
- offroad10 stack3d rr3d_pump nominal seed 2: ok, 5 laps, passed 1/3, opponents out 0
- offroad10 stack3d rr3d_pump everything seed 2: ok, 5 laps, passed 0/3, opponents out 0
- offroad10 stack3d rr3d_wild nominal seed 0: ok, 4 laps, passed 0/3, opponents out 0
- offroad10 stack3d rr3d_wild everything seed 0: ok, 4 laps, passed 0/3, opponents out 0
- offroad10 stack3d rr3d_wild nominal seed 1: hit car, 1 laps, passed 0/3, opponents out 1
- offroad10 stack3d rr3d_wild everything seed 1: ok, 4 laps, passed 0/3, opponents out 0
- offroad10 stack3d rr3d_wild nominal seed 2: ok, 4 laps, passed 0/3, opponents out 0
- offroad10 stack3d rr3d_wild everything seed 2: ok, 4 laps, passed 0/3, opponents out 0
