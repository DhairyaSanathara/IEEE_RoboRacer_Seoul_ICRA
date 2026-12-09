# 01 Official websites saved as PDF (9 Dec 2026)

How: the event sites are static builds from public GitHub repos, so we cloned the source, served it locally and printed every page with headless Chrome (reduced-motion mode so animated sections show). Text of the pages is identical to the live sites at these commits:
- icra2027-race.roboracer.ai ← f1tenth/icra2027_race @ 1932947 (2026-12-08)
- roboracer.ai ← f1tenth/roboracer-site @ c29654c (2026-12-07)
The ICRA 2027 conference competitions page was captured as text through a real browser (the site blocks our build machine).

## icra2027-race.roboracer.ai/ (12 pages)
index (home), timeline, registration, rules (General Rules v3.2026-draft, 23 pages), competition_rules (TBA), faq, race_resources, roboracer_resources, race_schedule, results, multi_car_sim, photos. Plus the source `competition_rules.md`, `faq.md`, `event.json`.

## roboracer.ai/ (17 pages + 56 course pages)
home, about, build, learn, learn_courses, learn_teach, learn-new (+ syllabus, syllabus-fall26, grading), news, news_aurorus (AuRoRus Rust stack guest post), race (race calendar), research, rules, **3d** (RoboRacer is going 3D), assembly (3D viewer; static print shows little). `learn-new-docs/`: every lab (1-10), race assignments, lecture modules A-G, getting started.
Note: the roboracer.ai FAQ lives inside the learn/courses pages and the ICRA 2027 FAQ is `icra2027-race.roboracer.ai/faq.pdf`.

## 2027.ieee-icra.org/
`competitions.md` / `.pdf`: ICRA 2027 competitions page (5 competitions; RoboRacer is COMP 4: "3D RoboRacer Race on a non-planar off-road racetrack", many-on-many, 3D visual SLAM sensing).

## rules/
- `roboracer-general-rules-3.2026-draft_as-posted-2026-12-08.txt`: full text of the draft rules (what applies to ICRA 2027 until competition rules are posted).
- `roboracer_rules_repo_README.md`: f1tenth/roboracer_rules (Oct 2025 version) for comparison.

## Key facts (checked 9 Dec 2026)
- Race days 25-28 May 2027, Coex, Seoul; qualifying time trial 27 May, head-to-head 28 May. Registration ~4 Feb to ~18 Apr 2027 (toolkit default offsets, "subject to change").
- Only a 3D off-road track at ICRA 2027; organiser car = same 1/10 chassis with a stereo depth camera + IMU (roboracer.ai/3d). Simulator, stack and car specs: "More details soon".
- Competition rules page: all "To be announced".
Copyright: pages belong to RoboRacer / IEEE; saved for internal team reference.
