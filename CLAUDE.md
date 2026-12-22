# CLAUDE.md: IEEE RoboRacer / BFMC team repo

Read this first. It tells Claude Code (and new teammates) what this repo is and how to work in it.

## What this project is
A student team (owner: Sd, GitHub `DhairyaSanathara`) building an autonomous 1/10-scale car.
The goal has changed several times, so check the dates:

1. Nov to mid Dec 2026: IEEE RoboRacer (ex-F1TENTH) at ICRA 2027, Seoul. Lots of CAD, purchasing and sim work for that.
2. 21 Dec 2026 reset: Traxxas Slash 4x4 VXL Ultimate only, simulation first, no printing or building yet.
   Plan: `planning/2026-12-21-slash-sim-first-plan/`.
3. **22 Dec 2026 pivot (current):** Sd said "forget all the before things". Target competition is now
   **BFMC 2026 (Bosch Future Mobility Challenge)**, and the final CAD is the team repo
   https://github.com/Samarth030312/reelydeathwatchercad (not in this repo).

Treat older folders as history and reference, not as the current plan, unless Sd says otherwise.

## Where things are
| Path | What |
|---|---|
| `PROJECT_LOG.md` | Dated log of everything, newest first. **Add an entry for every piece of work.** |
| `README.md` | Start-here links and folder map |
| `cad/` | All CAD, numbered folders 01..14, each with a README. `01_bfmc-odysiix-original` = the team's real BFMC car (ground truth). |
| `vehicle-kb/` | Every car part, screws to sockets, with CAD/datasheets/status |
| `planning/` | Master plan, purchasing, funding, university docs, reports, strategy |
| `software/` | `sim2d-and-ros2/` (ROS 2 Jazzy + Gazebo), `sim3d/` (3D terrain sim, learned driver) |
| `knowledge-base/` | Official rules/pages, f1tenth repos, datasheets, design reference |
| `docs/` | Team bible, Drive index, install guide, research |
| `project-files/` | Raw full copy of the shared cloud folder (22 Dec 2026). Curated folders above win when both exist. |

## Standing rules from Sd
- Keep everything in **both** this GitHub repo and Sd's Google Drive folder "RoboRacer". After making a file, put it in both.
- Append to `PROJECT_LOG.md` (and the Drive doc "RoboRacer project log") for every output or decision: `## <date>` then `### title`, 1-4 lines, file links.
- The team's "Research3" Drive folder is the team's working drive: do not edit or upload there unless asked.
- Sd's personal photos and uploads stay out of this repo.
- Do not use the university HPC until Sd says go.
- No secrets (keys, passwords, tokens) in any file.

## Working in this repo
- Big binaries go through **Git LFS** (see `.gitattributes`). Run `git lfs install` once.
- To skip downloading big files: `GIT_LFS_SKIP_SMUDGE=1 git pull`, then `git lfs pull --include="cad/01_*"` for what you need.
- Pull before you start, one topic per commit, clear messages.
- New CAD goes in a new numbered `cad/NN_name/` folder with its own README.
