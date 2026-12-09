# 3D stack test results

Generated 2026-11-12 00:15 by tools/evaluate3d.py. Fast 3D sim (rr3d), not Isaac Sim.

## Time trial, 3 laps alone (clean conditions)

| car | track | driver | result | laps | best lap s | flights | hardest landing m/s | off track s |
|---|---|---|---|---|---|---|---|---|
| max5 | gen3d_900 | flat | hit wall | 0 | - | 4 | 3.37 | 0.0 |
| max5 | gen3d_900 | stack3d | hit wall | 1 | 20.74 | 5 | 1.89 | 0.0 |
| max5 | gen3d_901 | flat | hit wall | 0 | - | 0 | 0.00 | 0.0 |
| max5 | gen3d_901 | stack3d | hit wall | 1 | 19.04 | 1 | 0.77 | 0.0 |
| max5 | gen3d_902 | flat | hit wall | 0 | - | 1 | 2.34 | 0.0 |
| max5 | gen3d_902 | stack3d | ok | 3 | 25.50 | 6 | 1.30 | 0.0 |
| max5 | rr3d_hall | flat | hard landing | 0 | - | 1 | 3.41 | 0.0 |
| max5 | rr3d_hall | stack3d | hit wall | 2 | 18.72 | 7 | 0.89 | 0.0 |
| max5 | rr3d_pump | flat | hard landing | 1 | 17.22 | 6 | 3.97 | 1.8 |
| max5 | rr3d_pump | stack3d | ok | 3 | 15.76 | 1 | 0.30 | 0.0 |
| max5 | rr3d_wild | flat | hard landing | 0 | - | 4 | 3.58 | 0.0 |
| max5 | rr3d_wild | stack3d | ok | 3 | 22.76 | 2 | 0.31 | 0.0 |

## Stress conditions, 2 laps alone: runs finished without a crash

| condition | max5 stack3d |
|---|---|
| low_grip | 5/9 |
| very_low_grip | 6/9 |
| slam_drift | 6/9 |
| camera_bad | 9/9 |
| latency_80ms | 6/9 |
| ramps_moved | 7/9 |
| odom_trim | 7/9 |
| everything | 8/9 |
| total | **54/72** |

Failures:

- max5 stack3d rr3d_hall low_grip seed 0: hit wall after 0.71 laps
- max5 stack3d rr3d_hall low_grip seed 1: hit wall after 0.70 laps
- max5 stack3d rr3d_hall low_grip seed 2: cliff / ramp face after 0.29 laps
- max5 stack3d rr3d_hall very_low_grip seed 0: hit wall after 0.30 laps
- max5 stack3d rr3d_hall very_low_grip seed 1: hit wall after 0.30 laps
- max5 stack3d rr3d_hall very_low_grip seed 2: hit wall after 0.30 laps
- max5 stack3d rr3d_hall slam_drift seed 0: hit wall after 1.02 laps
- max5 stack3d rr3d_hall slam_drift seed 1: hit wall after 0.71 laps
- max5 stack3d rr3d_hall slam_drift seed 2: hit wall after 1.02 laps
- max5 stack3d rr3d_hall latency_80ms seed 0: hard landing after 0.31 laps
- max5 stack3d rr3d_hall latency_80ms seed 1: hit wall after 0.31 laps
- max5 stack3d rr3d_hall latency_80ms seed 2: hit wall after 0.32 laps
- max5 stack3d rr3d_hall odom_trim seed 0: hit wall after 0.70 laps
- max5 stack3d rr3d_hall odom_trim seed 1: hit wall after 0.70 laps
- max5 stack3d rr3d_hall everything seed 1: hit wall after 0.76 laps
- max5 stack3d rr3d_pump low_grip seed 2: left the course after 1.12 laps
- max5 stack3d rr3d_pump ramps_moved seed 0: stuck after 1.34 laps
- max5 stack3d rr3d_pump ramps_moved seed 2: stuck after 1.34 laps

## 4-car race: start last behind cars at 85 / 75 / 65 % pace, 5 laps

| car | driver | conditions | races | finished | no contact | cars passed (of 3 per race) | closest approach m |
|---|---|---|---|---|---|---|---|
| max5 | stack3d | nominal | 9 | 3 | 8 | 12/27 | 0.75 |
| max5 | stack3d | everything | 9 | 2 | 8 | 1/27 | 0.67 |

Per race:

- max5 stack3d rr3d_hall nominal seed 0: hit wall, 3 laps, passed 2/3, opponents out 0
- max5 stack3d rr3d_hall everything seed 0: hit wall, 3 laps, passed 0/3, opponents out 0
- max5 stack3d rr3d_hall nominal seed 1: hit wall, 1 laps, passed 2/3, opponents out 0
- max5 stack3d rr3d_hall everything seed 1: hit wall, 2 laps, passed 0/3, opponents out 0
- max5 stack3d rr3d_hall nominal seed 2: hit wall, 2 laps, passed 2/3, opponents out 0
- max5 stack3d rr3d_hall everything seed 2: ok, 4 laps, passed 0/3, opponents out 0
- max5 stack3d rr3d_pump nominal seed 0: ok, 5 laps, passed 2/3, opponents out 0
- max5 stack3d rr3d_pump everything seed 0: ok, 5 laps, passed 0/3, opponents out 0
- max5 stack3d rr3d_pump nominal seed 1: ok, 5 laps, passed 1/3, opponents out 0
- max5 stack3d rr3d_pump everything seed 1: ok, 5 laps, passed 0/3, opponents out 0
- max5 stack3d rr3d_pump nominal seed 2: ok, 5 laps, passed 1/3, opponents out 0
- max5 stack3d rr3d_pump everything seed 2: hit car, 3 laps, passed 0/3, opponents out 1
- max5 stack3d rr3d_wild nominal seed 0: ok, 3 laps, passed 0/3, opponents out 0
- max5 stack3d rr3d_wild everything seed 0: ok, 4 laps, passed 1/3, opponents out 0
- max5 stack3d rr3d_wild nominal seed 1: hit car, 0 laps, passed 1/3, opponents out 1
- max5 stack3d rr3d_wild everything seed 1: ok, 3 laps, passed 0/3, opponents out 0
- max5 stack3d rr3d_wild nominal seed 2: ok, 4 laps, passed 1/3, opponents out 0
- max5 stack3d rr3d_wild everything seed 2: ok, 3 laps, passed 0/3, opponents out 0
