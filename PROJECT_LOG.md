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

## 16 Dec 2026

- **Procurement-ready final purchase list** (thread "Pick one official dealer for car and spares"). This applies Sd's 16 Dec changes:
  - Removed the USB Mini-B cable, Jetson fan, LiPo bag, Fevikwik, soldering iron, solder, flux, wire stripper, knife and sandpaper.
  - Buy 1 drive battery first.
  - Added the Fastrax FAST615 metric tool set (£20.89).
  - Spare budget is now ₹25,000.
  - Heat-set inserts kept (Sd's card: the RR27-MS1 mounts need them).
  - Net ₹1,83,636 (UK ₹1,23,307 + VESC ₹9,855 + India ₹50,474); total ₹2,08,636.
  - Wheelspin cart https://wheelspinmodels.co.uk/basket/7PRF81yOyR/ (47 lines / 60 items, all in stock).
  - Robu lines re-checked in stock on 16 Dec.
  - File IEEE_ICRA_2027_RoboRacer_Final_Purchase_List.xlsx has 4 sheets, as in Sd's layout. Drive id 1fWzPTkadSA4FMKsksCWl-XnvZrnyE3ik; the 15 Dec version is trashed.
  - Email Doc figures updated.

## 15 Dec 2026

### FINAL IEEE ICRA purchase Excel + 30-page Vehicle Lead Document (team only)
Sd asked for a first-principles rethink of every part and a 30-page document. An independent audit found: 10 A kill relay could not sit in the 60-90 A drive path; no 12 AWG wire; no Traxxas-to-XT60 adapter for the fallback ESC; 7.5 A fuses too big; no compute-pack charge lead; Jetson fan, battery straps missing; TRX1654R not on the official parts list. Fixes: VESC now the Flipsky 6.7 PRO variant with a built-in 300 A anti-spark switch (US$107), relay wired into its switch loop, XT90-S + adapters removed; 12 AWG wire, XT60 plugs and Traxxas adapter added at Wheelspin; 5 A fuses; 2nd XT60/JST lead; fan; straps; TRX1654; trims (7 mm driver, nylocs, jumpers, LED spare, buck converter). Net Rs 1,99,764 (UK 1,21,205 + VESC 9,855 + India 68,704), total Rs 2,34,764. Cart https://wheelspinmodels.co.uk/basket/FWlRMgpF98/ (46 lines, 59 items, GBP 1,204.64). Files in planning/purchasing/traxxas-order-wheelspin-2026-12-14/final/: Final_IEEE_ICRA_2027_RoboRacer_Purchase_List.xlsx (Drive 1J4piVnnyJ-xMhCCPIqmI52Ia5q9tM-MH) and RoboRacer_Vehicle_Lead_Document_TEAM_ONLY_2026-12-15.pdf (30 pages, 11 diagrams, 112 questions; Drive 1McysVw234P7kPrsuaLpf0O3dCkGDBRw-). Earlier approval xlsx and why-each-part PDF superseded (Drive copies trashed).

### Wheel-speed hall sensor: Honeywell SS451A (through-hole) replaces the A1102 chip
Sd asked how the SMD A1102 could be used. Swapped for Honeywell SS451A (Robu Rs 89, in stock): always-on omnipolar switch, 3-24 V so it runs on the STM32's 3.3 V, 3 through-hole legs (solder wires on, no PCB). Wiring pin 1 3.3 V, pin 2 GND, pin 3 to a timer input with pull-up. Net now Rs 1,99,404, total Rs 2,34,404. Wiring figure encoder/RoboRacer_hall_sensor_SS451A_wiring.png (Drive 1ETe0Fvq_jRwnasyDvbGwUD3hBSj6OZxw); approval xlsx Drive 1aCedqTQNOdtiwByoCGTsJov8_tKAfDmV, team PDF 1zSpwr7N69EoFn-7rQVvNbl2hNHtGHo_z (older copies trashed).

### Purchase list for approval v2 (net Rs 1,99,568 + Rs 35,000 spare) and team-only "why each part" PDF
Sd's new rule: net expense at most Rs 2,00,000 plus a fixed Rs 35,000 spare budget. Changes: one 512 GB microSD (team has a 256 GB), lab multimeter/caliper dropped, Robu replaces Flipkart where it stocks the item, one VESC only, one spare Velineon. Cuts: spare servo, spare front diff, steel CV front shafts, 4th pair of arms, 2nd charger, 2nd VESC. Independent review fixes: DRV5032 (duty-cycled, misses pulses) -> Allegro A1102; XT60-to-DC-jack lead (12 V into Jetson risk) -> XT60/JST lead to the Bosch board; 7.5 A blade fuses added; 6854X/6853X/6828X/1834 removed (not in the official 68277-4 parts list) -> CV stub axles 6754 + 6753. Wheelspin cart 42 lines / 56 items GBP 1,206.76 incl VAT: https://wheelspinmodels.co.uk/basket/tDpv6upiPj/ . UK Rs 1,21,417 + VESC Rs 8,657 + India Rs 69,494 = net Rs 1,99,568; total requested Rs 2,34,568. Files: planning/purchasing/traxxas-order-wheelspin-2026-12-14/final/ (approval xlsx, TEAM_ONLY pdf with purpose + "without it" for every line, wiring, kill chain, tyre plan, rule checks, verify list). Drive 02_ORDERS: xlsx 1AzSaY5D7rTNAPK3H2JOHmPcaCB4agr4T, pdf 1_BKKtycNWfMLZhDGMjcYaCHXRxwAd8D5.

### Final purchase list for the college (all checks done)
One workbook: Summary, UK Wheelspin (47 lines/63 items, GBP 1,363.02 incl VAT, cart https://wheelspinmodels.co.uk/basket/eJgDXF1aHg/), VESC import (2x Flipsky FSESC 6.7 PRO, works on 3S), India (53 lines, all in stock), owned kit (2x D435i, URM37, Bosch power board...), tyre plan (6 full sets, 3 grip levels), race-day box, 27 rule/physics/power/data checks. Net Rs 2,23,107 + 35% misc Rs 78,087 = Rs 3,01,194; net is Rs 23,107 over the Rs 2 lakh cap (trim option listed). Fixes: 17 mm wrench did not fit M4 wheel nuts (7 mm drivers added), single tyre pairs replaced by full sets, Mini VESCs rejected (4S minimum).
Files: repo `planning/purchasing/traxxas-order-wheelspin-2026-12-14/final/` · Drive Parts Library 02_ORDERS

### Wheel-speed sensors: where they go on the Slash and how the data flows
The Velineon motor is sensorless and the ESC gives no rpm, so speed comes from hall switches. S1: 4-magnet printed collar on the long front centre driveshaft, DRV5032 hall switch on a bracket on the tub floor 2-3 mm away. S2: magnets in the spur gear face, hall switch on the gear cover (the rear centre shaft is too short for a collar). Pulses go to STM32 timer capture, then UART to the Jetson, which fuses them with the IMU and camera odometry for speed control and traction control. India list v3 swaps the AS5600 for 4x DRV5032 + magnets (India Rs 47,367, project Rs 1,64,282).
Files: repo `planning/purchasing/traxxas-order-wheelspin-2026-12-14/encoder/` · Drive [sensor positions](https://drive.google.com/file/d/17VBT4a_lO18BpSIA2WmXrnqten_2Whfr/view), [information flow](https://drive.google.com/file/d/1BVGjMynPTJxxaZEVimRLNeew_IhyItoT/view), [India list v3](https://drive.google.com/file/d/1IwtEaIZiLfWHFGyzH_uUu-6ukc4VwllD/view)

- **15 Dec 2026 (Pick one official dealer):** Full build BOM v2 inside Rs 1.5 lakh: car + all Traxxas spares/mounts from Wheelspin UK (Rs 1,02,161 = GBP 846.19 ex VAT, 40 lines / 50 items in cart, share link https://wheelspinmodels.co.uk/basket/O2cPOM8szG/), screws/electronics/batteries/tools from India (Rs 41,388), Rs 6,400 buffer; total Rs 1,49,949. Tab 'Full BOM v2 (Wheelspin + India)' in the live spares sheet. Files: planning/purchasing/traxxas-order-wheelspin-2026-12-14/full_bom_v2/.

## 14 Dec 2026

### Final car = Ultimate; spares workbook grouped by how often parts fail
Sd made the Slash 4x4 VXL Ultimate 68277-4 final (Wheelspin UK cart now holds only the car, ~Rs 1.47 lakh landed incl. clearance, leaving ~Rs 3.3k of the Rs 1.5 lakh cap). New spares workbook: G1 breaks every session (Rs 66k), G2 wears over weeks (Rs 1.34 lakh), G3 occasional but race-stopping (Rs 1.57 lakh), G4 our electronics + printed parts (Rs 22.5k); all spares Rs 3.80 lakh, so none fit inside the cap and need extra funds. Cinerigs (duty paid) used where stocked, else Wheelspin landed calc; estimates marked. Also set up the Drive Parts Library + Parts & Purchases Register sheet (master checklist, all parts by price).
Files: repo `planning/purchasing/traxxas-order-wheelspin-2026-12-14/spares_by_failure/RoboRacer_Spares_by_Failure_Group_2026-12-14.xlsx` · Drive [RoboRacer Parts Library](https://drive.google.com/drive/folders/1N-PXNXMyeDEuXcDTHI7lIcSxEwKsa1Yu)

### Budget is Rs 1.5 lakh TOTAL including the car: Ultimate no longer fits
Sd clarified the Rs 1.5 lakh includes the car. Imported Ultimate lands at ~Rs 1.44 lakh (FedEx Rs 15k est + 100.6% duty), leaving ~Rs 6k. Recommended: Slash VX3 68454-4 from Wheelspin (same Low-CG chassis, in stock, ~Rs 1.20 lakh landed) + Rs 21k essential spares from Cinerigs/Robu = Rs 1.41 lakh. Cheapest if it comes back in stock: Cinerigs VXL HD/VX3 at Rs 58-59k duty-paid. Decision card sent to Sd.
Files: repo `planning/purchasing/traxxas-order-wheelspin-2026-12-14/RoboRacer_Car_plus_Spares_within_1.5_lakh_TOTAL_2026-12-14.xlsx` · Drive Quotations folder (same name)

### Spares cut to a Rs 1.5 lakh budget: India first, import only what India lacks
Sd capped spares, hardware and tools at Rs 1.5 lakh (car separate) and asked to use Indian sources. New buy list: Rs 1.41 lakh = Cinerigs Mumbai (authorised Traxxas, duty paid) Rs 50k for 25 parts + Wheelspin UK import in the car's FedEx box Rs 86k for 29 parts India doesn't stock (incl. tyre sets 2 and 3) + generic Robu hardware/tools ~Rs 5k (estimate). Indian dealer prices are about half of a landed import.
Files: repo `planning/purchasing/traxxas-order-wheelspin-2026-12-14/RoboRacer_Spares_Buy_List_1.5_lakh_India_first_2026-12-14.xlsx` · Drive Quotations folder (same name)

### Final call: buy the Slash Ultimate + all spares from one authorised Traxxas dealer (Wheelspin Models, UK)
Funds are open, so we chose on reliability rather than price. Wheelspin Models (Cannock, UK) is on traxxas.com/findadealer, has the Slash 4X4 VXL Ultimate 68277-4 in stock (GBP 559) and stocks every spare on our 6-month list (76 lines, 123 pieces; only the hardware kit is due 17 Dec). It ships abroad without UK VAT. Order is GBP 1,995 ex VAT (about Rs 2.41 lakh), about Rs 5.6 lakh landed with 100.6% duty (HS 9503 00 10 car / 9503 00 91 parts; university not DSIR-registered). We picked the Ultimate over the VXL HD (which is on order, not in stock) because its extra parts carry over to our plate chassis. Ask Wheelspin to remove the TQi transmitter and Link module (ETA risk; we use the FS-i6X). Backup: Cinerigs Mumbai special order.
Files: repo `planning/purchasing/traxxas-order-wheelspin-2026-12-14/` · Drive Quotations folder: [order sheet xlsx](https://drive.google.com/file/d/1TBpvrmZDb5ja9OcmGrbDxAZaYg3fisU5/view), [order brief](https://docs.google.com/document/d/1gSkg5011XX3c1l1i4-MG53dZsYTG5BPy43oDpuFOdp8/edit)

## 13 Dec 2026

### Metal (aluminium) chassis options checked
Every Traxxas option in Report 3 has a plastic main chassis. No aluminium Slash 4x4 chassis is on sale now (the STRC LCG kit is discontinued). The only ready-made aluminium car in our size band is the Losi Tenacity TT Pro (4 mm 6061, 536 x 297 mm), which is mostly discontinued and would cost ~₹1.1-1.2 lakh landed. Recommendation: our own 6061 plate chassis on Slash running gear (Config B).
Files: same sellers doc, section "Update: which options have a METAL chassis?"

### Cheaper genuine sellers for the Slash 4x4 and chassis spares
Only Indian dealers on Traxxas's own dealer locator: Cinerigs / The Stockist, Mumbai (+91 93722 16165). Their Slash 4x4 VXL HD is ₹58,000 and the new Low-CG Slash 4X4 Brushless VX3 (68454-4) is ₹59,000, both sold out now, versus about ₹1.05 lakh to import one (plus transmitter/BIS customs risk). Buy the 6822 tub on Amazon.in (₹3,856). Get other spares in one bundled order (Cinerigs quote first, then a single US eBay seller), with customs at about 50-110%. Report 3 fix: 6788 is the front diff, 6789 is the rear.
Files: repo `cad/06_ready-made-chassis-bases/F_sourcing/genuine-chassis-sellers-2026-12-13.md` · Drive [Genuine chassis sellers - cheaper sources (13 Dec 2026)](https://docs.google.com/document/d/1lAzOR9ybeYH-_AGbvtf3jLOmdCANzi0vyGBBx7YrCOk/edit)

## 12 Dec 2026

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
