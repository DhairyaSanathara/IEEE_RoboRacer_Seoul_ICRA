# Gaps and VERIFY list (vehicle)

Generated from the master register. Close a gap by adding the file to the part folder (or measuring), then regenerate.

## Top 12 to close first

1. **Weigh and measure the real Slash Ultimate** when it arrives: weight (model 5.29-5.31 kg vs the 5 kg limit), length (~618 vs 625 mm), battery bay, tub holes. This unlocks every `WAIT` mount and 48 `D` parts.
2. **Caliper sizes of receiver, UBEC, kill relay, fuse holder, voltage sensor** (owed by Sd): unlocks the 12 `MEASURE-FIRST` trays/bridges.
3. **Check the 3 BFMC power-board holes** on the real board before printing M-12b; buy M2 x 6 screws (RRP-121).
4. **Buy the missing hardware** (section below): steel dowels 3x8, M3x30, M3x6, M2.5x12, M3x12 flat-head, 9 mm washers, 3.2x5x4 sleeves, 10x3 magnets, CF tube 20x20x2, 6061 plate/blocks, CF plate.
5. **Print ~28 thumb knobs (M-09)**, not 16: the car uses about 27 thumb screws.
6. **Resolve the M-26d / M-26e name clash**: print files call the camera clamp M-26e, SolidWorks calls it M-26d and uses M-26e for the aluminium block. Proposal: clamp = M-26d (printed), block = M-26e (6061); rename the STL on the next print-pack revision.
7. **Deck material**: purchase list has an acrylic deck (Rs 1,800), the SolidWorks car and strength check use 3 mm carbon (M-31). Decide and update one of them.
8. **2D drawings (PDF with tolerances) for the machined parts** M-26a, M-26e block, M-27a, M-31, M-37a before going to a shop. Export from SolidWorks on the laptop/HPC.
9. **STEP exports** for every RR27-M part (many have STL + SLDPRT only): one SolidWorks batch export on the HPC.
10. **Maker datasheets** the cloud could not download (FSESC 6.7 PRO, BNO085, SS451A, URM37, FS-iA10B, XT60, Bonka pack, UBEC, relay): download on the laptop into each part's `datasheet/` folder. Links are in each PART.md.
11. **Which BNO085 board do we own** (Adafruit 4754 assumed; GY-BNO085 clone also modelled) and Jetson Nano revision (B01 assumed).
12. **Signature box openings**: ask the organisers whether a rear camera window / vents in the 126 mm box are allowed.

## Not on purchase list (13)

| ID | Name | Status | VERIFY / note |
|---|---|---|---|
| RRP-071 | USB cables: D435i USB-C (x2), STM32 Mini-B (ferrite) | NOT-ON-LIST | Bend radius and plug length (keep-out volumes in CAD) |
| RRP-122 | Carbon square tube 20 x 20 x 2 mm (camera mast + bar stock) | NOT-ON-LIST | M-26b mast 80 mm + M-26c bar 88 mm. Fallback 6061 tube 20 x 20 x 1.5. Structural verdict: CF spine 502 Hz, 58 g. NOT on the purchase list. |
| RRP-123 | Aluminium 6061-T6 plate 2 mm + 10-20 mm block stock | NOT-ON-LIST | FSESC plate M-37a (case runs 60-85 C, no plastic under it), mast foot, clamp block, rear camera bracket. NOT on the purchase list. |
| RRP-124 | Carbon fibre plate 3 mm (deck), 2 mm (box walls) | NOT-ON-LIST | Deck M-31 and signature box walls. Purchase list has an ACRYLIC deck (Rs 1,800): decide CF vs acrylic. CF Tg ~80 C. |
| RRP-117 | Steel dowel pin 3 x 8 mm (ISO 8734 / ISO 2338 m6) | NOT-ON-LIST | Mount standard RR27-MS1: every removable mount = 2 thumb screws + steel dowels (M-33, M-35b, M-26a, M-27a, M-10). NOT on the purchase list. |
| RRP-118 | Metal compression sleeve 3.2 ID x 5 OD x 4 mm | NOT-ON-LIST | Pressed into M-26e camera holes so the PETG cannot creep and tilt the camera. NOT on the purchase list (cut from 5 mm OD brass tube). |
| RRP-119 | Countersunk screw ISO 10642 M3 x 12 | NOT-ON-LIST | M-38b rear corner under the receiver tray. RRP-090 covers M3x10 only. |
| RRP-120 | Socket head cap screw ISO 4762 M3 x 30 | NOT-ON-LIST | M-26e clamp into the camera bar (2), M-11b bench clamp (2). Longest in the 081-089 set is M3x25. |
| RRP-121 | Socket head cap screw ISO 4762 M2 x 6 + M2 heat-set insert | NOT-ON-LIST | BFMC power board on M-12b (3 holes from the BFMC CAD, VERIFY on the real board). M2 inserts are in the RRP-096 kit, M2 screws are not. |
| RRP-126 | Neodymium disc magnet 10 x 3 mm (body posts) | NOT-ON-LIST | Magnetic body posts M-25a/b (no holes in the shell). Only 6x2 magnets are on the list. |
| RRP-131 | Washer large M3, 9 mm OD (ISO 7093) | NOT-ON-LIST | Mount standard: clamp M3 at 0.4 N.m on 9 mm washers (M-33, M-36). RRP-094 is the small 7 mm washer. |
| RRP-132 | Socket head cap screw ISO 4762 M3 x 6 | NOT-ON-LIST | Cable clips M-06 (12), antenna holder M-07, URM37 board (4). Not in the RRP-081..089 set. |
| RRP-133 | Socket head cap screw ISO 4762 M2.5 x 12 | NOT-ON-LIST | Split magnet collar M-17b (2 per pair). |

## No CAD: measure (49)

| ID | Name | Status | VERIFY / note |
|---|---|---|---|
| RRP-001 | Traxxas Slash 4x4 VXL Ultimate RTR (base car) | ON-LIST | Real weight, length (~618 vs 625 mm rule), battery bay, all tub hole positions |
| RRP-002 | Chassis (LCG tub) | IN-KIT | Tub outline, all hole positions, floor thickness, battery bay 165 x 49.5 x 23/25 mm (Traxxas): measure and photograph from top/side with a r |
| RRP-003 | Bulkhead, front | IN-KIT | Bolt pattern to tub, diff seat, tower holes |
| RRP-004 | Bulkhead, rear | IN-KIT | Bolt pattern to tub, diff seat, tower holes |
| RRP-005 | Bulkhead tie bars, front + rear (aluminium) | IN-KIT | Our deck may replace these (rev A plan CP02): measure hole spacing |
| RRP-006 | Shock tower, front | IN-KIT | Which tower is fitted (plastic 6839 or 7075 6839X); hole heights |
| RRP-007 | Shock tower, rear | IN-KIT | Hole heights |
| RRP-008 | Skid plate, front | IN-KIT |  |
| RRP-009 | Bumper, front + support | IN-KIT | Our 50 mm EVA soft bumper mounts here: measure face and holes |
| RRP-010 | Bumper, rear + mount | IN-KIT |  |
| RRP-011 | Nerf bars (2) | IN-KIT | Overall width with nerf bars vs 326 mm max |
| RRP-012 | Battery hold-down + retainers | IN-KIT | Does the Bonka hard-case pack fit under 7426, or is 7426X (tall) needed |
| RRP-013 | Receiver box (sealed) | IN-KIT | Stock TQi receiver lives here; FlySky receiver may go here instead |
| RRP-017 | Suspension arms (front/rear, L+R) | IN-KIT | Arm length and pin spacing (sets track width) |
| RRP-018 | Suspension pin set (front + rear) | IN-KIT | Pin diameters and lengths |
| RRP-019 | Caster blocks (C-hubs), aluminium | IN-KIT | Ultimate alu or plastic 6832; caster angle |
| RRP-020 | Steering blocks, aluminium | IN-KIT | Kingpin length, bearing seats 5x11x4 + 8x16x5? (check) |
| RRP-021 | Rear stub-axle carriers, aluminium | IN-KIT | Ultimate alu or plastic 1952; toe angle |
| RRP-022 | Camber links front, 7075 tubes | IN-KIT |  |
| RRP-023 | Camber links rear, 7075 tubes | IN-KIT | Length c-c |
| RRP-024 | Toe links, 7075 tubes | IN-KIT | Length c-c |
| RRP-025 | GTR shocks, front (long) and rear (xx-long), hard-anodised | IN-KIT | Eye-to-eye extended + compressed, body dia, spring OD; exact PN on box |
| RRP-026 | Springs, GTR long 0.892 (front) / xx-long 1.004 (rear) | ON-LIST | Free length, wire dia, OD |
| RRP-027 | Sway bar kit front + rear, links | IN-KIT | Is the sway bar kit fitted on the Ultimate (parts list shows it) |
| RRP-028 | Steering bellcranks / servo saver / drag link | IN-KIT |  |
| RRP-029 | Steering linkage (servo to bellcrank) | IN-KIT |  |
| RRP-032 | Pinion 15T 32P hardened (stock) | ON-LIST | Bore (3 or 3.175 mm), width |
| RRP-033 | Spur gear 54T 0.8 module (centre diff) | IN-KIT | Face width; room for 4x 6x2 magnets in the face (hall S2) |
| RRP-034 | Centre differential, complete | IN-KIT | Housing size, output positions |
| RRP-035 | Motor mount 6061 + motor plate | IN-KIT | Slot length (gear mesh range) |
| RRP-036 | Gear cover / wire retainer | IN-KIT | Hall S2 mounts on this cover |
| RRP-037 | Centre driveshafts, front and rear | IN-KIT | Front shaft OD and length for the S1 magnet collar |
| RRP-038 | Differential, front (13/37) | IN-KIT |  |
| RRP-039 | Differential, rear (13/37) | IN-KIT |  |
| RRP-040 | CV driveshafts, steel-spline, front / rear | IN-KIT | Plunge length |
| RRP-041 | Stub axles front / rear, steel-spline CV | IN-KIT |  |
| RRP-042 | 12 mm hex wheel hubs + axle pins | IN-KIT |  |
| RRP-044 | Wheels + tyres, SCT 2.2/3.0, 12 mm hex (race: Louise Maglev mounted) | ON-LIST | Tyre OD, width, wheel offset for each of the 4 tyre types |
| RRP-048 | Stock ESC VXL-3s (fallback, not fitted in race) | IN-KIT | Removed for race: VESC replaces it |
| RRP-051 | Bosch BFMC power board (compute rail) | OWNED | Board outline, holes, height, input range (3S OK?). Its model may be in the team BFMC Inventor export on the laptop |
| RRP-059 | LiPo straps 30 cm | ON-LIST |  |
| RRP-056 | Bullet connectors 3.5 mm (motor leads) | ON-LIST |  |
| RRP-058 | Wire 12 AWG (drive) / 17 AWG (compute) | ON-LIST | Route in SolidWorks as sweep, not a part |
| RRP-071 | USB cables: D435i USB-C (x2), STM32 Mini-B (ferrite) | NOT-ON-LIST | Bend radius and plug length (keep-out volumes in CAD) |
| RRP-079 | Magnet collar for front centre shaft (S1), PETG | WAIT | Needs measured shaft OD (part 6855) |
| RRP-080 | URM37 rear bracket | MEASURE-FIRST | Designed as M-15 on the rear wall of the box. |
| RRP-014 | Body mount front / rear (clipless) | IN-KIT |  |
| RRP-015 | Body latches + latch mounts | IN-KIT |  |
| RRP-016 | Body, Slash 4x4 green (painted) | IN-KIT | Race may run without body; signature box needs a clear view |

## CAD is an envelope only (13)

| ID | Name | Status | VERIFY / note |
|---|---|---|---|
| RRP-030 | Steering servo, digital high-speed, metal gear, waterproof | IN-KIT | 2075R body/ear sizes, horn spline, output shaft position |
| RRP-031 | Brushless motor Velineon 3500 kV (sensorless) | IN-KIT | Shaft dia, mount-hole pattern (25 mm, M3 typical 540), can length, weight, 3.5 mm bullets |
| RRP-047 | VESC motor controller FSESC 6.7 PRO, aluminium case + anti-spark switch | ON-LIST | Case size, mounting tabs, where the switch and leads exit; weigh it |
| RRP-049 | Drive battery 3S 5200 mAh 45C hard case | ON-LIST | Real size vs bay 165 x 49.5 x 23/25 mm; connector (Robu says T-plug on some listings, we want XT60); weight |
| RRP-050 | Compute battery 3S 2500 mAh 3C | ON-LIST | Size, weight, connector (JST? XT60?) |
| RRP-052 | UBEC 5 V 7 A (servo supply) | ON-LIST | Size, weight |
| RRP-053 | RC relay switch 10 A (kill chain layer 3) | ON-LIST | Size, holes |
| RRP-054 | Blade fuse holder (medium/ATO, PCB) + 5 A fuse | ON-LIST | Holder size |
| RRP-057 | Battery voltage sensor 0-25 V | ON-LIST | Size |
| RRP-061 | Cooling fan 5 V 40 x 40 x 20 (Jetson) | OPTION |  Sd removed the Jetson fan from the purchase list on 16 Dec; M-34 guard is ready if a fan is fitted. |
| RRP-067 | Ultrasonic sensor DFRobot URM37 V5.0 | OWNED | Transducer dia/height, hole positions |
| RRP-068 | RC receiver FlySky FS-iA10B | ON-LIST |  |
| RRP-069 | Status LED WS2812B 4x4 module | ON-LIST | Board size and holes |

## No datasheet (28)

| ID | Name | Status | VERIFY / note |
|---|---|---|---|
| RRP-026 | Springs, GTR long 0.892 (front) / xx-long 1.004 (rear) | ON-LIST | Free length, wire dia, OD |
| RRP-032 | Pinion 15T 32P hardened (stock) | ON-LIST | Bore (3 or 3.175 mm), width |
| RRP-033 | Spur gear 54T 0.8 module (centre diff) | IN-KIT | Face width; room for 4x 6x2 magnets in the face (hall S2) |
| RRP-037 | Centre driveshafts, front and rear | IN-KIT | Front shaft OD and length for the S1 magnet collar |
| RRP-042 | 12 mm hex wheel hubs + axle pins | IN-KIT |  |
| RRP-044 | Wheels + tyres, SCT 2.2/3.0, 12 mm hex (race: Louise Maglev mounted) | ON-LIST | Tyre OD, width, wheel offset for each of the 4 tyre types |
| RRP-045 | Ball bearings 5x11x4 (wheels) | IN-KIT |  |
| RRP-046 | Ball bearings 10x15x4 / 12x18x4 / 6x12x4 / 8x16x5 / 5x8x2.5 (diffs, steering) | IN-KIT | Count of each size on the car |
| RRP-050 | Compute battery 3S 2500 mAh 3C | ON-LIST | Size, weight, connector (JST? XT60?) |
| RRP-051 | Bosch BFMC power board (compute rail) | OWNED | Board outline, holes, height, input range (3S OK?). Its model may be in the team BFMC Inventor export on the laptop |
| RRP-052 | UBEC 5 V 7 A (servo supply) | ON-LIST | Size, weight |
| RRP-053 | RC relay switch 10 A (kill chain layer 3) | ON-LIST | Size, holes |
| RRP-057 | Battery voltage sensor 0-25 V | ON-LIST | Size |
| RRP-059 | LiPo straps 30 cm | ON-LIST |  |
| RRP-099 | LiPo cell checker 1-8S with buzzer | ON-LIST | Check packs before every run; LVC on VESC 9.9 V for 3S. |
| RRP-058 | Wire 12 AWG (drive) / 17 AWG (compute) | ON-LIST | Route in SolidWorks as sweep, not a part |
| RRP-071 | USB cables: D435i USB-C (x2), STM32 Mini-B (ferrite) | NOT-ON-LIST | Bend radius and plug length (keep-out volumes in CAD) |
| RRP-100 | Adapter Traxxas female to XT60 male | ON-LIST | Lets the stock VXL-3s ESC (RRP-048) run on our XT60 packs (fallback only). |
| RRP-101 | SafeConnect XT60 pair with JST-BEC tap lead | ON-LIST | Compute pack -> Bosch power board + charge lead. |
| RRP-102 | Jumper wires female-female 20 cm | ON-LIST | Sensor wiring to Nucleo headers. Replace with crimped JST-XH before the race (vibration). |
| RRP-129 | USB isolator (Jetson <-> VESC USB) | OPTION | Design-lead flag: ground loop via VESC USB. Or run VESC over UART via STM32. Not on the list. |
| RRP-061 | Cooling fan 5 V 40 x 40 x 20 (Jetson) | OPTION |  Sd removed the Jetson fan from the purchase list on 16 Dec; M-34 guard is ready if a fan is fitted. |
| RRP-122 | Carbon square tube 20 x 20 x 2 mm (camera mast + bar stock) | NOT-ON-LIST | M-26b mast 80 mm + M-26c bar 88 mm. Fallback 6061 tube 20 x 20 x 1.5. Structural verdict: CF spine 502 Hz, 58 g. NOT on the purchase list. |
| RRP-123 | Aluminium 6061-T6 plate 2 mm + 10-20 mm block stock | NOT-ON-LIST | FSESC plate M-37a (case runs 60-85 C, no plastic under it), mast foot, clamp block, rear camera bracket. NOT on the purchase list. |
| RRP-124 | Carbon fibre plate 3 mm (deck), 2 mm (box walls) | NOT-ON-LIST | Deck M-31 and signature box walls. Purchase list has an ACRYLIC deck (Rs 1,800): decide CF vs acrylic. CF Tg ~80 C. |
| RRP-125 | Acrylic (PMMA) sheet 3 mm, clear or black | OPTION | IMU laser base (RR27-IMUB), acrylic plate pack, test coupons. |
| RRP-108 | EVA foam sheet 50 mm (raw stock for bumper) | ON-LIST | Rule: front bumper soft, >= 5 cm. Cut to RRP-078 shape. |
| RRP-127 | Polycarbonate sheet 0.5 mm (vacuum-formed body) | OPTION | Aero shell rev B ~136 g. Body choice still open (full-width shell vs open-wheel aero). |

## No 2D drawing for the shop (10)

| ID | Name | Status | VERIFY / note |
|---|---|---|---|
| RR27-M-26a | Camera mast foot (CP10) | MAKE | Machined. Whole camera pod comes off and back to the same place |
| RR27-M-26b | Camera mast tube 80 mm | MAKE | Cut from RRP-122 |
| RR27-M-26c | Camera bar tube 88 mm | MAKE | Cut from RRP-122 |
| RR27-M-27a | Rear D435i bracket (inside the box) | MAKE | Machined. Rear camera glass at x -158.5, z 230 (aero rev B) |
| RR27-M-31 | Electronics deck, 20 mm M3 grid | MAKE | Waterjet/CNC. Must fit /y/<=88 (x -32..95) and <=70 (x>100) under the aero cowl |
| RR27-M-37a | FSESC plate 2 mm | MAKE | Case runs 60-85 C: no plastic under it. Screw length into case VERIFY |
| RRP-072 | Electronics deck (acrylic / CF plate) | MAKE | Rev C CP08 STEP kept for history. Current: 3 mm CF deck M-31 with 20 mm M3 grid + nut rails M-08. CP08 was sized for Orin, not Nano. Rev C w |
| RRP-073 | Camera mast (2x D435i) | MAKE | Rev C CP09 superseded. Current: CF 20x20x2 tube spine + 6061 foot/block (PETG pod failed at 129 Hz). 1 front + 1 rear D435i (Sd 16 Dec). Rev |
| RRP-074 | Mast foot blocks | MAKE | Rev C CP10a/b superseded. Current: 6061 mast foot M-26a, keep metal (printed CP10 failed). |
| RRP-075 | Signature box 12 x 12 cm (rule) | MAKE | Rule box 12 x 12 cm; make 126 mm (120 = zero margin). Rear D435i, URM37, FSESC, receiver/UBEC/relay inside. Ask organisers if rear-face open |

## No STEP (STL/SLDPRT only) (39)

| ID | Name | Status | VERIFY / note |
|---|---|---|---|
| RR27-M-05 | XT60 double holder | PRINT-NOW | 2x M3 per holder into the deck grid; CA glue if loose Print time ~25 min each. |
| RR27-M-06 | Cable clip, snap (12 AWG pair / USB-C) | PRINT-NOW | Print time ~9 min each. |
| RR27-M-07 | Antenna tube holder (2 tubes, 90 deg) | PRINT-NOW | 3 mm antenna tubes Print time ~17 min each. |
| RR27-M-08a | Deck nut rail, 5 holes | PRINT-NOW | Epoxy under the CF deck along the 20 mm grid Print time ~12 min each. |
| RR27-M-08b | Deck nut rail, 8 holes | PRINT-NOW | Print time ~17 min each. |
| RR27-M-09 | Thumb knob for M3 x 12 SHCS | PRINT-NOW | Makes any M3x12 a thumb screw. The car needs ~25 (see fastener roll-up): print 28. Print time ~6 min each. |
| RR27-M-12b | BFMC power board tray, stiffened (side cheeks) | PRINT-NOW | Replaces M-12 (26 Hz upright). Check 3 board holes on the real board first. Inserts: 3x M2 (hole 3.2). Print time ~75 min each. |
| RR27-M-13a | Voltage sensor tray | MEASURE-FIRST | Board 28 x 14 x 11 assumed Print time ~15 min each. |
| RR27-M-13b | Voltage sensor bridge | MEASURE-FIRST | Print time ~10 min each. |
| RR27-M-15 | URM37 bracket (rear wall of the box) | MEASURE-FIRST | Sensor centres 26 apart, board holes 45 x 16 Inserts: 2x M3. Print time ~20 min each. |
| RR27-M-16 | Status LED bezel (lid) | MEASURE-FIRST | LED board 32 x 32 Print time ~10 min each. |
| RR27-M-17a | Hall sensor bracket S1 | WAIT | Glued to the tub; position needs the real centre shaft Print time ~6 min each. |
| RR27-M-17b | Split magnet collar (half, print 2) | WAIT | Centre shaft 8.0 mm assumed: VERIFY Print time ~10 min each. |
| RR27-M-18a | Drive pack clamp | WAIT | Pack 138 x 46 x 37 assumed Inserts: 2x M3 in added tub blocks. Print time ~30 min each. |
| RR27-M-18b | Battery end stop | WAIT | Print on its side (upright failed) Print time ~15 min each. |
| RR27-M-19 | Compute pack clamp | WAIT | Pack 105 x 34 x 24 Inserts: 2x M3. Print time ~15 min each. |
| RR27-M-20a | Soft pad clamp/pack (print 2) | WAIT | Glued Print time ~10 min each. |
| RR27-M-20b | End pad, drive pack 3 mm | WAIT | Print time ~25 min each. |
| RR27-M-20c | End pad, compute pack 3 mm | WAIT | Print time ~15 min each. |
| RR27-M-24 | Bumper foam carrier (ribbed C-beam) | WAIT | 2 screws into skid plate, 2 into Traxxas bumper Print time ~140 min each. |
| RR27-M-25a | Body post front, magnetic (print 2) | WAIT | Front tower thickness 5 mm assumed Inserts: 2x M3. Print time ~20 min each. |
| RR27-M-25b | Body post rear, magnetic (print 2) | WAIT | Inserts: 2x M3. Print time ~20 min each. |
| RR27-M-26e | Front D435i clamp plate, sleeved | PRINT-NOW | NAME CLASH: SolidWorks mounts.csv calls the clamp M-26d and the aluminium bar-to-mast block M-26e. Print files call the clamp M-26e. See GAP |
| RR27-M-27b | Rear camera visor | WAIT | Print with the signature box Print time ~50 min each. |
| RR27-M-33 | Jetson Nano B01 tray | PRINT-NOW | Inserts: 4x M2.5. Print time ~70 min each. |
| RR27-M-34 | Jetson fan guard | PRINT-NOW | Shares the 4 fan screws (length VERIFY) Print time ~10 min each. |
| RR27-M-35b | Nucleo F401RE tray (bosses OD 8) | PRINT-NOW | Hole by the pin header is M2.5 Inserts: 2x M3, 1x M2.5. Print time ~65 min each. |
| RR27-M-37b | FSESC corner guide (print 4) | WAIT | Bonded to M-37a, locates only Print time ~6 min each. |
| RR27-M-38b | Box shelf, ribbed (over the FSESC) | PRINT-NOW | Replaces M-38 (60 Hz, failed). Fit all 4 corner screws Inserts: M3, 1 per used grid hole (16 max). Print time ~150 min each. |
| RR27-M-39a | Receiver tray | MEASURE-FIRST | Receiver 47 x 26.2 x 15 assumed Print time ~35 min each. |
| RR27-M-39b | Receiver bridge | MEASURE-FIRST | Print time ~10 min each. |
| RR27-M-40a | UBEC tray | MEASURE-FIRST | UBEC 43 x 17 x 8 assumed Print time ~20 min each. |
| RR27-M-40b | UBEC bridge | MEASURE-FIRST | Print time ~15 min each. |
| RR27-M-41a | Kill relay tray | MEASURE-FIRST | Relay 38 x 16 x 17 assumed Print time ~20 min each. |
| RR27-M-41b | Kill relay bridge | MEASURE-FIRST | Print time ~10 min each. |
| RR27-M-42a | Fuse holder tray (print 2) | MEASURE-FIRST | Holder 25 x 9 x 17 assumed Print time ~15 min each. |
| RR27-M-42b | Fuse holder bridge (print 2) | MEASURE-FIRST | Print time ~10 min each. |
| RRP-079 | Magnet collar for front centre shaft (S1), PETG | WAIT | Needs measured shaft OD (part 6855) |
| RRP-080 | URM37 rear bracket | MEASURE-FIRST | Designed as M-15 on the rear wall of the box. |

## VERIFY open (53)

| ID | Name | Status | VERIFY / note |
|---|---|---|---|
| RRP-001 | Traxxas Slash 4x4 VXL Ultimate RTR (base car) | ON-LIST | Real weight, length (~618 vs 625 mm rule), battery bay, all tub hole positions |
| RRP-002 | Chassis (LCG tub) | IN-KIT | Tub outline, all hole positions, floor thickness, battery bay 165 x 49.5 x 23/25 mm (Traxxas): measure and photograph from top/side with a r |
| RRP-003 | Bulkhead, front | IN-KIT | Bolt pattern to tub, diff seat, tower holes |
| RRP-004 | Bulkhead, rear | IN-KIT | Bolt pattern to tub, diff seat, tower holes |
| RRP-005 | Bulkhead tie bars, front + rear (aluminium) | IN-KIT | Our deck may replace these (rev A plan CP02): measure hole spacing |
| RRP-006 | Shock tower, front | IN-KIT | Which tower is fitted (plastic 6839 or 7075 6839X); hole heights |
| RRP-007 | Shock tower, rear | IN-KIT | Hole heights |
| RRP-009 | Bumper, front + support | IN-KIT | Our 50 mm EVA soft bumper mounts here: measure face and holes |
| RRP-011 | Nerf bars (2) | IN-KIT | Overall width with nerf bars vs 326 mm max |
| RRP-012 | Battery hold-down + retainers | IN-KIT | Does the Bonka hard-case pack fit under 7426, or is 7426X (tall) needed |
| RRP-017 | Suspension arms (front/rear, L+R) | IN-KIT | Arm length and pin spacing (sets track width) |
| RRP-018 | Suspension pin set (front + rear) | IN-KIT | Pin diameters and lengths |
| RRP-019 | Caster blocks (C-hubs), aluminium | IN-KIT | Ultimate alu or plastic 6832; caster angle |
| RRP-020 | Steering blocks, aluminium | IN-KIT | Kingpin length, bearing seats 5x11x4 + 8x16x5? (check) |
| RRP-021 | Rear stub-axle carriers, aluminium | IN-KIT | Ultimate alu or plastic 1952; toe angle |
| RRP-023 | Camber links rear, 7075 tubes | IN-KIT | Length c-c |
| RRP-024 | Toe links, 7075 tubes | IN-KIT | Length c-c |
| RRP-025 | GTR shocks, front (long) and rear (xx-long), hard-anodised | IN-KIT | Eye-to-eye extended + compressed, body dia, spring OD; exact PN on box |
| RRP-026 | Springs, GTR long 0.892 (front) / xx-long 1.004 (rear) | ON-LIST | Free length, wire dia, OD |
| RRP-027 | Sway bar kit front + rear, links | IN-KIT | Is the sway bar kit fitted on the Ultimate (parts list shows it) |
| RRP-030 | Steering servo, digital high-speed, metal gear, waterproof | IN-KIT | 2075R body/ear sizes, horn spline, output shaft position |
| RRP-031 | Brushless motor Velineon 3500 kV (sensorless) | IN-KIT | Shaft dia, mount-hole pattern (25 mm, M3 typical 540), can length, weight, 3.5 mm bullets |
| RRP-032 | Pinion 15T 32P hardened (stock) | ON-LIST | Bore (3 or 3.175 mm), width |
| RRP-033 | Spur gear 54T 0.8 module (centre diff) | IN-KIT | Face width; room for 4x 6x2 magnets in the face (hall S2) |
| RRP-034 | Centre differential, complete | IN-KIT | Housing size, output positions |
| RRP-035 | Motor mount 6061 + motor plate | IN-KIT | Slot length (gear mesh range) |
| RRP-037 | Centre driveshafts, front and rear | IN-KIT | Front shaft OD and length for the S1 magnet collar |
| RRP-040 | CV driveshafts, steel-spline, front / rear | IN-KIT | Plunge length |
| RRP-044 | Wheels + tyres, SCT 2.2/3.0, 12 mm hex (race: Louise Maglev mounted) | ON-LIST | Tyre OD, width, wheel offset for each of the 4 tyre types |
| RRP-046 | Ball bearings 10x15x4 / 12x18x4 / 6x12x4 / 8x16x5 / 5x8x2.5 (diffs, steering) | IN-KIT | Count of each size on the car |
| RRP-047 | VESC motor controller FSESC 6.7 PRO, aluminium case + anti-spark switch | ON-LIST | Case size, mounting tabs, where the switch and leads exit; weigh it |
| RRP-049 | Drive battery 3S 5200 mAh 45C hard case | ON-LIST | Real size vs bay 165 x 49.5 x 23/25 mm; connector (Robu says T-plug on some listings, we want XT60); weight |
| RRP-050 | Compute battery 3S 2500 mAh 3C | ON-LIST | Size, weight, connector (JST? XT60?) |
| RRP-051 | Bosch BFMC power board (compute rail) | OWNED | Board outline, holes, height, input range (3S OK?). Its model may be in the team BFMC Inventor export on the laptop |
| RRP-052 | UBEC 5 V 7 A (servo supply) | ON-LIST | Size, weight |
| RRP-053 | RC relay switch 10 A (kill chain layer 3) | ON-LIST | Size, holes |
| RRP-054 | Blade fuse holder (medium/ATO, PCB) + 5 A fuse | ON-LIST | Holder size |
| RRP-057 | Battery voltage sensor 0-25 V | ON-LIST | Size |
| RRP-071 | USB cables: D435i USB-C (x2), STM32 Mini-B (ferrite) | NOT-ON-LIST | Bend radius and plug length (keep-out volumes in CAD) |
| RRP-060 | NVIDIA Jetson Nano Developer Kit B01 (carrier P3449 + module P3448 + heatsink) | OWNED | Weight; whether the team unit is B01 or A02; fan fitted |
| RRP-062 | Intel RealSense D435i depth camera | OWNED | M3 hole spacing on the back; USB-C cable bend radius |
| RRP-063 | IMU BNO085 breakout (Adafruit 4754 assumed) | OWNED | Which BNO085 board the team owns (Adafruit 4754, SparkFun, or GY clone): check silkscreen |
| RRP-064 | STM32 Nucleo-64 F401RE (MB1136) | OWNED | Weight |
| RRP-065 | Hall switch Honeywell SS451A (wheel speed S1, S2) | ON-LIST | Pin order against the datasheet before soldering |
| RRP-067 | Ultrasonic sensor DFRobot URM37 V5.0 | OWNED | Transducer dia/height, hole positions |
| RRP-069 | Status LED WS2812B 4x4 module | ON-LIST | Board size and holes |
| RRP-079 | Magnet collar for front centre shaft (S1), PETG | WAIT | Needs measured shaft OD (part 6855) |
| RRP-081 | Socket head cap screw ISO 4762 M2.5 x 6 | ON-LIST | Check the assorted kit (RRP-091 line) really has this size; else buy. |
| RRP-082 | Socket head cap screw ISO 4762 M2.5 x 8 | ON-LIST | Check the assorted kit (RRP-091 line) really has this size; else buy. |
| RRP-083 | Socket head cap screw ISO 4762 M2.5 x 10 | ON-LIST | Check the assorted kit (RRP-091 line) really has this size; else buy. |
| RRP-090 | Countersunk screw ISO 10642 M3 x 10 (deck) | ON-LIST | Check the assorted kit (RRP-091 line) really has this size; else buy. |
| RRP-095 | Hex standoff M3 male-female 10 / 15 / 20 (brass, 5.5 AF) | ON-LIST | Across-flats size and lengths in the kit |
| RRP-096 | Heat-set insert M3 (and M2.5) | ON-LIST | Insert OD and length (sets the printed hole size) |
