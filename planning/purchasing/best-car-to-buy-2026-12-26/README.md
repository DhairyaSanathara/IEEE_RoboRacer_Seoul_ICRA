# Best rule-legal car to buy now (26 Dec 2026)

Question (Sd, 26 Dec 2026): the best car to buy now for IEEE RoboRacer at ICRA 2027, legal under the rules, available in high volume, good quality.

Tags: **[checked]** = read today on the source page. **[inferred]** = my calculation or reading, not stated by a source.

## Answer

**Buy the Traxxas Slash 4x4 Brushless VX3, part 68454-4** (1/10, 4WD, RTR, battery and charger not included).

- It is the current Slash 4x4 brushless model. The older Slash 4x4 VXL 68386-4 is listed as discontinued at Wheelspin Models. [checked]
- It is exactly the size the rules are centred on, from the brand the rules recommend, and it is the most widely sold 1/10 short-course truck, so spares are easy to get (including in India). [checked for size and brand; "most widely sold" is common knowledge, not measured]

## Where to buy (checked 26 Dec 2026)

| Seller | Price | Stock | Notes |
|---|---|---|---|
| [Wheelspin Models, UK](https://wheelspinmodels.co.uk/i/traxxas-slash-4wd-vx3-394677/) (authorised Traxxas dealer) | £439 (RRP £489.99) | Black "Ships same day"; green, orange, red, 40th "Ships next day" [checked] | "Worldwide shipping available at checkout". India at checkout not confirmed. UK VAT should come off for export (from our 14 Dec notes). Fits the university FedEx route. |
| [desertcart.in](https://www.desertcart.in/products/873176894-traxxas-slash-4x4-brushless-short-course-truck-green) | ₹81,477 to ₹84,334 (Google Shopping, 26 Dec) | Not shown on the page | Its FAQ says prices include customs and delivery is 4 to 9 business days. Easiest door-to-door, most expensive. |
| [Cinerigs, Mumbai](https://cinerigs.in/product/traxxas-slash-4x4-vx3-brushless-rtr/) | ₹59,000 | **Out of stock** [checked] | Cheapest in India if it comes back. Worth an email to ask for an ETA. |
| [traxxas.com](https://traxxas.com/slash-4x4-brushless-68454-4) | US$429.95 | "Available" [checked] | Reference price only. |

Not available in India today: Havoc Hobby lists every Slash 4x4 as sold out; Cinerigs Slash 4x4 VXL (₹58,000) is out of stock. [checked]

## Rule check

Rules: General Rules v3.2026-draft (roboracer.ai/rules, unchanged since 21 Sep 2026). The ICRA 2027 competition rules are still "To be announced" (event repo, last change 8 Dec 2026). [checked]

| Rule | Limit | Slash 4x4 VX3 68454-4 | Result |
|---|---|---|---|
| Width | 296 mm ±10% (266 to 326) | 296 mm | Pass (centre of band) |
| Length | 568 mm ±10% (511 to 625) | 568 mm | Pass (centre). Leaves 57 mm for the soft front bumper. |
| Height | ≤ 400 mm | 193 mm stock | Pass; ~207 mm left for camera mast |
| Weight (fully equipped) | ≤ 5 kg | 2.64 kg stock | Pass; ~2.36 kg left for compute, sensors, bumper |
| Chassis | free; recommended Traxxas 1:10 | Traxxas 1:10 | Pass, recommended brand |
| Drivetrain | 2WD or 4WD | 4WD | Pass |
| Battery (drive) | up to 4S LiPo | 2S/3S | Pass |
| ESC | free; VESC recommended | VX3 (swap to VESC later) | Pass |
| Motor torque | ≤ 0.237 N·m + 10% (defined as 100 A at 3500 Kv) | V3200, 3200 Kv | **Pass only with a current cap.** [inferred] Kt ≈ 9.55/Kv ≈ 0.0030 N·m/A, so cap motor current at about 87 A in the VESC, or fit a Velineon 3500 (the organisers' recommended motor). |
| Front bumper | soft, ≥ 5 cm | none in the box | Must add. Organisers' example: TRA7436 + TRA7437 + TRA7415X. |

Watch-outs:
- Ground clearance is 47 mm (LCG chassis). The discontinued VXL had 72 mm. For the 3D off-road track this is a real trade-off. [checked numbers; impact inferred]
- The organisers' reference build is on the Slash 4x4 platform. Whether their laser-cut deck bolts straight onto the new LCG chassis is not checked. [inferred risk]

## The team's b26v1 car (Reely chassis) does not meet the size rule

The OdyssiX `b26v1` race car is built on the Reely Deathwatcher EVO (FS53113CE). Conrad's manual gives **420 × 195 × 135 mm**, wheelbase 260 mm, about 1,150 g. [checked]

- Length 420 mm vs minimum 511 mm: **91 mm short**.
- Width 195 mm vs minimum 266 mm: **71 mm narrow**.

So it cannot pass inspection under the current draft rules unless the organisers grant an exception. Good as a test mule, not as the race car. (The org repo is read-only for us: this is for Sd to raise with the team.)

## Runner-up

**Traxxas Slash 4x4 Ultimate 68277-4**: best on paper (lighter at 2.28 kg, Velineon 3500 = the exact recommended motor, aluminium parts). But traxxas.com shows it **out of stock**, and Indian and UK listings found today could not be confirmed in stock. Buy it only if a seller confirms stock.

Other brand, if Traxxas falls through: **ARRMA Senton 4x4 223S BLX V4** (558 × 305 × 210 mm, 3.55 kg, 3100 Kv, US$339.99) passes the size band, but leaves only ~1.45 kg for the whole autonomy kit and is not the organisers' platform. India stock not checked.

## Sources
- Rules: https://github.com/f1tenth/roboracer-site/blob/main/public/rules.md ; https://github.com/f1tenth/icra2027_race/blob/main/pages/competition_rules.md
- Organiser build on Slash 4x4: https://github.com/f1tenth/f1tenth_doc/blob/main/getting_started/build_car/bom.rst
- Traxxas specs: https://traxxas.com/slash-4x4-brushless-68454-4 , https://traxxas.com/slash-4x4-vxl-68386-4 , https://traxxas.com/slash-4x4-vxl-ultimate-68277-4
- Wheelspin: https://wheelspinmodels.co.uk/i/traxxas-slash-4wd-vx3-394677/ , https://wheelspinmodels.co.uk/i/traxxas-slash-4x4-vxl-ehd-371556/
- Reely: https://asset.conrad.com/media10/add/160267/c1/-/gl/001289806ML02/manual-1289806-reely-tc-04-deathwatcher-evo-brushed-110-rc-model-car-electric-road-version-4wd-rtr-24-ghz.pdf
- ARRMA: https://www.arrma-rc.com/en/product/ARA4303V4T2.html
