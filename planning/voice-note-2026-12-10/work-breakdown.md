# RoboRacer ICRA 2027: work breakdown (board copy)

Made 10 Dec 2026 from the voice note, the master plan (master-plan/master-status-and-plan-2026-12-09.md) and the official site dates. Owners are suggestions to confirm at Saturday's task allotment. SD = Sd/Dhairya, BF = BFMC-experienced member, MF = manufacturing member, AI = LLM/prompt member.

| # | Phase / task | Owner | Needs | Done when | Due |
|---|---|---|---|---|---|
| **P0** | **Knowledge base** | | | | **Sat 12 Dec** |
| 0.1 | Save every page of the official site (roboracer.ai, icra2027-race site, rules) as PDFs | SD | - | PDF folder in repo | 11 Dec |
| 0.2 | List and clone the 57 GitHub repos + past track maps | SD, AI | - | Repo list with one-line purpose each | 11 Dec |
| 0.3 | Datasheets: QuicRun Fusion SE 1800 KV, Jetson Nano, RealSense D435, Nucleo-F401RE | SD, BF | - | PDFs in repo | 11 Dec |
| 0.4 | BFMC stack + STM32 firmware into the knowledge base | BF | - | Code in repo | 11 Dec |
| 0.5 | Own GitHub repo; Claude analysis "how we win 2027" | SD, AI | 0.1-0.4 | Summary doc + question list | 12 Dec AM |
| M0 | **Task allotment + plan locked** | ALL | P0 | Owners per row | **12 Dec** |
| **P1** | **Decisions** | | | | **15 Jan** |
| 1.1 | Chassis: own vs bought. Size band 511-625 L x 266-326 W, ≤400 H, ≤5 kg | MF, SD | M0 | Decision + CAD | 15 Jan |
| 1.2 | Sensor stack: LiDAR or not, front/rear camera, wheel encoder, ultrasonics | BF, SD | M0 | Sensor list + reasons | 31 Dec |
| 1.3 | Compute: Jetson Nano vs Orin (Nano has no ROS 2 Jazzy). Motor torque ≤0.237 N·m check | BF | M0 | Board chosen | 31 Dec |
| 1.4 | Priced BOM v0 (about $5,000 cap) | MF | 1.1-1.3 | Sheet | 15 Jan |
| **P2** | **Simulation + software** | | | | **Apr** |
| 2.1 | ROS 2 sim: one high-fidelity 3D off-road track first, sensor models | SD | M0 | Car laps in sim | 31 Jan |
| 2.2 | SIL: planner + controller in sim | SD, BF | 2.1 | 10 clean laps in sim | 28 Feb |
| 2.3 | Perception: dataset, car vs barricade detection, segmentation (U-Net) | AI, SD | 1.2 | Model runs on board | 31 Mar |
| 2.4 | Racing: rear-car speed, defend line, overtake, crash stop at side | SD | 2.2, 2.3 | Head-to-head in sim | 15 Apr |
| **P3** | **Test car (Bosch/BFMC)** | | | | **Feb** |
| 3.1 | Manual driving | BF | car | Drives on lab track | 7 Feb |
| 3.2 | SIL to HIL | BF, SD | 2.2, 3.1 | Same code on car | 21 Feb |
| 3.3 | Controller-in-loop (STM32 + ROS 2) | BF | 1.3, 3.2 | Closed-loop laps | 28 Feb |
| **P4** | **Lab track** | | | | **Feb** |
| 4.1 | Build track: surfaces, friction, bumps (3D off-road) | MF, ALL | - | Track usable | 31 Jan |
| 4.2 | Tyres + grip tests | MF | 4.1 | Tyre choice | 28 Feb |
| M1 | **Race chassis locked + ordered** | ALL | 1.1, 1.4, 3.3 | Order placed | **1 Mar** |
| **P5** | **Race car build + port** | | | | **Apr** |
| 5.1 | Build race car, signature box 12 x 12 cm, ≥5 cm soft front bumper | MF | M1 | Passes rule check | 31 Mar |
| 5.2 | Port stack through a hardware layer (no rewrite) | BF, SD | 3.3, 5.1 | Autonomous laps | 10 Apr |
| 5.3 | Autonomous video + priced hardware list | ALL | 5.2 | Files ready | 15 Mar (on test car), refresh by 15 Apr |
| M2 | **Registration** (opens ~4 Feb, closes ~18 Apr) | SD | 5.3 | Registered | **~18 Apr** |
| **P6** | **Race prep** | | | | **May** |
| 6.1 | Clean-lap consistency runs (half the time-trial score) | ALL | 5.2 | 20 clean laps | 15 May |
| 6.2 | Spares, shipping to Seoul, race checklist | MF | 5.1 | Packed | 15 May |
| M3 | **ICRA 2027, Coex Seoul** | ALL | | | **25-28 May** |

Site dates come from the event site's defaults and are "subject to change": check icra2027-race.roboracer.ai each month.
