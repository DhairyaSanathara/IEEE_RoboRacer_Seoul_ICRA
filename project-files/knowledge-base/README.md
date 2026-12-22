# RoboRacer ICRA 2027: team knowledge base

Built 9 Dec 2026 for the Saturday 12 Dec planning meeting (asks from the 10 Dec voice note). Owner of design: Sd. Everything is in three places: Google Drive (RoboRacer › Knowledge base), the team GitHub repo, and the project files folder `knowledge-base/`.

## Read these first (15 minutes)
1. [`03_datasheets/motor_torque_rule_check.md`](03_datasheets/motor_torque_rule_check.md): our QuicRun Fusion SE 1800 KV **fails** the 0.237 N·m rule by the organisers' own formula; race with a Velineon 3500 (or ≥ 3184 KV) on a VESC.
2. [`04_design_reference/design_reference.md`](04_design_reference/design_reference.md): rule envelope, Traxxas Slash 4x4 numbers and part numbers, F1TENTH deck hole groups, sensor/compute mounting data, signature box, measure list.
3. [`02_github_repos/repo_analysis.md`](02_github_repos/repo_analysis.md): all 57 f1tenth repos rated, plus what ICRA 2026 teams actually raced (29 hardware lists).
4. [`01_official_sites/coverage_list.md`](01_official_sites/coverage_list.md): every official page as PDF, URL by URL.
5. [`06_organisers/organisers_profiles_and_papers.md`](06_organisers/organisers_profiles_and_papers.md): who runs ICRA 2027 and RoboRacer, their Google Scholar pages and key papers with a one-line brief.

## Folders
| Folder | What is inside |
|---|---|
| `01_official_sites/` | 327 PDFs, full recrawl 11 Dec 2026 (see `coverage_list.md`): roboracer.ai (122 pages incl. /sim, /3d, every course page), icra2027-race.roboracer.ai (12), ICRA 2026/IROS 2026/IV 2026/VTC 2026 race sites (86), official F1TENTH build guide and course kit (106), ICRA 2027 competitions page, rules text |
| `02_github_repos/` | `repo_analysis.md`, `repo_catalog.csv` (57 repos), `past_races/` (ICRA 2026, IROS 2026, IV 2026, VTC 2026 rules/results/FAQ + ICRA 2026 hardware table), `tracks_and_maps/` (past competition tracks, 22 scaled F1 circuits, lab maps, contact sheets) |
| `03_datasheets/` | `README.md` (spec tables: Fusion SE, Velineon, VESC 6, Jetson Nano vs Orin Nano, D435, Nucleo-F401RE), `motor_torque_rule_check.md`, `pdfs/` (20 original maker PDFs) |
| `04_design_reference/` | `design_reference.md`, F1TENTH platform deck DXF/PDF/STEP + hole tables (CSV), ICRA 2026 bridge profile |
| `05_bfmc_stack/` | placeholder + checklist for the BFMC teammate's stack and STM32 code |
| `06_organisers/` | `organisers_profiles_and_papers.md` (9 ICRA 2027 organisers + 15 more RoboRacer faculty/developers: role, affiliation, Scholar and homepage links, 100 papers with briefs; past crew list), `scholar_profiles_2026-12-11.json` (raw Scholar data) |
| `SOURCES_AND_LICENSES.md` | where each file came from and its licence |

## Big findings for Saturday
- ICRA 2027 is **3D, off-road, camera-based** (stereo depth + IMU on the same 1/10 chassis). Competition rules, simulator and car specs are still "To be announced".
- **Size band**: 511-625 × 266-326 mm, ≤ 400 mm high, ≤ 5 kg. The BFMC car (~443 × 194) fails; Traxxas Slash 4x4 / Fiesta ST Rally fit (used by 22 of 29 ICRA 2026 teams).
- **Motor**: Fusion SE 1800 KV is a crawler motor (2-3S, 40 A cont.) and fails the torque rule; Velineon 3500 is the reference.
- **Compute**: Jetson Nano (JetPack 4, no ROS 2 Jazzy) is not enough for stereo depth + VIO + segmentation; plan an Orin Nano Super / Orin NX.
- **Camera**: D435 has no IMU (D435i does). For VIO either buy a D435i/ZED or add an IMU.

## Not done / still open
- BFMC stack and STM32 code: waiting for the teammate (folder 05).
- Official 3D track, simulator and car spec: not published yet; re-check icra2027_race repo weekly.
- VERIFY items (D435 M3 spacing, Jetson carrier hole pattern, Slash post positions): measure on real parts.
