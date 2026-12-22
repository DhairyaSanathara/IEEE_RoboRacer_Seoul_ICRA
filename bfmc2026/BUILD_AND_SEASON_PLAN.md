# BFMC 2026 car: build and season plan

**Car:** Reely Deathwatcher EVO BL 4WD, from the team's final CAD ([Samarth030312/reelydeathwatchercad](https://github.com/Samarth030312/reelydeathwatchercad), "b23").
**Competition:** Bosch Future Mobility Challenge, 2026-27 season. The final is in Cluj-Napoca in mid-May 2027.
**Written:** 22 Dec 2026. Everything older in this project (RoboRacer, Slash, the Odysiix chassis) is set aside. This plan starts from the b23 CAD only.

---

## 1. What we are assuming

You asked me to assume what the team will do. These are the assumptions. Change any of them and tell me, and I will redo the parts that depend on it.

| # | Assumption | Why |
|---|---|---|
| A1 | The b23 car is the car we race. Its CAD is final. We do not change the chassis, suspension or drivetrain. | Your instruction. The b23 dynamics show the car has plenty of margin for BFMC speeds. |
| A2 | We fit the **standard BFMC kit electronics**: Raspberry Pi 5 8 GB with Active Cooler, Nucleo-F401RE, Raspberry Pi Camera Module 3 Wide, BFMC power board, BFMC IMU, Quicrun Fusion SE 1200KV motor with built-in ESC, RS-610WP-class servo, and a 2S LiPo of 4500 to 6200 mAh. | This is the official kit list ([hardware page](https://bosch-future-mobility-challenge-documentation.readthedocs-hosted.com/data/hardwaresetupofcar.html)). The b23 dynamics already assume the Fusion SE motor. |
| A3 | We use the **official software** as the base: ECC-BFMC `Brain` on the Pi, `Embedded_Platform` on the Nucleo, and the `Simulator` (Gazebo). We build our own autonomy on top of `Brain`. | The organisers' stack already talks to their servers (traffic lights, localisation, V2X). Rewriting it wastes weeks. |
| A4 | The car runs **without the Lexan body** during development. For the races we either cut the body to clear the deck and mast, or we run body-off if the organisers allow it. | The stock body (135 mm tall) cannot cover a deck at 91 mm plus boards. See open question Q2. |
| A5 | Mount parts are **3D printed in PETG**, and the deck is **laser cut** from 3 mm sheet (acrylic, G10 or 5052 aluminium). A printed deck also works. | Quick and cheap. Custom prints do not count against the €1000 budget. |
| A6 | We spend part of the **€1000 modification budget** on the upgrades in section 5. Each needs organiser approval on the forum first. | Rule: changes must be requested on the forum, with supplier links, and approved. |

## 2. Rules that shape the car

From the official [regulations](https://regulation.boschfuturemobility.com/data/additional.html):

- **Modifications** must be requested on the competition forum with supplier links, and approved by the organisers.
- **Budget:** €1000 including VAT, for bought modifications such as sensors, computers or a modem. 3D prints and custom PCBs are not counted.
- **Size:** nothing may stick out past the car body's width or length. Nothing may be higher than **300 mm** above the ground.
- **Reports:** each report is a PDF of at most 2 pages. It is uploaded to the website and kept in our GitHub repo. The repo must also hold the code, the project plan and the architecture.

**How our car meets the size rule:** the widest part is the deck at 140 mm. The stock body is 195 mm wide. The deck runs from 24 mm ahead of the front axle to 12 mm behind the rear axle, which is inside the car's 420 mm length. The camera is the highest point, at about **235 mm**.

## 3. The car with the BFMC kit fitted

![Iso view](mount-kit/renders/01_iso_front_left.png)

### Layout

| Level | What sits there | Where (car frame: X right, Y up, Z back from the front axle) |
|---|---|---|
| Chassis plate | 2S LiPo hard case (138 × 47 × 25) on the **left**, over the battery slots, held by the stock strap and a printed strap bridge | X -59 to -12.5, Z 78 to 216 |
| Chassis plate (stock) | Fusion SE motor on the **right** at the rear, steering servo on the **right** at the front | unchanged |
| Aluminium spine (upper deck, Y 41) | **IMU**, on a rigid printed pad at the car's centre of mass (Z 148), held by the existing side-ear screw | X -17 to 3, Z 138 to 158 |
| Main deck (underside Y 88, 3 mm) | Front: **power board**. Middle: **Raspberry Pi 5**. Rear: **Nucleo**, in an edge-located tray | power board Z 40-100, Pi Z 110-166, Nucleo Z 191-261 |
| Camera mast (front of the deck) | **Camera Module 3 Wide** on a pitch head, adjustable from 5° to 35° down, 20° by default | lens about 221 mm above the ground |

The order is chosen around the kit cables. The Pi's USB-C power lead must be under 10 cm, so the power board sits directly in front of the Pi. The Pi to Nucleo USB lead is 15 cm, so the Nucleo sits directly behind the Pi. The 30 cm camera ribbon runs down the hollow mast to the Pi's camera connector, a path of about 25 cm.

### How the deck is held: 6 points, no new holes in the car

| Support | Uses which existing feature |
|---|---|
| 2 front standoffs (M3, 47 mm) | They replace the 2 upper-deck screws on top of the steering bellcrank posts, at X ±28, Z 43.7. |
| 2 rear standoffs (M3, 47 mm) | They replace the 2 upper-deck screws into the motor mount, at X ±7.7, Z 213. |
| Front tower bracket (printed) | It uses the 2 screws that hold the front shock tower (replace them with M3 × 20). |
| Rear tower tabs, left and right (printed) | They bolt through the rear tower's body-post holes at X ±51. |

### Checks done

- **Clash check:** I checked every kit part against the full b23 CAD (300,000 surface points) and against keep-out envelopes for the motor and servo, which the b23 CAD does not model. The result is **0 clashes**. The only overlaps are the 4 standoffs, which take the place of existing screws. They are listed as intended in `mount-kit/clash_check.json`.
- **Suspension and steering:** the deck is 12 mm above the highest point a tyre can reach (top of the tyre at full bump is Y 76). Wheel travel and steering lock cannot touch the deck.
- **Camera view:** at 20° pitch, the bottom of the image meets the road **164 mm ahead of the lens**. The top of the image is above the horizon, so signs and traffic lights stay in view. At 30° pitch the near edge is 110 mm ahead.

### Mass and balance

| | b23 as measured | With the BFMC kit |
|---|---|---|
| Mass | 1275 g, no battery | **1966 g**, with battery |
| Height of the centre of mass | 32.8 mm | **45.2 mm** |
| Front / rear | 46.1 / 53.9 % | 46.3 / 53.7 % |
| Left / right | 52.7 / 47.3 % | **54.9 / 45.1 %** (the battery is on the left) |
| Roll-over threshold | 2.54 g | **1.85 g** (1.67 g toward the heavy side) |

The car still slides long before it rolls: tyre grip is about 0.8 g, which is assumed and not yet measured. At BFMC speeds, which are under 1 m/s on the city track, this margin is large. The 55/45 left bias comes from the battery. Moving the Pi and power board 15 mm to the right only recovers about half a percent, so it is not worth changing the layout for. It does not need fixing before the qualifiers.

## 4. Build steps

1. **Measure the BFMC power board** and the IMU board. Their outlines are assumed: a 90 × 60 × 20 mm envelope for the power board. The deck has a 10 mm grid of M3 holes under the power board, so any hole pattern fits.
2. **Print** RR-BF-02 to 08 in PETG (4 walls, 40 % gyroid; the IMU pad at 100 %). **Laser cut** RR-BF-01 from the DXF, or print it.
3. **Check the CAD against the real car.** This is the one step with real risk: the b23 CAD gives some hole positions from photos (±1 mm). Before you cut the deck, offer it up on the real car at the 4 standoff points, using a printed or paper test template.
4. Fit the 4 standoffs in place of the upper-deck screws (M3 male-female 25 + 20 mm, plus a washer to reach 47 mm). Fit the brackets.
5. Fit the battery and strap, the IMU on its pad, then the deck. Then fit the power board, Pi, Nucleo tray and mast.
6. **Wiring:** battery to power board (lead through the left edge slot). Power board to Pi over USB-C. Pi to Nucleo over USB. Nucleo to servo and motor signal through the rear slots. IMU lead up through the centre-left slot.
7. Run the official start-up code: remote driving, then the steering and speed calibration on the Nucleo.

The parts list, screws and print settings are in `mount-kit/KIT_README.md`.

## 5. What to spend the €1000 on

Each item needs forum approval before it goes on the car. Prices are approximate.

| Priority | Item | Why | About |
|---|---|---|---|
| 1 | **Wheel speed sensor**: AS5600 magnetic encoder on the centre shaft, or a hall sensor on the 62T spur | The kit has no speed feedback. Odometry is needed for parking, speed control at highway signs, and dead reckoning between localisation updates. | €10 |
| 2 | **AI accelerator for the Pi 5**: Raspberry Pi AI HAT+ (Hailo-8L, 13 TOPS) | It runs sign, traffic light, pedestrian and car detection at full camera rate, which frees the Pi's CPU for lanes and planning. | €80 |
| 3 | **Short-range distance sensors**: 3 × VL53L1X time-of-flight (front, right side, rear) | Parallel and perpendicular parking, and a safety stop. Cheaper and more reliable at 5 to 100 cm than the camera alone. | €30 |
| 4 | **Spares**: 2 extra 2S packs, 1 servo, 1 camera, a set of tyres, Pi and Nucleo spares | A single dead part at the final ends the run. | €250 |
| 5 | Optional: a depth camera (the team already has RealSense D435i units) | Only if obstacle and pedestrian detection from the mono camera is not good enough by the 2nd report. It costs CPU and USB bandwidth on the Pi. | €0, already owned |

The total is about €370, leaving about €600 in reserve for problems found at the qualifiers.

## 6. Software plan

Base: the official `Brain` (Python, one process per module) and `Embedded_Platform` (Nucleo firmware), tested first in the Gazebo `Simulator`.

| Module | Approach |
|---|---|
| Lane keeping | Bird's-eye warp and sliding-window lane fit as the robust baseline, with a pure-pursuit controller. Then a small CNN trained on our own and simulator images. |
| Signs, traffic lights, pedestrians, cars | A YOLO-nano class detector trained on the BFMC sign set and our own photos. It runs on the AI HAT+, or on the CPU at a lower rate. |
| Intersections and path | The organisers' track graph with a route planner. The localisation feed and our own odometry fuse into one estimate (an EKF with the IMU and the wheel speed sensor). |
| Behaviour | A state machine: lane follow, stop sign, priority, crosswalk, parking, highway entry and exit, roundabout, overtaking. Each state is tested in the simulator first. |
| Speed control | A PID loop on the Nucleo, using the wheel speed sensor. |

## 7. Season timeline

Dates are from the official [project development page](https://regulation.boschfuturemobility.com/data/projectdevelopment.html). Each deadline closes at 23:59 Romanian time, which is 03:29 the next morning in India (02:29 after Romania moves its clocks forward on 28 March).

| Date | Milestone | What we must have |
|---|---|---|
| 15 Dec 2026 | Team photo | Passed |
| 21 Dec 2026 | **Report 1** | Car driven with the start-up code. **Passed yesterday: please confirm whether it was submitted.** |
| by 10 Jan 2027 | Our target | Mount kit printed and fitted, car wired, remote driving and calibration done, simulator running |
| by 25 Jan 2027 | Our target | Lane keeping in the simulator and on a taped test track. Wheel speed sensor working. |
| **1 Feb 2027** | **Report 2** | Camera to steering control working (lane keeping) |
| by 22 Feb 2027 | Our target | Stop sign, crosswalk, priority, parking, highway speed signs, intersection crossing |
| **8 Mar 2027** | **Qualifiers** | A video of at most 5 minutes, filmed in one run: intersection crossing, lane keeping, action after a stop sign, crosswalk, priority and parking signs, and speed control at highway entry and exit. The top 20 teams pass. |
| 11 Apr 2027 | Visa documents | Request them by this date |
| **12 Apr 2027** | **Report 3** | Autonomy almost complete: complex intersection paths, localisation, V2X |
| 16 Apr 2027 | Promotional video, travel plan | If we are asked |
| mid-May 2027 | **Final, Cluj-Napoca** (7 days) | Race-ready car, spares, and a printed spare-parts kit |

## 8. Open questions

| # | Question | Who |
|---|---|---|
| Q1 | The official 2026 hardware page lists a **Reely TC-04** chassis. Is our Deathwatcher EVO the kit chassis this season, or our own choice? If it is our own choice, it needs organiser approval as a modification. | Team, on the forum |
| Q2 | Do we have to race with the Lexan body on? Where is the sponsor display area? | Organisers |
| Q3 | What are the real outline and hole positions of the BFMC power board and IMU? | Team: measure them |
| Q4 | Was Report 1 submitted on 21 Dec? | Team |
| Q5 | The b23 values still to measure: differential ratio, tyre friction, centre of mass height, hinge heights. They change the dynamics numbers. The b23 repo explains how to measure them. | Team |

## Sources

- [BFMC regulations, Additional aspects](https://regulation.boschfuturemobility.com/data/additional.html) (modifications, budget, size)
- [BFMC regulations, Project development](https://regulation.boschfuturemobility.com/data/projectdevelopment.html) (timeline, reports, qualifiers)
- [BFMC regulations, What's provided](https://regulation.boschfuturemobility.com/data/whatsprovided.html) (kit)
- [BFMC documentation, car hardware](https://bosch-future-mobility-challenge-documentation.readthedocs-hosted.com/data/hardwaresetupofcar.html) (kit parts list)
- [ECC-BFMC on GitHub](https://github.com/ECC-BFMC) (Brain, Embedded_Platform, Simulator)
- [b23 CAD and dynamics](https://github.com/Samarth030312/reelydeathwatchercad)
