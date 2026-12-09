# Robustness report (2D sim)

## Stress tests: share of runs that finish every lap with no contact

Each cell = runs on rr_oval, rr_hall_a, rr_technical x (alone, 4 boxes on the racing line) x seeds. Lap = mean lap time alone, relative to the same driver in the clean sim.

| stress | ml finish | ml lap | race_stack finish | race_stack lap |
|---|---|---|---|---|
| nominal | 8/18 | +0 % | 16/18 | +0 % |
| lidar_noise | 7/18 | -1 % | 17/18 | +0 % |
| lidar_dropout | 0/18 | - | 15/18 | +0 % |
| scan_loss | 8/18 | -0 % | 16/18 | +0 % |
| latency | 12/18 | +25 % | 16/18 | +1 % |
| low_grip | 7/18 | -0 % | 11/18 | +12 % |
| very_low_grip | 7/18 | +0 % | 0/18 | - |
| loc_error | 8/18 | +0 % | 3/18 | - |
| odom_error | 2/18 | +26 % | 0/18 | - |
| bad_start | 7/18 | +0 % | 17/18 | +0 % |
| combined | 0/18 | - | 6/18 | +23 % |

**ml: 66/198 stress runs clean (33 %)**, steering jitter 1.89 rad/s rms

**race_stack: 117/198 stress runs clean (59 %)**, steering jitter 0.70 rad/s rms

## Tracks nobody tuned or trained on (rr_technical + 6 random layouts)

| driver | finish clean | mean lap vs race_stack | steering jitter rad/s |
|---|---|---|---|
| ml | 8/28 | +37 % | 1.55 |
| race_stack | 25/28 | +0 % | 0.39 |

## Head-to-head: rival starts ahead, we must pass without touching

| driver | race | runs | no contact | passed all rivals | car contact | wall contact |
|---|---|---|---|---|---|---|
| ml | 1v1 vs 65 % | 9 | 7/9 | 0/9 | 2 | 0 |
| ml | 1v1 vs 75 % | 9 | 6/9 | 0/9 | 0 | 3 |
| ml | 1v1 vs 85 % | 9 | 6/9 | 0/9 | 0 | 3 |
| ml | 1v2 vs 65 % + 60 % | 9 | 3/9 | 0/9 | 3 | 3 |
| ml | 1v1 vs 65 %, combined stress | 9 | 0/9 | 0/9 | 1 | 8 |
| race_stack | 1v1 vs 65 % | 9 | 8/9 | 6/9 | 1 | 0 |
| race_stack | 1v1 vs 75 % | 9 | 8/9 | 1/9 | 1 | 0 |
| race_stack | 1v1 vs 85 % | 9 | 9/9 | 0/9 | 0 | 0 |
| race_stack | 1v2 vs 65 % + 60 % | 9 | 7/9 | 4/9 | 2 | 0 |
| race_stack | 1v1 vs 65 %, combined stress | 9 | 3/9 | 3/9 | 0 | 6 |

## Runs that did not finish clean

| driver | track | scenario | stress | rival | seed | what |
|---|---|---|---|---|---|---|
| race_stack | rr_oval | obstacles | nominal | - | 1 | wall / obstacle contact |
| race_stack | rr_oval | obstacles | lidar_dropout | - | 1 | too slow (timeout) |
| race_stack | rr_oval | obstacles | scan_loss | - | 1 | too slow (timeout) |
| race_stack | rr_oval | obstacles | latency | - | 1 | wall / obstacle contact |
| race_stack | rr_oval | obstacles | low_grip | - | 1 | wall / obstacle contact |
| race_stack | rr_oval | obstacles | low_grip | - | 2 | wall / obstacle contact |
| race_stack | rr_oval | time_trial | very_low_grip | - | 0 | wall / obstacle contact |
| race_stack | rr_oval | time_trial | very_low_grip | - | 1 | wall / obstacle contact |
| race_stack | rr_oval | time_trial | very_low_grip | - | 2 | wall / obstacle contact |
| race_stack | rr_oval | obstacles | very_low_grip | - | 0 | too slow (timeout) |
| race_stack | rr_oval | obstacles | very_low_grip | - | 1 | wall / obstacle contact |
| race_stack | rr_oval | obstacles | very_low_grip | - | 2 | wall / obstacle contact |
| race_stack | rr_oval | time_trial | loc_error | - | 0 | wall / obstacle contact |
| race_stack | rr_oval | time_trial | loc_error | - | 1 | wall / obstacle contact |
| race_stack | rr_oval | time_trial | loc_error | - | 2 | wall / obstacle contact |
| race_stack | rr_oval | obstacles | loc_error | - | 0 | wall / obstacle contact |
| race_stack | rr_oval | obstacles | loc_error | - | 1 | wall / obstacle contact |
| race_stack | rr_oval | time_trial | odom_error | - | 0 | wall / obstacle contact |
| race_stack | rr_oval | time_trial | odom_error | - | 1 | wall / obstacle contact |
| race_stack | rr_oval | time_trial | odom_error | - | 2 | wall / obstacle contact |
| race_stack | rr_oval | obstacles | odom_error | - | 0 | wall / obstacle contact |
| race_stack | rr_oval | obstacles | odom_error | - | 1 | wall / obstacle contact |
| race_stack | rr_oval | obstacles | odom_error | - | 2 | wall / obstacle contact |
| race_stack | rr_oval | time_trial | combined | - | 1 | wall / obstacle contact |
| race_stack | rr_oval | time_trial | combined | - | 2 | wall / obstacle contact |
| race_stack | rr_oval | obstacles | combined | - | 0 | too slow (timeout) |
| race_stack | rr_oval | obstacles | combined | - | 1 | too slow (timeout) |
| race_stack | rr_oval | obstacles | combined | - | 2 | wall / obstacle contact |
| race_stack | rr_hall_a | obstacles | nominal | - | 2 | too slow (timeout) |
| race_stack | rr_hall_a | obstacles | lidar_noise | - | 2 | too slow (timeout) |
| race_stack | rr_hall_a | obstacles | lidar_dropout | - | 2 | too slow (timeout) |
| race_stack | rr_hall_a | obstacles | scan_loss | - | 2 | too slow (timeout) |
| race_stack | rr_hall_a | obstacles | latency | - | 2 | too slow (timeout) |
| race_stack | rr_hall_a | time_trial | low_grip | - | 0 | wall / obstacle contact |
| race_stack | rr_hall_a | time_trial | low_grip | - | 1 | wall / obstacle contact |
| race_stack | rr_hall_a | time_trial | low_grip | - | 2 | wall / obstacle contact |
| race_stack | rr_hall_a | obstacles | low_grip | - | 2 | too slow (timeout) |
| race_stack | rr_hall_a | time_trial | very_low_grip | - | 0 | wall / obstacle contact |
| race_stack | rr_hall_a | time_trial | very_low_grip | - | 1 | wall / obstacle contact |
| race_stack | rr_hall_a | time_trial | very_low_grip | - | 2 | wall / obstacle contact |

... and 229 more (all rows are in the .json next to this file)

## Gates

- FAIL stress: race_stack 59 % < 97 %
- FAIL race: race_stack contact in 10/45 runs
- FAIL race: race_stack passed the 65 % rival in only 6/9 runs
