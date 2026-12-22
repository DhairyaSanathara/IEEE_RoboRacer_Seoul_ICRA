# Organiser watch: last known state

Daily check of the ICRA 2027 RoboRacer organiser sources. Each run compares against this file, reports changes, then updates it.

| Source | How to check | Last known (21 Dec 2026) |
|---|---|---|
| Official 3D simulator github.com/f1tenth/roboracer_sim | `git ls-remote https://github.com/f1tenth/roboracer_sim HEAD`; if changed, shallow clone and read README / git log | 644f9e8e54a149838af935f8d783c598a4fc2fc8 (MuJoCo/MJX, tracks flat_debug, repaired_terrain, offroad_3d, rock_garden, rock_garden_v2) |
| Event site repo github.com/f1tenth/icra2027_race | `git ls-remote ... HEAD`; if changed, clone and diff pages/ (competition_rules, rules, event.json dates) | 1932947e7aab7bfa9f38f534fd6ab84c2850bc44 (competition rules all "To be announced") |
| roboracer.ai site repo github.com/f1tenth/roboracer-site | `git ls-remote ... HEAD`; if changed, diff public/data/going3d.json and /3d page | 689ad043d4bd074ade0f7a2160f4a34f0018fe0f (reference sim available, reference stack and car "coming soon") |
| General rules | event site rules page | v3.2026-draft, unchanged since 8 Dec |

## Change history
- Last checked: 22 Dec 2026 10:23 IST, no change.
- 21 Dec 2026: baseline set.
