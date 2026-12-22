# What each project thread did (as of 2026-11-11)

| Thread | Status | Outcome |
|---|---|---|
| Write the RoboRacer 2027 team bible | done 2026-11-07 | 15-section bible (rules, BOM, architecture, plan). Copy: `team-bible.md`; online: https://claude.ai/artifact/BJZFcdf6J7ZdFvv2w3Q9Lz |
| Check RoboRacer 2027 registration dates | done 2026-11-07 | No 2027 race announced. ICRA 2027 May 24-28, Seoul; past pattern: registration opens ~Feb, closes ~2 weeks before race |
| Design 3D-printed chassis parts and BOM | done 2026-11-10 | 13 original parts, deck DXF, BOM xlsx, 9 VERIFY measurements. Files: `../cloud/chassis/` |
| Build RoboRacer autonomous racing simulation | waiting on Sd | Tracks, Gazebo worlds, race stack with predictive overtaking planner, ML driver, 2D sim. Setup doc: https://claude.ai/artifact/MWLzpTduKFeoQSXefknioP. Plan/results: `how-we-win.md` |
| Set up Ubuntu for RoboRacer | waiting on Sd | Laptop on 24.04.5, ROS 2 Jazzy + Gazebo 8.15 installed, sim builds and runs; local fixes listed in CLAUDE.md; open: race_monitor bogus first lap |
| Keep RoboRacer docs updated in Drive | waiting on Sd | Drive folder https://drive.google.com/drive/folders/1nl92hCcU0z6I5Rw_f9yL-q0RfqgAsei2 with bible, how-we-win, Ubuntu setup log, Chassis/, Simulation/ |
| Make the car race-proof against past winners | in progress | Stress tests added to evaluate.py; stack 131/132 stress runs clean (was 91), 1v1 contact-free 36/36; working on 1v2 contact, passing 75-85% rivals, then ML on unseen tracks. New code will arrive as a new tarball |
| Bring project context into laptop CLI | done 2026-11-11 | PROJECT_CONTEXT.md + docs/ + this hub |
