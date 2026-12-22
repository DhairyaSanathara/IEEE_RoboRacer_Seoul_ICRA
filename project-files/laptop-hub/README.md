# ~/roboracer — RoboRacer 2027 project hub

This folder is the single place on the laptop for everything in the claude.ai project "IEEE - RoboRacer".
Start Claude Code here (`cd ~/roboracer && claude`) and it loads `CLAUDE.md` → `PROJECT_CONTEXT.md` automatically.

| Path | What | Who changes it |
|---|---|---|
| `CLAUDE.md` | Instructions + laptop setup status for Claude Code (imports PROJECT_CONTEXT.md) | you / local Claude |
| `PROJECT_CONTEXT.md` | One-page summary of the whole project: goal, rules, car, sim, results, next steps | updated on every sync |
| `CHANGELOG.md` | Dated record of every sync from the cloud and every important local change | append only |
| `DECISIONS.md` | Decisions made so far and why (append new ones at the bottom) | append only |
| `docs/` | Key documents: team bible, how-we-win plan, chassis + sim READMEs, install guide, results, thread findings | refreshed on sync |
| `cloud/` | **Read-only mirror** of the cloud project files (see below). Don't edit here; it is overwritten on sync | sync only |
| `roboracer-sim/` | **Your working copy** of the code, with the laptop-only Gazebo fixes. Edit and run here | you / local Claude |

## cloud/ (mirror of the cloud project files)

| Path | What |
|---|---|
| `cloud/chassis/` | Printed parts package: STL, STEP, laser-cut DXF, BOM xlsx, deck drawing, CadQuery source |
| `cloud/sim-package/` | Simulation package as published in the cloud, incl. `results/` plots and `videos/` (2D-sim clips) |
| `cloud/archives/roboracer-sim-code.tar.gz` | Latest code tarball (sha256 4de58c20…, the version roboracer-sim/ was built from) |
| `cloud/uploads/` | Screenshots you uploaded to the project, oldest first |

Not mirrored: `roboracer-sim.tar.gz` (31 MB, same content as `cloud/sim-package/`).

## Keeping it up to date

The cloud project can't be pulled from the laptop by a script, so a sync is done by Claude:

1. In the claude.ai project chat say **"sync my laptop hub"**. Claude copies anything new into `cloud/` and
   `docs/`, refreshes `PROJECT_CONTEXT.md`, and adds a dated entry to `CHANGELOG.md`. It never touches
   `roboracer-sim/` (your working code).
2. New code from the cloud lands in `cloud/archives/`. Merge it into `roboracer-sim/` with local Claude
   (`claude` → "merge the new code tarball, keep my Gazebo fixes").
3. To push laptop work back to the cloud, ask local Claude to write a short note in `CHANGELOG.md`, then
   mention it in the project chat (or upload the changed files).

## Keeping a history (recommended, one-time)

Make the hub a git repository so every sync and edit is recorded and can be undone:

```bash
cd ~/roboracer
printf 'roboracer-sim/ros2_ws/build/\nroboracer-sim/ros2_ws/install/\nroboracer-sim/ros2_ws/log/\n__pycache__/\n*.bag\n' > .gitignore
git init && git add -A && git commit -m "Hub snapshot 2026-11-11"
```
After each sync: `git add -A && git commit -m "Sync <date>"`. Pushing it to a private GitHub repo later also
lets your 2 teammates and cloud Claude work on the same code.
