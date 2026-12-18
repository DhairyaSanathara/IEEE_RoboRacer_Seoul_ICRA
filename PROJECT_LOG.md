# RoboRacer project log

A running, dated record of everything that happens in our IEEE RoboRacer (ICRA 2027, Seoul) project: what was done, what was decided, and where the files are. Newest entries are at the top.

This log is kept in two places that must match:
- **GitHub:** `PROJECT_LOG.md` in the root of this repo
- **Google Drive:** [Google Doc "RoboRacer project log"](https://docs.google.com/document/d/1Ssu0H_LtzobOs1bA_mz5OX-6evhcax9OA0tb6WvqjRM/edit) in the [RoboRacer folder](https://drive.google.com/drive/folders/1nl92hCcU0z6I5Rw_f9yL-q0RfqgAsei2)

## How to add an entry

1. Add a new entry **at the top of the Log section**, under the right date heading (create the date heading if it isn't there). Use the date in India time.
2. Write 1 to 4 short lines: what happened or was decided, and why if it matters.
3. Add a **Files** line with links: repo path and Drive link. If something is only in one place, say so.
4. Make the same change in **both** this file and the Drive doc, in the same sitting.
5. Upload the work itself to both the repo and Drive before logging it. Files over ~10 MB can't go to Drive through Claude: say "repo only" and why.

Entry template:

```
### Title of what happened
What was done or decided, in plain words.
Files: repo `path/` · Drive [name](link)
```

Repo base: https://github.com/DhairyaSanathara/IEEE_RoboRacer_Seoul_ICRA (links below are relative to `main`).

---

## Log

## 14 Dec 2026

### Winning car pick: CG, fit and edge-case analysis
Ranked the base cars by the car they become after the Report 3 modifications: 1 Slash 4x4 VXL HD 68386-4 (our alu tub v3 plate fits it, Velineon 3500, Extreme HD parts, 72 mm clearance), 2 VX3 68454-4 (LCG tub only ~4 mm lower CG with our kit, 47 mm clearance, plate must be redrawn), 3 Ultimate 68277-4, 4 Fiesta ST Rally (donor only, 15 deg breakover). Estimated CG with full kit: stock ~105 mm, Config B ~93 mm, Config B optimised ~89 mm. Report 3 corrections: rollover used overall width instead of contact track (threshold ~1.0 g, not 1.4 g, for the stock car with our kit); the 85 mm CG target is not reachable as packed (use <=90 mm + 12 mm wider hexes); 50 mm foam ahead of the stock bumper leaves only 6.8 mm length margin. Camera: D435i 150-160 mm high, 60-90 mm behind the bumper face, 10 deg down; tube mast (single plate fails 150 Hz). All 177 hyperlinks compiled.
Files: repo `planning/vehicle/winning-car-analysis-2026-12-13/` · Drive [Winning car analysis folder](https://drive.google.com/drive/folders/1uiJ1ygTSgvPH03jQcXdrbZotLPnLScAr)

## 13 Dec 2026

### India alternatives to the Slash 68386-4: workbook sheet "India alternatives"
Sd asked for every genuine alternative that is available in India. Checked: Cinerigs, Havoc Hobby, MRC Hobbies, CrazyRC, Daddy Drones and Ubuy India (Amazon.in blocks automated browsers).
- No Slash 4x4 is in stock at any Indian dealer.
- In stock today:
  - Slash VX3 68454-4 on Ubuy India: Rs 51,207 plus customs, about Rs 1.14 lakh landed.
  - Ford Fiesta ST Rally BL-2S on Ubuy India: Rs 45,186 plus customs, about Rs 1.01 lakh landed.
  - Losi Baja Rey 1/10 at Havoc: Rs 1,18,750.
- On pre-order at CrazyRC: Fiesta VXL (Rs 83,299) and Fiesta BL-2S (Rs 63,799).
- These fail the rules: Arrma Senton 223S (over 5 kg with the kit), Rustler 4x4, Vorteks, Granite, Raptor R and Baja Rey 2.0.
- The cheapest route is still a Cinerigs backorder (Rs 58-59k).

Files: repo `planning/purchasing/chassis-purchase-2026-12-13/` (xlsx, INDIA_ALTERNATIVES_2026-12-13.md) · Drive chassis purchase folder

### Realistic stock Slash 68386-4 look in Fusion (body on/off) + race car rev F
Sd wanted the car to look like the Traxxas 68386-4 gallery photos. Built in Sd's Fusion (project "RR27 Full Car (Slash 68386-4)"): "RR27 Slash 68386-4 - realistic stock look (body on)" = Slash running gear on aluminium tub v3 + lugged tyres, split-spoke beadlock wheels, tube bumper, skid plate and a short-course body traced from the Traxxas side/front spec photos (516 x 276 mm, 193 mm high; open bed and cab windows; hide the "Body shell" body to see the chassis). Also "RR27 full car rev F" = rev E race car with the same realistic wheels and bumper. Look-alike only, not Traxxas CAD (none is published).
Files: repo `cad/05_rr27-own-chassis/realistic_slash_68386-4/` · Drive chassis purchase folder (RR27_Slash_68386-4_realistic_look.zip, RR27_slash_realistic_overview.png)

### Full car rev E: Slash 68386-4 on the aluminium tub v3, new Fusion project
Built in Sd's Fusion as a new project "RR27 Full Car (Slash 68386-4)": aluminium tub v3 replacing the plastic 6822 tub, Traxxas running gear (our model from the Traxxas drawings; no real Traxxas CAD exists), real maker CAD for the Jetson Orin Nano, Nucleo-F401RE and other electronics, and the RR27 race kit (deck, camera mast, signature box, bumper). Our own plate parts CP01/03/05/06/07 removed. 598 x 298 x 310 mm, inside the size band. Stock motor and servo mounts still to be modelled.
Files: repo `cad/05_rr27-own-chassis/fullcar_revE_alu_tub/` · Drive chassis purchase folder (renders)

### Aluminium tub v3: flat drop-in plate replacing the Slash 4x4 tub, built in Fusion
Sd confirmed the target: a flat aluminium plate with the 6822 footprint and the Traxxas hole pattern, so every 68386-4 part bolts on and only the plastic tub is replaced. v3 = 6061-T6 4 mm plate 310 x 180 mm (29 holes, slots, motor clearance) + 11 aluminium standoffs for the moulded lugs, built in Sd's Fusion (roboraccer, "RR27 aluminium tub v3 - flat drop-in plate for Slash 4x4 (6822)"); DXF exported from Fusion. Shape from the Traxxas drawing + 6822 product photos; same concept as commercial CF Slash 4x4 chassis kits. Positions are estimates: acrylic test fit on the real car before waterjet. Supersedes v1.
Files: repo `cad/05_rr27-own-chassis/alu_tub_v3/` · Drive chassis purchase folder (RR27_AluTub_v3.zip)

### Aluminium tub v1: shape of the real Slash 6822, built in Sd's Fusion
Redrawn to the real tub: 310 x 180 mm (published 6822 spec), layout traced from the Traxxas 68386-4 chassis drawing, 25 mounting holes for the Traxxas parts, 6061-T6 4 mm. Built in Fusion (project roboraccer). Holes are approximate until the real tub is measured; rev0 superseded.
Files: repo `cad/05_rr27-own-chassis/alu_tub_v1/` · Drive chassis purchase folder (RR27_AluTub_v1.zip)

### Aluminium tub (1:1 replacement of Slash tub 6822), preliminary DXF + measuring guide
Sd's decision: the aluminium chassis is a direct copy of the plastic tub, so every Traxxas part bolts on as on the tub. Preliminary DXF (6061-T6 4 mm, 278 x 164 mm, 22 holes, positions estimated) for an acrylic test fit; measuring guide for the real 6822 tub; rev1 after measuring is the waterjet file. The rev D waterjet plates are on hold.
Files: repo `cad/05_rr27-own-chassis/alu_tub_rev0/` · Drive chassis purchase folder (RR27_AluTub_PRELIM_rev0.zip) · [measuring guide](https://claude.ai/artifact/2LrDo81roiYpmKeZfW7z9z)

### Waterjet DXF pack: aluminium chassis plates for the Slash 4x4 VXL 68386-4
Waterjet-ready DXFs (layers CUT + PILOT, mm) from the rev D design: CP01 bottom plate 6061-T6 4 mm (replaces tub 6822), CP02 top deck 3 mm (replaces tie bars 6823), CP06 battery strap 2 mm. Countersinks and the 2 dowel reams are done after cutting. Check the acrylic CP01 on the real bulkheads before cutting metal.
Files: repo `cad/05_rr27-own-chassis/waterjet_revD/` · Drive [chassis purchase folder](https://drive.google.com/drive/folders/1kxSwEWSOFyDtxm70L09-wcCAO6n9ZFF2) (RR27_waterjet_DXF_revD.zip)

### Pitch doc Rev B: bought car as backup base, VXL HD over VX3
Added "Our point of view: the bought car is the backup base": why we buy a full car even though we make our own chassis (backup we can always race, measuring template, cheapest source of running gear and wheels, autonomy starts 15 Jan), how each part moves between the stock tub and our plate, and a base package (VXL HD RTR, spare 6822 tub, spare wheels/tyres, crash spares, about ₹77-79k). Pick changed to Slash 4x4 VXL HD 68386-4 (cheap 6822 tub in India, mature spares, motor clearly passes torque); VX3 only if VXL HD stays out of stock.
Files: repo `planning/purchasing/chassis-purchase-2026-12-13/WHAT_TO_BUY_AND_WHY.md` · Drive [What to buy and why Rev B](https://docs.google.com/document/d/1xrbsLoZEVVIURzZ5CnEpBK0GC95SAS0oR_w4Z-VxL0o/edit)

### Pitch document: what to buy and why
One document to pitch the purchase. It covers: the rules we must meet, how options were scored, the full chassis comparison and why the Slash 4x4 from Cinerigs wins, why the electronics are bought separately, a buy / don't buy list, the budget (about ₹1.2 lakh of POs, about US$2.2k against the US$5k cap), risks, and talking points. Recommendation: Slash VX3 68454-4 (only if KV ≥ 3184 is confirmed, else VXL HD), then our own 6061 plate chassis (Config B).
Files: repo `planning/purchasing/chassis-purchase-2026-12-13/WHAT_TO_BUY_AND_WHY.md` · Drive [What to buy and why](https://docs.google.com/document/d/1xrbsLoZEVVIURzZ5CnEpBK0GC95SAS0oR_w4Z-VxL0o/edit)

### Chassis and parts purchase comparison workbook + laptop folder
Excel workbook with every Report 3 link and new options: 26 full-chassis offers and 74 part offers in 14 categories, each with rule PASS/FAIL (size band, height, mass, torque/KV, 4S), landed INR, weighted score and rank, Verified (Yes/No/Pending), notes, a verification checklist, cost-cap check and a sheet for our own 6061 aluminium chassis with the Slash geometry (Config B). Top picks: Slash 4x4 VXL HD or VX3 68454-4 from Cinerigs (both 85/100), then Config B. New in-band options found: Team Associated Pro4 SC10, Arrma Senton 4x4 223S, Tekno SCT410 2.0 (aluminium kit). Organised folder with manuals, datasheets and design files on Sd's laptop (Downloads\RoboRacer_Chassis_Purchase).
Files: repo `planning/purchasing/chassis-purchase-2026-12-13/` · Drive [Chassis purchase comparison (13 Dec 2026)](https://drive.google.com/drive/folders/1kxSwEWSOFyDtxm70L09-wcCAO6n9ZFF2)

### Metal (aluminium) chassis options checked
Every Traxxas option in Report 3 has a plastic main chassis. No aluminium Slash 4x4 chassis is on sale now (the STRC LCG kit is discontinued). The only ready-made aluminium car in our size band is the Losi Tenacity TT Pro (4 mm 6061, 536 x 297 mm), which is mostly discontinued and would cost ~₹1.1-1.2 lakh landed. Recommendation: our own 6061 plate chassis on Slash running gear (Config B).
Files: same sellers doc, section "Update: which options have a METAL chassis?"

### Cheaper genuine sellers for the Slash 4x4 and chassis spares
Only Indian dealers on Traxxas's own dealer locator: Cinerigs / The Stockist, Mumbai (+91 93722 16165). Their Slash 4x4 VXL HD is ₹58,000 and the new Low-CG Slash 4X4 Brushless VX3 (68454-4) is ₹59,000, both sold out now, versus about ₹1.05 lakh to import one (plus transmitter/BIS customs risk). Buy the 6822 tub on Amazon.in (₹3,856). Get other spares in one bundled order (Cinerigs quote first, then a single US eBay seller), with customs at about 50-110%. Report 3 fix: 6788 is the front diff, 6789 is the rear.
Files: repo `cad/06_ready-made-chassis-bases/F_sourcing/genuine-chassis-sellers-2026-12-13.md` · Drive [Genuine chassis sellers - cheaper sources (13 Dec 2026)](https://docs.google.com/document/d/1lAzOR9ybeYH-_AGbvtf3jLOmdCANzi0vyGBBx7YrCOk/edit)

### Lab photo additions undone (Sd's request)
Sd asked to keep the reports as they were and keep the 20 lab photos out of the team's shared folders. Removed the photo sections from Reports 3, 4 and 6 (back to 38, 36 and 33 pages), took the photos out of the chassis knowledge base and its register, and out of this repo. The photos stay only in Sd's own Drive folder.
Files: repo `planning/reports/` (restored) · Drive [Report 3 folder](https://drive.google.com/drive/folders/1ce5l8CC9ZdYFHw52V7PHIzQEuqE-uIk5), [Reports 4-7 folder](https://drive.google.com/drive/folders/1Bhih1YAdgHYzf6TKgni7X8QujoLTNqJz)

### Reports 4–7, Report 3 Rev 1.1 and a 1–7 alignment review (for Samarth's proofreading)
Applied the team's final decisions from the Research 3 TEAMDISCUSSION tab: one Slash first, Config A then custom Config B, A/B comparison, second car decided at V4. Report 3 Rev 1.1 fixes Samarth's corrections (VESC 120 A burst, IMU rigid with the camera and not isolated, 4WD is our choice, exact size band 266.4–325.6 mm) and adds the PO-01–07 list (₹1.03–1.27 lakh), phases and new gates V0–V6.
New reports: R4 Jetson autonomy software (BFMC Brain teardown, upgrade backlog, CNN vs classical vision), R5 STM32 firmware and who controls what (VESC current limit as torque proof, 100 ms deadman, 3-layer kill chain), R6 lab track (layout B3 + six validation modules, about ₹1.4–1.6 lakh), R7 hard testing (A/B statistics, kill-chain and torture tests, gate evidence matrix). The alignment review lists errata for R1/R2 and 14 open items.
Files: repo `planning/reports/` (report3-vehicle-development/…Rev1.1.pdf, report4-autonomy-software/, report5-embedded-control/, report6-lab-track/, report7-testing-validation/, alignment-review-reports1-7/) · Drive [Reports 4-7 and alignment review](https://drive.google.com/drive/folders/1Bhih1YAdgHYzf6TKgni7X8QujoLTNqJz) + [Report 3 (ICRA 2027)](https://drive.google.com/drive/folders/1ce5l8CC9ZdYFHw52V7PHIzQEuqE-uIk5); PDF copies in the Research3 folder

## 12 Dec 2026

### Report 3: Vehicle Development Dossier (Car1 test mule to Car2 race chassis)
33-page PDF in the style of Reports 1 and 2, built from the Research 3 brief after reading the whole team Drive folder (car_1 544 files, car_2 164 items, Research1/2/3), the BFMC repos and organiser sources. Key calls: Car1 (Reely Deathwatcher EVO, 1:10 on-road 4WD) is a software/electronics mule only until 1 Feb; Car2 = own plate chassis on bought Slash 4x4 running gear, buy a complete Slash now; Velineon 3500 + VESC so the torque rule is provable (QuicRun can't be current-limited); 3S drive + separate 2S compute pack; 6061 bottom plate for v1; no aero, no in-house composites. Lists conflicts with the tinkering paper and organiser questions. For team proofreading.
Files: repo `planning/reports/report3-vehicle-development/` · Drive [Report 3 (ICRA 2027) folder](https://drive.google.com/drive/folders/1ce5l8CC9ZdYFHw52V7PHIzQEuqE-uIk5) · [PDF in Research3 folder](https://drive.google.com/file/d/1lGdp7rH6rbrKvHQfCUWzRM6CH8oj-eHp/view)

### Team chassis knowledge base in Drive (document control)
All chassis work so far (BFMC reference, ready-made bases, Slash model, acrylic prototype, rev D 3D master, plate chassis pack, sourcing, plans, and 7 superseded designs) organised into the team Drive folder car_2 with a numbered folder tree, file names `RR27-CH-<pkg>-<NN>_<TYPE>_<Title>_Rev<X>_<date>`, status tags, a README per package, a master document register + revision log (RR27-CH-001), and a rules summary (RR27-CH-010-04). Big BFMC native CAD exports (~450 MB) wait on Sd's PC for one drag-drop into package 100.
Files: repo `docs/drive-chassis-kb/` · Drive [car_2 chassis knowledge base](https://drive.google.com/drive/folders/1gVjPzwWkUM0lfqFwxzfNoSQbkUclKENP) · [README RR27-CH-000](https://docs.google.com/document/d/13DUCdnNrNFzv47radzG2WuPpW3WZWU-mm_z-T-Pm0rc/edit) · [Register RR27-CH-001](https://docs.google.com/spreadsheets/d/19xmHdix7XzSMcmJ8LqKEgug90Gtz3VU6Diqxi3SwjGc/edit)

### Acrylic prototype assembly guide + 3D viewer
Build guide for the acrylic prototype: what each laser-cut piece is, where it goes and why (first principles), full screw/standoff/insert shopping list with sizes, 8 build steps with 3D pictures (plus a bench step 0 for screws CP02 would block), wiring, tests to run and acrylic tips. Also a rotatable 3D viewer (build steps + explode slider) and STLs for the 7 printed parts.
Files: repo `cad/05_rr27-own-chassis/acrylic_laser_v1/prototype_guide/` · Drive [Prototype assembly guide folder](https://drive.google.com/drive/folders/1RztKRQmZkYE9aXBOJuhr0_1QI69qffvx) · Claude Doc https://claude.ai/artifact/YXn2DHddFnhvquLACEqqAP · 3D viewer https://claude.ai/artifact/SYyaxA47fw4UuaKQ8rwe4w

### Complete chassis cut file (one DXF)
All 13 acrylic plates once each, cut lines only, real size in mm, on one 528 x 672 mm sheet.
Files: repo `cad/05_rr27-own-chassis/acrylic_laser_v1/cut_only/RR27_COMPLETE_CHASSIS_CUT.dxf` · Drive [RR27 acrylic laser-cut DXF pack v1](https://drive.google.com/drive/folders/1nxlwpjzQht8Kcp0gB8NRHqcvT9tUif5q)

### Cut-only DXF for every acrylic plate
Same as the CP01 file for all 13 laser plates (one red CUT layer, no engraving, 1:1 mm), one file each plus all parts on one 3 mm sheet (565 x 670 mm, mast twice to glue into 6 mm).
Files: repo `cad/05_rr27-own-chassis/acrylic_laser_v1/cut_only/` · Drive [RR27 acrylic laser-cut DXF pack v1](https://drive.google.com/drive/folders/1nxlwpjzQht8Kcp0gB8NRHqcvT9tUif5q) (RR27_cut_only_DXF.zip, RR27_ALL_PARTS_3mm_CUT_ONLY.dxf)

### CP01 bottom plate, cut-only DXF
Just the bottom plate with no engraving: outline + all holes/slots, 260 x 164 mm, 3 mm acrylic.
Files: repo `cad/05_rr27-own-chassis/acrylic_laser_v1/RR27_CP01_bottom_plate_CUT_ONLY.dxf` · Drive [RR27_CP01_bottom_plate_CUT_ONLY.dxf](https://drive.google.com/file/d/1GB9aeEgljZluvdChzev5vEeTT1dbz9Pd/view)

### Project log started
This log was created in GitHub and Drive and backfilled from all earlier work. From now on every piece of work gets an entry here. Missing items were also uploaded: the HPC readiness plan and India buy list into the repo, and the LiDAR pros and cons answer into both places.
Files: repo `PROJECT_LOG.md`, `cad/05_rr27-own-chassis/plan/`, `docs/answers/2026-12-11-lidar-pros-and-cons.md` · Drive "RoboRacer project log", [LiDAR pros and cons (11 Dec 2026)](https://docs.google.com/document/d/1122ESmUb1EQL-CZSy7qHx3bT-X7jvxcLD39mtNc3Ais/edit), final DXF preview PNG added to the acrylic folder

### Final single DXF for the acrylic chassis
Sd asked for one file to just cut. All plates are now in one DXF, `RR27_FINAL_acrylic_3mm_ALL_PARTS.dxf`: 3 mm acrylic, sheet at least 565 x 670 mm, mm at 1:1. Red = cut, blue = fill-engrave names, green = line-engrave part outlines. Engrave first, then cut. The camera mast is cut twice and glued to make 6 mm.
Files: repo [`cad/05_rr27-own-chassis/acrylic_laser_v1/`](cad/05_rr27-own-chassis/acrylic_laser_v1/) (commit 3cb1af0) · Drive [RR27_FINAL_acrylic_3mm_ALL_PARTS.dxf](https://drive.google.com/file/d/17fMgV8zb4I1vq8lIyT9ZOE5UpO519yEO/view), folder [acrylic laser](https://drive.google.com/drive/folders/1nxlwpjzQht8Kcp0gB8NRHqcvT9tUif5q)

### Acrylic laser-cut DXF pack v1 (new, simpler direction)
Sd said the detailed Fusion work was not what was wanted, and chose to laser-cut the chassis in acrylic now as a mock-up to place all parts, with part names engraved. Pack has every flat plate (CP01, CP02, CP06, CP08, CP09 mast, CP11a-f signature box, CP12, CP15), sheets per thickness, plus an all-in-3 mm set and a preview PDF. Motor mount, servo blocks, mast feet, IMU cradle and encoder bracket stay 3D-printed.
Files: repo [`cad/05_rr27-own-chassis/acrylic_laser_v1/`](cad/05_rr27-own-chassis/acrylic_laser_v1/) (commit 7cec0bf) · Drive folder [acrylic laser](https://drive.google.com/drive/folders/1nxlwpjzQht8Kcp0gB8NRHqcvT9tUif5q) (zip + preview PDF)

## 11 Dec 2026

### Full car CAD rev D: makers' real 3D models
Fusion design "RR27 final car rev D - real maker models" uses the makers' own STEP files for the Waveshare Jetson carrier (holes 92 x 58 M2.5) and Arducam OV9281 cameras (34 x 34 confirmed). Nucleo rebuilt from ST's board files (3 holes). 0 clashes. Still placeholder shapes: Orin module (needs NVIDIA sign-in), camera HAT, VESC, IMU board, LiDAR.
Files: repo [`cad/05_rr27-own-chassis/finalcar_revD_real_maker_models/`](cad/05_rr27-own-chassis/finalcar_revD_real_maker_models/) (a02a89e) · Drive [rev D folder](https://drive.google.com/drive/folders/1IOUehb8cKLJL3GdwmxqyvuW13Q4UlIBL)

### Full car CAD rev C: race ready, everything mounted
"RR27 final car rev C - race ready" in Fusion: cameras, Jetson, STM32, IMU and wiring all mounted with standoffs and screws. 598 x 298 x 310 mm, about 3.9 kg, 0 clashes. LiDAR and rear cameras are a hidden optional group, so the race config is camera-only. Fixed the see-through rendering in the Fusion builder.
Files: repo [`cad/05_rr27-own-chassis/finalcar_revC_race_ready/`](cad/05_rr27-own-chassis/finalcar_revC_race_ready/) (106c9d8, 65830cf) · Drive [rev C folder](https://drive.google.com/drive/folders/18TxLVKAmVmGcHqHropo1omZ8qf-boG_k)

### Full car CAD rev B: lead's camera-only architecture
Built to the team lead's report: front stereo pair (2 x OV9281, 120 mm baseline, hardware sync), isolated BMI088 IMU, wheel encoder, Jetson Orin Nano 8 GB + STM32 on a carbon deck, rear signature box, soft front foam, kill switch, with space, power and wiring reserved for a LiDAR and rear cameras.
Files: repo [`cad/05_rr27-own-chassis/fullcar_revB_camera_only/`](cad/05_rr27-own-chassis/fullcar_revB_camera_only/) (f5d9dca) · Drive [rev B folder](https://drive.google.com/drive/folders/1cLoAkv1s_aVlVtbqbbOK3xDfZA4Kkx-D) (the 8 MB zip is repo only)

### LiDAR pros and cons answered
LiDAR is accurate and proven but sees ramps as walls, is costly and has no colour. Recommendation: camera-first (stereo + IMU), optionally a cheap 2D LiDAR as a flat-section safety layer, keep ultrasonics. The lead then chose camera-only for now with LiDAR space reserved.
Files: repo [`docs/answers/2026-12-11-lidar-pros-and-cons.md`](docs/answers/2026-12-11-lidar-pros-and-cons.md) · Drive [LiDAR pros and cons doc](https://docs.google.com/document/d/1122ESmUb1EQL-CZSy7qHx3bT-X7jvxcLD39mtNc3Ais/edit)

### HPC readiness plan for an industrial-grade chassis
Plan for using the Ahmedabad University HPC (SolidWorks, Fusion) to build a manufacturing-grade chassis. Needs from our side: remote access (Claude Code on the HPC), university and licence sign-off, a real Slash measured with calipers, one manufacturer contact. Gates: review 5 Feb, tested prototype + priced BOM 15 Mar, frozen race batch 26 Apr 2027. Includes a priced car 1 buy list from Indian shops (~Rs 59k, about the same as a complete Slash).
Files: repo [`cad/05_rr27-own-chassis/plan/`](cad/05_rr27-own-chassis/plan/) · Drive [HPC readiness plan doc](https://docs.google.com/document/d/1hXXjLhnNA6cAn9FObU9Jy159G-HVlZUtcAJzQPTMzm8/edit), [buy list sheet](https://docs.google.com/spreadsheets/d/1uxba27Bb9ftEVI-IGKKu0dWPLTf4v8A-1CLErXGoE08/edit)

### Knowledge base recrawl: 327 PDFs + organiser profiles
Every RoboRacer web page saved as PDF (327 files) with a coverage list mapping each URL to its file, plus profiles of 24 organisers and faculty with Scholar links and 100 paper briefs. Also in Sd's Downloads as RoboRacer-Official-Websites-2026-12-11.
Files: repo [`knowledge-base/`](knowledge-base/) (0a5a18a) · Drive [Knowledge base folder](https://drive.google.com/drive/folders/1PpXtB7ZkzoaoV2yj16-H9uqQc8WoZFra), [coverage list](https://docs.google.com/document/d/1D88nIrOpt4pehSsDHgEoYkmHdgKwqGVNgjNik-LqMLo/edit), [organiser profiles](https://docs.google.com/document/d/1N-FPrCcaAD1MQ5OLAZU_vLvnLMOYBS6MwXna7a3Jc3A/edit) (Drive has the key PDFs, not all 327)

### Lab test track plan
Three layouts to build in the lab: A 8 x 6 m (17.6 m lap, ~Rs 15k), B 12 x 8 m (29.4 m lap, ~Rs 23k, recommended), C 20 x 10 m with split and bridge (~Rs 39k). Walls of 30 cm yellow sunpack with black stripes, plywood ramp modules, Indian BOM. Waiting on the lab's real size.
Files: repo `docs/track/` in [PR 2](https://github.com/DhairyaSanathara/IEEE_RoboRacer_Seoul_ICRA/pull/2) (open, needs merge) · Drive [track doc](https://docs.google.com/document/d/14cQRjsNEyzTKyRFTgvetQH_MiVgSRWf_OpBNUd26Q48/edit), [drawings PDF](https://drive.google.com/file/d/1gEbPXy_7Q0XNV9azC3KveJFYBKdk7XkQ/view)

### Research paper survey
91 autonomous racing papers in 12 topics with briefs, 15 must-reads and a reading order. Start from the ETH ForzaETH stack; UPenn's 2026 3D-track paper matters for ramps. Camera-only localisation is our biggest risk because little literature covers it.
Files: repo `docs/research/` in [PR 1](https://github.com/DhairyaSanathara/IEEE_RoboRacer_Seoul_ICRA/pull/1) (open, needs merge) · Drive [survey doc](https://docs.google.com/document/d/1_4FKBpuaJxoYMvmxspXORbV1Hb0quNakpKcH1dhOL68/edit)

## 10 Dec 2026

### Team voice note and planning session
Team voice note turned into actions: hardware on hand (Jetson Nano, D435, QuicRun 1800KV, F401RE), roles, the Sat 12 Dec meeting, knowledge-base asks. Planning board photos written up as the registration process and corrected vehicle spec checklist. Finding: the QuicRun 1800 KV fails the torque rule (minimum ~3,200 KV); the Jetson Nano can't run ROS 2 Jazzy.
Files: repo [`planning/voice-note-2026-12-10/`](planning/voice-note-2026-12-10/), [`planning/planning-session-2026-12-10/`](planning/planning-session-2026-12-10/) · Drive [Planning session folder](https://drive.google.com/drive/folders/1v12UFm-R1xCTgx0rsrTNJshUWqKh9Q0j)

### Slash 4x4 chassis CAD community search
No public full Slash 4x4 / LCG chassis CAD exists anywhere; only partial parts. Plan: buy and measure or scan a 6822/7421 tub.
Files: repo `cad/06_ready-made-chassis-bases/` (81878f4) · Drive [Chassis base doc](https://docs.google.com/document/d/1Ozx_aSZ77kbqgKoevvv2TRyrMYiL-ONJc28tpzO_UxU/edit)

## 9 Dec 2026

### Team GitHub repo set up
Private repo created by Sd and filled with all team files (CAD, sim code, docs, knowledge base, planning, media), with Git LFS for big files. Rule: everything lives in both the repo and Drive.
Files: repo root (a0e0993) · Drive ["GitHub repo index" doc](https://docs.google.com/document/d/19E2jt6wpGqTxb2a7sQvywz3QMErQmQgN-P5N9hoMERY/edit)

### Knowledge base v1
310 files: official sites, 57 f1tenth repos rated, datasheets, design reference, BFMC stack. Found ICRA 2026 stats (18 of 29 cars ran a Velineon, 22 a VESC, 22 a Hokuyo).
Files: repo [`knowledge-base/`](knowledge-base/) · Drive [Knowledge base folder](https://drive.google.com/drive/folders/1PpXtB7ZkzoaoV2yj16-H9uqQc8WoZFra)

### Official ICRA 2027 rules live: master plan written
Event site went live: only a 3D off-road track, race days 25 to 28 May 2027, registration about 4 Feb to 18 Apr 2027 (needs an autonomous video and priced hardware list). Size band 266-326 mm wide, 511-625 mm long, max 5 kg, signature box required. Our BFMC car fails the size band, so it becomes the development car.
Files: repo [`planning/master-plan/`](planning/master-plan/) · Drive [master plan doc](https://docs.google.com/document/d/1FVT4zieXAeRnQ0x0knkSz_de4xvs8NrLs5t5LlbfkYY/edit)

### Own chassis: detailed Slash model, plate chassis rev A, ready-made bases
Detailed Traxxas Slash 4x4 VXL reference model (233 parts) in Fusion plus a spares list. Sd chose a plate chassis on bought Slash parts; rev A manufacturing package made (estimated positions, not to be cut until measured). Ready-made bases shortlisted: Slash 4x4 + F1TENTH deck + TUM mounts. Cheaper Chinese chassis compared: only the Remo 1025 is Slash-size.
Files: repo [`cad/05_rr27-own-chassis/`](cad/05_rr27-own-chassis/), [`cad/06_ready-made-chassis-bases/`](cad/06_ready-made-chassis-bases/) · Drive [Chassis base folder](https://drive.google.com/drive/folders/1-uhhPtUBtfH5jvxQnDf3Xy4-WV5y64L3)

## 30 Nov 2026

### Camera + ultrasonic winning strategy
The lead ruled out LiDAR. New plan: ZED VIO, depth turned into a virtual scan with slope-aware ground removal, 2.5D height map so ramps aren't obstacles, ultrasonics for blind spots and safety.
Files: repo [`planning/strategy/`](planning/strategy/) · Drive [how we win (camera + ultrasonic)](https://docs.google.com/document/d/15GOZrqYd2ftUJ9_zjAgeIUF0-oZ0R8ja4JZqRv_DOCY/edit)

### Team's real BFMC car CAD, rev B and race car v1
Sd uploaded the team's real CAD (BFMC 2026 car by team Odysiix). Rev B kept the real mesh and only added RoboRacer parts. Race car v1 / v1.1: BFMC chassis, 85 mm printed wheels on stock hubs, single-part printed mounts, 4 HC-SR04 ultrasonics. Built and saved in Fusion.
Files: repo [`cad/01_bfmc-odysiix-original/`](cad/01_bfmc-odysiix-original/), [`cad/04_icra2027-car-revB-and-race-car-v1/`](cad/04_icra2027-car-revB-and-race-car-v1/) · Drive [Odysiix Car Designs folder](https://drive.google.com/drive/folders/1WIHAfb-GtBnE-y2tYvuiTbZmyGHFZxG2)

## 28 Nov 2026

### CAD recreation of the team car from a screenshot
First estimate of the team car from one Fusion screenshot. Superseded on 30 Nov by the real CAD.
Files: repo [`cad/03_team-car-recreation/`](cad/03_team-car-recreation/)

## 11 to 12 Nov 2026

### ICRA 2027 is a 3D off-road race: 3D sim and terrain-aware stack
Built a 3D-terrain simulator, terrain-aware race stack and learned driver (pure Python). 228 test runs: clean time trials 5/6 for both the stack and the ML driver; four-car races still have contact.
Files: repo [`software/sim3d/`](software/sim3d/) · Drive [Simulation folder](https://drive.google.com/drive/folders/1LwbTbk6Vx1YzMgimyBuLNM4JfSXZVS-w)

### Car race-proofed against past winners
Robustness layer, ML driver v2 and stress gates added to the 2D sim and race stack. The car now overtakes (15 of 18 passes, no contact).
Files: repo [`software/sim2d-and-ros2/`](software/sim2d-and-ros2/), [`docs/how-we-win.md`](docs/how-we-win.md) · Drive [how we win doc](https://docs.google.com/document/d/1udbmRmGcFyCYBT9IMwsS6QBUqwKjH5s37LyvpKW_Kms/edit)

### Sd's Ubuntu laptop set up
Upgraded to Ubuntu 24.04.5, ROS 2 Jazzy + Gazebo installed (ROS moved to /home because the root partition is 19 GB). Gazebo race sim runs without crashing after fixes made on the laptop (not yet merged into the repo copy). Open: race_monitor reports a bogus first lap.
Files: laptop `~/roboracer` · Drive [Ubuntu setup log](https://docs.google.com/document/d/1Q5iZjBboof58yGPaCdUU1aUd3n42RYmDRrW4VK3Q9Zs/edit)

### Drive folder set up
RoboRacer folder created in Drive to hold all project docs.
Files: Drive [RoboRacer folder](https://drive.google.com/drive/folders/1nl92hCcU0z6I5Rw_f9yL-q0RfqgAsei2)

## 10 Nov 2026

### First simulation and 3D-printed chassis parts
2D race simulator, ROS 2 + Gazebo workspace and ML driver built; first test videos. 3D-printed chassis parts and full BOM down to the screws.
Files: repo [`software/sim2d-and-ros2/`](software/sim2d-and-ros2/), [`cad/02_deck-v0-nov2026/`](cad/02_deck-v0-nov2026/), [`docs/chassis-README.md`](docs/chassis-README.md) · Drive [Chassis folder](https://drive.google.com/drive/folders/1p6PAOCo5bBBhb_Z8FGqTbauZqqVoaI6Y)

## 7 Nov 2026

### Project started: team bible
Goal: build our own car and win IEEE RoboRacer at ICRA 2027 on the first attempt, with a team of 3. Wrote the team bible: rules, top teams, system architecture, algorithms and a 1,000-hour plan. Registration not open yet at the time.
Files: repo [`docs/team-bible.md`](docs/team-bible.md) · Drive [Team Bible](https://docs.google.com/document/d/1M9m7SZGUvuqyhdnvGXeflfG0A3id5URGSrpgXb3GF7M/edit)
