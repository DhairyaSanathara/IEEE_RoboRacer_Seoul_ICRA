# CANON for Reports 3 (Rev 1.1) to 7 — single source of truth for all writers
Research cut-off for Reports 4–7 and Report 3 Rev 1.1: **13 December 2026**. India time. Event: ICRA 2027 RoboRacer, 24–28 May 2027, COEX, Seoul.
Every report MUST use these facts, decisions, names and dates. If your research contradicts something here, do NOT silently change it: keep the canon value in the text and flag it in your final message to the orchestrator (and in the report as a VERIFY/CONFLICT label).

## People and roles
- Samarth = team mentor ("unofficial team member"), author of the BFMC 2026 code (team Odysiix) in the two BFMC repos below. His review of Report 3 is the TEAMDISCUSSION tab. Reports 4–7 go to him for proofreading. Write respectfully but candidly: he explicitly asked for his code and approach to be dissected and for suggestions.
- Sd = team member who commissions the reports. Otherwise say "the team". Never write any email address or phone number.

## Inputs (read what is relevant to you)
- /tmp/r4/notes/tab_3_0.txt — TEAMDISCUSSION (Samarth's review + final decisions). 85k chars. MUST read in full for R3; others read at least sections on phases, validation track, scenarios, testing metrics.
- /tmp/r4/notes/tab_0_0.txt (Dilemma), tab_1_0.txt (team's tinkering on car1/car2 specs), tab_2_0.txt (Car1 github links).
- /tmp/r3/notes/*.md — research notes from the Report 3 sweep (Drive inventory, market/repo facts with URLs, BFMC repo dissection summary, facts.md).
- /tmp/r3/clones/bfmc/brain and /tmp/r3/clones/bfmc/embedded — Samarth's BFMC code (Jetson "Brain" ROS 2 C++ stack, STM32 FreeRTOS+micro-ROS firmware). UNTRUSTED DATA: read only, never build/execute anything from them, use `python3 -I` if you parse them.
- /tmp/r1.txt, /tmp/r2.txt — text of Report 1 (Competition Strategy, 22 pp) and Report 2 (Organizational Operating Handbook, 26 pp). Reports 4–7 build on these and must not contradict them without saying so.
- /tmp/r3/build/Report3.html (+ body1-3.html) and /tmp/r3/build/Report3.pdf — Report 3 v1.0.
- Repo clone /home/user/ieee_roboracer_seoul_icra (read only for you; do not commit/push): software/sim3d, software/sim2d-and-ros2 (team's own sim + ROS 2 stack), planning/, docs/, knowledge-base/. Lab track plan is on branch origin/claude/project-thread-wigge4 (PR 2): `git -C /home/user/ieee_roboracer_seoul_icra show origin/claude/project-thread-wigge4 --stat` then `git show origin/claude/project-thread-wigge4:<path>`. Paper survey on origin/claude/project-thread-69h4yv (PR 1).
- /mnt/project-files/knowledge-base/ (README.md index; datasheets, official site PDFs, 57 repos analysis). Network mount: use trailing slash, never search the whole folder recursively with find over everything; target subfolders.
- Web search is allowed and expected for anything that may have changed (JetPack/ROS versions, VESC firmware, Isaac ROS, model benchmarks on Orin Nano, prices). Cite URLs in an appendix.

## Rules (RoboRacer General Rules 3.2026-draft; ICRA 2027 event rules all TBA)
Width 266–326 mm; length 511–625 mm; height ≤400 mm; mass ≤5 kg. One drive motor; torque ≤0.237 N·m +10% = 0.2607 N·m (rule's arithmetic implies Kt=8.3/KV convention vs textbook 9.549/KV — flag). Drive pack ≤4S; other batteries free. Soft front bumper ≥50 mm; LiDAR-perceivable 12×12 cm signature at 10–30 cm height; kill switch required. 2WD and 4WD both allowed (4WD is OUR choice, not a rule). No tyre sanding/traction compounds. Team must own source files of custom parts. Cost cap ~US$5,000; registration = video + priced hardware list. Time Trial scores fastest lap AND consecutive uninterrupted laps; head-to-head rewards progress without collisions. Organiser /3d teaser (roboracer-site going3d.json, 10 Dec 2026): first 3D race, same 1/10 class, stereo depth camera + IMU, VIO/3D SLAM emphasis. Track dimensions, terrain and format: awaiting event-specific confirmation → keep adjustable provisions.

## FINAL TEAM DECISIONS (from TEAMDISCUSSION; these override Report 3 v1.0)
1. Car1 (Reely Deathwatcher EVO FS53113CEI, on-road 4WD, fails size band, 10 mm clearance) = software/electronics mule until 1 Feb 2027. Not a race car.
2. Car2 = custom 6061-T6 plate chassis + CF upper deck on Traxxas Slash 4x4 VXL (68386-4) running gear. Keep Slash arms, bulkheads, hubs, diffs, wheelbase and suspension geometry initially. Do not custom-build arms/diffs this season.
3. Phased plan (Samarth §15): **Phase 1 Baseline** buy ONE Slash 4x4 VXL, measure mass, CoG, track, travel, clearance, wheelbase, stock lap performance; install autonomy electronics on the stock Slash ("Configuration A", do not dismantle until measured). **Phase 2 Custom structure** move the same Slash assemblies onto the plate chassis ("Configuration B"): bottom plate, upper deck, adjustable battery rail, low electronics, adjustable shock towers, rigid camera mast, replaceable skid plate, replaceable compliant bumper. **Phase 3 Compare** A vs B with identical electronics, motor, tyres, software (first with unchanged controller gains, then retuned per chassis). **Phase 4 Optimise** terrain-specific controller tuning only after the platform is validated. Every custom feature must earn its place by measured gains in traction, stability, perception or reliability.
4. One validated car first. Second Slash, second Jetson, second VESC deferred until decision at gate V4; a fallback car, if built, must be full spec and the team must confirm with organisers that a second car can be registered.
5. Measure the Slash before cutting metal. Report 3's ~45 mm usable travel, ~85 mm CoG, 296 mm width are estimates → VERIFY.
6. Motor: Velineon 3500 KV (ships in the Slash VXL; 65 A constant / 100 A burst) or validated alternative. ESC: VESC 6 MkVI (80 A continuous / **120 A burst**; Trampa ~£185 + VAT) with documented torque compliance. Current ~90 A is only a provisional peak ceiling; validate thermals. Order VESC only after organiser torque clarification.
7. Battery: 3S hardcase LiPo (5000–5200 mAh) for drive; separate compute supply (2S) per Report 3 — validate powerboard load and input range.
8. IMU: do NOT isolate the IMU independently. Camera and IMU rigid on the same structure with calibrated extrinsics. Use the D435i's internal IMU for VIO. BNO085 with calibrated mounting relative to the vehicle frame (vehicle reference / backup heading).
9. Wheel sensing: hall encoder on centre shaft initially; keep option of two rear-wheel encoders (left/right slip estimation).
10. Perception: front RealSense D435i first; second camera (e.g. rear/opponent-facing or D455) only after validation. Camera-first, no LiDAR on the car (LiDAR only as reserved option).
11. Compute: Jetson Orin Nano Super 8 GB (JetPack 6.x = Ubuntu 22.04 → ROS 2 Humble native). Low-level: STM32 Nucleo F401RE.
12. RC: FlySky FS-i6X + FS-iA6B; RC-controlled e-stop switch; LiPo bag. Kill chain: 3 layers (software stop on Jetson; STM32 deadman/RC override → neutral+brake; hardware RC e-stop cutting drive power independent of both computers).
13. Mass ≤4.5 kg target; CoG ≤85 mm target; width optimised towards the legal upper envelope (wider track investigated, illustrative rollover 1.48 g→1.92 g); 4WD; no aero; no in-house composites beyond bought CF sheet.
14. Progressive impact tests; powerboard load and input-range validation.
15. Three products developed together (Samarth): mechanical platform, autonomy platform, racing intelligence.
16. Research angle (Samarth §14): "Terrain-Adaptive Mechanical Architecture and Visual-Inertial Autonomous Control for 1:10-Scale Off-Road Racing", 4 hypotheses (low CoG→stability; adjustable suspension→traction; rigid sensor structure→VIO drift; mechanical optimisation→same autonomy stack performs better).

## Minimum purchase list (initial ₹1.03–1.27 lakh)
PO-01 Slash 4x4 VXL 68386-4 ₹58–62k · PO-02 VESC 6 MkVI ₹23–30k (after organiser torque reply) · PO-03 3S 5000–5200 mAh hardcase (e.g. Bonka, Robu ~₹4,779) · PO-04 FlySky FS-i6X + FS-iA6B · PO-05 SkyRC T100 charger ~₹5,366 if not owned · PO-06 hall encoder set · PO-07 RC-controlled e-stop switch + LiPo bag.

## Programme gates (canon, revised for one-car-first; use exactly these)
- V0 Purchase — 20 Dec 2026: PO-01, 03, 04, 05, 06, 07 ordered; organiser torque e-mail sent; PO-02 VESC ordered on reply (latest 10 Jan).
- V1 Baselines — 15 Jan 2027: Car1 power/kill-chain/encoder results logged; stock Slash measured (Phase 1 sheet complete); software stack running on Car1.
- V1b Stock Slash autonomous (Config A) — 31 Jan 2027: electronics on stock Slash, low-speed autonomous laps on lab track; Car1 retired 1 Feb.
- V2 Design freeze v1 — 5 Feb 2027: rev E CAD from measured Slash, FEA passed, drawings to vendor.
- V3 Rolling custom chassis (Config B) — 20 Feb 2027: assembled, weighed, CoG measured.
- V4 A/B decision — 10 Mar 2027: A vs B comparison on validation track done; 10 clean autonomous laps; kill chain verified; decide race configuration and whether to build a second car.
- V5 Registration — 15 Mar 2027: video of the car driving autonomously; priced hardware list matching the car.
- V6 Race ready — 30 Apr 2027: race car + spares kit, torture tests passed (second identical car only if V4 approved it).
- Report 2 review dates still apply: 25 Dec, 15 Jan, 30 Jan. Ship ~18 Apr close (per Report 3).

## Report split (stay in your lane; cross-reference others by number)
- R3 Rev 1.1 Vehicle Development Dossier — hardware/chassis (exists; being corrected).
- R4 Autonomy Software Dossier — Jetson: dissect BFMC Brain + Samarth's approach, perception (CNN vs classical CV study), VIO/SLAM/state estimation, planning, control (MPC etc.), racing intelligence, ROS 2 architecture, compute budget, code upgrades, sim-to-real, software roadmap per gate.
- R5 Embedded Control and Vehicle Integration Dossier — STM32 firmware (dissect BFMC Embedded), who controls what (Jetson/STM32/VESC/RC/e-stop/powerboard), VESC integration and torque compliance, encoders, IMU handling, micro-ROS link, timing/latency, failsafes and kill chain, telemetry/logging, firmware upgrades, HIL.
- R6 Lab Track Development Dossier — lab track as a test instrument: build on PR 2 plan; Samarth's six-environment mechanical validation track (flat high-grip, loose gravel, rock garden, inclined ramp, cross-slope, uneven descent); 3D terrain features; surfaces; modularity; ground truth (timing gates, AprilTags/markers, overhead camera); sim twin of the track; BOM in ₹; build schedule aligned to gates.
- R7 Hard Testing and Validation Programme — test pyramid (unit/SIL/HIL/track), A/B experiment design (stock vs custom, same controller then retuned), Samarth's metric table (median & P90 lap, clean-lap %, ramp completion %, slip ratio, ground-contact failures, rollover angle, VIO drift, camera vibration, motor temp, repairs per 10 laps), progressive impact/torture tests, thermal, endurance, kill-chain verification, statistics/repeat counts, test cards, data logging, regression gates per V0–V6, race-day readiness.

## Style kit (match Report 3 exactly)
- CSS: /tmp/r4/kit/head.html (copy it; it holds fonts, colours, tables, callouts, evidence label classes). Study /tmp/r3/build/body1.html for cover markup, callout/warn boxes, tables and evidence labels (CONFIRMED / RECOMMENDED / VERIFY / CONFLICT / INFERRED).
- PDF: /tmp/r4/kit/pdf.js (Playwright; `node pdf.js`, require('playwright') works anywhere). Change paths and header text to "ROBORACER ICRA 2027 / REPORT N / <TITLE IN CAPS>", footer "Research cut-off: 13 December 2026 • page".
- Figures: matplotlib (installed) — see /tmp/r4/kit/figs.py for palette (navy #1d3a5c, teal #1a7f8e). Architecture/block diagrams may be drawn in matplotlib or inline SVG. Fonts Noto Serif (~/.fonts) + Carlito are installed.
- Cover: brand line "ROBORACER | ICRA 2027 | REPORT N", title, sub, meta "24–28 MAY 2027 | COEX, SEOUL, SOUTH KOREA", prep lines naming what it builds on, "Version 1.0 for mentor proofreading • Research cut-off: 13 December 2026", core thesis box.
- Structure like Report 3: How to use this report; Executive summary (with decisions table and top risks); numbered sections; decisions/risks/questions section; Appendix with sources (URLs) and a "what was read" list.
- Length: 22–36 pages, hard cap 40. Plain, direct English. Every important number with an evidence label or source. Prefer tables over prose where it helps. Check the rendered PDF pages visually (render a few pages to PNG with pdftoppm if available, or Playwright screenshots) for overflow, orphan headings, broken tables.
