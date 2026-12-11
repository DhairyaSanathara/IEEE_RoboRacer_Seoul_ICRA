# Official website coverage list (11 Dec 2026)

Every page of the RoboRacer websites, saved as PDF, with the URL each file came from. 327 PDFs, about 157 MB.

## How the pages were captured
roboracer.ai and the event sites are built from public GitHub repos (f1tenth/roboracer-site, f1tenth/icra2027_race and the past race repos). The cloud cannot open those sites directly, so I pulled the latest source (roboracer-site at commit 9128cd4, 10 Dec 2026) and printed each page with Chrome. I listed the pages by crawling every link from 36 starting routes and adding every route the site's code defines. The F1TENTH docs (course kit and car build guide) were built from their repos the same way.

## Totals

| Folder | What | PDFs | Status |
|---|---|---|---|
| roboracer.ai/pages | Main pages: home, about, build, race, research, rules, 3D, assembly, sim | 9 | refreshed; /sim is NEW (added 10 Dec) |
| roboracer.ai/learn | Learn hub, course catalogue, 4 course plans, MPC/RRT/RL pages + 3 RL slide decks | 13 | mostly NEW |
| roboracer.ai/learn-new | New course site: intro, syllabus, grading, modules A-E with every lecture and tutorial page | 42 | 38 NEW |
| roboracer.ai/learn-new-docs | Lecture notes, labs 1-10, races 1-3, final project, getting started | 56 | refreshed |
| roboracer.ai/news | News list and the Aurorus article | 2 | refreshed |
| linked_official_docs/f1tenth.readthedocs.io | Official car build guide (chassis, power board, VESC, Jetson, sensors), linked from roboracer.ai/build (incl. Jetson install PDF) | 41 | NEW |
| linked_official_docs/f1tenth-coursekit.readthedocs.io | Course kit shown inside roboracer.ai/learn | 65 | NEW |
| past_event_sites | ICRA 2026 (incl. team pages and bridge), IROS 2026, IV 2026, VTC 2026 race sites | 86 | NEW as PDFs |
| icra2027-race.roboracer.ai | ICRA 2027 race site, 12 pages | 12 | unchanged since 8 Dec (source repo has no new commit) |
| 2027.ieee-icra.org | ICRA 2027 competitions page | 1 | unchanged |

## Not captured, and why
- roboracer.ai/news/write, /chat, /styleguide: internal editor, chat and design-test pages, no content.
- roboracer.ai/learn/courses/tum and /ucsd: unpublished course pages (the site shows "No such course").
- 2026ifac-roboracer.com (IFAC 2026 race, run by a separate organiser) and older race sites that now exist only on web.archive.org (2016-2025, linked from roboracer.ai/race): not reachable from the cloud. I can print them through your Chrome if you want them.
- YouTube videos, LinkedIn posts and news articles linked from roboracer.ai/news and /race: third-party pages, not official RoboRacer content.
- Google Sheets/Docs embedded in learn-new (course outline sheet): the links are in the PDFs.

## Full list

| URL | File | Status |
|---|---|---|
| https://roboracer.ai/ | roboracer.ai/pages/home.pdf | refreshed |
| https://roboracer.ai/3d | roboracer.ai/pages/3d.pdf | refreshed |
| https://roboracer.ai/about | roboracer.ai/pages/about.pdf | refreshed |
| https://roboracer.ai/assembly | roboracer.ai/pages/assembly.pdf | refreshed |
| https://roboracer.ai/build | roboracer.ai/pages/build.pdf | refreshed |
| https://roboracer.ai/learn | roboracer.ai/learn/learn.pdf | refreshed |
| https://roboracer.ai/learn-new | roboracer.ai/learn-new/learn-new.pdf | refreshed |
| https://roboracer.ai/learn-new/doc/assignments/final_project | roboracer.ai/learn-new-docs/assignments_final_project.pdf | refreshed |
| https://roboracer.ai/learn-new/doc/assignments/labs/index | roboracer.ai/learn-new-docs/assignments_labs_index.pdf | refreshed |
| https://roboracer.ai/learn-new/doc/assignments/labs/lab1 | roboracer.ai/learn-new-docs/assignments_labs_lab1.pdf | refreshed |
| https://roboracer.ai/learn-new/doc/assignments/labs/lab10 | roboracer.ai/learn-new-docs/assignments_labs_lab10.pdf | refreshed |
| https://roboracer.ai/learn-new/doc/assignments/labs/lab2 | roboracer.ai/learn-new-docs/assignments_labs_lab2.pdf | refreshed |
| https://roboracer.ai/learn-new/doc/assignments/labs/lab3 | roboracer.ai/learn-new-docs/assignments_labs_lab3.pdf | refreshed |
| https://roboracer.ai/learn-new/doc/assignments/labs/lab4 | roboracer.ai/learn-new-docs/assignments_labs_lab4.pdf | refreshed |
| https://roboracer.ai/learn-new/doc/assignments/labs/lab5 | roboracer.ai/learn-new-docs/assignments_labs_lab5.pdf | refreshed |
| https://roboracer.ai/learn-new/doc/assignments/labs/lab6 | roboracer.ai/learn-new-docs/assignments_labs_lab6.pdf | refreshed |
| https://roboracer.ai/learn-new/doc/assignments/labs/lab7 | roboracer.ai/learn-new-docs/assignments_labs_lab7.pdf | refreshed |
| https://roboracer.ai/learn-new/doc/assignments/labs/lab8 | roboracer.ai/learn-new-docs/assignments_labs_lab8.pdf | refreshed |
| https://roboracer.ai/learn-new/doc/assignments/labs/lab9 | roboracer.ai/learn-new-docs/assignments_labs_lab9.pdf | refreshed |
| https://roboracer.ai/learn-new/doc/assignments/labs/solutions | roboracer.ai/learn-new-docs/assignments_labs_solutions.pdf | refreshed |
| https://roboracer.ai/learn-new/doc/assignments/races/index | roboracer.ai/learn-new-docs/assignments_races_index.pdf | refreshed |
| https://roboracer.ai/learn-new/doc/assignments/races/race1 | roboracer.ai/learn-new-docs/assignments_races_race1.pdf | refreshed |
| https://roboracer.ai/learn-new/doc/assignments/races/race2 | roboracer.ai/learn-new-docs/assignments_races_race2.pdf | refreshed |
| https://roboracer.ai/learn-new/doc/assignments/races/race3 | roboracer.ai/learn-new-docs/assignments_races_race3.pdf | refreshed |
| https://roboracer.ai/learn-new/doc/getting_started/index | roboracer.ai/learn-new-docs/getting_started_index.pdf | refreshed |
| https://roboracer.ai/learn-new/doc/lectures/ModuleA/lecture02 | roboracer.ai/learn-new-docs/lectures_ModuleA_lecture02.pdf | refreshed |
| https://roboracer.ai/learn-new/doc/lectures/ModuleA/lecture03 | roboracer.ai/learn-new-docs/lectures_ModuleA_lecture03.pdf | refreshed |
| https://roboracer.ai/learn-new/doc/lectures/ModuleA/tutorial1 | roboracer.ai/learn-new-docs/lectures_ModuleA_tutorial1.pdf | refreshed |
| https://roboracer.ai/learn-new/doc/lectures/ModuleA/tutorial2 | roboracer.ai/learn-new-docs/lectures_ModuleA_tutorial2.pdf | refreshed |
| https://roboracer.ai/learn-new/doc/lectures/ModuleA/tutorial3 | roboracer.ai/learn-new-docs/lectures_ModuleA_tutorial3.pdf | refreshed |
| https://roboracer.ai/learn-new/doc/lectures/ModuleB/index | roboracer.ai/learn-new-docs/lectures_ModuleB_index.pdf | refreshed |
| https://roboracer.ai/learn-new/doc/lectures/ModuleB/lecture04 | roboracer.ai/learn-new-docs/lectures_ModuleB_lecture04.pdf | refreshed |
| https://roboracer.ai/learn-new/doc/lectures/ModuleB/lecture05 | roboracer.ai/learn-new-docs/lectures_ModuleB_lecture05.pdf | refreshed |
| https://roboracer.ai/learn-new/doc/lectures/ModuleB/lecture06 | roboracer.ai/learn-new-docs/lectures_ModuleB_lecture06.pdf | refreshed |
| https://roboracer.ai/learn-new/doc/lectures/ModuleB/tutorial4 | roboracer.ai/learn-new-docs/lectures_ModuleB_tutorial4.pdf | refreshed |
| https://roboracer.ai/learn-new/doc/lectures/ModuleC/index | roboracer.ai/learn-new-docs/lectures_ModuleC_index.pdf | refreshed |
| https://roboracer.ai/learn-new/doc/lectures/ModuleC/lecture07 | roboracer.ai/learn-new-docs/lectures_ModuleC_lecture07.pdf | refreshed |
| https://roboracer.ai/learn-new/doc/lectures/ModuleC/lecture08 | roboracer.ai/learn-new-docs/lectures_ModuleC_lecture08.pdf | refreshed |
| https://roboracer.ai/learn-new/doc/lectures/ModuleC/lecture09 | roboracer.ai/learn-new-docs/lectures_ModuleC_lecture09.pdf | refreshed |
| https://roboracer.ai/learn-new/doc/lectures/ModuleC/lecture09optional | roboracer.ai/learn-new-docs/lectures_ModuleC_lecture09optional.pdf | refreshed |
| https://roboracer.ai/learn-new/doc/lectures/ModuleC/tutorial5 | roboracer.ai/learn-new-docs/lectures_ModuleC_tutorial5.pdf | refreshed |
| https://roboracer.ai/learn-new/doc/lectures/ModuleD/index | roboracer.ai/learn-new-docs/lectures_ModuleD_index.pdf | refreshed |
| https://roboracer.ai/learn-new/doc/lectures/ModuleD/lecture10 | roboracer.ai/learn-new-docs/lectures_ModuleD_lecture10.pdf | refreshed |
| https://roboracer.ai/learn-new/doc/lectures/ModuleD/lecture11 | roboracer.ai/learn-new-docs/lectures_ModuleD_lecture11.pdf | refreshed |
| https://roboracer.ai/learn-new/doc/lectures/ModuleE/index | roboracer.ai/learn-new-docs/lectures_ModuleE_index.pdf | refreshed |
| https://roboracer.ai/learn-new/doc/lectures/ModuleE/lecture12 | roboracer.ai/learn-new-docs/lectures_ModuleE_lecture12.pdf | refreshed |
| https://roboracer.ai/learn-new/doc/lectures/ModuleE/lecture13 | roboracer.ai/learn-new-docs/lectures_ModuleE_lecture13.pdf | refreshed |
| https://roboracer.ai/learn-new/doc/lectures/ModuleF/index | roboracer.ai/learn-new-docs/lectures_ModuleF_index.pdf | refreshed |
| https://roboracer.ai/learn-new/doc/lectures/ModuleF/lecture17 | roboracer.ai/learn-new-docs/lectures_ModuleF_lecture17.pdf | refreshed |
| https://roboracer.ai/learn-new/doc/lectures/ModuleF/lecture18 | roboracer.ai/learn-new-docs/lectures_ModuleF_lecture18.pdf | refreshed |
| https://roboracer.ai/learn-new/doc/lectures/ModuleF/lecture19 | roboracer.ai/learn-new-docs/lectures_ModuleF_lecture19.pdf | refreshed |
| https://roboracer.ai/learn-new/doc/lectures/ModuleF/lecture20 | roboracer.ai/learn-new-docs/lectures_ModuleF_lecture20.pdf | refreshed |
| https://roboracer.ai/learn-new/doc/lectures/ModuleF/lecture21 | roboracer.ai/learn-new-docs/lectures_ModuleF_lecture21.pdf | refreshed |
| https://roboracer.ai/learn-new/doc/lectures/ModuleF/lecture22 | roboracer.ai/learn-new-docs/lectures_ModuleF_lecture22.pdf | refreshed |
| https://roboracer.ai/learn-new/doc/lectures/ModuleF/lecture23 | roboracer.ai/learn-new-docs/lectures_ModuleF_lecture23.pdf | refreshed |
| https://roboracer.ai/learn-new/doc/lectures/ModuleG/index | roboracer.ai/learn-new-docs/lectures_ModuleG_index.pdf | refreshed |
| https://roboracer.ai/learn-new/doc/lectures/ModuleG/lecture26 | roboracer.ai/learn-new-docs/lectures_ModuleG_lecture26.pdf | refreshed |
| https://roboracer.ai/learn-new/doc/lectures/ModuleG/lecture27 | roboracer.ai/learn-new-docs/lectures_ModuleG_lecture27.pdf | refreshed |
| https://roboracer.ai/learn-new/doc/lectures/ModuleG/lecture28 | roboracer.ai/learn-new-docs/lectures_ModuleG_lecture28.pdf | refreshed |
| https://roboracer.ai/learn-new/doc/lectures/index | roboracer.ai/learn-new-docs/lectures_index.pdf | refreshed |
| https://roboracer.ai/learn-new/doc/press/logos | roboracer.ai/learn-new-docs/press_logos.pdf | refreshed |
| https://roboracer.ai/learn-new/doc/support/acknowledgment | roboracer.ai/learn-new-docs/support_acknowledgment.pdf | refreshed |
| https://roboracer.ai/learn-new/doc/support/contact | roboracer.ai/learn-new-docs/support_contact.pdf | refreshed |
| https://roboracer.ai/learn-new/grading | roboracer.ai/learn-new/learn-new_grading.pdf | refreshed |
| https://roboracer.ai/learn-new/module-a | roboracer.ai/learn-new/learn-new_module-a.pdf | NEW |
| https://roboracer.ai/learn-new/module-a/lecture-1 | roboracer.ai/learn-new/learn-new_module-a_lecture-1.pdf | NEW |
| https://roboracer.ai/learn-new/module-a/lecture-2 | roboracer.ai/learn-new/learn-new_module-a_lecture-2.pdf | NEW |
| https://roboracer.ai/learn-new/module-a/lecture-3 | roboracer.ai/learn-new/learn-new_module-a_lecture-3.pdf | NEW |
| https://roboracer.ai/learn-new/module-a/lecture-4 | roboracer.ai/learn-new/learn-new_module-a_lecture-4.pdf | NEW |
| https://roboracer.ai/learn-new/module-a/lecture-5 | roboracer.ai/learn-new/learn-new_module-a_lecture-5.pdf | NEW |
| https://roboracer.ai/learn-new/module-a/lecture-6 | roboracer.ai/learn-new/learn-new_module-a_lecture-6.pdf | NEW |
| https://roboracer.ai/learn-new/module-a/t1-intro-to-ros-2 | roboracer.ai/learn-new/learn-new_module-a_t1-intro-to-ros-2.pdf | NEW |
| https://roboracer.ai/learn-new/module-a/t2-intro-to-git | roboracer.ai/learn-new/learn-new_module-a_t2-intro-to-git.pdf | NEW |
| https://roboracer.ai/learn-new/module-a/t3-intro-to-roboracer-sim | roboracer.ai/learn-new/learn-new_module-a_t3-intro-to-roboracer-sim.pdf | NEW |
| https://roboracer.ai/learn-new/module-a/t4-debugging-ros-nodes | roboracer.ai/learn-new/learn-new_module-a_t4-debugging-ros-nodes.pdf | NEW |
| https://roboracer.ai/learn-new/module-a/t4-setting-up-the-car | roboracer.ai/learn-new/learn-new_module-a_t4-setting-up-the-car.pdf | NEW |
| https://roboracer.ai/learn-new/module-a/t5-ros-2-and-tf2 | roboracer.ai/learn-new/learn-new_module-a_t5-ros-2-and-tf2.pdf | NEW |
| https://roboracer.ai/learn-new/module-a/t6-know-the-car-and-battery-safety | roboracer.ai/learn-new/learn-new_module-a_t6-know-the-car-and-battery-safety.pdf | NEW |
| https://roboracer.ai/learn-new/module-a/t6-setting-up-the-car | roboracer.ai/learn-new/learn-new_module-a_t6-setting-up-the-car.pdf | NEW |
| https://roboracer.ai/learn-new/module-b | roboracer.ai/learn-new/learn-new_module-b.pdf | NEW |
| https://roboracer.ai/learn-new/module-b/lecture-10 | roboracer.ai/learn-new/learn-new_module-b_lecture-10.pdf | NEW |
| https://roboracer.ai/learn-new/module-b/lecture-7 | roboracer.ai/learn-new/learn-new_module-b_lecture-7.pdf | NEW |
| https://roboracer.ai/learn-new/module-b/lecture-8 | roboracer.ai/learn-new/learn-new_module-b_lecture-8.pdf | NEW |
| https://roboracer.ai/learn-new/module-b/lecture-9 | roboracer.ai/learn-new/learn-new_module-b_lecture-9.pdf | NEW |
| https://roboracer.ai/learn-new/module-b/t7-running-slam-toolbox-and-pf | roboracer.ai/learn-new/learn-new_module-b_t7-running-slam-toolbox-and-pf.pdf | NEW |
| https://roboracer.ai/learn-new/module-c | roboracer.ai/learn-new/learn-new_module-c.pdf | NEW |
| https://roboracer.ai/learn-new/module-c/ethics-moral-decision-making-with-autonomous-systems | roboracer.ai/learn-new/learn-new_module-c_ethics-moral-decision-making-with-autonomous-systems.pdf | NEW |
| https://roboracer.ai/learn-new/module-c/final-project-overview | roboracer.ai/learn-new/learn-new_module-c_final-project-overview.pdf | NEW |
| https://roboracer.ai/learn-new/module-c/lecture-11 | roboracer.ai/learn-new/learn-new_module-c_lecture-11.pdf | NEW |
| https://roboracer.ai/learn-new/module-c/lecture-12 | roboracer.ai/learn-new/learn-new_module-c_lecture-12.pdf | NEW |
| https://roboracer.ai/learn-new/module-c/lecture-13 | roboracer.ai/learn-new/learn-new_module-c_lecture-13.pdf | NEW |
| https://roboracer.ai/learn-new/module-c/lecture-14 | roboracer.ai/learn-new/learn-new_module-c_lecture-14.pdf | NEW |
| https://roboracer.ai/learn-new/module-c/lecture-15 | roboracer.ai/learn-new/learn-new_module-c_lecture-15.pdf | NEW |
| https://roboracer.ai/learn-new/module-c/lecture-16 | roboracer.ai/learn-new/learn-new_module-c_lecture-16.pdf | NEW |
| https://roboracer.ai/learn-new/module-c/lecture-17 | roboracer.ai/learn-new/learn-new_module-c_lecture-17.pdf | NEW |
| https://roboracer.ai/learn-new/module-c/lecture-18 | roboracer.ai/learn-new/learn-new_module-c_lecture-18.pdf | NEW |
| https://roboracer.ai/learn-new/module-c/lecture-19 | roboracer.ai/learn-new/learn-new_module-c_lecture-19.pdf | NEW |
| https://roboracer.ai/learn-new/module-c/lecture-20 | roboracer.ai/learn-new/learn-new_module-c_lecture-20.pdf | NEW |
| https://roboracer.ai/learn-new/module-d | roboracer.ai/learn-new/learn-new_module-d.pdf | NEW |
| https://roboracer.ai/learn-new/module-d/lecture-22 | roboracer.ai/learn-new/learn-new_module-d_lecture-22.pdf | NEW |
| https://roboracer.ai/learn-new/module-d/lecture-23 | roboracer.ai/learn-new/learn-new_module-d_lecture-23.pdf | NEW |
| https://roboracer.ai/learn-new/module-e | roboracer.ai/learn-new/learn-new_module-e.pdf | NEW |
| https://roboracer.ai/learn-new/syllabus | roboracer.ai/learn-new/learn-new_syllabus.pdf | refreshed |
| https://roboracer.ai/learn-new/syllabus-fall26 | roboracer.ai/learn-new/learn-new_syllabus-fall26.pdf | refreshed |
| https://roboracer.ai/learn/courses | roboracer.ai/learn/learn_courses.pdf | refreshed |
| https://roboracer.ai/learn/courses/10-weeks | roboracer.ai/learn/learn_courses_10-weeks.pdf | NEW |
| https://roboracer.ai/learn/courses/15-weeks | roboracer.ai/learn/learn_courses_15-weeks.pdf | NEW |
| https://roboracer.ai/learn/courses/4-weeks | roboracer.ai/learn/learn_courses_4-weeks.pdf | NEW |
| https://roboracer.ai/learn/courses/penn | roboracer.ai/learn/learn_courses_penn.pdf | NEW |
| https://roboracer.ai/learn/rl/slides/module1.html | roboracer.ai/learn/learn_rl_slides_module1.pdf | NEW |
| https://roboracer.ai/learn/rl/slides/module2.html | roboracer.ai/learn/learn_rl_slides_module2.pdf | NEW |
| https://roboracer.ai/learn/rl/slides/module3.html | roboracer.ai/learn/learn_rl_slides_module3.pdf | NEW |
| https://roboracer.ai/learn/teach | roboracer.ai/learn/learn_teach.pdf | refreshed |
| https://roboracer.ai/news | roboracer.ai/news/news.pdf | refreshed |
| https://roboracer.ai/news/aurorus | roboracer.ai/news/news_aurorus.pdf | refreshed |
| https://roboracer.ai/race | roboracer.ai/pages/race.pdf | refreshed |
| https://roboracer.ai/research | roboracer.ai/pages/research.pdf | refreshed |
| https://roboracer.ai/rules | roboracer.ai/pages/rules.pdf | refreshed |
| https://roboracer.ai/sim/ | roboracer.ai/pages/sim.pdf | NEW |
| https://roboracer.ai/learn/mpc/ | roboracer.ai/learn/learn_mpc.pdf | NEW |
| https://roboracer.ai/learn/rl/ | roboracer.ai/learn/learn_rl.pdf | NEW |
| https://roboracer.ai/learn/rrt/ | roboracer.ai/learn/learn_rrt.pdf | NEW |
| https://f1tenth-coursekit.readthedocs.io/en/latest/assignments/final_project.html | linked_official_docs/f1tenth-coursekit.readthedocs.io/assignments_final_project.pdf | NEW |
| https://f1tenth-coursekit.readthedocs.io/en/latest/assignments/grading.html | linked_official_docs/f1tenth-coursekit.readthedocs.io/assignments_grading.pdf | NEW |
| https://f1tenth-coursekit.readthedocs.io/en/latest/assignments/labs/index.html | linked_official_docs/f1tenth-coursekit.readthedocs.io/assignments_labs_index.pdf | NEW |
| https://f1tenth-coursekit.readthedocs.io/en/latest/assignments/labs/lab1.html | linked_official_docs/f1tenth-coursekit.readthedocs.io/assignments_labs_lab1.pdf | NEW |
| https://f1tenth-coursekit.readthedocs.io/en/latest/assignments/labs/lab10.html | linked_official_docs/f1tenth-coursekit.readthedocs.io/assignments_labs_lab10.pdf | NEW |
| https://f1tenth-coursekit.readthedocs.io/en/latest/assignments/labs/lab2.html | linked_official_docs/f1tenth-coursekit.readthedocs.io/assignments_labs_lab2.pdf | NEW |
| https://f1tenth-coursekit.readthedocs.io/en/latest/assignments/labs/lab3.html | linked_official_docs/f1tenth-coursekit.readthedocs.io/assignments_labs_lab3.pdf | NEW |
| https://f1tenth-coursekit.readthedocs.io/en/latest/assignments/labs/lab4.html | linked_official_docs/f1tenth-coursekit.readthedocs.io/assignments_labs_lab4.pdf | NEW |
| https://f1tenth-coursekit.readthedocs.io/en/latest/assignments/labs/lab5.html | linked_official_docs/f1tenth-coursekit.readthedocs.io/assignments_labs_lab5.pdf | NEW |
| https://f1tenth-coursekit.readthedocs.io/en/latest/assignments/labs/lab6.html | linked_official_docs/f1tenth-coursekit.readthedocs.io/assignments_labs_lab6.pdf | NEW |
| https://f1tenth-coursekit.readthedocs.io/en/latest/assignments/labs/lab7.html | linked_official_docs/f1tenth-coursekit.readthedocs.io/assignments_labs_lab7.pdf | NEW |
| https://f1tenth-coursekit.readthedocs.io/en/latest/assignments/labs/lab8.html | linked_official_docs/f1tenth-coursekit.readthedocs.io/assignments_labs_lab8.pdf | NEW |
| https://f1tenth-coursekit.readthedocs.io/en/latest/assignments/labs/lab9.html | linked_official_docs/f1tenth-coursekit.readthedocs.io/assignments_labs_lab9.pdf | NEW |
| https://f1tenth-coursekit.readthedocs.io/en/latest/assignments/labs/solutions.html | linked_official_docs/f1tenth-coursekit.readthedocs.io/assignments_labs_solutions.pdf | NEW |
| https://f1tenth-coursekit.readthedocs.io/en/latest/assignments/races/index.html | linked_official_docs/f1tenth-coursekit.readthedocs.io/assignments_races_index.pdf | NEW |
| https://f1tenth-coursekit.readthedocs.io/en/latest/assignments/races/race1.html | linked_official_docs/f1tenth-coursekit.readthedocs.io/assignments_races_race1.pdf | NEW |
| https://f1tenth-coursekit.readthedocs.io/en/latest/assignments/races/race2.html | linked_official_docs/f1tenth-coursekit.readthedocs.io/assignments_races_race2.pdf | NEW |
| https://f1tenth-coursekit.readthedocs.io/en/latest/assignments/races/race3.html | linked_official_docs/f1tenth-coursekit.readthedocs.io/assignments_races_race3.pdf | NEW |
| https://f1tenth-coursekit.readthedocs.io/en/latest/getting_started/index.html | linked_official_docs/f1tenth-coursekit.readthedocs.io/getting_started_index.pdf | NEW |
| https://f1tenth-coursekit.readthedocs.io/en/latest/index.html | linked_official_docs/f1tenth-coursekit.readthedocs.io/index.pdf | NEW |
| https://f1tenth-coursekit.readthedocs.io/en/latest/introduction/overview.html | linked_official_docs/f1tenth-coursekit.readthedocs.io/introduction_overview.pdf | NEW |
| https://f1tenth-coursekit.readthedocs.io/en/latest/introduction/syllabus.html | linked_official_docs/f1tenth-coursekit.readthedocs.io/introduction_syllabus.pdf | NEW |
| https://f1tenth-coursekit.readthedocs.io/en/latest/lectures/ModuleA/index.html | linked_official_docs/f1tenth-coursekit.readthedocs.io/lectures_ModuleA_index.pdf | NEW |
| https://f1tenth-coursekit.readthedocs.io/en/latest/lectures/ModuleA/lecture01.html | linked_official_docs/f1tenth-coursekit.readthedocs.io/lectures_ModuleA_lecture01.pdf | NEW |
| https://f1tenth-coursekit.readthedocs.io/en/latest/lectures/ModuleA/lecture02.html | linked_official_docs/f1tenth-coursekit.readthedocs.io/lectures_ModuleA_lecture02.pdf | NEW |
| https://f1tenth-coursekit.readthedocs.io/en/latest/lectures/ModuleA/lecture03.html | linked_official_docs/f1tenth-coursekit.readthedocs.io/lectures_ModuleA_lecture03.pdf | NEW |
| https://f1tenth-coursekit.readthedocs.io/en/latest/lectures/ModuleA/tutorial1.html | linked_official_docs/f1tenth-coursekit.readthedocs.io/lectures_ModuleA_tutorial1.pdf | NEW |
| https://f1tenth-coursekit.readthedocs.io/en/latest/lectures/ModuleA/tutorial2.html | linked_official_docs/f1tenth-coursekit.readthedocs.io/lectures_ModuleA_tutorial2.pdf | NEW |
| https://f1tenth-coursekit.readthedocs.io/en/latest/lectures/ModuleA/tutorial3.html | linked_official_docs/f1tenth-coursekit.readthedocs.io/lectures_ModuleA_tutorial3.pdf | NEW |
| https://f1tenth-coursekit.readthedocs.io/en/latest/lectures/ModuleB/index.html | linked_official_docs/f1tenth-coursekit.readthedocs.io/lectures_ModuleB_index.pdf | NEW |
| https://f1tenth-coursekit.readthedocs.io/en/latest/lectures/ModuleB/lecture04.html | linked_official_docs/f1tenth-coursekit.readthedocs.io/lectures_ModuleB_lecture04.pdf | NEW |
| https://f1tenth-coursekit.readthedocs.io/en/latest/lectures/ModuleB/lecture05.html | linked_official_docs/f1tenth-coursekit.readthedocs.io/lectures_ModuleB_lecture05.pdf | NEW |
| https://f1tenth-coursekit.readthedocs.io/en/latest/lectures/ModuleB/lecture06.html | linked_official_docs/f1tenth-coursekit.readthedocs.io/lectures_ModuleB_lecture06.pdf | NEW |
| https://f1tenth-coursekit.readthedocs.io/en/latest/lectures/ModuleB/tutorial4.html | linked_official_docs/f1tenth-coursekit.readthedocs.io/lectures_ModuleB_tutorial4.pdf | NEW |
| https://f1tenth-coursekit.readthedocs.io/en/latest/lectures/ModuleC/index.html | linked_official_docs/f1tenth-coursekit.readthedocs.io/lectures_ModuleC_index.pdf | NEW |
| https://f1tenth-coursekit.readthedocs.io/en/latest/lectures/ModuleC/lecture07.html | linked_official_docs/f1tenth-coursekit.readthedocs.io/lectures_ModuleC_lecture07.pdf | NEW |
| https://f1tenth-coursekit.readthedocs.io/en/latest/lectures/ModuleC/lecture08.html | linked_official_docs/f1tenth-coursekit.readthedocs.io/lectures_ModuleC_lecture08.pdf | NEW |
| https://f1tenth-coursekit.readthedocs.io/en/latest/lectures/ModuleC/lecture09.html | linked_official_docs/f1tenth-coursekit.readthedocs.io/lectures_ModuleC_lecture09.pdf | NEW |
| https://f1tenth-coursekit.readthedocs.io/en/latest/lectures/ModuleC/lecture09optional.html | linked_official_docs/f1tenth-coursekit.readthedocs.io/lectures_ModuleC_lecture09optional.pdf | NEW |
| https://f1tenth-coursekit.readthedocs.io/en/latest/lectures/ModuleC/tutorial5.html | linked_official_docs/f1tenth-coursekit.readthedocs.io/lectures_ModuleC_tutorial5.pdf | NEW |
| https://f1tenth-coursekit.readthedocs.io/en/latest/lectures/ModuleD/index.html | linked_official_docs/f1tenth-coursekit.readthedocs.io/lectures_ModuleD_index.pdf | NEW |
| https://f1tenth-coursekit.readthedocs.io/en/latest/lectures/ModuleD/lecture10.html | linked_official_docs/f1tenth-coursekit.readthedocs.io/lectures_ModuleD_lecture10.pdf | NEW |
| https://f1tenth-coursekit.readthedocs.io/en/latest/lectures/ModuleD/lecture11.html | linked_official_docs/f1tenth-coursekit.readthedocs.io/lectures_ModuleD_lecture11.pdf | NEW |
| https://f1tenth-coursekit.readthedocs.io/en/latest/lectures/ModuleE/index.html | linked_official_docs/f1tenth-coursekit.readthedocs.io/lectures_ModuleE_index.pdf | NEW |
| https://f1tenth-coursekit.readthedocs.io/en/latest/lectures/ModuleE/lecture12.html | linked_official_docs/f1tenth-coursekit.readthedocs.io/lectures_ModuleE_lecture12.pdf | NEW |
| https://f1tenth-coursekit.readthedocs.io/en/latest/lectures/ModuleE/lecture13.html | linked_official_docs/f1tenth-coursekit.readthedocs.io/lectures_ModuleE_lecture13.pdf | NEW |
| https://f1tenth-coursekit.readthedocs.io/en/latest/lectures/ModuleF/index.html | linked_official_docs/f1tenth-coursekit.readthedocs.io/lectures_ModuleF_index.pdf | NEW |
| https://f1tenth-coursekit.readthedocs.io/en/latest/lectures/ModuleF/lecture14.html | linked_official_docs/f1tenth-coursekit.readthedocs.io/lectures_ModuleF_lecture14.pdf | NEW |
| https://f1tenth-coursekit.readthedocs.io/en/latest/lectures/ModuleF/lecture15.html | linked_official_docs/f1tenth-coursekit.readthedocs.io/lectures_ModuleF_lecture15.pdf | NEW |
| https://f1tenth-coursekit.readthedocs.io/en/latest/lectures/ModuleF/lecture16.html | linked_official_docs/f1tenth-coursekit.readthedocs.io/lectures_ModuleF_lecture16.pdf | NEW |
| https://f1tenth-coursekit.readthedocs.io/en/latest/lectures/ModuleF/lecture17.html | linked_official_docs/f1tenth-coursekit.readthedocs.io/lectures_ModuleF_lecture17.pdf | NEW |
| https://f1tenth-coursekit.readthedocs.io/en/latest/lectures/ModuleF/lecture18.html | linked_official_docs/f1tenth-coursekit.readthedocs.io/lectures_ModuleF_lecture18.pdf | NEW |
| https://f1tenth-coursekit.readthedocs.io/en/latest/lectures/ModuleF/lecture19.html | linked_official_docs/f1tenth-coursekit.readthedocs.io/lectures_ModuleF_lecture19.pdf | NEW |
| https://f1tenth-coursekit.readthedocs.io/en/latest/lectures/ModuleF/lecture20.html | linked_official_docs/f1tenth-coursekit.readthedocs.io/lectures_ModuleF_lecture20.pdf | NEW |
| https://f1tenth-coursekit.readthedocs.io/en/latest/lectures/ModuleF/lecture21.html | linked_official_docs/f1tenth-coursekit.readthedocs.io/lectures_ModuleF_lecture21.pdf | NEW |
| https://f1tenth-coursekit.readthedocs.io/en/latest/lectures/ModuleF/lecture22.html | linked_official_docs/f1tenth-coursekit.readthedocs.io/lectures_ModuleF_lecture22.pdf | NEW |
| https://f1tenth-coursekit.readthedocs.io/en/latest/lectures/ModuleF/lecture23.html | linked_official_docs/f1tenth-coursekit.readthedocs.io/lectures_ModuleF_lecture23.pdf | NEW |
| https://f1tenth-coursekit.readthedocs.io/en/latest/lectures/ModuleG/index.html | linked_official_docs/f1tenth-coursekit.readthedocs.io/lectures_ModuleG_index.pdf | NEW |
| https://f1tenth-coursekit.readthedocs.io/en/latest/lectures/ModuleG/lecture26.html | linked_official_docs/f1tenth-coursekit.readthedocs.io/lectures_ModuleG_lecture26.pdf | NEW |
| https://f1tenth-coursekit.readthedocs.io/en/latest/lectures/ModuleG/lecture27.html | linked_official_docs/f1tenth-coursekit.readthedocs.io/lectures_ModuleG_lecture27.pdf | NEW |
| https://f1tenth-coursekit.readthedocs.io/en/latest/lectures/ModuleG/lecture28.html | linked_official_docs/f1tenth-coursekit.readthedocs.io/lectures_ModuleG_lecture28.pdf | NEW |
| https://f1tenth-coursekit.readthedocs.io/en/latest/lectures/index.html | linked_official_docs/f1tenth-coursekit.readthedocs.io/lectures_index.pdf | NEW |
| https://f1tenth-coursekit.readthedocs.io/en/latest/press/logos.html | linked_official_docs/f1tenth-coursekit.readthedocs.io/press_logos.pdf | NEW |
| https://f1tenth-coursekit.readthedocs.io/en/latest/support/acknowledgment.html | linked_official_docs/f1tenth-coursekit.readthedocs.io/support_acknowledgment.pdf | NEW |
| https://f1tenth-coursekit.readthedocs.io/en/latest/support/contact.html | linked_official_docs/f1tenth-coursekit.readthedocs.io/support_contact.pdf | NEW |
| https://f1tenth.readthedocs.io/en/main/autoware/intro.html | linked_official_docs/f1tenth.readthedocs.io/autoware_intro.pdf | NEW |
| https://f1tenth.readthedocs.io/en/main/getting_started/appendix/appendix_a.html | linked_official_docs/f1tenth.readthedocs.io/getting_started_appendix_appendix_a.pdf | NEW |
| https://f1tenth.readthedocs.io/en/main/getting_started/appendix/index.html | linked_official_docs/f1tenth.readthedocs.io/getting_started_appendix_index.pdf | NEW |
| https://f1tenth.readthedocs.io/en/main/getting_started/build_car/additional_components.html | linked_official_docs/f1tenth.readthedocs.io/getting_started_build_car_additional_components.pdf | NEW |
| https://f1tenth.readthedocs.io/en/main/getting_started/build_car/all_together.html | linked_official_docs/f1tenth.readthedocs.io/getting_started_build_car_all_together.pdf | NEW |
| https://f1tenth.readthedocs.io/en/main/getting_started/build_car/autonomy_elements.html | linked_official_docs/f1tenth.readthedocs.io/getting_started_build_car_autonomy_elements.pdf | NEW |
| https://f1tenth.readthedocs.io/en/main/getting_started/build_car/bom.html | linked_official_docs/f1tenth.readthedocs.io/getting_started_build_car_bom.pdf | NEW |
| https://f1tenth.readthedocs.io/en/main/getting_started/build_car/index.html | linked_official_docs/f1tenth.readthedocs.io/getting_started_build_car_index.pdf | NEW |
| https://f1tenth.readthedocs.io/en/main/getting_started/build_car/lower_level_chassis.html | linked_official_docs/f1tenth.readthedocs.io/getting_started_build_car_lower_level_chassis.pdf | NEW |
| https://f1tenth.readthedocs.io/en/main/getting_started/build_car/upper_level_chassis.html | linked_official_docs/f1tenth.readthedocs.io/getting_started_build_car_upper_level_chassis.pdf | NEW |
| https://f1tenth.readthedocs.io/en/main/getting_started/driving/drive_autonomous.html | linked_official_docs/f1tenth.readthedocs.io/getting_started_driving_drive_autonomous.pdf | NEW |
| https://f1tenth.readthedocs.io/en/main/getting_started/driving/drive_calib_odom.html | linked_official_docs/f1tenth.readthedocs.io/getting_started_driving_drive_calib_odom.pdf | NEW |
| https://f1tenth.readthedocs.io/en/main/getting_started/driving/drive_manual.html | linked_official_docs/f1tenth.readthedocs.io/getting_started_driving_drive_manual.pdf | NEW |
| https://f1tenth.readthedocs.io/en/main/getting_started/driving/index.html | linked_official_docs/f1tenth.readthedocs.io/getting_started_driving_index.pdf | NEW |
| https://f1tenth.readthedocs.io/en/main/getting_started/faq.html | linked_official_docs/f1tenth.readthedocs.io/getting_started_faq.pdf | NEW |
| https://f1tenth.readthedocs.io/en/main/getting_started/firmware/drive_workspace.html | linked_official_docs/f1tenth.readthedocs.io/getting_started_firmware_drive_workspace.pdf | NEW |
| https://f1tenth.readthedocs.io/en/main/getting_started/firmware/drive_workspace_docker.html | linked_official_docs/f1tenth.readthedocs.io/getting_started_firmware_drive_workspace_docker.pdf | NEW |
| https://f1tenth.readthedocs.io/en/main/getting_started/firmware/firmware_vesc.html | linked_official_docs/f1tenth.readthedocs.io/getting_started_firmware_firmware_vesc.pdf | NEW |
| https://f1tenth.readthedocs.io/en/main/getting_started/firmware/index.html | linked_official_docs/f1tenth.readthedocs.io/getting_started_firmware_index.pdf | NEW |
| https://f1tenth.readthedocs.io/en/main/getting_started/intro.html | linked_official_docs/f1tenth.readthedocs.io/getting_started_intro.pdf | NEW |
| https://f1tenth.readthedocs.io/en/main/getting_started/odom_calib/index.html | linked_official_docs/f1tenth.readthedocs.io/getting_started_odom_calib_index.pdf | NEW |
| https://f1tenth.readthedocs.io/en/main/getting_started/software_setup/index.html | linked_official_docs/f1tenth.readthedocs.io/getting_started_software_setup_index.pdf | NEW |
| https://f1tenth.readthedocs.io/en/main/getting_started/software_setup/optional_software_nx.html | linked_official_docs/f1tenth.readthedocs.io/getting_started_software_setup_optional_software_nx.pdf | NEW |
| https://f1tenth.readthedocs.io/en/main/getting_started/software_setup/software_advance.html | linked_official_docs/f1tenth.readthedocs.io/getting_started_software_setup_software_advance.pdf | NEW |
| https://f1tenth.readthedocs.io/en/main/getting_started/software_setup/software_host.html | linked_official_docs/f1tenth.readthedocs.io/getting_started_software_setup_software_host.pdf | NEW |
| https://f1tenth.readthedocs.io/en/main/getting_started/software_setup/software_jetson.html | linked_official_docs/f1tenth.readthedocs.io/getting_started_software_setup_software_jetson.pdf | NEW |
| https://f1tenth.readthedocs.io/en/main/going_forward/algorithms/gap_finding.html | linked_official_docs/f1tenth.readthedocs.io/going_forward_algorithms_gap_finding.pdf | NEW |
| https://f1tenth.readthedocs.io/en/main/going_forward/algorithms/index.html | linked_official_docs/f1tenth.readthedocs.io/going_forward_algorithms_index.pdf | NEW |
| https://f1tenth.readthedocs.io/en/main/going_forward/algorithms/wall_following.html | linked_official_docs/f1tenth.readthedocs.io/going_forward_algorithms_wall_following.pdf | NEW |
| https://f1tenth.readthedocs.io/en/main/going_forward/algorithms/waypoints.html | linked_official_docs/f1tenth.readthedocs.io/going_forward_algorithms_waypoints.pdf | NEW |
| https://f1tenth.readthedocs.io/en/main/going_forward/drive_rosbag.html | linked_official_docs/f1tenth.readthedocs.io/going_forward_drive_rosbag.pdf | NEW |
| https://f1tenth.readthedocs.io/en/main/going_forward/intro.html | linked_official_docs/f1tenth.readthedocs.io/going_forward_intro.pdf | NEW |
| https://f1tenth.readthedocs.io/en/main/going_forward/simulation_archive/index.html | linked_official_docs/f1tenth.readthedocs.io/going_forward_simulation_archive_index.pdf | NEW |
| https://f1tenth.readthedocs.io/en/main/going_forward/simulator/index.html | linked_official_docs/f1tenth.readthedocs.io/going_forward_simulator_index.pdf | NEW |
| https://f1tenth.readthedocs.io/en/main/going_forward/simulator/sim_info.html | linked_official_docs/f1tenth.readthedocs.io/going_forward_simulator_sim_info.pdf | NEW |
| https://f1tenth.readthedocs.io/en/main/going_forward/simulator/sim_install.html | linked_official_docs/f1tenth.readthedocs.io/going_forward_simulator_sim_install.pdf | NEW |
| https://f1tenth.readthedocs.io/en/main/going_forward/simulator/sim_use.html | linked_official_docs/f1tenth.readthedocs.io/going_forward_simulator_sim_use.pdf | NEW |
| https://f1tenth.readthedocs.io/en/main/index.html | linked_official_docs/f1tenth.readthedocs.io/index.pdf | NEW |
| https://f1tenth.readthedocs.io/en/main/support/acknowledgment.html | linked_official_docs/f1tenth.readthedocs.io/support_acknowledgment.pdf | NEW |
| https://f1tenth.readthedocs.io/en/main/support/contact.html | linked_official_docs/f1tenth.readthedocs.io/support_contact.pdf | NEW |
| https://f1tenth.readthedocs.io/en/main/ (pdf/jetson_install.pdf) | linked_official_docs/f1tenth.readthedocs.io/jetson_install.pdf | NEW |
| https://icra2026-race.roboracer.ai/competition_rules.html | past_event_sites/icra2026-race.roboracer.ai/competition_rules.pdf | NEW (markdown text was already in 02_github_repos/past_races) |
| https://icra2026-race.roboracer.ai/competition_schedule.html | past_event_sites/icra2026-race.roboracer.ai/competition_schedule.pdf | NEW (markdown text was already in 02_github_repos/past_races) |
| https://icra2026-race.roboracer.ai/faq-physical.html | past_event_sites/icra2026-race.roboracer.ai/faq-physical.pdf | NEW (markdown text was already in 02_github_repos/past_races) |
| https://icra2026-race.roboracer.ai/faq.html | past_event_sites/icra2026-race.roboracer.ai/faq.pdf | NEW (markdown text was already in 02_github_repos/past_races) |
| https://icra2026-race.roboracer.ai/gallery.html | past_event_sites/icra2026-race.roboracer.ai/gallery.pdf | NEW (markdown text was already in 02_github_repos/past_races) |
| https://icra2026-race.roboracer.ai/index.html | past_event_sites/icra2026-race.roboracer.ai/index.pdf | NEW (markdown text was already in 02_github_repos/past_races) |
| https://icra2026-race.roboracer.ai/race_resources.html | past_event_sites/icra2026-race.roboracer.ai/race_resources.pdf | NEW (markdown text was already in 02_github_repos/past_races) |
| https://icra2026-race.roboracer.ai/race_schedule.html | past_event_sites/icra2026-race.roboracer.ai/race_schedule.pdf | NEW (markdown text was already in 02_github_repos/past_races) |
| https://icra2026-race.roboracer.ai/registrants_table.html | past_event_sites/icra2026-race.roboracer.ai/registrants_table.pdf | NEW (markdown text was already in 02_github_repos/past_races) |
| https://icra2026-race.roboracer.ai/registration.html | past_event_sites/icra2026-race.roboracer.ai/registration.pdf | NEW (markdown text was already in 02_github_repos/past_races) |
| https://icra2026-race.roboracer.ai/registration_auto_table.html | past_event_sites/icra2026-race.roboracer.ai/registration_auto_table.pdf | NEW (markdown text was already in 02_github_repos/past_races) |
| https://icra2026-race.roboracer.ai/results.html | past_event_sites/icra2026-race.roboracer.ai/results.pdf | NEW (markdown text was already in 02_github_repos/past_races) |
| https://icra2026-race.roboracer.ai/roboracer_resources.html | past_event_sites/icra2026-race.roboracer.ai/roboracer_resources.pdf | NEW (markdown text was already in 02_github_repos/past_races) |
| https://icra2026-race.roboracer.ai/rules.html | past_event_sites/icra2026-race.roboracer.ai/rules.pdf | NEW (markdown text was already in 02_github_repos/past_races) |
| https://icra2026-race.roboracer.ai/t2v.html | past_event_sites/icra2026-race.roboracer.ai/t2v.pdf | NEW (markdown text was already in 02_github_repos/past_races) |
| https://icra2026-race.roboracer.ai/teams.html | past_event_sites/icra2026-race.roboracer.ai/teams.pdf | NEW (markdown text was already in 02_github_repos/past_races) |
| https://icra2026-race.roboracer.ai/teams/0.html | past_event_sites/icra2026-race.roboracer.ai/teams_0.pdf | NEW (markdown text was already in 02_github_repos/past_races) |
| https://icra2026-race.roboracer.ai/teams/10.html | past_event_sites/icra2026-race.roboracer.ai/teams_10.pdf | NEW (markdown text was already in 02_github_repos/past_races) |
| https://icra2026-race.roboracer.ai/teams/12.html | past_event_sites/icra2026-race.roboracer.ai/teams_12.pdf | NEW (markdown text was already in 02_github_repos/past_races) |
| https://icra2026-race.roboracer.ai/teams/14.html | past_event_sites/icra2026-race.roboracer.ai/teams_14.pdf | NEW (markdown text was already in 02_github_repos/past_races) |
| https://icra2026-race.roboracer.ai/teams/17.html | past_event_sites/icra2026-race.roboracer.ai/teams_17.pdf | NEW (markdown text was already in 02_github_repos/past_races) |
| https://icra2026-race.roboracer.ai/teams/19.html | past_event_sites/icra2026-race.roboracer.ai/teams_19.pdf | NEW (markdown text was already in 02_github_repos/past_races) |
| https://icra2026-race.roboracer.ai/teams/20.html | past_event_sites/icra2026-race.roboracer.ai/teams_20.pdf | NEW (markdown text was already in 02_github_repos/past_races) |
| https://icra2026-race.roboracer.ai/teams/21.html | past_event_sites/icra2026-race.roboracer.ai/teams_21.pdf | NEW (markdown text was already in 02_github_repos/past_races) |
| https://icra2026-race.roboracer.ai/teams/22.html | past_event_sites/icra2026-race.roboracer.ai/teams_22.pdf | NEW (markdown text was already in 02_github_repos/past_races) |
| https://icra2026-race.roboracer.ai/teams/23.html | past_event_sites/icra2026-race.roboracer.ai/teams_23.pdf | NEW (markdown text was already in 02_github_repos/past_races) |
| https://icra2026-race.roboracer.ai/teams/24.html | past_event_sites/icra2026-race.roboracer.ai/teams_24.pdf | NEW (markdown text was already in 02_github_repos/past_races) |
| https://icra2026-race.roboracer.ai/teams/25.html | past_event_sites/icra2026-race.roboracer.ai/teams_25.pdf | NEW (markdown text was already in 02_github_repos/past_races) |
| https://icra2026-race.roboracer.ai/teams/27.html | past_event_sites/icra2026-race.roboracer.ai/teams_27.pdf | NEW (markdown text was already in 02_github_repos/past_races) |
| https://icra2026-race.roboracer.ai/teams/29.html | past_event_sites/icra2026-race.roboracer.ai/teams_29.pdf | NEW (markdown text was already in 02_github_repos/past_races) |
| https://icra2026-race.roboracer.ai/teams/31.html | past_event_sites/icra2026-race.roboracer.ai/teams_31.pdf | NEW (markdown text was already in 02_github_repos/past_races) |
| https://icra2026-race.roboracer.ai/teams/32.html | past_event_sites/icra2026-race.roboracer.ai/teams_32.pdf | NEW (markdown text was already in 02_github_repos/past_races) |
| https://icra2026-race.roboracer.ai/teams/35.html | past_event_sites/icra2026-race.roboracer.ai/teams_35.pdf | NEW (markdown text was already in 02_github_repos/past_races) |
| https://icra2026-race.roboracer.ai/teams/37.html | past_event_sites/icra2026-race.roboracer.ai/teams_37.pdf | NEW (markdown text was already in 02_github_repos/past_races) |
| https://icra2026-race.roboracer.ai/teams/38.html | past_event_sites/icra2026-race.roboracer.ai/teams_38.pdf | NEW (markdown text was already in 02_github_repos/past_races) |
| https://icra2026-race.roboracer.ai/teams/41.html | past_event_sites/icra2026-race.roboracer.ai/teams_41.pdf | NEW (markdown text was already in 02_github_repos/past_races) |
| https://icra2026-race.roboracer.ai/teams/42.html | past_event_sites/icra2026-race.roboracer.ai/teams_42.pdf | NEW (markdown text was already in 02_github_repos/past_races) |
| https://icra2026-race.roboracer.ai/teams/43.html | past_event_sites/icra2026-race.roboracer.ai/teams_43.pdf | NEW (markdown text was already in 02_github_repos/past_races) |
| https://icra2026-race.roboracer.ai/teams/46.html | past_event_sites/icra2026-race.roboracer.ai/teams_46.pdf | NEW (markdown text was already in 02_github_repos/past_races) |
| https://icra2026-race.roboracer.ai/teams/47.html | past_event_sites/icra2026-race.roboracer.ai/teams_47.pdf | NEW (markdown text was already in 02_github_repos/past_races) |
| https://icra2026-race.roboracer.ai/teams/5.html | past_event_sites/icra2026-race.roboracer.ai/teams_5.pdf | NEW (markdown text was already in 02_github_repos/past_races) |
| https://icra2026-race.roboracer.ai/teams/53.html | past_event_sites/icra2026-race.roboracer.ai/teams_53.pdf | NEW (markdown text was already in 02_github_repos/past_races) |
| https://icra2026-race.roboracer.ai/teams/54.html | past_event_sites/icra2026-race.roboracer.ai/teams_54.pdf | NEW (markdown text was already in 02_github_repos/past_races) |
| https://icra2026-race.roboracer.ai/teams/57.html | past_event_sites/icra2026-race.roboracer.ai/teams_57.pdf | NEW (markdown text was already in 02_github_repos/past_races) |
| https://icra2026-race.roboracer.ai/teams/7.html | past_event_sites/icra2026-race.roboracer.ai/teams_7.pdf | NEW (markdown text was already in 02_github_repos/past_races) |
| https://icra2026-race.roboracer.ai/teams/9.html | past_event_sites/icra2026-race.roboracer.ai/teams_9.pdf | NEW (markdown text was already in 02_github_repos/past_races) |
| https://icra2026-race.roboracer.ai/timeline.html | past_event_sites/icra2026-race.roboracer.ai/timeline.pdf | NEW (markdown text was already in 02_github_repos/past_races) |
| https://iros2026-race.roboracer.ai/competition_rules.html | past_event_sites/iros2026-race.roboracer.ai/competition_rules.pdf | NEW (markdown text was already in 02_github_repos/past_races) |
| https://iros2026-race.roboracer.ai/faq-physical.html | past_event_sites/iros2026-race.roboracer.ai/faq-physical.pdf | NEW (markdown text was already in 02_github_repos/past_races) |
| https://iros2026-race.roboracer.ai/faq.html | past_event_sites/iros2026-race.roboracer.ai/faq.pdf | NEW (markdown text was already in 02_github_repos/past_races) |
| https://iros2026-race.roboracer.ai/index.html | past_event_sites/iros2026-race.roboracer.ai/index.pdf | NEW (markdown text was already in 02_github_repos/past_races) |
| https://iros2026-race.roboracer.ai/multi_car_sim.html | past_event_sites/iros2026-race.roboracer.ai/multi_car_sim.pdf | NEW (markdown text was already in 02_github_repos/past_races) |
| https://iros2026-race.roboracer.ai/orientation_1.html | past_event_sites/iros2026-race.roboracer.ai/orientation_1.pdf | NEW (markdown text was already in 02_github_repos/past_races) |
| https://iros2026-race.roboracer.ai/orientation_2.html | past_event_sites/iros2026-race.roboracer.ai/orientation_2.pdf | NEW (markdown text was already in 02_github_repos/past_races) |
| https://iros2026-race.roboracer.ai/photos.html | past_event_sites/iros2026-race.roboracer.ai/photos.pdf | NEW (markdown text was already in 02_github_repos/past_races) |
| https://iros2026-race.roboracer.ai/race_resources.html | past_event_sites/iros2026-race.roboracer.ai/race_resources.pdf | NEW (markdown text was already in 02_github_repos/past_races) |
| https://iros2026-race.roboracer.ai/race_schedule.html | past_event_sites/iros2026-race.roboracer.ai/race_schedule.pdf | NEW (markdown text was already in 02_github_repos/past_races) |
| https://iros2026-race.roboracer.ai/registration.html | past_event_sites/iros2026-race.roboracer.ai/registration.pdf | NEW (markdown text was already in 02_github_repos/past_races) |
| https://iros2026-race.roboracer.ai/results.html | past_event_sites/iros2026-race.roboracer.ai/results.pdf | NEW (markdown text was already in 02_github_repos/past_races) |
| https://iros2026-race.roboracer.ai/roboracer_resources.html | past_event_sites/iros2026-race.roboracer.ai/roboracer_resources.pdf | NEW (markdown text was already in 02_github_repos/past_races) |
| https://iros2026-race.roboracer.ai/rules.html | past_event_sites/iros2026-race.roboracer.ai/rules.pdf | NEW (markdown text was already in 02_github_repos/past_races) |
| https://iros2026-race.roboracer.ai/timeline.html | past_event_sites/iros2026-race.roboracer.ai/timeline.pdf | NEW (markdown text was already in 02_github_repos/past_races) |
| https://iv2026-race.roboracer.ai/competition_rules.html | past_event_sites/iv2026-race.roboracer.ai/competition_rules.pdf | NEW (markdown text was already in 02_github_repos/past_races) |
| https://iv2026-race.roboracer.ai/faq-physical.html | past_event_sites/iv2026-race.roboracer.ai/faq-physical.pdf | NEW (markdown text was already in 02_github_repos/past_races) |
| https://iv2026-race.roboracer.ai/index.html | past_event_sites/iv2026-race.roboracer.ai/index.pdf | NEW (markdown text was already in 02_github_repos/past_races) |
| https://iv2026-race.roboracer.ai/orientation_1.html | past_event_sites/iv2026-race.roboracer.ai/orientation_1.pdf | NEW (markdown text was already in 02_github_repos/past_races) |
| https://iv2026-race.roboracer.ai/orientation_2.html | past_event_sites/iv2026-race.roboracer.ai/orientation_2.pdf | NEW (markdown text was already in 02_github_repos/past_races) |
| https://iv2026-race.roboracer.ai/race_resources.html | past_event_sites/iv2026-race.roboracer.ai/race_resources.pdf | NEW (markdown text was already in 02_github_repos/past_races) |
| https://iv2026-race.roboracer.ai/race_schedule.html | past_event_sites/iv2026-race.roboracer.ai/race_schedule.pdf | NEW (markdown text was already in 02_github_repos/past_races) |
| https://iv2026-race.roboracer.ai/registration.html | past_event_sites/iv2026-race.roboracer.ai/registration.pdf | NEW (markdown text was already in 02_github_repos/past_races) |
| https://iv2026-race.roboracer.ai/results.html | past_event_sites/iv2026-race.roboracer.ai/results.pdf | NEW (markdown text was already in 02_github_repos/past_races) |
| https://iv2026-race.roboracer.ai/roboracer_resources.html | past_event_sites/iv2026-race.roboracer.ai/roboracer_resources.pdf | NEW (markdown text was already in 02_github_repos/past_races) |
| https://iv2026-race.roboracer.ai/rules.html | past_event_sites/iv2026-race.roboracer.ai/rules.pdf | NEW (markdown text was already in 02_github_repos/past_races) |
| https://iv2026-race.roboracer.ai/timeline.html | past_event_sites/iv2026-race.roboracer.ai/timeline.pdf | NEW (markdown text was already in 02_github_repos/past_races) |
| https://vtc2026-race.roboracer.ai/faq-physical.html | past_event_sites/vtc2026-race.roboracer.ai/faq-physical.pdf | NEW (markdown text was already in 02_github_repos/past_races) |
| https://vtc2026-race.roboracer.ai/index.html | past_event_sites/vtc2026-race.roboracer.ai/index.pdf | NEW (markdown text was already in 02_github_repos/past_races) |
| https://vtc2026-race.roboracer.ai/orientation_1.html | past_event_sites/vtc2026-race.roboracer.ai/orientation_1.pdf | NEW (markdown text was already in 02_github_repos/past_races) |
| https://vtc2026-race.roboracer.ai/orientation_2.html | past_event_sites/vtc2026-race.roboracer.ai/orientation_2.pdf | NEW (markdown text was already in 02_github_repos/past_races) |
| https://vtc2026-race.roboracer.ai/race_resources.html | past_event_sites/vtc2026-race.roboracer.ai/race_resources.pdf | NEW (markdown text was already in 02_github_repos/past_races) |
| https://vtc2026-race.roboracer.ai/race_schedule.html | past_event_sites/vtc2026-race.roboracer.ai/race_schedule.pdf | NEW (markdown text was already in 02_github_repos/past_races) |
| https://vtc2026-race.roboracer.ai/registrants_table.html | past_event_sites/vtc2026-race.roboracer.ai/registrants_table.pdf | NEW (markdown text was already in 02_github_repos/past_races) |
| https://vtc2026-race.roboracer.ai/registration.html | past_event_sites/vtc2026-race.roboracer.ai/registration.pdf | NEW (markdown text was already in 02_github_repos/past_races) |
| https://vtc2026-race.roboracer.ai/results.html | past_event_sites/vtc2026-race.roboracer.ai/results.pdf | NEW (markdown text was already in 02_github_repos/past_races) |
| https://vtc2026-race.roboracer.ai/roboracer_resources.html | past_event_sites/vtc2026-race.roboracer.ai/roboracer_resources.pdf | NEW (markdown text was already in 02_github_repos/past_races) |
| https://vtc2026-race.roboracer.ai/rules.html | past_event_sites/vtc2026-race.roboracer.ai/rules.pdf | NEW (markdown text was already in 02_github_repos/past_races) |
| https://vtc2026-race.roboracer.ai/timeline.html | past_event_sites/vtc2026-race.roboracer.ai/timeline.pdf | NEW (markdown text was already in 02_github_repos/past_races) |
| https://icra2027-race.roboracer.ai/competition_rules.html | icra2027-race.roboracer.ai/competition_rules.pdf | unchanged (source repo has no change since 8 Dec) |
| https://icra2027-race.roboracer.ai/faq.html | icra2027-race.roboracer.ai/faq.pdf | unchanged (source repo has no change since 8 Dec) |
| https://icra2027-race.roboracer.ai/index.html | icra2027-race.roboracer.ai/index.pdf | unchanged (source repo has no change since 8 Dec) |
| https://icra2027-race.roboracer.ai/multi_car_sim.html | icra2027-race.roboracer.ai/multi_car_sim.pdf | unchanged (source repo has no change since 8 Dec) |
| https://icra2027-race.roboracer.ai/photos.html | icra2027-race.roboracer.ai/photos.pdf | unchanged (source repo has no change since 8 Dec) |
| https://icra2027-race.roboracer.ai/race_resources.html | icra2027-race.roboracer.ai/race_resources.pdf | unchanged (source repo has no change since 8 Dec) |
| https://icra2027-race.roboracer.ai/race_schedule.html | icra2027-race.roboracer.ai/race_schedule.pdf | unchanged (source repo has no change since 8 Dec) |
| https://icra2027-race.roboracer.ai/registration.html | icra2027-race.roboracer.ai/registration.pdf | unchanged (source repo has no change since 8 Dec) |
| https://icra2027-race.roboracer.ai/results.html | icra2027-race.roboracer.ai/results.pdf | unchanged (source repo has no change since 8 Dec) |
| https://icra2027-race.roboracer.ai/roboracer_resources.html | icra2027-race.roboracer.ai/roboracer_resources.pdf | unchanged (source repo has no change since 8 Dec) |
| https://icra2027-race.roboracer.ai/rules.html | icra2027-race.roboracer.ai/rules.pdf | unchanged (source repo has no change since 8 Dec) |
| https://icra2027-race.roboracer.ai/timeline.html | icra2027-race.roboracer.ai/timeline.pdf | unchanged (source repo has no change since 8 Dec) |
| https://2027.ieee-icra.org/competitions/ | 2027.ieee-icra.org/competitions.pdf | unchanged |