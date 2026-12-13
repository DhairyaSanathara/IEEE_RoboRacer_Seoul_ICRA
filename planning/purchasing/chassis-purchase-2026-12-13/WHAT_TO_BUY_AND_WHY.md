# RoboRacer ICRA 2027 car: what to buy and why

Dec 13, 2026 · @Dhairya Sanathara

## Recommendation at a glance

**Buy one genuine Traxxas Slash 4x4 brushless from the Indian dealer (Cinerigs / The Stockist, Mumbai), then build our own 6061 aluminium plate chassis on its running gear.** Electronics are bought separately at a good level, from Indian online shops wherever possible.

| Step | What | Approx. cost |
| --- | --- | --- |
| 1 | Slash 4x4 VXL HD 68386-4 from Cinerigs (VX3 68454-4 only if the VXL HD stays out of stock) | ₹58,000–59,000 |
| 2 | Race electronics and safety: VESC 6 MkVI, 3S hardcase LiPo, FS-i6X kill chain, SkyRC T100 charger, EVA bumper, wheel encoder | ₹55,000–60,000 |
| 3 | Config B: our own 6061-T6 plate chassis (waterjet or CNC, local) | about ₹14,000 |
|  | **Purchase orders PO-01 to PO-07** | **about ₹1.2 lakh** |

**Why this stands out, in five lines:**

1. **It is the size the rules are written around.** At 568 × 296 mm, the Slash 4x4 sits in the middle of the legal band (width 266.4–325.6, length 511.2–624.8 mm), with room for the 5 cm bumper.
2. **It is the cheapest genuine car we can buy in India.** Importing the same car costs about ₹1.05 lakh, and customs can refuse the transmitter.
3. **Spares exist in India.** If we break a part on 15 Jan, we can replace it in days, not weeks.
4. **We get metal without paying for metal.** No aluminium Slash chassis is sold any more, so we cut our own plate for about ₹14k and keep every Traxxas driveline part.
5. **Electronics are where the money goes.** The VESC proves torque compliance by its current limit and gives us telemetry, which is what scrutineering and autonomy need.

**Comparison score (from the purchase workbook):** Slash VXL HD at Cinerigs 85/100 · Slash VX3 at Cinerigs 85/100 · our aluminium Config B 83/100 · best non-Traxxas option (Arrma Senton) 72/100.

## Our point of view: the bought car is the backup base

We plan to make our own aluminium chassis. So why buy a whole car? Because the car we buy does four jobs that our own chassis cannot do by itself:

1. **It is the backup we can always race.** Our first plates (rev A) are drawn from estimates, not measurements. If a plate cracks at V3 or the geometry is wrong, we bolt the parts back into the stock tub and keep going. Registration needs an autonomous video by about April, so we cannot be left without a car.
2. **It is the measuring template.** Our chassis must match the Slash bulkhead, diff, skid and shock-tower holes exactly. We cannot design rev B correctly without a real car on the bench to measure.
3. **It is the cheapest way to get the base, wheels and everything else.** Our chassis is only a plate. It still needs diffs, driveshafts, arms, shocks, hubs, wheels, tyres, servo and motor. Bought loose (mostly imported, plus 50% duty), those cost more than the whole car at ₹58,000.
4. **It lets autonomy start now.** The software team gets a driving car from 15 Jan, while the chassis is still being designed.

### How it fits with our own chassis

| Part of the bought car | Backup car (Config A, stock tub) | Our chassis (Config B, 6061 plate) |
| --- | --- | --- |
| Plastic tub | Stays as the backup base | Measured, then put on the shelf |
| Bulkheads, diffs (6788 front, 6789 rear), driveshafts | Fitted | Moved across: same bolt pattern |
| Arms, shocks, steering, hubs | Fitted | Moved across |
| Wheels and tyres | Fitted | Moved across |
| Servo (2075) and motor (Velineon 3500) | Fitted | Moved across |
| Stock ESC, TQ radio, body | Manual driving and backup only | Not used (VESC, FS-i6X kill chain instead) |
| Our bought electronics (VESC, Jetson, D435i, STM32) | Mounted on the deck | Mounted on the deck |

**The honest limit:** one car means one set of running gear. While it sits in our chassis, the backup tub is empty. Because both chassis use the same mounting holes, switching back takes about one to two hours on the bench. That is enough of a backup until V4 (10 Mar). If both must run at the same time after V4, we buy the second car then, as the team already decided.

### What this changes in the pick: VXL HD over VX3

From the backup point of view, the **Slash 4x4 VXL HD 68386-4** is the safer buy:

- Its standard tub (6822) is sold on Amazon.in for ₹3,856, so a spare backup base is cheap and quick. The VX3 uses a new Low-CG tub, and we found no Indian listing for it.
- The VX3 came out in November 2026, so few of its spare parts are in shops yet. The VXL HD shares parts with ten years of Slash 4x4s.
- Its Velineon 3500 KV motor passes the torque rule with no question. The VX3 motor (about 3200 KV) is only just above the line.

The VX3 handles better because of its low centre of gravity, but our own plate chassis will be low anyway. **Recommendation: buy the VXL HD.** Take the VX3 only if the VXL HD stays out of stock past early January.

### Base package to buy (backup + running gear)

| # | Item | Why we need it | Where / price |
| --- | --- | --- | --- |
| B1 | Slash 4x4 VXL HD 68386-4 RTR | Backup base, running gear, wheels, servo, motor | Cinerigs, Mumbai ₹58,000 (+ about ₹1,500 shipping) |
| B2 | Spare stock tub, Traxxas 6822 | A second backup base, and a tub we can cut, scan or measure without stripping the car | Amazon.in ₹3,856 |
| B3 | Spare wheel and tyre set, 12 mm hex, set of 4 | Tyres wear out fast in testing. Keeps the race set fresh | Amazon.in about ₹5,250 (generic 4-pack); genuine Traxxas 6873 pair ₹4,762 |
| B4 | Crash spares bundle: arms 3655X × 2, steering blocks 6837, HD driveshafts 6851X/6852X, spur gear 3956 | The parts that break first in crashes. Without them one crash stops both cars | One US seller, about US$60–80 + shipping + 50% duty, about ₹9,000–11,000 |
|  | **Base package total** |  | **about ₹77,000–79,000** |

The electronics (VESC, battery, radio, charger, bumper, encoder) and the aluminium plates are on top of this, as listed in the budget section.

**Plan C if our own plate fails and time is short:** Cobra Racing sells a carbon-fibre rolling chassis kit made for Slash 4x4 running gear (listed from US$14.95 to US$199.95 depending on options; price and India shipping not yet checked). Do not buy it now. It only matters if Config B fails at V3 and we want a stiffer chassis than the stock tub.

## What the rules demand and how we scored

Source: ICRA 2027 RoboRacer General Rules v3.2026-draft. Every option in the comparison was checked against these lines.

| Rule | Limit | What it means for buying |
| --- | --- | --- |
| Width (fully equipped) | 266.4–325.6 mm | Slash 296 mm passes with margin on both sides |
| Length (fully equipped, incl. bumper) | 511.2–624.8 mm | 568 + 30 mm bumper = about 598 mm, passes |
| Height | ≤ 400 mm | Camera mast must stay under 400 mm |
| Mass | ≤ 5 kg | Slash about 2.3–2.8 kg + about 1.7 kg autonomy kit, about 4.5 kg, passes |
| Motor | one motor, torque ≤ 0.2607 N·m (0.237 + 10%) | Needs about 3184 KV or higher at a 100 A limit. Velineon 3500 passes, QuicRun 1800 KV fails |
| Drive battery | ≤ 4S | We run 3S (2S for early tests) |
| Front bumper | soft, ≥ 5 cm, must not fall off | 50 mm EVA, bolted. The Traxxas 7436 foam is only 23 mm and fails alone |
| Signature box | 12 × 12 cm filled at every height from 10 to 30 cm | Plan the mast and box on the deck early |
| Safety | no GPS, mandatory remote kill switch | FS-i6X channel into the STM32 kill chain |
| Cost cap | about US$5,000 retail | Our car is about US$2,200, passes |

**How the score works (out of 100):** Report 3's seven weighted criteria, each scored 0–5: rule margin 20, 3D/off-road ability 20, centre of gravity and packaging 15, spares in India 15, time to first drive 15, cost 10, learning value 5. Any rule FAIL scores 0. Landed price = price × exchange rate + shipping, then customs of 50% on parts or 110% on complete cars when imported. Parts use five criteria: fit 30, quality/genuine 20, cost 20, availability 20, support 10.

## Full chassis comparison and the winner

Twenty-six offers were compared in the workbook. These are the ones worth talking about. "Equipped length" includes the 30 mm bumper allowance.

| Rank | Option | Equipped L × W (mm) | Chassis | Where | Landed cost | Rules | Score |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 1 | Traxxas Slash 4x4 VXL HD 68386-4 | 598 × 296 | plastic tub | Cinerigs, Mumbai | ₹59,500 | PASS | 85 |
| 2 | Traxxas Slash 4x4 VX3 68454-4 (Low-CG) | 598 × 296 | plastic LCG | Cinerigs, Mumbai | ₹60,500 | PASS (KV to confirm) | 85 |
| 3 | Slash 4x4 BL-2S HD | 598 × 296 | plastic | Cinerigs, Mumbai | ₹49,500 | CHECK (2S motor torque, may need a swap) | 83 |
| 4 | **Our 6061 plate chassis + Slash running gear (Config B)** | 598 × 298 | **3 mm 6061-T6 aluminium** | made locally | ₹59,400 incl. donor car | PASS | 83 |
| 5 | Slash 4x4 Ultimate | 598 × 296 | plastic LCG | MRC Hobbies, Mumbai | ₹59,500 | CHECK | 82 |
| 6 | Slash 4x4 VXL HD, Amazon.in importer | 598 × 296 | plastic tub | Amazon.in | price varies | PASS | 78 |
| 8 | Arrma Senton 4x4 223S | 588 × 305 | composite | Amazon.in | ₹74,206 | CHECK | 72 |
| 13 | Team Associated Pro4 SC10 | 595 × 292 | composite | Ubuy India | ₹62,607 | CHECK | 68 |
| 16 | Losi Tenacity TT Pro | 566 × 297 | 4 mm aluminium | HobbyTown, USA | about ₹1.2 lakh | CHECK | 65 |
| 18 | Tekno SCT410 2.0 (kit, no electronics) | 532 × 292 | 4 mm aluminium | Tekno RC, USA | about ₹73,000 (kit only) | CHECK (close to the 511 mm minimum) | 64 |
| ✗ | ZD DBX-10, HSP 94170, Reely, our BFMC car | under 511 mm or too narrow | — | — | — | FAIL size | 0 |

**Why the Slash wins over the others:**

- **Senton and Pro4 SC10** fit the size band too, but cost more and have no spare parts stocked in India. One broken hub carrier means an import and 2–4 weeks lost.
- **Tekno and Losi** have the aluminium chassis Sd wants, but Tekno is a bare kit (we would still buy every electronic part and it sits only about 20 mm above the minimum length), and the Losi is mostly discontinued and costs about double.
- **Cheap options (HSP, ZD, Reely)** fail the size band outright. Saving ₹15–25k there would cost a car we cannot race.
- **The same Slash imported** (US dealers via forwarder) scores only 70 because it lands at about ₹1.06–1.08 lakh with transmitter customs risk.

**VX3 or VXL HD?** Both score 85. From the backup point of view (see the section above) the **VXL HD 68386-4** wins: its 6822 tub is sold in India for ₹3,856, its spares are everywhere, and its Velineon 3500 KV motor passes the torque rule with no doubt. The VX3 is newer (Nov 2026) with a Low-CG tub we could not find in India, and its motor (about 3200 KV) is only just above the 3184 KV line. Take the VX3 only if the VXL HD stays out of stock past early January. Both were sold out on 13 Dec, so call +91 93722 16165 for the next stock date.

## Why one complete car first, then parts separately

**Why not build from loose parts on day one?** A Slash driveline bought part by part (diffs 6788 front / 6789 rear, shafts, hubs, arms, shocks, servo, steering) costs more than the whole RTR in India, and much more if imported, because customs adds 50–110% to each parcel. The RTR also gives us a known-good reference car (Config A) to measure, drive and start autonomy on before 15 Jan.

**Why buy the electronics separately and not upgrade inside the box?**

| Reason | Detail |
| --- | --- |
| Torque compliance | The stock Traxxas ESC cannot cap current or log it. A VESC limits phase current, which is how we prove the 0.2607 N·m limit to scrutineers |
| Autonomy control | The VESC takes commands over UART/CAN from the STM32 and reports speed and current. The stock ESC only takes PWM |
| Price | Batteries, radio and charger are cheaper at Robu and Robocraze than bundled or imported (3S 5200 hardcase ₹4,839; FS-i6X + iA10B ₹6,499; SkyRC T100 ₹4,959) |
| Safety | The FS-i6X gives a dedicated kill channel into the STM32. The Traxxas TQ radio has no spare channel for that |
| Import risk | An imported RTR can be held at customs for its transmitter (BIS / WPC). Buying the car in India and the radio locally avoids that completely |

**Why our own aluminium chassis instead of buying a metal one?** No aluminium Slash 4x4 chassis is sold today (the STRC kit is discontinued, and Hot Racing, Integy and GPM sell only parts). 6061-T6 plate costs ₹382–500 per kg in Maharashtra and local waterjet costs ₹3,200–4,500 per hour, so our plates come to about ₹14k. Every Traxxas driveline part bolts straight on, so spares stay the same.

**Rule for spares:** bundle all spare-part orders with one seller (Cinerigs first). Import from one US eBay seller only if India has no stock, because each listing adds about US$14–30 shipping before duty.

## Electronics picks (good level, not the most expensive)

| Part | Pick | Where / price | Why this one |
| --- | --- | --- | --- |
| Motor | Velineon 3500 KV (comes with the car) | in the box (spare ₹16,108–20,382) | Passes the torque rule. No purchase needed |
| ESC | VESC 6 MkVI (80 A cont., 120 A burst) | Trampa, about ₹32,000 landed | Current limit proves torque compliance, UART/CAN control, telemetry. Order after the organiser replies on the torque method |
| Budget ESC fallback | Flipsky Mini V6 MK5 | Technobotix ₹10,249 | Same firmware, lower current. Fine for Config A tests |
| Drive battery | 3S 5200 mAh 45C hardcase LiPo | Robu ₹4,839 (buy 1 now, 2 more by V2) | Within 4S, hardcase survives crashes |
| Charger | SkyRC T100 | Robu ₹4,959 | Balance charging for 2S/3S, safe storage mode |
| Radio and kill switch | FlySky FS-i6X + iA10B receiver | Robu ₹6,499 | Spare channels for the mandatory remote kill, iBUS into the STM32 |
| Wheel encoder | Hall encoder (or AS5600) | Robu ₹471 / ₹749 | Wheel speed for odometry and the 100 ms deadman |
| Bumper | 50 mm EVA foam sheet | Amazon.in ₹249–1,298 | Meets the ≥ 5 cm soft bumper rule. Bolt it, do not glue |
| Compute | Jetson Orin Nano Super | owned | JetPack 6.2 + ROS 2 Humble frozen |
| Camera | Intel RealSense D435i (one, front) | owned | Depth + IMU for VIO. Second camera only after V4 |
| Microcontroller | STM32 Nucleo | owned | Sole actuator authority, 3-layer kill chain |

**Do not cut corners on:** the ESC (compliance and control), the radio (safety rule) and the battery (fire risk). These three are where "good level" pays off.

## Buy, don't buy, and what will work

### Buy

- One Slash 4x4 VXL HD 68386-4 from Cinerigs, plus the base package (spare 6822 tub, spare wheels and tyres, crash spares)
- VESC 6 MkVI (after the organiser's torque reply), or the Flipsky Mini V6 as a stop-gap
- One 3S 5200 hardcase LiPo now, two more before V2 (5 Feb)
- FS-i6X + iA10B radio, SkyRC T100 charger, LiPo safe bag
- 50 mm EVA foam for the bumper, hall wheel encoder
- 6061-T6 plate (3 mm, per the rev D plate drawings) and local waterjet or CNC cutting for Config B
- A small spares bundle from one seller: spur/pinion, front and rear arms, steering knuckles, a spare servo saver

### Don't buy

| Item | Why not |
| --- | --- |
| An imported RTR (any brand) | About ₹1.05 lakh landed, transmitter can be held at customs, no warranty |
| Slash Platinum or 7421 Low-CG kit when buying the VX3 | The VX3 is already Low-CG. Platinum only adds aluminium hubs for much more money |
| Traxxas 7436 foam bumper alone | 23 mm, fails the 5 cm rule |
| QuicRun 1800 KV for the race car | Fails the torque rule (fine on the mule car only) |
| Flipsky 6.7 (4S-only) | Wrong voltage for our 3S plan |
| Losi, Tekno, Arrma, Pro4 SC10 | No spares in India, higher landed cost. Tekno is a bare kit near the minimum length |
| Carbon prepreg or vacuum kits | Expensive and slow. Aluminium plate does the job |
| A second car before V4 (10 Mar) | Decided at V4 after the A/B comparison |
| LiDAR | The team decided camera-only. Deck space is reserved if that changes |

### What will work

- **Config A (stock Slash + our electronics)** runs autonomy from V1 (15 Jan) with no fabrication risk.
- **Config B (our aluminium plate)** uses the same diffs, shafts, arms and shocks, so the A/B comparison at V4 measures only the chassis.
- **If Config B is not better by V4, we race Config A.** We lose nothing because the running gear is shared.

## Budget and cost cap

| PO | Item | Best price found |
| --- | --- | --- |
| PO-01 | Slash 4x4 VX3 / VXL HD (Cinerigs) | ₹58,000–59,000 |
| PO-02 | VESC 6 MkVI (landed estimate) | ₹32,110 |
| PO-03 | 3S 5200 hardcase LiPo × 1 | ₹4,839 |
| PO-04 | SkyRC T100 charger | ₹4,959 |
| PO-05 | FS-i6X + iA10B radio | ₹6,499 |
| PO-06 | EVA bumper foam + hall encoder | about ₹1,800 |
| PO-07 | Config B 6061 plates, cutting, fasteners | about ₹13,900 |
|  | **Total, purchase orders** | **about ₹1.2 lakh** (Report 3 range ₹1.03–1.27 lakh) |

**Cheaper path if money is tight:** Flipsky Mini V6 instead of the VESC 6 (saves about ₹22k) for Config A, and buy the VESC 6 only after the organiser confirms the torque method. Total then falls to about ₹98k.

**Full one-car programme** (two more batteries, spares, mast and signature box, crash replacements) comes to about ₹1.8–2.5 lakh. That excludes the Jetson, D435i and Nucleo, which we already own.

**Cost cap check:** the race car at retail is about **US$2,228**, against the US$5,000 cap. That leaves about US$2,700 of headroom if we later add a second camera or better sensors.

## Risks, things to verify, timeline and pitch points

### Verify before paying

1. **VX3 motor KV** only matters if we fall back to the VX3 (needs ≥ 3184 KV). The VXL HD's Velineon 3500 already passes.
2. **Stock date** at Cinerigs (both models sold out on 13 Dec). Call +91 93722 16165.
3. **Organiser reply** on the torque convention before ordering the VESC 6.
4. **Measured size** of the car with bumper and mast fitted, against the band, at V0/V1.
5. **Prices** in the workbook are from 13 Dec 2026; recheck on the day of purchase.

### Risks and fallbacks

| Risk | Fallback |
| --- | --- |
| Cinerigs stock does not arrive by early Jan | Slash 4x4 BL-2S with a motor swap, or Pro4 SC10 from Ubuy (₹62.6k) |
| VESC delayed | Flipsky Mini V6 (₹10,249, in India) |
| Config B plate cracks or flexes | Race Config A. Shared running gear means no loss |
| Customs on imported spares | Bundle orders, buy in India first |

### Timeline

V0 20 Dec: order car and radio · V1 15 Jan: Config A driving, autonomy starts · V1b 31 Jan: mule car retired · V2 5 Feb: Config B plates cut · V3 20 Feb: Config B running · V4 10 Mar: A/B comparison, second-car decision · V5 15 Mar: registration · V6 30 Apr: race-ready.

### Pitch talking points

- "We picked the car the rules are sized around, from the only Indian dealer, at half the import price."
- "We spend on the parts that win and pass scrutineering: a VESC that proves torque compliance, a real kill switch and safe batteries."
- "We get an aluminium chassis for about ₹14k by making it ourselves, because nobody sells one."
- "Config A and B share every moving part, so the comparison is fair and we can never be left without a car."
- "The whole car is about US$2,200, less than half the US$5,000 cap."

Supporting file: the purchase comparison workbook (RoboRacer\_Chassis\_Purchase\_Comparison\_2026-12-13.xlsx) with all 26 chassis offers, 74 part offers, rule checks and links.
