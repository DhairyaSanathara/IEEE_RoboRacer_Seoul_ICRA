# RoboRacer ICRA 2027: funding proposal knowledge base (team copy)

Prepared 14 December 2026 (IST) for the Ahmedabad University RoboRacer team. This is the long version for the team to read. The short version that goes to the professor is `AU_RoboRacer_ICRA2027_Funding_Proposal.pdf` (5 pages, plain black, also as .docx). Every number in the short version comes from here.

## 0. How to use this

- Read sections 1 to 3 to understand what we are asking for and why.
- Section 4 is the full budget with every vendor link. Section 5 is the headroom maths.
- Section 9 lists what is still open. **Ask Samarth for anything technical** (he is the main person to work with on hardware and code).
- Before mailing: fill in Nimay sir's full name and designation, confirm the team size (4 assumed), and confirm which Jetson and camera we own (section 3).
- Mail rules from Sd's note: send to Nimay sir only, no CC. A separate later email goes to Keyur sir and Amol sir (plus security), and Rahul sir for HPC (Sam and all). Names and roles to be confirmed for that email.

## 1. What changed since the dean brief (same day)

The dean brief (thread "Prepare funding brief for the associate dean", Drive folder `1eU4wjo14FsamSDV_u7zK7EuLJfseVs5-`, PR #8) asked only for the car and its essential parts, ceiling Rs 1,90,000 with 10% contingency. This proposal is wider, as Sd asked:

| Topic | Dean brief | This proposal |
|---|---|---|
| Scope | Car + PO-02..08 | Car + all electronics + mechanical, spares, lab track + IEEE/RAS membership + ICRA registration |
| Electronics heading | Purchase orders | All under **Consumables** (so the professor's office can buy them directly) |
| Safety margin | 10% contingency | Base total shown, then x1.25, **x1.5 (requested)**, x2.0 (upper limit) |
| Owned compute and camera | Assumed fine | Flagged: replace if it is an old Jetson Nano or a plain D435 (conditional lines) |
| Travel | Not included | Still not included; indicative figure given |

Car import numbers are taken unchanged from the procurement brief (thread "Find cheapest worldwide Slash import via FedEx", Drive doc `1Mpsqs8W38ohHOioDj3c3wBdWsF77EG5FdVKlbW_5Li0`, spreadsheet `1OcbJcxN5pU6ZZCqXWKPaKC_UaxqshR7K`, PR #9), as revised in the dean brief rev 2.

## 2. Competition facts and the vehicle rules

- **Event:** 32nd RoboRacer Autonomous Racing Competition at IEEE ICRA 2027, COEX, Seoul, 24 to 28 May 2027. Practice 25-26 May, qualifying time trial 27 May, head-to-head 28 May (event site toolkit dates, "subject to change").
- **Track:** first 3D off-road track. Organiser car = same 1/10 chassis with a depth camera and IMU instead of 2D LiDAR.
- **Registration:** about 4 Feb to about 18 Apr 2027 (toolkit offsets). Final only with an autonomous-driving video and a priced hardware list. "Registration to ICRA 2027 is expected for all competitors." Accommodation is paid by participants. Team entry fee: not announced.
- **General Rules v3.2026-draft** (https://icra2027-race.roboracer.ai/rules.html):

| Rule | Limit | Our plan |
|---|---|---|
| Width | 296 mm +/-10% = 266-326 mm | 296 mm (Slash) |
| Length | 568 mm +/-10% = 511-625 mm | 568 mm stock, about 598 mm with foam bumper |
| Height | up to 400 mm | about 310 mm with camera mast |
| Mass | up to 5 kg | target 4.5 kg max, estimate about 3.9-4.5 kg |
| Motor | one drive motor, torque up to 0.237 N m (+10% = 0.2607) | Velineon 3500 KV + VESC motor-current limit |
| Drive battery | up to 4S; other batteries not limited | 3S drive pack + separate 2S compute pack |
| Bumper | soft front bumper at least 5 cm | 50 mm EVA foam |
| Signature | 12 x 12 cm panel at 10-30 cm height | printed/PVC panel |
| Kill switch | required | 3 layers: Jetson software stop, STM32 100 ms deadman + RC kill, hardware RC e-stop on drive power |
| Sensors | LiDAR allowed (<=40 Hz), cameras unlimited, no GPS | camera-first, no LiDAR |
| Cost | about US$5,000 (estimate, "from 2027") | about US$2,200-2,600 at retail |

Open with the organisers (alignment review section 4): which torque-constant convention they use (rule arithmetic implies Kt = 8.3/KV, textbook is 9.55/KV), and whether a vision-only car is fully eligible.

## 3. What we have, what we buy, and what fails the rules

| Item on hand | Verdict | Why / action |
|---|---|---|
| NVIDIA Jetson | **Check model.** Usable if Orin Nano (Super) 8 GB | Report 3 Drive inventory lists an Orin Nano dev kit; the 10 Dec voice note says "Jetson Nano". The old Jetson Nano tops out at JetPack 4 / Ubuntu 18.04, so it cannot run the frozen JetPack 6.2 + ROS 2 Humble stack. If old: buy K1 (Rs 65,049). Not a rule issue. |
| Intel RealSense | **Check model.** Usable if D435i | Report 3 says "check which unit is on Car1"; the CAD models a plain D435. Team decision: the D435i's internal IMU is the VIO IMU, rigid with the camera. A D435 has no IMU. If D435: buy K2 (about Rs 44,000) or run D435 + BNO085 as a weaker fallback. Not a rule issue. |
| STM32 Nucleo-F401RE | OK | Safety gate and actuator owner (Report 5). |
| BNO085 (and BNO055) IMU | OK | BNO085 is vehicle reference / backup heading. One spare budgeted (C10). |
| Hobbywing QuicRun Fusion SE 1800 KV | **Fails** | About 0.46 N m at 100 A (textbook Kt), legal only under about 49 A, and its ESC cannot be set to that. Car1 mule only. Race car uses the Slash's Velineon 3500 KV + VESC 6. |
| BFMC (Bosch) car, 443 x 194 mm | **Fails size band** | Development mule only. |
| Reely Deathwatcher EVO (Car1) | **Fails size band** (on-road, 10 mm clearance) | Mule until 1 Feb 2027, then retired. |
| 2S 5200 mAh pack | OK | Compute pack (other batteries are unlimited). Check health. |
| SRT DL3017 servo, URM37 ultrasonic | OK | Spares / optional. URM37 keep-or-drop still open. |
| Waveshare UPS module, BFMC powerboard | OK after validation | Powerboard must pass load and input-range tests; else fabricate CTU powerboard (Rs 6-12k, not in base). |
| LiDAR | Not needed | Allowed but the 2027 track is built around depth cameras. Not budgeted. |

## 4. Full budget with vendors and links

Prices from vendor pages on 13-14 Dec 2026 (GST included where shown). FX: ECB 10 Dec 2026, US$1 = Rs 92.78. Links were checked from a browser on 13-14 Dec; some shop sites block automated checks, so open each one before ordering.

### A. Equipment: race vehicle (import via FedEx): Rs {{TV}}

{{VEH}}

### B. Consumables: electronic components: Rs {{TC}}

All electronics sit under Consumables. Items the professor's office buys directly are booked here.

{{CON}}

### B2. Conditional electronics (not in base): Rs {{TK}}

{{CND}}

### C. Mechanical materials, spares and lab test track: Rs {{TM}}

{{MEC}}

Lab track detail (Report 6): minimum viable track Rs 71,440, full validation track Rs 1,40,295, with V6 upgrades Rs 1,45,895 (about Rs 1.6 lakh with 10%). The lean variant (phone timing, team laptop as lab PC, no extra lights) is about Rs 48,000 and is what we budget. Upgrade later with IR break-beam timing gates (about Rs 6,300 for three) and a C920 overhead webcam (Rs 7,849) if money allows.

### D. Memberships and registration (4 members assumed): Rs {{TF}}

{{FEE}}

Per member: about Rs {{PP}} (IEEE student US$25 + RAS student US$11 + ICRA early-bird RAS student US$420). Other ICRA 2027 student rates: IEEE student member US$450 early / 670 standard / 720 on-site; student non-member US$550 / 750 / 800. Workshops (24 and 28 May) are extra and optional (RAS student US$100 early). Early bird ends on a date still TBD; registration opens early Feb 2027; full refund less US$50 until 9 Apr 2027. ICRA 2026 had a cheaper "Competition Only Registration" through the competition organiser: ask on the RoboRacer Slack. IEEE students joining between 1 Mar and 15 Aug pay half dues; INR payment by UPI is accepted.

### Not in this request: travel

From Report 1 (planning ranges, 11 Dec 2026), per person for 7 nights: return flight Ahmedabad-Seoul Rs 50,000-70,000, shared accommodation Rs 35,000-60,000, meals Rs 12,000-20,000, Korea visa and insurance extra; total about **Rs 1.12-1.77 lakh per person**. For 4 competitors plus a mentor, Report 1 puts the whole trip at Rs 8.3-14.0 lakh before badges. Car shipping and LiPo carriage rules (UN38.3) are separate. This goes in a later request.

## 5. Totals and safety headroom

| Head | Rs |
|---|---|
| A. Equipment: race vehicle | {{TV}} |
| B. Consumables: electronics | {{TC}} |
| C. Mechanical, spares, lab track | {{TM}} |
| D. Memberships and registration | {{TF}} |
| **Base total** | **{{BASE}}** |
| Base + conditional electronics (B2) | {{BASEK}} |
| Base x 1.25 | {{B125}} |
| **Base x 1.5 (requested sanction)** | **{{B15}}** |
| Base x 2.0 (upper limit) | {{B2}} |

Sd's typed note said "1.25% + safety amount" and the voice note said 1.5 to 2x. We show all three and request 1.5x, with 2x as the stated upper limit. The 1.5x figure already covers every conditional item.

What the headroom absorbs: exchange rate, FedEx's real freight (Rs 14k contract vs Rs 26k list, which also moves duty because freight is in the customs value), customs classification, price rises, crash damage, the conditional items, and ICRA standard-rate fees if early bird is missed (4 x US$220 = about Rs 81,600 more).

## 6. Charges comparison

### Car

| Seller | Country | Model | Price | Landed Rs (Rs 14k freight) | Stock 14 Dec |
|---|---|---|---|---|---|
| Cinerigs / The Stockist | India | VXL HD | Rs 58,000 | 58,000 | Sold out |
| Cinerigs / The Stockist | India | VX3 | Rs 59,000 | 59,000 | Sold out |
| Ubuy India | US stock | VX3 | Rs 51,207 + ship + customs | ~1,03,400 | 10 left |
| New Sun Racing | USA | VXL HD | US$399.95 | 1,04,900 (1,28,900 at list freight) | Available, ships US/MX only |
| Modellbau Lindinger | Austria | VXL HD | EUR 374.96 ex-VAT | 1,06,200 | In stock, few left |
| New Sun Racing | USA | VX3 | US$429.95 | 1,10,600 | Available |
| Modellbau-Profi | Germany | VX3 | EUR 403.32 ex-VAT | 1,12,100 | In stock |
| Hobbies Direct | Australia | VX3 | AUD 676.14 ex-GST | 1,13,500 | 1 in stock |

Customs: HS 9503 00 10, BCD 70%, SWS nil (Notification 03/2026), IGST 18% = x2.006 on CIF. FedEx disbursement 2.5% of duty (min Rs 500) + GST. Research concession (45/2025-Customs, old 51/96) needs DSIR registration; AU is not in DSIR's Oct 2025 directory. 2.4 GHz transmitter: licence-exempt, but Customs may ask for an ETA self-declaration; fallback is to ask the seller to remove it (we use our own FlySky). No LiPo in the shipment.

Purchase options discussed for the dean meeting (rev 2): (1) personal import "for personal use" = mis-declaration, not recommended; (2) AU pays the vendor directly, slower; (3) team buys legally with pre-approval and AU reimburses = recommended if speed matters.

### Electronics

Buy in India on GST invoices where a genuine product exists (Robu, Robocraze, Fab.to.Lab, Probots, Think Robotics). Exceptions that must be imported: Trampa VESC 6 MkVI (no Indian distributor; Flipsky clones in India do not meet the 80/120 A rating or need 4S), Hobbywing sensored motor (conditional), DFRobot converter (small; or substitute an Indian buck-boost), Traxxas crash spares (Indian stock is one or two units per line).

## 7. Procurement and funding route

- Source: **School funds** (SEAS). Wording in the proposal asks for School funds, leaves the exact budget head to the professor.
- Vehicle: university purchase, FedEx import on the university account (needs IEC, GSTIN, FedEx account number).
- Electronics: purchased directly by the professor's office and booked under **Consumables**.
- Mechanical + track: local purchase against bills.
- Fees: paid on IEEE and ICRA portals.
- Every line: quotation + invoice; unused money returned; car, track and software stay with AU.

## 8. Timeline (programme gates, Reports 3-7)

V0 purchase 20 Dec 2026 · V1 baselines 15 Jan 2027 · V1b stock Slash autonomous 31 Jan · V2 design freeze 5 Feb · V3 own chassis running 20 Feb · V4 A/B decision, 10 clean laps 10 Mar · V5 registration video + hardware list 15 Mar · V6 race-ready 30 Apr · race 24-28 May. VESC ordered after the organiser torque reply, latest 10 Jan.

## 9. Open items

1. Nimay sir's full name and designation (proposal "To" line).
2. Team size for ICRA registration (4 assumed).
3. Exact Jetson and RealSense models on hand (decides K1, K2). Ask Samarth.
4. Health of the owned 2S pack and validation of the BFMC powerboard.
5. Cinerigs restock date (saves about Rs 46,000 if in time).
6. FedEx contract freight and broker's HS/IGST view; ETA for the radio.
7. Organiser answers: torque convention, vision-only eligibility, competition-only pass, team fee.
8. Later email to Keyur sir and Amol sir (and security), and to Rahul sir for HPC: names and roles to confirm.

## 10. Sources read

- Sd's RoboRacer Drive: dean brief folder (rev 2 PDFs, voice-note translation), Quotations folder (procurement brief, landed-cost xlsx, vendor emails MAIN_1-6), chassis purchase comparison (13 Dec), Reports 3-7 and alignment review folders, "02 Team reports and research" (Report 1 Strategy, Report 2 Operating Handbook, Research3), project log.
- Team drive (read only, nothing uploaded there): Research3 doc incl. TEAMDISCUSSION decisions (summarised in the shared fact sheet used by Reports 3-7).
- Official: https://icra2027-race.roboracer.ai/ (rules, registration, FAQ, event.json), https://2027.ieee-icra.org/attend/registration-information/ (fees, fetched 13 Dec 2026), IEEE R10 dues table (student US$25, RAS student US$11).
- Vendor pages fetched 14 Dec: Robu Orin Nano Super Rs 65,049; Think Robotics D435i Rs 43,999.99 (out of stock); Robocraze BNO085 Rs 2,039; Fab.to.Lab Pololu RC switch with relay Rs 1,240.81; Probots XT90-S pair Rs 749; Robu LiPo bag Rs 331. Others from the 13 Dec purchase workbook.
