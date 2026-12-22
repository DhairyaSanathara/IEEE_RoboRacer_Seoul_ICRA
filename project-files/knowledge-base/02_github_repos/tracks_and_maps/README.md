# Tracks and maps

All maps are ROS map_server format (image + YAML: resolution m/px, origin). Contact sheets: `past_competition_tracks/_contact_sheet.png`, `sim_and_lab_maps/_contact_sheet.png`.

## past_competition_tracks/ (real RoboRacer/F1TENTH race tracks)
| File | Event | Size of drivable area (bbox) | Source repo |
|---|---|---|---|
| icra2026_classic.pgm/.yaml | ICRA 2026 Vienna, Classic cup (0.019 m/px) | 17.4 × 16.4 m | f1tenth/icra2026_race `track/` |
| icra2026_master.pgm/.yaml | ICRA 2026 Vienna, Master cup | 36.4 × 16.4 m | same |
| icra2026_bridge_side_profile_V3.pdf, icra2026_bridge_check.py | ICRA 2026 bridge (slope) element | - | same `bridge/` |
| icra2026_venue_layout.png | ICRA 2026 hall layout | - | same `images/` |
| icra2026_qualisys_mocap_lap_0002.csv | ICRA 2026 motion-capture lap (ground-truth trajectory sample) | - | same `qualisys/` |
| IROS2026.png/.yaml, iros2026_track_design.* | IROS 2026 Pittsburgh track design (drawing, not an occupancy map) | hall ~52 × 32 m | f1tenth/roboracer_event_tools examples, iros2026_race `Utils/tracks/` |
| iros2026_floorplan.png, iros2026_tube_layout.png | IROS 2026 floor plan and 25 ft tube layout | - | iros2026_race |
| porto.* | CPS-Week 2018 Porto GP (scanned map) | 15.6 × 5.6 m | f1tenth/f1tenth_simulator `maps/` |
| torino.* | ESWeek 2018 Torino GP | 10.7 × 24.6 m | same |
| mtl.* | CPS-IoT Week 2019 Montreal | 22.5 × 17.7 m | same |
| columbia.* | Columbia 2019 | 15.6 × 14.6 m | same |
| berlin.* | Berlin (gym map, IFAC 2020 era, VERIFY event) | 19.8 × 28.4 m | same |
| icra2022_virtual_*.png | ICRA 2022 virtual race (Silverstone, Sochi + obstacle versions, Oschersleben) | - | f1tenth/icra_2022_logs |

## f1tenth_racetracks_1to10_F1_DTM/ (GPL-3.0, TUM)
22 real circuits scaled 1:10 (Austin … YasMarin): `<Track>_map.png/.yaml`, `_centerline.csv` (x, y, w_right, w_left), `_raceline.csv` (optimised). Good for raceline optimiser tests and RL.

## sim_and_lab_maps/
Levine (UPenn), Levine blocked/lobby, Stata basement (MIT), Vegas, Skirk (gym examples).

Notes: no official ICRA 2027 (3D) track exists yet. Licences: racetracks GPL-3.0; other maps come from repos with MIT or no stated licence (internal reference use).
