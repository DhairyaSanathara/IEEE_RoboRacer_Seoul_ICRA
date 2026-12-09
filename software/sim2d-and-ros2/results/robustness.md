# Robustness report (2D sim)

## Stress tests: share of runs that finish every lap with no contact

Each cell = runs on rr_oval, rr_hall_a, rr_technical x (alone, 4 boxes on the racing line) x seeds. Lap = mean lap time alone, relative to the same driver in the clean sim.

| stress | ml finish | ml lap | race_stack finish | race_stack lap |
|---|---|---|---|---|
| nominal | 18/18 | +0 % | 18/18 | +0 % |
| lidar_noise | 18/18 | +1 % | 18/18 | +0 % |
| lidar_dropout | 18/18 | +1 % | 18/18 | -0 % |
| scan_loss | 17/18 | +0 % | 18/18 | -0 % |
| latency | 17/18 | +18 % | 18/18 | +0 % |
| low_grip | 18/18 | +11 % | 18/18 | +11 % |
| very_low_grip | 18/18 | +26 % | 18/18 | +23 % |
| loc_error | 18/18 | -0 % | 18/18 | +0 % |
| odom_error | 18/18 | +37 % | 18/18 | +27 % |
| bad_start | 18/18 | +0 % | 18/18 | +0 % |
| combined | 17/18 | +6 % | 18/18 | +8 % |

**ml: 195/198 stress runs clean (98 %)**, steering jitter 0.48 rad/s rms

**race_stack: 198/198 stress runs clean (100 %)**, steering jitter 0.50 rad/s rms

## Tracks nobody tuned or trained on (rr_technical + 6 random layouts)

| driver | finish clean | mean lap vs race_stack | steering jitter rad/s |
|---|---|---|---|
| ml | 28/28 | +11 % | 0.32 |
| race_stack | 28/28 | +0 % | 0.32 |

## Head-to-head: rival starts ahead, we must pass without touching

| driver | race | runs | no contact | passed all rivals | car contact | wall contact |
|---|---|---|---|---|---|---|
| ml | 1v1 vs 65 % | 9 | 7/9 | 3/9 | 2 | 0 |
| ml | 1v1 vs 75 % | 9 | 6/9 | 0/9 | 3 | 0 |
| ml | 1v1 vs 85 % | 9 | 9/9 | 0/9 | 0 | 0 |
| ml | 1v2 vs 65 % + 60 % | 9 | 6/9 | 2/9 | 3 | 0 |
| ml | 1v1 vs 65 %, combined stress | 9 | 8/9 | 2/9 | 1 | 0 |
| race_stack | 1v1 vs 65 % | 9 | 9/9 | 9/9 | 0 | 0 |
| race_stack | 1v1 vs 75 % | 9 | 9/9 | 1/9 | 0 | 0 |
| race_stack | 1v1 vs 85 % | 9 | 9/9 | 0/9 | 0 | 0 |
| race_stack | 1v2 vs 65 % + 60 % | 9 | 9/9 | 9/9 | 0 | 0 |
| race_stack | 1v1 vs 65 %, combined stress | 9 | 9/9 | 9/9 | 0 | 0 |

## Runs that did not finish clean

| driver | track | scenario | stress | rival | seed | what |
|---|---|---|---|---|---|---|
| ml | rr_hall_a | obstacles | scan_loss | - | 2 | wall / obstacle contact |
| ml | rr_hall_a | obstacles | latency | - | 2 | wall / obstacle contact |
| ml | rr_hall_a | obstacles | combined | - | 2 | wall / obstacle contact |
| ml | rr_oval | race | nominal | 0.75 | 0 | car contact |
| ml | rr_oval | race | nominal | 0.75 | 1 | car contact |
| ml | rr_oval | race | nominal | 0.75 | 2 | car contact |
| ml | rr_technical | race | nominal | 0.65 | 0 | car contact |
| ml | rr_technical | race | nominal | 0.65 | 2 | car contact |
| ml | rr_technical | race2 | nominal | 0.65 | 0 | car contact |
| ml | rr_technical | race2 | nominal | 0.65 | 1 | car contact |
| ml | rr_technical | race2 | nominal | 0.65 | 2 | car contact |
| ml | rr_oval | race | combined | 0.65 | 1 | car contact |

## Gates

- all gates pass
