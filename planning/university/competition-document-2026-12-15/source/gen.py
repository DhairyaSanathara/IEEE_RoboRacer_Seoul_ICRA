import svg
# ---------- budget (₹ lakh): label, low, high, typical, colour, basis ----------
B=[("Hardware + spares (final list)",2.35,2.35,2.35,"#12305a","Final purchase list, 15 Dec: net ₹1,99,764 + fixed ₹35,000 spare = ₹2,34,764"),
   ("Import freight + customs",1.19,1.83,1.30,"#3f6ea5","Car (HS 9503 00 10, 100.6%) + Traxxas parts (9503 00 91, ~41.6%), FedEx ₹14-26k; depends on FedEx quote and broker"),
   ("IEEE, RAS + ICRA registration",2.78,4.53,2.86,"#1f6f78","5 students (4 members + technical mentor) × US$456 early (IEEE $25 + RAS $11 + ICRA $420) to $676 standard; 1 faculty $720-1,500; team fee TBA"),
   ("Travel, 6 people",4.74,13.80,8.52,"#2f7d4f","Per person ₹0.79 / 1.42 / 2.30 lakh (flights, visa, 7 nights shared, food, transport, insurance)"),
   ("Car carriage (excess baggage)",0.10,0.30,0.20,"#8aa05a","Hard case as checked baggage; airline-dependent"),
   ("Lab test track",0.48,1.40,0.71,"#b7791f","Report 6: lean ₹48k, minimum viable ₹71k, full ₹1.40 lakh; not in the final purchase list"),
   ("Contingency 10% (reg. + travel)",0.76,1.86,1.16,"#a6a6a6","Exchange rate, fare and hotel surges")]
tl=sum(r[1] for r in B); th=sum(r[2] for r in B); tt=sum(r[3] for r in B)
def L(v): return f"{v:.2f}"
brows="".join(f"<tr><td>{r[0]}</td><td class=r>{L(r[1])}</td><td class=r>{L(r[3])}</td><td class=r>{L(r[2])}</td><td class=n>{r[5]}</td></tr>" for r in B)
brows+=f"<tr class=tot><td>Total programme envelope</td><td class=r>{L(tl)}</td><td class=r>{L(tt)}</td><td class=r>{L(th)}</td><td class=n>Plus the team entry fee (not yet announced). Each further traveller adds ₹0.79-2.30 lakh + registration.</td></tr>"

CSS=open("style.css").read()
H=f"""<!DOCTYPE html><html><head><meta charset="utf-8"><title>AU RoboRacer ICRA 2027 Competition Document</title><style>{CSS}</style></head><body>

<section class=page>
<div class=head><div><div class=kick>Ahmedabad University · School of Engineering and Applied Science</div>
<h1>IEEE RoboRacer Autonomous Racing Competition at ICRA 2027</h1>
<div class=sub>Competition document for the University administration · 32nd RoboRacer race · COEX, Seoul, 24-28 May 2027</div></div>
<div class=meta>Prepared 15 Dec 2026<br>Team lead: Diyan Patel<br>Faculty mentor: Prof. Amol Gedam<br>Version 1.1 (6 pages)</div></div>

<div class=callout><b>Purpose.</b> This document explains, end to end, what the competition is, how a team qualifies, what it costs (as ranges, not guesses), who does what, how travel, visas and accommodation will be handled, what the University gains, and what is still unconfirmed. Every figure carries its basis. Where an organiser has not yet published something, it is marked <span class=tbc>TBC</span> rather than assumed.</div>

<h2>1. Summary for decision</h2>
<table class=kv>
<tr><td>What</td><td>An international autonomous racing competition for 1/10-scale self-driving cars, held as an official competition of IEEE ICRA 2027, the flagship conference of the IEEE Robotics and Automation Society (RAS).</td></tr>
<tr><td>When / where</td><td>On-site registration and practice 25 May, practice 26 May, qualification time trial 27 May, head-to-head race and awards 28 May 2027, COEX Convention Center, Seoul, South Korea (organiser timeline, "subject to change").</td></tr>
<tr><td>Who</td><td>4 student members, 1 student technical mentor and 1 faculty mentor (Prof. Amol Gedam). Travelling party of 6: the 4 students, the technical mentor (Samarth Prashant Bankar) and the faculty mentor.</td></tr>
<tr><td>Team goal</td><td>Qualify on the first attempt, finish in the top 4 of our cup (which also earns a workshop presentation slot), and target the win; leave a documented car, code base and lab track that later batches inherit.</td></tr>
<tr><td>Total envelope</td><td><b>₹{tl:.1f} lakh (low) · ₹{tt:.1f} lakh (typical) · ₹{th:.1f} lakh (high)</b>, of which hardware is fixed at ₹2,34,764 (final list). Detail in Section 6.</td></tr>
<tr><td>Decisions asked</td><td>(1) approve the hardware list and the FedEx import; (2) approve IEEE/RAS memberships in January and ICRA registration once our video is recorded (by mid-March 2027); (3) sanction travel in principle for 6 people (including both mentors) with a cap; (4) allot a 12 × 8 m lab space for the test track; (5) issue the letters needed for visas. Full list in Section 14.</td></tr>
</table>

<h2>2. The competition and its history</h2>
<div class=cols><div style="flex:1.05">
<p>RoboRacer (originally <b>F1TENTH</b>) was founded at the <b>University of Pennsylvania in 2016</b> together with the University of Virginia and UNIMORE (Italy). The first race ran at ES-Week 2016 in Pittsburgh. Since 2018 races have been held at least twice a year alongside major IEEE and IFAC conferences (ICRA, IROS, CDC, IV, ITSC, CPS-IoT Week, IFAC, VTC). The series was recently renamed RoboRacer; the exact rename date is not published.</p>
<p><b>Scale.</b> ICRA 2026 (Vienna, 27th race) had about <b>30 teams from more than 12 countries</b> and is described by the winning lab as the largest race so far. Recent winners include ETH Zürich (ForzaETH, ICRA 2023), TU Wien (22nd race, CDC 2024), UNICORN Racing, Korea (Master Cup, ICRA 2026) and VAUL, Canada (Classic Cup, ICRA 2026). Prizes are trophies and sponsor awards; <b>no prize money</b> has been announced for 2027.</p>
<p><b>What is new in 2027.</b> ICRA 2027 hosts the first <b>3D off-road</b> RoboRacer race on a non-planar track with ramps, and moves from 2D LiDAR towards depth cameras and visual SLAM. That favours teams strong in computer vision, state estimation and mechanical design, which is where our team has invested.</p>
</div><div style="flex:0.95"><div class=fig>{svg.history()}<div class=cap>Fig. 1. Race number by year (sourced points only; 24th ICRA 2025 Atlanta and 28th-30th IV, IFAC, VTC 2026 shown unlabelled). Seoul will be the 32nd race.</div></div></div></div>

<h2>3. How the race works and what is expected of teams</h2>
<div class=cols><div>
<ul>
<li><b>Build your own car.</b> Teams must "provide and build a RoboRacer car by themselves". All computing is on board; no GPS; a human may only trigger start and emergency stop.</li>
<li><b>Vehicle rules</b> (General Rules v3.2026-draft): width 266-326 mm, length 511-625 mm, height ≤400 mm, mass ≤5 kg, one drive motor ≤0.237 N m (+10%), drive battery ≤4S, soft front bumper ≥5 cm, 12 × 12 cm signature panel, working kill switch. A cost cap of about US$5,000 is announced "from 2027 (current estimate)"; our car costs well under it.</li>
</ul></div><div><ul>
<li><b>Time trial</b> (27 May): two heats of about 5 minutes. Points for fastest lap plus points for most consecutive clean laps. The ranking seeds the head-to-head.</li>
<li><b>Head-to-head</b> (28 May): two cars on track; the first to finish the set laps wins. A car that causes a crash restarts 2 m behind. Format chosen by organisers (single/double elimination, Classic/Master Cup).</li>
<li><b>Top 4 in each cup present</b> at the post-race workshop, which is the main publicity moment.</li>
</ul></div></div>
</section>

<section class=page>
<h2>4. Qualification: what makes us eligible at all</h2>
<div class=fig>{svg.qualification()}<div class=cap>Fig. 2. Eligibility pathway from the organisers' registration page and General Rules. Registration is "open for everyone of all levels"; no student-only or team-size requirement is published for 2027.</div></div>
<table>
<tr><th style="width:23%">Requirement</th><th>Exact position today (15 Dec 2026)</th><th style="width:26%">How we meet it</th></tr>
<tr><td>Preliminary registration</td><td>Online form, open ~4 Feb to ~18 Apr 2027 (organiser timeline, subject to change). The form currently shows "Registration Closed".</td><td>Team lead registers in the first week of February.</td></tr>
<tr><td>ICRA 2027 registration</td><td>"Registration to ICRA 2027 is expected for all competitors." Conference registration opens "beginning of February 2027".</td><td>Each traveller registers at the early rate (Section 5).</td></tr>
<tr><td>Video + priced hardware list</td><td>"A registration becomes final once the team has also submitted a video demonstration and a hardware list." Both due at registration close. The hardware list is published after the race.</td><td>Internal gate V5 on 15 Mar 2027, a month before the deadline.</td></tr>
<tr><td>Fees and approval</td><td>Eligibility needs the registration fee paid, team approved, materials on time and the car matching its hardware list. Team entry fee: <span class=tbc>not announced</span>.</td><td>Budgeted as TBC; we will report the figure as soon as it is posted.</td></tr>
<tr><td>On-site</td><td>On-site registration, technical inspection by referees, then a one-lap qualification without touching or crashing. "Each person must belong to only one team."</td><td>Car built inside the size band with margin; dry-run inspection at gate V6 (30 Apr).</td></tr>
</table>

<h2>5. IEEE and RAS membership, and what it does to cost</h2>
<div class=cols><div style="flex:1.1">
<p>ICRA is run by the IEEE Robotics and Automation Society. Membership is not required to compete, but it lowers every competitor's ICRA registration fee and is cheap for students in India. A student must first be an IEEE member (US$25 a year, Asia-Pacific student rate, payable in INR by UPI) and can then add RAS (US$11 a year). For a student the RAS rate saves US$130 against a non-member at the early rate. Faculty pay professional rates.</p>
<p><b>Refund rule:</b> full refund less US$50 until 9 Apr 2027. This is <b>before</b> race registration closes (18 Apr), so we register for ICRA only once our autonomous video is recorded (gate V5, 15 Mar). Early-bird deadline: <span class=tbc>TBD by ICRA</span>.</p>
<p><b>Travel grants:</b> RAS travel grants (about US$1,500, hotel prepaid in 2027) need an accepted ICRA paper, so they do not apply to competitors without a paper. We do not count on them.</p>
</div><div style="flex:0.9">
<table class=fee><tr><th>ICRA 2027 fee (US$)</th><th class=r>Early</th><th class=r>Standard</th><th class=r>On-site</th></tr>
<tr><td>RAS student member</td><td class=r><b>420</b></td><td class=r>640</td><td class=r>690</td></tr>
<tr><td>IEEE student member</td><td class=r>450</td><td class=r>670</td><td class=r>720</td></tr>
<tr><td>Student non-member</td><td class=r>550</td><td class=r>750</td><td class=r>800</td></tr>
<tr><td>RAS member (faculty)</td><td class=r>720</td><td class=r>1,080</td><td class=r>1,180</td></tr>
<tr><td>IEEE member (faculty)</td><td class=r>800</td><td class=r>1,200</td><td class=r>1,320</td></tr>
<tr><td>Non-member (faculty)</td><td class=r>1,100</td><td class=r>1,500</td><td class=r>1,700</td></tr>
<tr class=sub><td>Per student, cheapest legal route</td><td class=r colspan=3>IEEE 25 + RAS 11 + ICRA 420 = US$456 ≈ ₹42,300</td></tr>
</table>
<div class=cap>Source: 2027.ieee-icra.org registration page, read 15 Dec 2026 ("subject to change"). Workshop days (24, 28 May) are a separate, optional fee. ₹ at US$1 = ₹92.78.</div>
</div></div>
</section>

<section class=page>
<h2>6. Cost of participation: ranges, with the basis for each</h2>
<p>All amounts in ₹ lakh. Low, typical and high are real scenarios, not padding: low = early-bird fees, shared budget rooms, booked-early fares; high = standard fees, late fares, rooms next to the venue in conference week. Hardware is fixed because the list has been priced line by line.</p>
<table class=bud><tr><th style="width:24%">Head</th><th class=r>Low</th><th class=r>Typical</th><th class=r>High</th><th>Basis</th></tr>{brows}</table>
<div class=fig>{svg.budget(B)}<div class=cap>Fig. 3. Envelope by scenario (₹ lakh). The hardware block is fixed; travel is the largest uncertain item and is controlled by booking dates and room sharing.</div></div>
<div class=cols><div>
<h3>Hardware already priced (final list, 15 Dec 2026)</h3>
<table><tr><th>Part of budget</th><th>Where</th><th class=r>₹</th></tr>
<tr><td>Car (Traxxas Slash 4x4 VXL Ultimate 68277-4), Traxxas spares, tyres, spare motor, tools</td><td>Wheelspin Models, UK (authorised Traxxas dealer)</td><td class=r>1,21,205</td></tr>
<tr><td>VESC motor controller</td><td>Flipsky</td><td class=r>9,855</td></tr>
<tr><td>Electronics, batteries, charger, hardware, tools</td><td>India (51 lines, in stock)</td><td class=r>68,704</td></tr>
<tr class=sub><td>Net (under the ₹2,00,000 limit)</td><td></td><td class=r>1,99,764</td></tr>
<tr><td>Fixed spare budget (breakages, last-minute)</td><td>Reserve</td><td class=r>35,000</td></tr>
<tr class=tot><td>Total requested for hardware</td><td></td><td class=r>2,34,764</td></tr></table>
<p class=small>Prices are plain shop prices (no duty, no freight), as the University asked. Import freight and customs are shown separately above. Owned by the team and not bought: Jetson Nano, 2× RealSense D435i, BNO085 IMU, STM32 Nucleo-F401RE, URM37, Bosch power board. This list supersedes the hardware totals in the 14 Dec briefs.</p>
</div><div>
<h3>The base car: import or buy in India (attached Excel)</h3>
<table><tr><th>Option</th><th class=r>Shop price ₹</th><th class=r>Landed ₹</th><th>Status</th></tr>
<tr><td><b>Ultimate, Wheelspin UK (chosen)</b></td><td class=r>56,240</td><td class=r>1.45-1.69 L</td><td>In stock</td></tr>
<tr><td>Ultimate, Lindinger Austria</td><td class=r>41,959</td><td class=r>1.16-1.40 L</td><td>Out till ~Jan</td></tr>
<tr><td>VXL HD, Cinerigs India</td><td class=r>58,000</td><td class=r>58,000</td><td>Sold out</td></tr>
<tr><td>VX3, Cinerigs India</td><td class=r>59,000</td><td class=r>59,000</td><td>Sold out</td></tr>
<tr><td>Ultimate, Cinerigs India</td><td class=r colspan=2><span class=tbc>special order, no quote</span></td><td>Not listed</td></tr></table>
<p class=small>Landed = (price + FedEx ₹14-26k) × 2.006 (70% BCD + 18% IGST, HS 9503 00 10) + ₹3,800 clearance. India is cheaper on paper, but no Indian stock exists and the Ultimate is not listed; we will still ask Cinerigs for a written quote by 20 Dec. The research-institution duty concession needs DSIR registration, which the University does not hold today.</p>
</div></div>
</section>

<section class=page>
<h2>7. Travel, visas and accommodation: how it will be handled</h2>
<div class=cols><div>
<table><tr><th>Per person (₹)</th><th class=r>Low</th><th class=r>Typical</th><th class=r>High</th></tr>
<tr><td>Return flight AMD-ICN (one stop)</td><td class=r>40,000</td><td class=r>70,000</td><td class=r>1,20,000</td></tr>
<tr><td>Visa C-3-1 + Mumbai submission</td><td class=r>6,700</td><td class=r>7,700</td><td class=r>13,400</td></tr>
<tr><td>Hotel, 7 nights, shared</td><td class=r>14,000</td><td class=r>37,000</td><td class=r>60,000</td></tr>
<tr><td>Food, metro, airport bus, SIM</td><td class=r>18,000</td><td class=r>26,000</td><td class=r>35,000</td></tr>
<tr><td>Travel insurance</td><td class=r>600</td><td class=r>1,200</td><td class=r>2,000</td></tr>
<tr class=tot><td>Per person</td><td class=r>≈79,000</td><td class=r>≈1,42,000</td><td class=r>≈2,30,000</td></tr>
<tr class=sub><td>Party of 4 / 5 / 6 (typical)</td><td class=r colspan=3>₹5.7 L / ₹7.1 L / ₹8.5 L</td></tr></table>
<p class=small>Fares are aggregator snapshots (May is a peak month); hotel rates are current Samseong/COEX rates plus a 20-40% conference-week uplift. Our earlier internal estimate (Report 1: ₹1.12-1.77 lakh per person) sits inside this range. FX: US$1 = ₹92.45, ₩10,000 ≈ ₹687 (11-15 Dec 2026).</p>
<div class=callout style="margin-top:5pt"><b>Each traveller's file (ready by 15 Feb 2027)</b>
<ul class=tight style="margin-top:2pt"><li>Passport valid to at least end-Nov 2027, 2 blank pages (check now: renewal takes weeks)</li>
<li>ICRA 2027 paid registration + invitation letter</li><li>University bonafide certificate, NOC, funding letter, equipment letter for the car</li>
<li>Bank statements or sponsor letter; parental consent (students)</li><li>Travel insurance, IEEE/RAS membership card, emergency contacts</li>
<li>Faculty: employer NOC, salary slips, ITR</li></ul></div>
</div><div>
<ul class=tight>
<li><b>Flights.</b> No direct flight. Air India or Korean Air via Delhi (about 10-14 h) or Singapore Airlines via Singapore. All travellers on one booking so the car case and tools spread across baggage allowances. Book changeable fares in February, after paid registration.</li>
<li><b>Visa.</b> Indian passports need a visa (K-ETA does not apply). Type <b>C-3-1</b> covers conferences and competitions. Gujarat residents apply at the Korean Consulate in Mumbai through <b>BLS International</b>, Nariman Point, in person or via an accredited agent (no courier). Fee ₹4,700 standard / ₹7,400 express; 10 working days. Documents: passport (6+ months valid), photo, e-form, ICRA invitation letter (issued only after paid registration), <b>university bonafide certificate, NOC and funding letter</b>, 6 months' bank statements / sponsor letter. Window: late February to 15 April 2027. A refusal blocks reapplication for 3 months, so files must be complete first time.</li>
<li><b>Accommodation.</b> Paid by participants. ICRA's official Housing Bureau opens with registration in February. Plan: twin/quad rooms or a serviced apartment one or two metro stops from COEX on Line 2 or 9; University pays the hotel directly against an invoice.</li>
<li><b>Carrying the car.</b> In a hard case as checked baggage with a University equipment letter. LiPo batteries only in cabin bags, terminals taped, UN38.3 papers; Air India allows 2 spare packs ≤100 Wh per person (our 3S 5,200 mAh pack ≈ 58 Wh). Tools in checked bags.</li>
<li><b>Technical mentor on site.</b> Samarth Prashant Bankar travels with the team: he wrote the car's software base and leads on-site repairs, inspection fixes and race-day software decisions.</li>
<li><b>Duty of care.</b> Faculty mentor travels with the students; insurance with ≥US$50,000 medical cover; parental consent for students; daily check-ins; emergency contacts with the Indian Embassy, Seoul.</li>
</ul></div></div>

<h2>8. Timeline and deadlines (team gates, organiser dates, University actions)</h2>
<div class=fig>{svg.gantt()}<div class=cap>Fig. 4. Plan from today to the race. Red = organiser dates (subject to change); navy = team engineering gates V0-V6 from Reports 3-7; green = University and admin actions; amber = post-event outputs.</div></div>
</section>

<section class=page>
<h2>9. The team, its strategy and how work is organised</h2>
<div class=fig>{svg.org()}<div class=cap>Fig. 5. Team structure. Green = mentors. Amber = data and test lead.</div></div>
<div class=cols><div>
<ul class=tight>
<li><b>Diyan Patel</b> (team lead): single point of contact for the University; perception, simulation and GPU profiling; Bosch Future Mobility Challenge experience.</li>
<li><b>Dhairya Sanathara</b> (B.Tech CSE): systems integration, registration, budgets and documentation.</li>
<li><b>Philip Ryan Rocha</b>: visual-inertial odometry and benchmark runs.</li>
<li><b>Hirva Vekariya</b> (joined last): <b>data and test lead</b>. Runs and logs tests in real time every day, keeps the run database, and compares each physical run with its simulation twin. Hirva is the bridge that turns engineers' changes into measured lap time, slip and failure data, so decisions are made on evidence rather than opinion.</li>
<li><b>Samarth Prashant Bankar</b> (technical mentor): wrote the Brain and Embedded software of the BFMC 2026 car; reviews every gate; travels as on-site technical lead.</li>
<li><b>Prof. Amol Gedam</b> (faculty mentor, Assistant Professor, Electrical Engineering; PhD power electronics, IIT Ropar): technical oversight of power and battery safety, gate reviews, travel lead.</li>
</ul></div><div>
<p><b>Strategy.</b> Camera-first car (no LiDAR, matching the 3D track) on a Traxxas Slash 4x4 Ultimate base inside the size band. Configuration A (stock chassis, autonomy first) is compared on the lab track with configuration B (our own 6061 aluminium plate chassis); the better one races. Safety is designed in: a 3-layer kill chain with a 100 ms STM32 dead-man watchdog, so the car stops if the computer goes silent.</p>
<p><b>Operating rhythm.</b> Monday objectives, mid-week integration, Friday/Saturday physical tests; weekly 30-60 min mentor review; formal gate reviews V0-V6 with pass/fail criteria (median and P90 lap time, clean-lap %, ramp completion, slip ratio, repairs per 10 laps). Seven internal reports (strategy to testing) are written and under mentor review.</p>
<p><b>End goal.</b> Qualify first time; top 4 in our cup; aim to win. Equally: a car, code base, dataset and lab track that stay with the University.</p>
</div></div>

<h2>10. What the University already has</h2>
<table><tr><th style="width:26%">Asset</th><th>What it is and why it matters</th></tr>
<tr><td>Bosch Future Mobility Challenge 2026 car and code</td><td>The team "Odysiix" car (1/18 base, Jetson + STM32, RealSense camera) reached the BFMC 2026 semi-finals. Its Brain and Embedded software, written by Samarth Prashant Bankar, is the starting point of our race software, so we do not start from zero. Samarth and Diyan carry this Bosch experience into RoboRacer.</td></tr>
<tr><td>Owned compute and sensors</td><td>Jetson Nano, 2× Intel RealSense D435i, BNO085 IMU, STM32 Nucleo-F401RE, URM37 ultrasonic, Bosch power board (about ₹1 lakh of equipment not requested again).</td></tr>
<tr><td>Facilities</td><td>Tinkers' Lab (fabrication, 3D printing), University HPC for simulation and training. <b>Gap:</b> a 12 × 8 m room for the test track is not yet booked.</td></tr>
<tr><td>Knowledge base</td><td>Official rules and pages archived, 57 open-source repositories, a 91-paper literature survey, CAD of the car and chassis, a 3D race simulator, and a dated project log in Drive and GitHub.</td></tr>
</table>
<h2>11. Value to the University: exposure and the next batches</h2>
<ul class='tight two'>
<li><b>Exposure.</b> Students compete and present at ICRA, the largest robotics conference, beside teams from ETH Zürich, TU Wien, UPenn and Korean universities, and meet sponsors and faculty who recruit for research roles. A top-4 finish puts the University's name on the workshop programme.</li>
<li><b>A self-driving initiative that continues.</b> BFMC (now closed to non-European teams) gave the University its first autonomous car. RoboRacer runs several races a year at IEEE conferences, so the same car and code can enter again at lower cost. Samarth and Diyan hand over BFMC know-how; Hirva's test and data role is designed for junior students to take over, so each batch trains the next.</li>
<li><b>Inspiration and intake.</b> A visible international result gives first-year students a concrete path from coursework to competition, and gives the University a showcase for admissions, open days and industry partners.</li>
<li><b>Lasting assets.</b> Car, spares, lab track, code, dataset and reports remain University property; unused money is returned.</li>
</ul>
</section>

<section class=page>
<h2>12. Research and publications</h2>
<div class=fig>{svg.research()}<div class=cap>Fig. 6. Research tree: each discipline uses the same car and the same logged data. Research ideas come from Reports 1-3 and the team discussion of 13 Dec 2026.</div></div>
<h2>13. Risks, safeguards and what is still unconfirmed</h2>
<table><tr><th style="width:24%">Risk</th><th style="width:9%">Level</th><th>Safeguard</th></tr>
<tr><td>Organiser rules or dates change (race-specific rules are still "To be announced")</td><td>Medium</td><td>Car built with margin on every limit; repo of official pages checked weekly; plan re-baselined within a week of any change.</td></tr>
<tr><td>Registration not made final (video/list late)</td><td>Low</td><td>Internal deadline 15 Mar, one month before the 18 Apr close.</td></tr>
<tr><td>Visa delay or refusal</td><td>Medium</td><td>Apply from late February with complete University letters; express option; no non-refundable booking before visas except fares with change options.</td></tr>
<tr><td>Cost overrun (exchange rate, fares, customs)</td><td>Medium</td><td>Ranges in Section 6; 10% contingency; FedEx quote before purchase; prices re-checked at order.</td></tr>
<tr><td>Car damaged in testing or transit</td><td>Medium</td><td>₹35,000 spare budget; crash-spares kit; hard case; spare motor.</td></tr>
<tr><td>Student safety abroad; exam clash</td><td>Low</td><td>Faculty and technical mentors travel with the team; insurance; dates 22-30 May checked against the academic calendar now.</td></tr>
<tr><td>Lab space not allotted</td><td>High</td><td>Request in this document; fallback: corridor/outdoor layouts A/B from Report 6.</td></tr>
</table>
<p class=small><b>Unconfirmed today (we will not assume these):</b> team entry fee; ICRA early-bird deadline; final race-specific rules and track; whether the US$5,000 cost cap applies in 2027; whether a camera-only car needs organiser confirmation (asked); FedEx freight quote and customs classification of parts; Cinerigs restock/quote; exact 2027 IEEE dues.</p>

<h2>14. Approvals requested from the University</h2>
<table class=kv>
<tr><td>1. Hardware</td><td>Approve the purchase list, ₹2,34,764 (net ₹1,99,764 + ₹35,000 reserve), and the import of the UK order on the University's FedEx account (freight and customs est. ₹1.2-1.8 lakh).</td></tr>
<tr><td>2. Memberships and registration</td><td>IEEE + RAS student memberships (US$36 each) in January; ICRA 2027 registration for travellers after gate V5 (by mid-March, inside the refund window); team entry fee when announced.</td></tr>
<tr><td>3. Travel</td><td>In-principle sanction for 6 travellers (4 students, technical mentor Samarth Prashant Bankar, faculty mentor Prof. Amol Gedam), typical ₹8.5 lakh, capped at the high case; final sanction once registration is confirmed.</td></tr>
<tr><td>4. Space and letters</td><td>A 12 × 8 m lab room from January; bonafide certificates, NOC and funding letter for visas; academic leave 22-30 May 2027.</td></tr>
</table>
<p class=small>Attachments: (A) Car-only import vs India comparison (Excel); (B) Final purchase list, 15 Dec 2026 (Excel). Reports 1-7 and the alignment review are available on request. Sources: icra2027-race.roboracer.ai (rules, registration, timeline, FAQ), 2027.ieee-icra.org (registration, visa, travel grants), f1tenth.github.io, BLS International Korea visa pages, IATA lithium battery guidance, Air India restricted items; all read 15 Dec 2026.</p>
<div class=sign><div>Diyan Patel<br><span>Team lead</span></div><div>Prof. Amol Gedam<br><span>Faculty mentor</span></div><div>Associate Dean, SEAS<br><span>Approval</span></div></div>
</section>
</body></html>"""
open("../AU_RoboRacer_ICRA2027_Competition_Document.html","w").write(H)
print(f"low {tl:.2f} typ {tt:.2f} high {th:.2f}")
