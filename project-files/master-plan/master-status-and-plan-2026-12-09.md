# RoboRacer ICRA 2027: master status and plan

Written 9 Dec 2026. This is the one page to read first. It replaces the dates in the 30 Nov "how we win" doc and the bible's timeline. The technical approach in "how we win (camera + ultrasonic)" still stands.

## 1. What went live, and what it means

**Official race site is up:** https://icra2027-race.roboracer.ai (built 8 Dec 2026 by the organisers, source github.com/f1tenth/icra2027_race). The ICRA competitions page now links to it (page updated 9 Dec).

| Item | What the official sources say now | Confirmed or not |
|---|---|---|
| Event | 32nd RoboRacer Autonomous Racing Competition, ICRA 2027, Coex Seoul | Confirmed |
| Track | Only an off-road 3D (non-planar) track at ICRA 2027. No flat 2D track "for now" | Confirmed (roboracer.ai/3d FAQ, 7 Dec) |
| Car | "The same 1/10-scale chassis. Swap the 2D LiDAR for a 3D depth camera." Stereo depth camera + IMU (visual-inertial), plans over terrain | Confirmed as the organisers' reference car (roboracer.ai/3d). **RoboRacer-Max 1/5 is not mentioned** |
| Format | Qualify with a solo time trial (clean laps, no wall contact), then head-to-head races | Confirmed (event home page) |
| Race days | 25 May on-site registration + practice, 26 May practice, 27 May qualification time trials, 28 May head-to-head + awards | Site timeline. Auto-filled from default offsets, "subject to change" |
| Registration | Opens about 4 Feb 2027, closes about 18 Apr 2027. Final only after a **video of the car driving autonomously** and a **priced hardware list** | Same caveat. Requirement for video + hardware list is in the rules |
| Orientations | 23 Mar (rules), 20 Apr (track setup, training), 11:00-12:00 ET | Same caveat |
| Rules | General Rules **v3.2026-draft** posted. ICRA competition rules (track, format, venue) all "To be announced" | Confirmed posted, still draft |
| Simulators | Official 2D gym is now ROS 2 Jazzy + JAX, multi-agent up to 4-8 cars. 3D simulator, 3D software stack and full car specs: "More details soon" | Confirmed |

### Rule changes that matter to us (General Rules v3.2026-draft vs the ICRA 2025 rules our docs used)

| Rule | Old (ICRA 2025) | Now (v3.2026-draft) | Our car v1.1 | Status |
|---|---|---|---|---|
| Width | 238-341 mm | **296 mm ± 10% = 266-326 mm** | about 194 mm | **FAILS by about 72 mm** |
| Length | 454-654 mm | **568 mm ± 10% = 511-625 mm** | about 443 mm with foam | **FAILS by about 68 mm** |
| Height | not set | ≤ 400 mm at all times | about 300 mm | OK |
| Weight | not set | ≤ 5 kg fully equipped | not weighed | Weigh it |
| Motor | Velineon 3500 or lower | one motor, torque ≤ 0.237 N·m (+10%) | BFMC BLDC, spec unknown | Check datasheet |
| Battery | ≤ 4S for motor | same | BFMC pack | Check cells |
| Front bumper | ≥ 5 cm soft | same | 50 mm EVA (F1) | OK |
| Rear bumper | required | no longer listed | 32 mm EVA (F2) | OK |
| "Signature box" | 12 x 12 cm at every height 10-30 cm, LiDAR-visible | **same, still required** | **not fitted** | **Must add** |
| LiDAR | allowed | allowed (≤ 40 Hz, ≥ 0.125°) | none (team lead's call) | Allowed either way |
| Camera | allowed | "no limits" | ZED X Mini | OK |
| GPS / indoor positioning | banned | banned | none | OK |
| Cost | none | none yet; **about $5,000 cap "starting from 2027" (estimate)** | not priced | Price it now |
| All compute onboard | yes | yes | Jetson | OK |
| Crash recovery | n/a | a car that is hit and **autonomously stops at the side** gets a 1 m extra head start | not built | Add to software |
| Time trial score | lap time | **fastest lap + most consecutive clean laps, equal points** | n/a | Consistency is half the score |

## 2. Decisions for Sd (rule changes that hit earlier decisions)

1. **Car platform (open, Sd deciding).** We develop on the **BFMC car** now. All software, sensors and printed mounts work on it, so nothing waits on this decision. The catch: under the posted General Rules the BFMC car v1.1 (about 443 x 194 mm) is below the size bands (511-625 x 266-326 mm). Three ways to race, kept open:
   - **A. Exception from the organisers.** Ask now whether a smaller 1/10 off-road chassis is allowed in the 3D race. Cost: nothing. Risk: a late or "no" answer.
   - **B. Widen and lengthen the BFMC car with bodywork.** Printed side guards about 36 mm per side (to at least 266 mm wide) and longer front/rear foam (to at least 511 mm long). The rule measures the "fully equipped car", so this may pass, but inspectors could refuse it. Adds weight and a wider, wall-touching body.
   - **C. Move to a rule-size Traxxas 1/10 4x4.** Safest for inspection; about 4 weeks of rebuild and retuning.
   - **Latest safe date to switch to C: 1 March 2027 (order placed).** Working back from the registration close (about 18 Apr): the video and hardware list must show the car we will race, so the new car must drive clean autonomous laps by about 11 Apr; that needs about 4 weeks of rebuild and retuning after the chassis arrives (by about 14 Mar), plus up to 2 weeks of shipping. If the organisers have not said yes by 1 Mar, go to B or C. Waiting for Orientation 1 (23 Mar) is too late.
2. **No LiDAR: still valid.** LiDAR is allowed, not required, and the organisers themselves dropped it for a depth camera. Our camera-first plan matches the official direction. No change needed.
3. **Signature box.** Still required in the general rules. We need a 12 x 12 cm box from 10 to 30 cm above the ground, at the back. It can double as the rear sensor mount and roll hoop. Organisers may drop it for a camera race; ask.
4. **Cost cap.** If the ~$5,000 cap applies, the hardware list must show retail prices for every part, plus a manufacturing estimate for printed parts. We should fit well under it, but it needs to be written down now, because it is also a registration deliverable.

## 3. Where we stand (honest status)

| Area | Status | Evidence |
|---|---|---|
| Race car design | v1.1 (BFMC + 85 mm wheels + ZED + 4 ultrasonics + e-stop) designed, 0 clashes, built and saved in Fusion | race_car_v1 README. **Fails size rule; no signature box** |
| Car hardware | Unknown to us: has the ZED X Mini, capture card and Jetson been bought? Has the test rim been printed? | Ask the team |
| 3D sim (`roboracer-sim3d`) | Terrain sim, terrain-aware stack and learned driver work. Clean time trials 5/6 (stack) and 5/6 (ML). Stress runs 53/72 and 52/72 against a 95% gate. Four-car races 5/9 finished | summary3d.md (12 Nov). **Gate not met. No camera/ultrasonic sensor model yet** |
| 2D race stack | All gates pass in the 2D sim (stress 198/198, no-contact races 45/45). Passing 75-85% pace rivals still fails | roboracer-sim results (11 Nov). LiDAR-based, used now only as code base |
| Gazebo on laptop | Runs. Fixes only on the laptop, not in the cloud tarball. race_monitor reports a bogus first lap | Memory notes |
| Organiser 3D sim | Isaac Sim needs an RTX 4070+ PC. We don't have one | Open since 11 Nov |
| Rules contact | Organisers not yet emailed (as far as the notes show). Not on the RoboRacer Slack | Ask the team |
| Docs | Bible and first "how we win" are LiDAR-era. Camera plan is current. This page now leads | Updated today |

## 4. Gap list (ranked)

| # | Gap | Impact | Fix | Owner |
|---|---|---|---|---|
| 1 | Car fails size bands | Not allowed to race | Develop on BFMC; ask organisers now; decide A/B/C by 1 Mar 2027 (section 2.1) | Hardware lead + Sd |
| 2 | No signature box | Fails inspection | Design printed/cardboard 12x12x20 box on the rear hoop | Hardware lead |
| 3 | No priced hardware list | Registration not final; cost cap | Priced BOM sheet with retail prices + print cost estimates | Sd |
| 4 | No autonomous driving video yet | Registration not final by ~18 Apr | Record a clean autonomous run by 15 Mar | Planning lead |
| 5 | Not on RoboRacer Slack, organisers not asked | Miss rule changes and answers | Join Slack today; email contact@roboracer.ai with 5 questions (section 7) | Sd |
| 6 | No camera + ultrasonic sensor model in sim3d | Plan built on a sensor set never tested | Add depth cone, VIO drift/drops, sonar beams; re-run gates | Planning/sim lead |
| 7 | sim3d stress gate 53/72 vs 95% target | Crashes under delay/noise | Tune after #6, focus on delay and landing | Planning/sim lead |
| 8 | Four-car racing weak (5/9 finish) | Losses in head-to-head | Opponent prediction + blind-spot rule in sim3d | Planning/sim lead |
| 9 | Time trial rewards consecutive clean laps | Half the qualifying points | Two tuned modes: "safe streak" and "fast lap" | Planning lead |
| 10 | Crash-recovery behaviour missing | Lose 1 m bonus, risk warnings | Detect contact (IMU spike + odom), pull to the side, stop | Planning lead |
| 11 | No GPU PC for Isaac Sim | No test in the organisers' likely sim | Borrow a lab PC; or wait for the official 3D sim release | Sd |
| 12 | Laptop Gazebo fixes not in cloud; race_monitor lap bug | Two diverging code copies | Push laptop repo to GitHub, merge, fix lap counter | Planning lead |
| 13 | Motor torque, battery cells, weight not checked | Fails inspection | Read the motor datasheet; weigh the car | Hardware lead |
| 14 | No physical test track | Real testing hours | Plywood ramps 0.17/0.20/0.30 m, curbs, turf, cardboard walls | Hardware lead |
| 15 | Travel: LiPo shipping to Korea, visas | Car or team not arriving | Check airline LiPo rules and Korean visa rules by Feb | Sd |

## 5. Plan to May 2027

Roles (names to assign): **Sd** = team lead, integration, registration and admin. **Hardware lead** = chassis, electronics, STM32, test track. **Perception lead** = ZED, VIO, height map, opponent detection. **Planning/sim lead** = raceline, planner, safety, sim3d, ML. With 3 people, Sd also covers one technical role.

| Weeks | Dates | Goal | Exit test | Lead |
|---|---|---|---|---|
| 1 | 9-15 Dec | Order missing parts for the BFMC car; join Slack; email organisers (size exception); start priced BOM | Questions sent | Sd |
| 1-2 | 9-21 Dec | BFMC mule bring-up: ZED on Jetson, STM32 ultrasonics, wheel speed, logging, heartbeat watchdog | All sensors in one bag, GPU load measured | Hardware + Perception |
| 1-3 | 9 Dec-3 Jan | Sim3d: camera + ultrasonic sensor model, crash recovery, time-trial modes; merge laptop Gazebo fixes | Gates re-run with honest before/after | Planning/sim |
| 2-5 | 16 Dec-10 Jan | Finish the BFMC car v1.2: signature box, bumpers, e-stop; design option-B side guards and longer foam (print only if needed); test track | Car passes our rule-check list except size | Hardware |
| 3-6 | 22 Dec-17 Jan | Perception + localisation v0: virtual scan, height map, VIO + EKF, map and relocalise | Hand-push over every ramp: no false obstacles, drift < 10 cm/lap | Perception |
| 6-9 | 11 Jan-7 Feb | First autonomy on the BFMC car: gap follow, then raceline + pure pursuit; system ID | 20 clean autonomous laps with ramps | Planning |
| 9 | 4 Feb (about) | **Register the day it opens** | Confirmation received | Sd |
| 12 | 1 Mar | **Platform deadline: organiser answer in, or choose B or C and order.** With C, the registration video moves to the new car, by about 11 Apr | Decision recorded | Sd |
| 9-14 | 8 Feb-15 Mar | Speed and terrain: jumps, relocalise after drops, raise grip step by step; passing tests with a second car | 100 laps no lost localisation; 30 passes no contact | All |
| 14 | by 15 Mar | **Record the registration video and finish the priced hardware list** | Submitted early, not on deadline day | Sd |
| 15 | 23 Mar | Orientation 1 (rules). Re-plan within a week of the competition rules | Plan updated | Sd |
| 15-19 | 22 Mar-25 Apr | Race prep: many-car tests, light changes, full event-day rehearsal (map, plan, qualify, race), 20-minute heat runs | Two rehearsals with no fixes needed | All |
| 18 | about 18 Apr | Registration closes (must already be done) | | Sd |
| 19 | 20 Apr | Orientation 2 (track setup) | Track details folded into plan | Sd |
| 20-22 | 26 Apr-16 May | Freeze: bug fixes only, spares, packing, LiPo bags, paperwork | Car + spares packed, code tagged | All |
| 24 | 25-28 May | Race: on-site 25th, practice 26th, qualify 27th, head-to-head 28th | | All |

## 6. How we win (short version)

1. **Be legal on day one.** Inspection failures end the event before it starts. Size, signature box, bumper, kill switch, hardware list.
2. **Never lose localisation on ramps.** ZED VIO + saved map + wheel/IMU EKF, with a gap-follow fallback.
3. **Never brake for a slope.** Height map + IMU gravity separates tilt from obstacles.
4. **Score both time-trial tables.** A long clean streak earns as many points as the fastest lap.
5. **Race clean in head-to-head.** Blind-spot rule, rival memory, hold the line when attacked, and stop at the side after contact to earn the 1 m bonus.
6. **Hours on the real car.** One person owns testing. Every run logged.

## 7. Questions to send the organisers (contact@roboracer.ai, and ask on Slack)

1. Do the General Rules v3.2026-draft size bands (568 ± 10% x 296 ± 10% mm) apply to the 3D race, or will a different 1/10 off-road chassis be allowed?
2. Is the 12 x 12 cm "LiDAR signature" box still required when the reference car has no LiDAR?
3. Is the ~$5,000 production cost cap in force for ICRA 2027?
4. Indoor or outdoor track? Which features (slopes, banks, surface changes, jumps)? Maximum slope?
5. When will the 3D simulator and the reference software stack be released, and what GPU will it need?

## 8. Sources

- Event site: https://icra2027-race.roboracer.ai (Timeline, Registration, Rules, Competition Rules, Multi-Car Simulation pages), checked 9 Dec 2026
- Event repo: github.com/f1tenth/icra2027_race (event.json, pages/), first commit 8 Dec 2026
- RoboRacer "going 3D" page and FAQ: roboracer.ai/3d, data in github.com/f1tenth/roboracer-site public/data/going3d.json (updated 7 Dec 2026)
- ICRA 2027 competitions page: https://2027.ieee-icra.org/program/competitions/ (modified 9 Dec 2026)
- Old rules for comparison: github.com/f1tenth/roboracer_rules (ICRA 2025)
- Full general rules text as posted: roboracer-general-rules-3.2026-draft_as-posted-2026-12-08.txt in this folder


## 9. Option C chassis: cheaper Chinese 1/10 trucks checked against the size rule (added 9 Dec 2026)

Result: only one Chinese truck is a true Slash-size copy, the Remo Hobby 1025 9EMU brushless short course truck. It is our pick if we go with option C on a budget. No Indian shop stocks it, so it has to be imported (allow 2 to 4 weeks), and its width must be measured on arrival because sellers list both 296 mm (track) and 345 mm (with body). Rule band: width 266 to 326 mm, length 511 to 625 mm, height up to 400 mm, weight up to 5 kg.

The other candidates miss the size band. HSP's 1/10 short course trucks are 470 x 265 mm (41 mm too short). Hosim's 1/10 brushless trucks are monster trucks about 400 mm long. ZD Racing's DBX-10 desert truck is listed at 470 to 520 mm depending on the seller. ZD Racing's Thunder SC-10 is 540 x 300 mm and passes on paper, but it is an old model that is hard to buy in India and has little parts support.

Every option needs the same work: replace the stock ESC with a VESC (all use sensorless 3650-size brushless motors in the same class as the Velineon 3500 the rule is based on), add the 5 cm soft front bumper, and fit the signature box. Import duty on RC cars into India is high (toys under HS 9503 carry about 70% basic duty plus 18% IGST, to be confirmed with the seller), so the landed price is roughly double the overseas price. Prices below were checked online on 9 Dec 2026.

| Truck | Size L x W x H (mm) | Weight | Motor and stock ESC | Passes size band? | India price and where | Spare parts in India |
|---|---|---|---|---|---|---|
| Traxxas Slash 4x4 VXL (reference) | 568 x 296 x 193 | 2.64 kg | Velineon 3500 kV, VXL-3s ESC | Yes (the band is built around it) | Rs 58,000 at Cinerigs (out of stock today); Slash Ultimate Rs 99,375 at Havoc Hobby (sold out) | Good: Traxxas parts sold by Indian hobby shops |
| Remo Hobby 1025 9EMU brushless | 530 to 568 x 296 to 345 x 193 | 2.3 kg listed | 3650 3300 kV, 45 A ESC, 2S/3S | Yes on length; measure width | No Indian stock found. About US$217 abroad (wl-toys.com); roughly Rs 40,000 landed with duty (estimate) | Import only (remorc.com, wl-toys.com list arms, motor, ESC) |
| ZD Racing Thunder SC-10 | 540 x 300 x 190 | Not listed | 3650 3000 kV, 45 A ESC, 2S/3S | Yes on paper | Old Amazon.in listing, price not shown; US$130 to 260 abroad | Poor |
| ZD Racing DBX-10 brushless (desert truck) | 470 to 520 x 300 x 170 | 2.2 to 2.8 kg | 3660 2300 kV, 80 A ESC, 3S | No or borderline (minimum length 511) | Rs 34,990 at Daddy Drones, Mumbai | Fair: ZD parts sold abroad |
| HSP 94170 Pro short course | 470 x 265 x 195 | Not listed | 3300 kV, 60 A ESC, 2S/3S | No: too short, width at the limit | No Indian listing found; about US$275 abroad | Poor |
| Hosim 1/10 brushless (X07 type) | About 400 x 300 x 150 | 2.7 kg | 2847 3100 kV, 45 A ESC | No: about 110 mm too short | Amazon.in listing (B0D96CSYZ4) | Poor |

Sources: traxxas.com Slash 4x4 VXL specs; remohobbyrc.com 1021 specs; ihobby.com.au and rc-today.ru (Remo 1025); wl-toys.com (Remo price, parts); flycamdrones.com (ZD SC-10); rchobbiesoutlet.com (HSP 94170 Pro); bometoys.com and daddydrones.in (ZD DBX-10); desertcart (Hosim X07); cinerigs.in and havochobby.in (Traxxas India).
