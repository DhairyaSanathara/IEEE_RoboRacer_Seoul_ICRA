# Changelog

Newest first. One entry per sync from the cloud project and per important local change.

## 2026-11-11 — hub created (cloud → laptop)
- Created the hub layout (README, CHANGELOG, DECISIONS, docs/, cloud/).
- Mirrored cloud project files into `cloud/`: chassis package (54 files), simulation package incl. results
  and videos, latest code tarball (sha256 4de58c208c40…), 28 uploaded screenshots.
- `docs/`: team bible, how-we-win plan (rev 11), chassis README, sim README, INSTALL, results summary,
  sensor positions, thread findings (`docs/threads.md`).
- `PROJECT_CONTEXT.md` written and imported from `CLAUDE.md`.
- Local only (not in cloud): Gazebo fixes in `roboracer-sim/` (lidar visual rename, node_runner shutdown,
  `timers` rename, `set +u` in install script). Open: race_monitor bogus first lap.
- In progress in the cloud: "Make the car race-proof" thread (stress tests, 1v2 contact, faster rivals, ML).

## 2026-11-12 ICRA 2027 3D race pivot
- New package `cloud/roboracer-sim3d/` (also `roboracer-sim3d.tar.gz`): 3D terrain sim, terrain-aware race stack, learned driver, results and videos.
- Report: "RoboRacer ICRA 2027 3D race: adapted plan and first simulation results" https://claude.ai/artifact/4Aka5hZ3DcbkmP3jgCK3tM
- DECISIONS.md: five new rows dated 2026-11-12. The flat-track `roboracer-sim/` working copy is untouched.

## 2026-12-09 Official ICRA 2027 site live: master review
- New `docs/master-status-and-plan-2026-12-09.md` (read first): live facts, rule diff, gap list, plan to May 2027. Drive copy: https://docs.google.com/document/d/1FVT4zieXAeRnQ0x0knkSz_de4xvs8NrLs5t5LlbfkYY/edit
- New `docs/roboracer-general-rules-3.2026-draft_as-posted-2026-12-08.txt` (rules as posted on icra2027-race.roboracer.ai).
- `docs/how-we-win-icra2027-camera-ultrasonic.md` (30 Nov camera plan) added, with an update note on top.
- Key finding: BFMC race car v1.1 (about 443 x 194 mm) is below the new size bands (511-625 x 266-326 mm); signature box still required. Platform decision pending with Sd.
- Still open: laptop Gazebo fixes not in the cloud tarball; race_monitor bogus first lap.

## 2026-12-11
- docs/rr27-industrial-chassis-hpc-readiness-plan.md: plan for the industrial-grade own chassis on the Ahmedabad University HPC (needs list, workflow, simulation plan, manufacturing pack, remote limits, timeline to May 2027).
- Manufacturing package rev A: /mnt/project-files/rr27-chassis/manufacturing/ (copy into cloud/ on next sync).
- Plan updated same day: materials comparison (plate index E^(1/3)/rho) and ideal-car rules + 3.75 kg mass budget.
- Plan updated: IMU placement section (dedicated isolated chassis IMU near CG, physics proofs, tests, cross-question answers).
- Plan updated: build-from-parts section (make / generic / Traxxas hard-parts lists, cost check vs complete car, measuring without a complete car).
- docs/RR27_car1_buy_list_India.xlsx: car-1 buy list priced in India (Cinerigs etc.); parts route ~Rs 59.4k vs complete Slash Rs 59k (break-even on car 1).
- Plan: F1TENTH ecosystem section (deck mount pattern, VESC/f1tenth_system, powerboard, URDF, ICRA 2026 hardware, min motor kV ~3,184).
