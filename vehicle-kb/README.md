# RR27 Vehicle Knowledge Base — START HERE

Everything about the **physical car** for IEEE RoboRacer ICRA 2027 (Seoul), from the base Traxxas Slash down to every screw, insert, connector and socket. One folder per part, one master register, one ID per item. Owner: Vehicle Engineering (chassis, suspension, CAD, drivetrain). Built 18 Dec 2026.

**Drive copy:** [00 RR27 Vehicle KB - START HERE](https://docs.google.com/document/d/1KunlchwvAw6tGZEQCAQ1RU9L1HIZU6Dv_t-eIYPLEyM) and folder [05_VEHICLE_KB](https://drive.google.com/drive/folders/1uRRZxJ53XXj7cvBizqdcgoEVMN-4MgrH) (one zip per system + register + gaps doc) in *RoboRacer Parts Library*.

![RR27 car, SolidWorks stage 2, body off](00_REGISTER/img/body_off_iso_front.png)

**198 items · 245 files (CAD, drawings, datasheets, images) · 142 items with an open gap.**

## 1. Where to look first
| I want to… | Go to |
|---|---|
| See every part in one table (filter by system, status, gaps) | [`00_REGISTER/RR27_Vehicle_Master_Parts_Register_2026-12-18.xlsx`](00_REGISTER/RR27_Vehicle_Master_Parts_Register_2026-12-18.xlsx) (also `.csv`, and the live Google Sheet [RR27 Vehicle Master Parts Register](https://docs.google.com/spreadsheets/d/11OQ8Xg24mgri-FdQSPtSCAfmAtUi1rVGfit16y_nFf0)) |
| Know what is still missing (no CAD, no datasheet, not bought, not measured) | [`00_REGISTER/GAPS_AND_VERIFY.md`](00_REGISTER/GAPS_AND_VERIFY.md) |
| Know how many screws / inserts / dowels the car needs | [`00_REGISTER/RR27_fastener_rollup.csv`](00_REGISTER/RR27_fastener_rollup.csv) and the "Fastener roll-up" sheet |
| Print something | [08 Printed mounts](08_printed-mounts/README.md): status `PRINT-NOW` = safe today; STL + STEP + 3MF + SolidWorks + preview image in each folder |
| Send a part to a machinist or laser shop | [09 Machined, carbon and laser-cut](09_machined-cf-laser/README.md) |
| Find a datasheet | the part's `datasheet/` folder or its PART.md "Links" (maker PDFs that the cloud could not download are linked) |
| Add or change a part | [`00_REGISTER/HOW_TO_USE.md`](00_REGISTER/HOW_TO_USE.md) |

## 2. Systems
| System | Items |
|---|---|
| [01 Chassis and structure](01_chassis-structure/README.md) | 13 |
| [02 Suspension and steering](02_suspension-steering/README.md) | 14 |
| [03 Drivetrain](03_drivetrain/README.md) | 12 |
| [04 Wheels, tyres and bearings](04_wheels-tyres-bearings/README.md) | 4 |
| [05 Power, motor control and safety](05_power-motor-control/README.md) | 13 |
| [06 Wiring and connectors](06_wiring-connectors/README.md) | 8 |
| [07 Compute and sensors](07_compute-sensors/README.md) | 12 |
| [08 Printed mounts (RR27-M)](08_printed-mounts/README.md) | 52 |
| [09 Machined, carbon and laser-cut parts](09_machined-cf-laser/README.md) | 19 |
| [10 Body, bumper and aero](10_body-aero/README.md) | 11 |
| [11 Fasteners, inserts and hardware](11_fasteners-hardware/README.md) | 26 |
| [12 Tools, consumables and raw material](12_tools-consumables/README.md) | 14 |

## 3. IDs (one scheme, no new numbering)
- **RRP-NNN**: anything we buy, get in the Slash kit, already own, or a standard part. Same numbers as the Drive *RoboRacer Parts Library* (RRP-001 = the car, RRP-002..096 from the 16 Dec real-parts collection, RRP-097+ added 18 Dec).
- **RR27-M-NN[a-e]**: our mounts and brackets (SolidWorks car, mount standard RR27-MS1). A letter = a part of a set or a fixed revision (M-38 → M-38b).
- **RR27-IMUB-xx**: laser-cut acrylic IMU base plates. **RR27-AERO-NN**: aero shell study.
- The chassis document numbers **RR27-CH-xxx** (team Drive *car_2*) are document/package numbers, not part numbers; they stay as they are.

Each part folder: `PART.md` (spec, status, files, links, buying, fasteners, VERIFY) + `cad/` + `drawing/` + `datasheet/` + `images/` (only the subfolders that have files).

## 4. Status codes
| Code | Meaning | Items |
|---|---|---|
| `OWNED` | Team already has it | 6 |
| `IN-KIT` | Comes fitted in the Slash 4x4 VXL Ultimate (68277-4) | 44 |
| `ON-LIST` | On the 16 Dec FINAL purchase list, not bought yet | 56 |
| `NOT-ON-LIST` | Needed but NOT on the purchase list yet (gap: add or confirm in stock) | 13 |
| `PRINT-NOW` | Our design, checked, print it now (Drive PRINT NOW 17 Dec 2026) | 14 |
| `MEASURE-FIRST` | Our design, print after measuring the real part (sizes from listings) | 13 |
| `WAIT` | Our design, touches the real Slash, wait for the car / calipers | 16 |
| `MAKE` | Our design, machine / cut / bond (not printed) | 15 |
| `STUDY` | Design study, not frozen | 5 |
| `BENCH-ONLY` | Valid part for bench tests only, not on the race car | 4 |
| `WITHDRAWN` | Do not make or use (kept for history) | 7 |
| `OPTION` | Optional / recommended, not decided | 5 |

CAD quality: A maker model or our design · B 3rd-party model of the real part · C our envelope from the datasheet · S ISO standard part · D **no CAD, measure the real part** (all 48 Traxxas parts: Traxxas publishes no CAD).

## 5. Rules for this knowledge base
1. **Authority for dimensions:** design-lead package sheet "1 Master dims" ([Drive](https://drive.google.com/drive/folders/1Q7QKIGpP9W8L84Fq5vauheSFLKKS3x8z), repo `planning/vehicle/design-lead-package-2026-12-16/`, PR #15). Physical truth beats everything: if calipers disagree, fix Master dims first, then the CAD, then this register.
2. **Authority for buying:** the 16 Dec FINAL purchase list ([Drive 02_ORDERS](https://drive.google.com/drive/folders/142vBieDCU4lHDYOJecdTNfu5vif0dDdn)). Prices here are copied from it for planning; order from the list.
3. **Never delete.** Superseded parts stay with status `WITHDRAWN` and a pointer to the replacement.
4. **One part, one folder, one ID.** New revision of our part = new letter (M-38 → M-38b), old one marked `WITHDRAWN`.
5. Regenerate after any change: edit `tools/kbdata.py`, run `tools/build_kb.py` and `tools/mk_index.py` (see HOW_TO_USE).

## 6. Not on the purchase list but needed (13)
| ID | Item | Why |
|---|---|---|
| RRP-071 | USB cables: D435i USB-C (x2), STM32 Mini-B (ferrite) |  Sd removed the USB Mini-B cable 16 Dec. Short D435i USB-C cables are in the spare-budget plan. |
| RRP-122 | Carbon square tube 20 x 20 x 2 mm (camera mast + bar stock) | M-26b mast 80 mm + M-26c bar 88 mm. Fallback 6061 tube 20 x 20 x 1.5. Structural verdict: CF spine 502 Hz, 58  |
| RRP-123 | Aluminium 6061-T6 plate 2 mm + 10-20 mm block stock | FSESC plate M-37a (case runs 60-85 C, no plastic under it), mast foot, clamp block, rear camera bracket. NOT o |
| RRP-124 | Carbon fibre plate 3 mm (deck), 2 mm (box walls) | Deck M-31 and signature box walls. Purchase list has an ACRYLIC deck (Rs 1,800): decide CF vs acrylic. CF Tg ~ |
| RRP-117 | Steel dowel pin 3 x 8 mm (ISO 8734 / ISO 2338 m6) | Mount standard RR27-MS1: every removable mount = 2 thumb screws + steel dowels (M-33, M-35b, M-26a, M-27a, M-1 |
| RRP-118 | Metal compression sleeve 3.2 ID x 5 OD x 4 mm | Pressed into M-26e camera holes so the PETG cannot creep and tilt the camera. NOT on the purchase list (cut fr |
| RRP-119 | Countersunk screw ISO 10642 M3 x 12 | M-38b rear corner under the receiver tray. RRP-090 covers M3x10 only. |
| RRP-120 | Socket head cap screw ISO 4762 M3 x 30 | M-26e clamp into the camera bar (2), M-11b bench clamp (2). Longest in the 081-089 set is M3x25. |
| RRP-121 | Socket head cap screw ISO 4762 M2 x 6 + M2 heat-set insert | BFMC power board on M-12b (3 holes from the BFMC CAD, VERIFY on the real board). M2 inserts are in the RRP-096 |
| RRP-126 | Neodymium disc magnet 10 x 3 mm (body posts) | Magnetic body posts M-25a/b (no holes in the shell). Only 6x2 magnets are on the list. |
| RRP-131 | Washer large M3, 9 mm OD (ISO 7093) | Mount standard: clamp M3 at 0.4 N.m on 9 mm washers (M-33, M-36). RRP-094 is the small 7 mm washer. |
| RRP-132 | Socket head cap screw ISO 4762 M3 x 6 | Cable clips M-06 (12), antenna holder M-07, URM37 board (4). Not in the RRP-081..089 set. |
| RRP-133 | Socket head cap screw ISO 4762 M2.5 x 12 | Split magnet collar M-17b (2 per pair). |

Also: the car needs about **27 M3 x 12 thumb screws** but only 16 thumb knobs (M-09) are in the print pack: print about 28.

## 7. Where the source packages live
| Package | Repo (branch / PR) | Drive |
|---|---|---|
| Real-parts collection (16 Dec) | `cad/07_rr27-new-car-real-parts/` · PR #14 | [folder](https://drive.google.com/drive/folders/16Ov1_yTwH5AkMkP65lPaqh-FQ1M9yw5b) |
| SolidWorks native car (stage 2) | `cad/09_rr27-solidworks-native/` · PR #14 | [renders](https://drive.google.com/drive/folders/109w86itc3td1Dk-FH5mBhrzDHozY0bYo) (SLDPRT in repo) |
| PRINT NOW 17 Dec | `cad/12_PRINT_NOW_17_Dec_2026/` · PR #14 | [folder](https://drive.google.com/drive/folders/1tDyXWW-FYG3X59s7RHPHt4GIWWW1wQNx) |
| Aero body rev B | `cad/10_rr27-aero-body/` · PR #16 | [folder](https://drive.google.com/drive/folders/1l6n6GwtsHNtLV_-a-RYgUb2L5lw-zZfb) |
| IMU laser base | `cad/13_imu-laser-base-2026-12-17/` · PR #19 | [folder](https://drive.google.com/drive/folders/1TEi9NZ4FbNHaaRfmRWfD0xWoPn_2pOkG) |
| Design-lead package | `planning/vehicle/design-lead-package-2026-12-16/` · PR #15 | [folder](https://drive.google.com/drive/folders/1Q7QKIGpP9W8L84Fq5vauheSFLKKS3x8z) |
| Strength validation + mount standard RR27-MS1 | `planning/vehicle/structural-validation-2026-12-16/` · PR #17 | [folder](https://drive.google.com/drive/folders/10vdjnJO9cvbxKc2KbZ16b_JKqyKVhhtp) |
| Final purchase list | `planning/purchasing/traxxas-order-wheelspin-2026-12-14/final/` · PR #11 | [02_ORDERS](https://drive.google.com/drive/folders/142vBieDCU4lHDYOJecdTNfu5vif0dDdn) |
| Maker datasheets (Jetson, D435i, Nucleo, Velineon, Slash manuals) | `knowledge-base/03_datasheets/pdfs/` (main) | [Knowledge base](https://drive.google.com/drive/folders/1PpXtB7ZkzoaoV2yj16-H9uqQc8WoZFra) |

These PRs are still open, so their paths exist on the PR branches until Sd merges them. This knowledge base carries its own copy of every small CAD file, so it works on its own.
