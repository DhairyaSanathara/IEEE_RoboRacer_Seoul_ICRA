# Which car wins after the Report 3 modifications? CG, fit and edge-case analysis

RoboRacer ICRA 2027 · 13 December 2026 (IST) · for Sd and the team · builds on Report 3 Rev 1.1 and the team decisions of 13 Dec

**Evidence labels:** CONFIRMED = from a maker page, manual or the rules. ESTIMATE = from our mass/CG model, so it must be weighed and measured before metal is cut. VERIFY = still to be checked on the real part.

---

## 1. The answer in one page

**Ranking (best first) of what to buy, judged by the car it becomes after the Report 3 modifications** (Config B: 6061 plate replaces the tub, VESC replaces the ESC, our electronics kit on top):

| Rank | Buy | Why it ranks here | Price and stock (13 Dec) |
|---|---|---|---|
| **1** | **Slash 4x4 VXL HD 68386-4** | Our alu tub v3 plate is drawn on its 6822 tub pattern, so it bolts on with no redesign. It ships with the Velineon 3500 (the motor the rules name) and the factory Extreme HD kit (reinforced C-hubs, carriers, steering blocks, towers, Maxx-duty shafts, 6 mm axles, steel hexes, HD arms). Its stock tub keeps 72 mm clearance (48° breakover), which makes it the best Config A fallback for 3D terrain. Most mature spares (6822 tub ₹3,856 in India). Weak point: plastic Ultra Shocks, so add GTR shocks. | Cinerigs ₹58,000 (sold out, backorder); New Sun Racing US$399.95 (US-only shipping) |
| **2** | **Slash 4x4 VX3 68454-4** | Same HD parts, and better stock shocks (composite GTR). Its Low-CG tub gives the best stock car (CG about 4 mm lower, battery on the centreline). But: 47 mm clearance (32° breakover) in Config A; the LCG tub's hole pattern differs from our v3 plate, so the plate must be re-measured and redrawn; V3200 motor (3200 KV) is fine with a VESC limit, but it is not the rule-named motor; the model is new (Nov 2026), so model-specific spares are thin. | Cinerigs ₹59,000 (sold out); Ubuy ~₹1.14 lakh landed (in stock); Modellbau-Profi €479.95 (stock unclear); Hobbies Direct AU A$743.75 |
| **3** | **Slash 4x4 VXL Ultimate 68277-4** | Best running gear out of the box: 6061 hubs, blocks and carriers, PTFE aluminium GTR shocks, Velineon 3500, LCG tub, 2.28 kg. It saves about ₹15–25k of upgrades. Same LCG plate-pattern issue as the VX3, and it costs more. Buy it only if it appears for ₹70k or less. | Havoc ₹99,375 (sold out); MRC Hobbies listing (out of stock) |
| **4** | **Ford Fiesta ST Rally (74276-4 VXL / 74154-4 BL-2S)** | Same 324 mm wheelbase and 4x4 drivetrain family, and the lowest CG (about 75 mm). But it has 21 mm ground clearance (15° breakover), rally arms and short shocks. It would ground on any crest or rock garden. Use it only as a **donor**: its diffs, bulkheads and shafts feed Config B once Slash arms, shocks, towers and SC wheels are added (VERIFY interchangeability). | CrazyRC pre-order ₹63,799 / ₹83,299; Ubuy ~₹1.0 lakh landed |

Not considered further: Stampede and Rustler (fail length), Hyper GO 1/14 (fails the size band), Arrma Senton 223S (over 5 kg with the kit).

**Bottom line.** After the modifications, **the base model matters much less than the plate, the packaging and the track width**. All four candidates share the Slash 4x4 running-gear family. Config B throws away the tub and the ESC, and the VESC limit makes any motor compliant. So the winning car is **Config B (optimised) on whichever Slash 4x4 arrives first**, with the VXL HD as the first choice because our plate already fits it. Our model gives these numbers (ESTIMATE):

- **CG height with the full kit:** stock VXL HD about **105 mm**, VX3 LCG about **101 mm**, Config B (3 mm plate) about **93 mm**, Config B optimised about **89 mm**.
- **Lateral acceleration at wheel lift, flat ground:** 0.98 g for the stock VXL HD, and **1.28 g** for Config B optimised with +12 mm wheel hexes.
- Stock or LCG, **every Config A car carrying our kit tips before it slides on high-grip carpet** (μ about 1.0). Config B optimised is the only Slash-based version with real margin.

### Three corrections to Report 3 that this analysis found

1. **The rollover threshold in Report 3 is too optimistic, by about 30–40%.** Report 3 §5.2 and §8.2 use the overall width (296 mm) as the track t. The tyres touch the ground about one tyre width further in: t ≈ 296 − 66 ≈ **230 mm** (VERIFY by measuring tyre-centre to tyre-centre). Using 230 mm and an allowance of about 10% for body roll, the stock Slash carrying our kit lifts a wheel at **≈1.0 g, not 1.4–1.5 g**.
2. **The ≤85 mm CG target cannot be reached with this kit as packed.** The bare Slash rolling chassis alone sits at about 82 mm (ESTIMATE), and the kit adds about 1.6 kg, most of it above 90 mm. Even optimised, Config B lands at about 89 mm. Recommendation: change the target to **≤90 mm**, and win the stability back with **track width** (+12 mm hexes give +24 mm of track) and a **lighter, lower kit** (low Jetson carrier, 2200 mAh compute pack, light signature box).
3. **Length margin is only 6.8 mm if the 50 mm foam goes in front of the stock bumper** (568 + 50 = 618 mm, against the 624.8 mm limit). Mount the foam on a plate that **replaces** the stock front bumper (about 593 mm). Never add the foam on top of the existing length.

---

## 2. The rules the car must fit (General Rules 3.2026-draft)

| Rule | Limit | VXL HD / VX3 / Ultimate | Fiesta | Config B (ours) |
|---|---|---|---|---|
| Width | 266.4–325.6 mm | 296 ✔ (320 with +12 mm hexes ✔, 5.6 mm spare) | 281 ✔ | 296–320 ✔ |
| Length | 511.2–624.8 mm | 568 bare; 593 with foam replacing the bumper ✔; 618 with foam added in front (6.8 mm spare) ⚠ | 535 → 560–585 ✔ | 593–598 ✔ |
| Height | ≤400 mm in every suspension state | Camera at 155–200 mm and signature box top about 306 mm ✔ | ✔ | ✔ (373 mm even with the reserved LiPo) |
| Mass | ≤5.0 kg (team ceiling 4.5) | 4.12–4.21 kg ✔ | 4.07 ✔ | 4.26 (3 mm plate), **4.36 (4 mm v3 plate: only 140 g under the ceiling)**, 4.03 optimised |
| Motor torque | ≤0.2607 N·m | Velineon 3500: limit at **95.6 A** (textbook Kt) or 110 A (8.3/KV); V3200: **87.4 A** or 100.5 A. Both are compliant only through a VESC current limit, because the stock VXL-3s and VX3 ESCs cannot be set to a limit | same | same |
| Bumper | ≥5 cm soft, cannot fall off | Foam bolted to a plate | | CP15 plate |
| Signature box | 12×12 cm, continuous 10–30 cm | Rear box, 91–306 mm ✔ (check at full droop and bump) | | ✔ |

---

## 3. CG, mass, weight split and stability (the maths)

### 3.1 Model

Each car is a list of masses at (x, y, z). x is measured rearward from the front axle (wheelbase 324 mm), z is height above ground. CG = Σ mᵢ rᵢ / Σ mᵢ. Every variant carries the same kit:

- VESC 6 MkVI 110 g
- 3S 5200 hardcase 380 g
- 2S compute pack 250 g
- Jetson Orin Nano Super with fan and mount 300 g
- powerboard, STM32, receiver, BNO085 and encoder 160 g
- deck 150 g
- D435i with bracket 82 g, mast 40 g
- bumper 90 g, signature box 120 g
- wiring 200 g

The stock ESC, receiver and body are removed. Positions come from the rev C/D CAD and the Traxxas specs: VXL HD clearance 72 mm and VX3/Ultimate 47 mm (CONFIRMED, traxxas.com); battery bay 165 × 50 × 23/25 mm (CONFIRMED, manual). Script: `analysis/cg_model.py`. Every mass and height is an **ESTIMATE**, and the **differences** between variants are more reliable than the absolute values.

![CG and mass](fig/fig1_cg_mass.png)

| Variant | Mass (kg) | CG h (mm) | Front/rear | Contact track t (mm) | Wheel lift, flat (g) | on 10° cross-slope (g) | on 15° (g) | Report-3-style t/2h (g) | Breakover (°) |
|---|---|---|---|---|---|---|---|---|---|
| A: VXL HD, stock 6822 tub | 4.15 | 105 | 50/50 | 230 | **0.98** | 0.69 | 0.57 | 1.41 | **48** |
| A: VX3, LCG tub | 4.12 | 101 | 50/50 | 230 | 1.02 | 0.71 | 0.59 | 1.46 | 32 |
| A: Ultimate, LCG | 4.21 | 101 | 50/50 | 230 | 1.02 | 0.72 | 0.59 | 1.46 | 32 |
| A: Fiesta ST Rally | 4.07 | 75 | 50/50 | 236 | 1.42 | 0.99 | 0.83 | 1.87 | **15** |
| B: 4 mm v3 plate (as drawn) | 4.36 | 93 | 50/50 | 230 | 1.12 | 0.79 | 0.65 | 1.60 | 47 |
| B: 3 mm plate (Report 3 spec) | 4.26 | 93 | 50/50 | 230 | 1.11 | 0.78 | 0.65 | 1.59 | 47 |
| **B optimised** (3 mm, low Jetson, 155 mm camera, light box, +12 mm hexes) | **4.03** | **89** | 49/51 | **254** | **1.28** | **0.90** | **0.75** | 1.79 | 47 |

Formulas used:

- Wheel lift on a cross-slope θ: a_y/g = (k − tan θ)/(1 + k tan θ), with k = 0.9·t/(2h) (the 0.9 allows for body roll).
- Breakover angle = 2·atan(2·clearance/wheelbase).
- Static tip-up on a ramp: climb limit atan(b/h) and descent limit atan(a/h). These come to 57–65° for every variant, so pitch-over is not a limit.

![Rollover vs cross-slope](fig/fig2_rollover_slope.png)

### 3.2 What the numbers mean

- **The LCG tub buys only 3–4 mm of CG with our kit**, because the battery already lies flat and low in the stock tub (25 mm bay). The kit on the deck dominates. The LCG tub costs 25 mm of ground clearance (breakover drops from 48° to 32°), which matters on a 3D course with crests and rocks. **So the LCG is not a reason to choose the VX3 once we go to Config B.**
- **Config B is worth about 12 mm of CG over the stock VXL HD**, because the deck sits on the flat plate (deck centre about 100 mm against about 138 mm on a tub-mounted deck), and both packs and the VESC go on the plate.
- **Track width is the strongest stability lever we have.** Going from 230 to 254 mm of contact track (+12 mm hex extensions each side, 320 mm overall, still legal) adds as much margin as dropping the CG by about 10 mm, and costs about ₹2–4k.
- **Weight split is about 50/50 for every variant.** Report 3 suggests 48/52 for traction. Get it with the battery-rail slots: moving the 380 g pack 20 mm rearward shifts the split by about 0.6%. The rail is a fine-tuning lever, not a big one.
- **Fiesta:** best CG and stability on paper, but with a 15° breakover it beaches on any ramp crest steeper than about 7° per side. It is not a 3D car.
- **Landing:** a 0.30 m drop over 45 mm of usable travel gives an average of about 6.7 g (peak about 13 g). With the LCG's 47 mm clearance, the chassis bottoms before the suspension is used up on rough landings. That is another point for a 72 mm-clearance base.

### 3.3 Mass budget warning

The 4 mm v3 plate (310 × 180 mm, 35% pocketed) weighs about 390 g, against about 280 g for the plastic tub it replaces. That puts the car at 4.36 kg, only 140 g under the team's 4.5 kg ceiling. Either cut the plate in **3 mm 6061-T6** (Report 3's own spec, saves about 100 g) or pocket the 4 mm plate harder after FEA.

---

## 4. Where the camera goes (D435i)

![Camera geometry](fig/fig3_camera.png)

The D435i depth view is 87° × 58°. Its minimum depth at 848 × 480 is about 0.19 m (VERIFY on our unit). Depth error is roughly z²·0.08/(f·B), with f ≈ 447 px and B = 50 mm: about 14 mm at 2 m, 32 mm at 3 m and 129 mm at 6 m.

| Lens height | Lens behind bumper face | Pitch down | Ground visible from | Bumper in lower view |
|---|---|---|---|---|
| 150 mm | 60 mm | 10° | 0.19 m | 0% |
| 155 mm | 90 mm | 10° | 0.19 m | 0% |
| 155 mm | 150 mm (on the front axle) | 10° | 0.19 m | **21%** |
| 170 mm | 150 mm | 15° | 0.18 m | **30%** |
| 200 mm | 150 mm | 10° | 0.25 m | 7% |

Recommended placement:

- **Lens 150–160 mm high**, **60–90 mm behind the bumper's front face** (about 80 mm ahead of the front axle, over the front bulkhead), **pitched 10° down**.
- Keep the **bumper foam top at or below 80 mm**. The rule asks for 50 mm of *thickness* (depth), not height.
- This clears the bumper from the depth image, sees the ground from 0.19 m, and keeps the horizon 19° above the optical axis.
- Mounting the camera on the front axle line, as rev C/D does, puts the bumper in 20–30% of the lower view.

Edge cases for the camera:

- The front shock tower top may sit near 150 mm. Check in CAD that the mast and camera clear the tower and shock caps at full bump and full steering lock.
- A camera forward of the axle is the first rigid part hit after the bumper. Give it a crash cage: the mast tube runs in front of the camera body, and the lens is recessed 5 mm behind the cage.
- Stopping distance: d = v·0.08 s + v²/(2μg). That is 2.8 m at 6 m/s on μ 0.8, and 4.1 m at μ 0.5. Beyond about 4 m, depth error passes 5 cm, so above about 6 m/s on loose surfaces the planner must rely on the map and VIO, not on fresh depth alone. Cap speed by terrain.
- The IR projector can blind other teams' D4xx cameras, and theirs can blind ours. Run with the emitter off or interleaved (on/off frames). Organiser question already listed in Report 3 §11.4.
- Debris on the glass: fit a short hood and a lens cover that can be wiped between heats.

### Mast stiffness (first mode must be above 150 Hz)

Cantilever with a tip mass of 82 g: f = (1/2π)·√(3EI/L³ / (m_tip + 0.24 m_beam)).

| Mast | 70 mm tall | 100 mm | 130 mm | Deflection at 13 g, 100 mm |
|---|---|---|---|---|
| Single 3 mm CF plate, 30 mm wide | 95 Hz ✘ | 56 Hz ✘ | 37 Hz ✘ | 1.0 mm |
| Single 4 mm 7075 plate | 174 Hz | 101 Hz ✘ | 68 Hz ✘ | 0.3 mm |
| **7075 square tube 15×15×1.5** | 679 Hz | **394 Hz ✔** | 264 Hz ✔ | 0.02 mm |
| CF round tube 16/14 | 498 Hz | 290 Hz ✔ | 195 Hz ✔ | 0.04 mm |
| Two CF plates braced as an A-frame | joint-limited, >300 Hz | | | |

**A single flat plate mast fails the 150 Hz rule. Use a tube or a braced A-frame,** and dowel-pin the camera bracket. On a stiff mast, the real calibration risk is bolted joints slipping, not the tube bending.

---

## 5. Edge cases, by area

### 5.1 Manufacturing (plate fit to the Slash)

| Edge case | Risk | What to do |
|---|---|---|
| v3 plate holes are estimated from exploded views and photos | Bulkheads will not line up and arms bind | **Transfer-drill from the real tub.** Waterjet the plate with 2 mm pilot holes only. Clamp the real 6822 tub (or its bulkheads) on it and drill to 3.4 mm through the tub's own holes. Then waterjet rev 1 from the measured coordinates. |
| Tub bosses sit at different heights (servo, battery hold-down, receiver box, body posts) | A flat plate puts parts at the wrong height, causing steering geometry change and driveshaft angle change | Use a height gauge on every boss. Make standoffs and brackets to ±0.1 mm. Check bump steer and CVD angle at full droop. |
| **LCG (VX3 / Ultimate) vs 6822 hole pattern** | v3 plate does not fit an LCG car, and LCG-only parts (battery hold-down retainers, possibly centre shafts) differ | If we buy a VX3 or Ultimate: buy a 6822 tub and the 6822-only small parts so v3 fits, **or** measure the LCG tub and draw plate rev "L". Decide from the VX3 exploded view before cutting (VERIFY). |
| Waterjet taper and small holes | Holes under about 3 mm wander; edges taper about 0.1 mm | Pilot or undersize, then drill and ream. Deburr. Countersink after cutting (M3 flat head needs about 1.7 mm depth in 3–4 mm plate). |
| 6061-T6 bends rather than springs back | A hard landing leaves a permanent bend | 3 mm plate plus CF top deck as a box beam (Report 3). Twist test ≥ stock tub. Keep a spare plate. |
| Threads in aluminium wear out | Stripped M3 after repeated rebuilds | Helicoils or steel nuts at bulkheads; 12.9 screws; medium threadlocker. |
| Galvanic corrosion of CF against Al | Corrosion at joints | Anodise the plate; nylon or fibre washers between CF and Al. |
| Anodise thickness | Tight holes | Mask the reamed holes, or ream after anodising. |
| Plate is conductive | Shorts from chafed wires | Grommets, a split loom and an insulating sheet under the PCBs. |
| Acrylic test fit first | Report 3 rule | Cut the v3 pattern in 3 mm acrylic, fit every part, then metal. |

### 5.2 Compute and power

| Edge case | What to do |
|---|---|
| Jetson DC input is 9–20 V. A 2S pack (7.4 V) is too low and needs the 18 V boost; a 3S pack sags below 9 V under motor load | Keep the **separate compute pack + boost** (BFMC board 18 V rail after bench validation, or DFRobot DFR0946 buck-boost). Never run the Jetson from the drive pack. |
| BFMC powerboard under-voltage threshold is 7.0 V (2S design) | Fine for a 2S compute pack. **Do not** feed it 3S until its input range is confirmed (12.6 V full charge). |
| Brown-out on servo stall (5–6 A peak) | Servo on its own 6 V rail; 1000 µF low-ESR capacitor at the servo; log rail droop at 1 kHz. |
| D435i USB 3 drops on vibration | Use the screw-lock USB-C cable (the D435i has screw-lock holes), strain relief on the mast, and a separate USB root port for any second camera. |
| Thermal throttling at 25 W in a closed box | Duct the fan to outside air; the Jetson sits on the plate deck under the signature-box roof, not inside a sealed box. 15-minute soak test. |
| Motor noise into the IMU | Twist and route the phase wires away from the mast; BNO085 at least 120 mm from the motor; ferrites on USB. |
| Connectors | Traxxas iD connector on the stock packs vs XT60 on the VESC: buy XT60 pigtails or adapters, and standardise **all** packs on XT60. |
| VX3 ESC is 2S/3S max; VXL-3s similar | Irrelevant once the VESC goes in. Keep the stock ESC for the Config A fallback. |
| ESC current limit (torque rule) | VESC motor max: **Velineon 3500 ≤ 95 A**, **V3200 ≤ 87 A** (textbook Kt; strictest reading). Absolute max lower; log it for inspection. |

### 5.3 Sensor calibration

| Edge case | What to do |
|---|---|
| Camera-to-IMU (D435i internal) | Factory-aligned inside the camera body, so VIO sees one rigid unit. Still run Kalibr (camera-IMU) once per unit, and refresh after any drop above 0.3 m. |
| BNO085 to vehicle frame | Rigid on the same mast/base structure (team decision). Calibrate the mounting rotation on a level table plus a 90° turntable. Turn the magnetometer off near the motor (game rotation vector). |
| base_link to camera extrinsics | Measure from CAD, then refine with a target board at three known positions. Dowel-pin the camera bracket so a rebuild returns the same pose (repeatability ≤0.1°). |
| Extrinsics drift after crashes | After every crash and every rebuild: 30-second check routine (target board in view, compare against the stored pose; reject if >0.3° or >2 mm). |
| Time sync | Use D435i hardware timestamps; STM32 encoder and BNO085 timestamped on the Jetson clock via micro-ROS time sync; measure camera-to-PWM latency with an LED (Report 3 §4). |
| Wheel odometry | Calibrate tyre radius at speed (balloon grows with rpm); compare against VIO on a 10 m straight; recalibrate per tyre compound. |
| Steering map | Protractor jig, ±1°; redo after any servo-saver or link change. |
| Temperature | D435i depth bias drifts warm: calibrate at running temperature (after 10 minutes on). |

### 5.4 Chassis fit with the kit

| Check | Result / action |
|---|---|
| Deck clears centre shaft, slipper and spur at full bump | Deck centre about 100 mm on the plate; slipper top about 95–100 mm (VERIFY), so a 10 mm standoff minimum. Cut a slot in the deck over the spur. |
| Battery change in under 60 s | Straps, not screws; both packs on the plate, slid out sideways. |
| Steering lock vs deck front | Deck front narrowed to ±70 mm (rev C lesson). |
| Signature box 10–30 cm in every suspension state | Box from 91 to 306 mm; verify at full droop (box rises) and full bump (box drops 45 mm, so the bottom must reach ≤100 mm at droop). |
| Width with offset hexes | 320 mm overall, legal, but check wheel-to-arm and wheel-to-plate clearance at full lock. |
| Height | Max 373 mm with a reserved LiPo spot; well under 400. |

---

## 6. Parts to add when ordering (whatever model we buy)

These go on top of the car. Prices are the best found on 13 Dec (purchase workbook), so VERIFY before ordering.

**Always (race-spec, any base):**

1. Trampa VESC 6 MkVI (80 A continuous / 120 A burst): about ₹32k landed. Order after the organiser torque reply, by 10 Jan at the latest.
2. 3S 5000–5200 mAh hardcase ×2 (Robu ₹4,939 each), plus a 2S 2200 mAh hardcase for compute.
3. XT60 pigtails / Traxxas-to-XT60 adapters, 12 AWG silicone wire, fuses.
4. FlySky FS-i6X + FS-iA10B (Robu ₹6,499) and an RC e-stop switch rated for 3S peak current; LiPo bags.
5. SkyRC T100 charger (₹4,959), if no balance charger is owned.
6. Hall encoder set: AS5600 or hall board, magnet ring and hub (about ₹600 plus machining).
7. **+12 mm wheel-hex extensions or wide-offset 12 mm hex wheels** (VERIFY part numbers; about ₹2–4k). This is the cheapest stability gain in the list.
8. 7075 square tube 15×15×1.5 for the mast, 3 mm dowel pins, a screw-lock USB-C cable for the D435i.
9. 6061-T6 3 mm plate (waterjet, IndiaMART ₹382–500/kg); 2–2.5 mm CF sheet for the deck; 3 mm acrylic for the test fit.
10. 50 mm EVA foam (₹249 per 1 ft²) plus a bumper plate; 5 mm foam board for the signature box.
11. M3 12.9 screws, nylocks, helicoils, medium threadlocker, nylon washers.
12. Spares: 2 front + 2 rear arms, 2 C-hubs, 2 rear carriers, 4 CVD driveshafts, spur and pinions (smaller pinion to gear for 9–10 m/s, about 18–20:1 overall), a spare tyre set in a second compound.

**Extra, by base model:**

| Base | Add | Approximate cost |
|---|---|---|
| VXL HD 68386-4 | GTR shock set (replaces Ultra Shocks); spare 6822 tub (₹3,856) so Config A can be rebuilt | ₹8–12k |
| VX3 68454-4 | 6822 tub + 6822-only parts for the v3 plate **or** a redrawn plate rev L; optional Velineon 3500 (₹20,382) to run the rule-named motor | ₹4–25k |
| Ultimate 68277-4 | Same LCG plate choice as the VX3; nothing else | ₹4k |
| Fiesta ST Rally | Slash arms, shocks, towers, SC 2.2/3.0 wheels and tyres on 12 mm hex, steering parts (VERIFY fit) | ₹20–30k |
| Slash 4x4 BL-2S HD (budget donor, ₹49.5k) | Velineon 3500 + VESC (ESC and motor replaced anyway) | ₹20k |

---

## 7. If the model we can buy is a compromise, how we still build a winning car

The winning car is made of five things. Only one of them depends on which RTR we buy:

1. **Structure, CG and stiffness:** our 6061 plate, deck and mast. This is independent of the model (the plate pattern is redrawn once if the tub is LCG).
2. **Powertrain and compliance:** VESC plus a current limit. This is independent of the model. Any 3,200–3,500 KV 540 motor works, and the Velineon 3500 is a ₹20k swap.
3. **Sensing and calibration:** D435i, BNO085, encoder, rigid mast, dowel pins. Independent of the model.
4. **Stability:** track width (hexes) plus a low kit. Independent of the model.
5. **Running gear:** bulkheads, diffs, arms, hubs, shocks. **This is the only part that comes with the RTR**, and all four candidates share the Slash 4x4 family. The weaker ones need ₹8–30k of parts to reach the same spec.

So the order of fallback is: VXL HD (Cinerigs backorder) → VX3 (Cinerigs backorder, or Ubuy in stock now) → Ultimate (if found at ₹70k or less) → Fiesta or BL-2S as a running-gear donor plus Slash parts. Whichever arrives, Config B optimised gives the same race car within about 1–2 mm of CG and 100 g. **Speed of delivery matters more than the model**: gate V1b (stock car autonomous) is on 31 Jan. If no Cinerigs ETA by about 20 Dec, take the in-stock VX3 from Ubuy (₹1.14 lakh landed; ask first whether customs will hold the transmitter).

---

## 8. Verify list before any metal is cut

1. Measure the contact-patch track (tyre-centre to tyre-centre) and the real tyre width.
2. Weigh the car and corner-weight it; tilt one axle 100 mm to get the real CG height (Report 3 §10.2). Recompute this report's table with the measured numbers (`cg_model.py`).
3. Measure every tub hole and boss height (measuring guide, Claude Doc in roboracer-chassis-purchase notes).
4. Confirm the LCG vs 6822 parts difference from the VX3 exploded view (not yet downloaded).
5. Confirm the D435i min-Z at 848×480, and the shock tower height relative to the camera position.
6. Confirm part numbers for the hex extensions and the GTR shock set.
7. Organiser e-mail: torque convention and measurement method, IR projector policy, second car (Report 3 §11.4).

Sources: traxxas.com product pages for 68386-4, 68454-4 and 68277-4 (13 Dec 2026); Slash 4x4 VXL 68086-4 and VX3 68454-4 owner's manuals (laptop folder 03_Full_Chassis_Manuals); RoboRacer General Rules 3.2026-draft; Report 3 Rev 1.1; purchase workbook 13 Dec. Full link list: `LINKS_ALL.md` / `links_all.csv` (177 unique links).
