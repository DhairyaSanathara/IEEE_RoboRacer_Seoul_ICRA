# IEEE RoboRacer: ICRA 2027, Seoul

Autonomous 1/10-scale race car for the IEEE RoboRacer 3D off-road competition at ICRA 2027, Seoul. Camera-first perception, ROS 2, custom chassis design.

This repo holds everything for our IEEE RoboRacer (formerly F1TENTH) entry at ICRA 2027 in Seoul, 25 to 28 May 2027. We're building a fully autonomous 1/10-scale car to race on a 3D off-road track with ramps and jumps, in time trials and head-to-head races.

**What's inside:** chassis CAD and manufacturing files, electronics and wiring, ROS 2 autonomy software (perception, localisation, planning and control), simulation, test logs, and the knowledge base.

**Stack:** Traxxas Slash 4x4-based chassis, NVIDIA Jetson, depth camera, STM32 low-level control, ROS 2.

> Every file here is also kept in the team Google Drive folder **RoboRacer**. If one copy is lost, the other is the backup.

> **22 Dec 2026: new direction.** The team now builds a **BFMC 2026** (Bosch Future Mobility Challenge) car on the Reely Deathwatcher EVO from the final CAD in [Samarth030312/reelydeathwatchercad](https://github.com/Samarth030312/reelydeathwatchercad). Start in [`bfmc2026/`](bfmc2026/README.md). The RoboRacer material below is kept for reference.

## Start here
- **Where is the latest of everything?** Google Drive: [00 START HERE - Drive index](https://docs.google.com/document/d/1j0LTxtf7Jmjkn1QxOoMQOWmJa45agsV8V4TtTQAPbFs/edit) (repo copy: [`docs/DRIVE_INDEX.md`](docs/DRIVE_INDEX.md)).
- **Build the car now:** print [`cad/12_PRINT_NOW_17_Dec_2026/`](cad/12_PRINT_NOW_17_Dec_2026/), cut [`cad/13_imu-laser-base-2026-12-17/`](cad/13_imu-laser-base-2026-12-17/), master dimensions in [`planning/vehicle/design-lead-package-2026-12-16/`](planning/vehicle/design-lead-package-2026-12-16/), real parts and CAD in [`cad/07_rr27-new-car-real-parts/`](cad/07_rr27-new-car-real-parts/) and [`cad/08_rr27-new-car-assembly/`](cad/08_rr27-new-car-assembly/).
- **Purchases:** the current purchase list is `IEEE_ICRA_2027_RoboRacer_Final_Purchase_List.xlsx` (16 Dec, ₹2,08,636 incl. ₹25,000 buffer) at [`planning/purchasing/traxxas-order-wheelspin-2026-12-14/final/`](planning/purchasing/traxxas-order-wheelspin-2026-12-14/final/) (other purchase lists there are older versions).
0. [`PROJECT_LOG.md`](PROJECT_LOG.md): dated log of everything that has happened, with links to the files (same log in Drive). Every new piece of work adds an entry.
1. [`vehicle-kb/README.md`](vehicle-kb/README.md): **vehicle knowledge base**: every part of the car, screws to sockets, with CAD, datasheets, buying status and gaps.
2. [`planning/master-plan/master-status-and-plan-2026-12-09.md`](planning/master-plan/master-status-and-plan-2026-12-09.md): official rules as live, where we stand, the gap list and the plan to May 2027.
2. [`knowledge-base/README.md`](knowledge-base/README.md): official pages, 57 f1tenth repos rated, datasheets, design reference, rule checks.
3. [`planning/strategy/how-we-win-icra2027-camera-ultrasonic.md`](planning/strategy/how-we-win-icra2027-camera-ultrasonic.md): the technical approach.
4. [`planning/voice-note-2026-12-10/`](planning/voice-note-2026-12-10/): team asks, roles and work breakdown.

## Folder map
| Folder | What is inside |
|---|---|
| [`cad/`](cad/) | All car CAD: the team's real BFMC car, the ICRA 2027 adaptation (rev B, race car v1), our own RR27 chassis, ready-made chassis bases, the first printed deck |
| [`electronics/`](electronics/) | Hardware on hand, power and wiring, STM32 low-level control (to be filled) |
| [`software/`](software/) | `sim2d-and-ros2/` (ROS 2 Jazzy + Gazebo workspace, 2D race sim, race stack, ML driver), `sim3d/` (3D-terrain sim and learned driver) |
| [`docs/`](docs/) | Team bible, how we win (first version), install guide, results summary |
| [`knowledge-base/`](knowledge-base/) | Research for the 12 Dec 2026 planning meeting |
| [`planning/`](planning/) | Master plan, planning session, voice-note plan, strategy |
| [`media/`](media/) | Simulation videos and car photos |
| [`vehicle-kb/`](vehicle-kb/) | Every car part, screws to sockets |
| [`project-files/`](project-files/) | Raw full copy of the shared cloud folder (22 Dec 2026) |
| [`CLAUDE.md`](CLAUDE.md) | Context for Claude Code: current goal, rules, where things are |

## Rules for this repo
- **Big files use Git LFS** (STL, STEP, DWG, DXF, F3Z, PDF, ZIP, MP4, images). Run `git lfs install` once before cloning. See `.gitattributes`.
- **No secrets.** No passwords, API keys or tokens in any file (see `.gitignore`).
- **One topic per commit**, with a clear message: what changed and why.
- New CAD goes in a new numbered folder under `cad/` with its own README (what it is, date, status, which files are source).
- Never overwrite a teammate's working copy: pull first, then commit.

## Clone
Windows: run [`tools/setup-windows.ps1`](tools/setup-windows.ps1) (clones to `C:\Users\<you>\roboracer`).

```bash
sudo apt install git-lfs    # once
git lfs install             # once
git clone https://github.com/DhairyaSanathara/IEEE_RoboRacer_Seoul_ICRA.git
```
To clone without the big files: `GIT_LFS_SKIP_SMUDGE=1 git clone ...`, then `git lfs pull --include="cad/06_*"` for just what you need.
