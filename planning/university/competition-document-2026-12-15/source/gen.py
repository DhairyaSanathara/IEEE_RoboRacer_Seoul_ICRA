import svg
# ---------- budget (₹ lakh): label, low, high, typical, colour, basis ----------
B=[("Hardware + spares (University purchase)",2.08,2.08,2.08,"#12305a","₹2,07,507 = final list ₹1,82,507 + ₹25,000 spare budget"),
   ("Import freight + customs (University purchase)",1.19,1.83,1.30,"#3f6ea5","Duty on the car ~100% and on Traxxas parts ~42%, plus FedEx ₹14-26k; final figure after the FedEx quote"),
   ("IEEE, RAS + ICRA registration",2.78,4.53,2.86,"#1f6f78","5 students (4 members + technical mentor) at US$456 each (early) to $676 (standard); faculty $720-1,500"),
   ("Travel, 6 people",4.74,13.80,8.52,"#2f7d4f","₹0.79 / 1.42 / 2.30 lakh per person: flights, visa, 7 nights shared, food, transport, insurance"),
   ("Lab test track",0.48,1.40,0.71,"#b7791f","Practice track in the lab: basic ₹48k, full ₹1.40 lakh"),
   ("Contingency 10% (reg. + travel)",0.76,1.86,1.16,"#a6a6a6","For exchange rate and fare changes")]
tl=sum(r[1] for r in B); th=sum(r[2] for r in B); tt=sum(r[3] for r in B)
def INR(v):
    n=str(int(round(v*1e5,-3))); h,t=n[:-3],n[-3:]
    while len(h)>2: t=h[-2:]+","+t; h=h[:-2]
    return (h+","+t) if h else t
def L(v): return f"₹{v:.2f} L"
brows="".join(f"<tr><td>{r[0]}</td><td class=r>{L(r[1])}</td><td class=r>{L(r[3])}</td><td class=r>{L(r[2])}</td><td class=n>{r[5]}</td></tr>" for r in B)
brows+=f"<tr class=tot><td>Total budget</td><td class=r>{L(tl)}</td><td class=r>{L(tt)}</td><td class=r>{L(th)}</td><td class=n>About ₹{INR(tl)} / ₹{INR(tt)} / ₹{INR(th)}. Team entry fee to be added once announced.</td></tr>"

CSS=open("style.css").read()
H=f"""<!DOCTYPE html><html><head><meta charset="utf-8"><title>AU RoboRacer ICRA 2027 Competition Document</title><style>{CSS}</style></head><body>

<section class=page>
<div class=head><div><div class=kick>Ahmedabad University · School of Engineering and Applied Science</div>
<h1>IEEE RoboRacer Autonomous Racing Competition at ICRA 2027</h1>
<div class=sub>Proposal to the University · 32nd RoboRacer race · COEX, Seoul, 24-28 May 2027</div></div>
<div class=meta>December 2026<br>Team lead: Diyan Patel<br>Faculty mentor: Prof. Amol Gedam</div></div>


<h2>1. Summary</h2>
<table class=kv>
<tr><td>What</td><td>An international autonomous racing competition for 1/10-scale self-driving cars, held as an official competition of IEEE ICRA 2027, the main conference of the IEEE Robotics and Automation Society (RAS).</td></tr>
<tr><td>When / where</td><td>Registration and practice 25-26 May, time trial 27 May, multi-car races and awards 28 May 2027, COEX Convention Center, Seoul, South Korea (organiser dates, subject to change).</td></tr>
<tr><td>Who</td><td>Four students, technical mentor Samarth Prashant Bankar and faculty mentor Prof. Amol Gedam. All six travel.</td></tr>
<tr><td>Our goal</td><td>Qualify on the first attempt, finish in the top 4 of our cup (the top 4 present at the workshop) and try to win. The car, code and test track stay with the University for future batches.</td></tr>
<tr><td>Total budget</td><td><b>₹{tl:.1f} lakh (low) · ₹{tt:.1f} lakh (typical) · ₹{th:.1f} lakh (high)</b>. Hardware is fixed at ₹2,07,507. Details in Section 6.</td></tr>
<tr><td>Approvals needed</td><td>(1) the hardware list and FedEx import; (2) IEEE/RAS memberships in January and ICRA registration by mid-March; (3) travel for 6 people in principle, with a cap. See Section 14.</td></tr>
</table>

<h2>2. The competition and its history</h2>
<div class=cols><div style="flex:1.05">
<p>RoboRacer (originally <b>F1TENTH</b>) was founded at the <b>University of Pennsylvania in 2016</b> together with the University of Virginia and UNIMORE (Italy). The first race ran at ES-Week 2016 in Pittsburgh. Since 2018 races have been held at least twice a year at major IEEE and IFAC conferences (ICRA, IROS, CDC, IV, ITSC). The series is now called RoboRacer.</p>
<p>ICRA 2026 (Vienna, 27th race) had about <b>30 teams from more than 12 countries</b> the largest race so far. Recent winners include ETH Zürich (ForzaETH, ICRA 2023), TU Wien (22nd race, CDC 2024), UNICORN Racing, Korea (Master Cup, ICRA 2026) and VAUL, Canada (Classic Cup, ICRA 2026). Prizes are trophies and sponsor awards; <b>no prize money</b> has been announced for 2027.</p>
<p>ICRA 2027 hosts the first <b>3D off-road</b> RoboRacer race on a non-planar track with ramps, and moves from 2D LiDAR towards depth cameras and visual SLAM. This suits our team, which is strong in computer vision and mechanical design.</p>
</div><div style="flex:0.95"><div class=fig>{svg.history()}<div class=cap>Fig. 1. Race number by year (sourced points only; 24th ICRA 2025 Atlanta and 28th-30th IV, IFAC, VTC 2026 shown unlabelled). Seoul will be the 32nd race.</div></div></div></div>

<h2>3. How the race works and what is expected of teams</h2>
<div class=cols><div>
<ul>
<li><b>Build your own car.</b> Teams must "provide and build a RoboRacer car by themselves". All computing is on board; no GPS; a human may only trigger start and emergency stop.</li>
<li><b>Vehicle rules</b> (General Rules v3.2026-draft): width 266-326 mm, length 511-625 mm, height ≤400 mm, mass ≤5 kg, one drive motor ≤0.237 N m (+10%), drive battery ≤4S, soft front bumper ≥5 cm, 12 × 12 cm signature panel, working kill switch. A cost cap of about US$5,000 is planned from 2027; our car is well under it.</li>
</ul></div><div><ul>
<li><b>Time trial</b> (27 May): two heats of about 5 minutes. Points for the fastest lap and for the most clean laps in a row. This ranking sets the starting order for the race.</li>
<li><b>Multi-car race</b> (28 May): several cars race on the track at the same time, so the car must overtake and avoid other cars safely. A car that causes a crash restarts behind. The organisers set the format (Classic and Master Cup).</li>
<li><b>Top 4 in each cup present</b> at the post-race workshop.</li>
</ul></div></div>
</section>

<section class=page>
<h2>4. Qualification: what makes us eligible at all</h2>
<div class=fig>{svg.qualification()}<div class=cap>Fig. 2. Eligibility pathway from the organisers' registration page and General Rules. Registration is "open for everyone of all levels"; no student-only or team-size requirement is published for 2027.</div></div>
<table>
<tr><th style="width:23%">Requirement</th><th>What the organisers say</th><th style="width:26%">How we meet it</th></tr>
<tr><td>Preliminary registration</td><td>Online form, open ~4 Feb to ~18 Apr 2027 (organiser timeline, subject to change). The form currently shows "Registration Closed".</td><td>We register in the first week of February.</td></tr>
<tr><td>ICRA 2027 registration</td><td>"Registration to ICRA 2027 is expected for all competitors." Conference registration opens "beginning of February 2027".</td><td>Each traveller registers at the early rate (Section 5).</td></tr>
<tr><td>Video + priced hardware list</td><td>"A registration becomes final once the team has also submitted a video demonstration and a hardware list." Both are due when registration closes.</td><td>Our own deadline is 15 Mar 2027, a month early.</td></tr>
<tr><td>Fees and approval</td><td>Eligibility needs the registration fee paid, team approved, materials on time and the car matching its hardware list. Team entry fee: <span class=tbc>not announced yet</span>.</td><td>We will inform the University as soon as it is posted.</td></tr>
<tr><td>On-site</td><td>On-site registration, technical inspection by referees, then a one-lap qualification without touching or crashing. "Each person must belong to only one team."</td><td>Car built inside the size limits with margin; practice inspection by 30 Apr.</td></tr>
</table>

<h2>5. IEEE and RAS membership, and what it does to cost</h2>
<div class=cols><div style="flex:1.1">
<p>ICRA is run by the IEEE Robotics and Automation Society. Membership is not required to compete, but it lowers every competitor's ICRA registration fee and is cheap for students in India. A student must first be an IEEE member (US$25 a year, Asia-Pacific student rate, payable in INR by UPI) and can then add RAS (US$11 a year). For a student the RAS rate saves US$130 against a non-member at the early rate. Faculty pay professional rates.</p>
<p><b>Refund rule:</b> full refund less US$50 until 9 Apr 2027, which is before race registration closes (18 Apr). So we will register for ICRA only after our autonomous video is recorded (by 15 Mar). The early-bird deadline is not announced yet.</p>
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
<div class=cap>Source: 2027.ieee-icra.org registration page (subject to change). Workshop days (24, 28 May) are a separate, optional fee. ₹ at US$1 = ₹92.78.</div>
</div></div>
</section>

<section class=page>
<h2>6. Cost of participation</h2>
<p>All amounts are in ₹ lakh (1 lakh = ₹1,00,000). Low = early-bird fees, shared budget rooms and early flight booking; high = standard fees, late fares and rooms next to the venue. Hardware and import are bought by the University; hardware is a fixed amount because every item is already priced.</p>
<table class=bud><tr><th style="width:24%">Head</th><th class=r>Low</th><th class=r>Typical</th><th class=r>High</th><th>Basis</th></tr>{brows}</table>
<div class=fig>{svg.budget(B)}<div class=cap>Fig. 3. Total budget by scenario (₹ lakh). Hardware is fixed; travel is the biggest variable and depends on booking dates and room sharing.</div></div>
<div class=cols><div>
<h3>Hardware (final purchase list)</h3>
<table><tr><th>Part of budget</th><th>Where</th><th class=r>₹</th></tr>
<tr><td>Car (Traxxas Slash 4x4 VXL Ultimate 68277-4), Traxxas spares, tyres, spare motor, tools</td><td>Wheelspin Models, UK (authorised Traxxas dealer)</td><td class=r>1,23,307</td></tr>
<tr><td>VESC motor controller</td><td>Flipsky</td><td class=r>9,855</td></tr>
<tr><td>Electronics, batteries, charger, hardware, tools</td><td>India (40 lines, in stock)</td><td class=r>49,345</td></tr>
<tr class=sub><td>Net (under the ₹2,00,000 limit)</td><td></td><td class=r>1,82,507</td></tr>
<tr><td>Fixed spare budget (breakages, last-minute)</td><td>Reserve</td><td class=r>25,000</td></tr>
<tr class=tot><td>Total requested for hardware</td><td></td><td class=r>2,07,507</td></tr></table>
<p class=small>Shop prices without duty or freight, as the University asked; import costs are shown separately above. Already owned and not bought again: Jetson Nano, 2× RealSense D435i, BNO085 IMU, STM32 Nucleo-F401RE, URM37, Bosch power board.</p>
</div><div>
<h3>Base car: import or buy in India (Excel attached)</h3>
<table><tr><th>Option</th><th class=r>Shop price ₹</th><th class=r>Landed ₹</th><th>Status</th></tr>
<tr><td><b>Ultimate, Wheelspin UK (chosen)</b></td><td class=r>56,240</td><td class=r>1.45-1.69 L</td><td>In stock</td></tr>
<tr><td>Ultimate, Lindinger Austria</td><td class=r>41,959</td><td class=r>1.16-1.40 L</td><td>Out till ~Jan</td></tr>
<tr><td>VXL HD, Cinerigs India</td><td class=r>58,000</td><td class=r>58,000</td><td>Sold out</td></tr>
<tr><td>VX3, Cinerigs India</td><td class=r>59,000</td><td class=r>59,000</td><td>Sold out</td></tr>
<tr><td>Ultimate, Cinerigs India</td><td class=r colspan=2><span class=tbc>special order, no quote</span></td><td>Not listed</td></tr></table>
<p class=small>Landed = (price + FedEx ₹14-26k) × 2.006 (70% basic duty + 18% IGST) + ₹3,800 clearance. Buying in India would be cheaper, but it is sold out and the Ultimate is not listed there. We have asked Cinerigs for a written quote.</p>
</div></div>
</section>

<section class=page>
<h2>7. Travel, visas and accommodation</h2>
<div class=cols><div>
<table><tr><th>Per person (₹)</th><th class=r>Low</th><th class=r>Typical</th><th class=r>High</th></tr>
<tr><td>Return flight Mumbai-Seoul (one stop)</td><td class=r>40,000</td><td class=r>70,000</td><td class=r>1,20,000</td></tr>
<tr><td>Visa C-3-1 + Mumbai submission</td><td class=r>6,700</td><td class=r>7,700</td><td class=r>13,400</td></tr>
<tr><td>Hotel, 7 nights, shared</td><td class=r>14,000</td><td class=r>37,000</td><td class=r>60,000</td></tr>
<tr><td>Food, metro, airport bus, SIM</td><td class=r>18,000</td><td class=r>26,000</td><td class=r>25,000</td></tr>
<tr><td>Travel insurance</td><td class=r>600</td><td class=r>1,200</td><td class=r>2,000</td></tr>
<tr class=tot><td>Per person</td><td class=r>≈79,000</td><td class=r>≈1,42,000</td><td class=r>≈2,30,000</td></tr>
<tr class=sub><td>Party of 4 / 5 / 6 (typical)</td><td class=r colspan=3>₹5.7 L / ₹7.1 L / ₹8.5 L</td></tr></table>
<p class=small>Fares are current online prices (May is a busy month); hotel rates are current rates near COEX plus 20-40% for conference week. US$1 = ₹92.45, ₩10,000 ≈ ₹687 (Dec 2026).</p>
<div class=callout style="margin-top:5pt"><b>Each traveller's file (ready by 15 Feb 2027)</b>
<ul class=tight style="margin-top:2pt"><li>Passport valid to at least end-Nov 2027, 2 blank pages (check now: renewal takes weeks)</li>
<li>ICRA 2027 paid registration + invitation letter</li><li>University bonafide certificate, NOC, funding letter, equipment letter for the car</li>
<li>Bank statements or sponsor letter; parental consent (students)</li><li>Travel insurance, IEEE/RAS membership card, emergency contacts</li>
<li>Faculty: employer NOC, salary slips, ITR</li></ul></div>
</div><div>
<ul class=tight>
<li><b>Flights.</b> We plan to fly from <b>Mumbai</b>, which has more one-stop options to Seoul (Air India via Delhi, Singapore Airlines, Vietnam Airlines; one-way fares from about ₹20,000) than Ahmedabad, and the visa is filed in Mumbai anyway. Ahmedabad stays an option if its fare is lower when we book. All six on one booking so the car case and tools share the baggage allowance; changeable fares booked in February.</li>
<li><b>Visa.</b> Indian passports need a visa (K-ETA does not apply). Type <b>C-3-1</b> covers conferences and competitions. Gujarat residents apply at the Korean Consulate in Mumbai through <b>BLS International</b>, Nariman Point, in person or via an accredited agent (no courier). Fee ₹4,700 standard / ₹7,400 express; 10 working days. Documents: passport (6+ months valid), photo, e-form, ICRA invitation letter (issued only after paid registration), <b>university bonafide certificate, NOC and funding letter</b>, 6 months' bank statements / sponsor letter. Window: late February to 15 April 2027. A refusal blocks reapplying for 3 months, so files must be complete.</li>
<li><b>Accommodation.</b> Paid by participants. ICRA's official Housing Bureau opens with registration in February. Plan: twin/quad rooms or a serviced apartment one or two metro stops from COEX on Line 2 or 9; University pays the hotel directly against an invoice.</li>
<li><b>Carrying the car.</b> In a hard case as checked baggage with a University equipment letter. LiPo batteries only in cabin bags, terminals taped, UN38.3 papers; Air India allows 2 spare packs ≤100 Wh per person (our 3S 5,200 mAh pack ≈ 58 Wh). Tools in checked bags.</li>
<li><b>Technical mentor on site.</b> Samarth Prashant Bankar travels with the team and leads on-site repairs, inspection fixes and race-day software decisions.</li>
<li><b>Duty of care.</b> Faculty mentor travels with the students; insurance with ≥US$50,000 medical cover; parental consent for students; daily check-ins; emergency contacts with the Indian Embassy, Seoul.</li>
</ul></div></div>

<h2>8. Timeline and deadlines</h2>
<div class=fig>{svg.gantt()}<div class=cap>Fig. 4. Plan from now to the race. Red = organiser dates (subject to change); navy = team work; green = University and admin actions; amber = after the event.</div></div>
</section>

<section class=page>
<h2>9. The team and how work is organised</h2>
<div class=fig>{svg.org()}<div class=cap>Fig. 5. Team structure. Green = mentors.</div></div>
<div class=cols><div>
<ul class=tight>
<li><b>Diyan Patel</b>, Team Lead and Electronics/PCB Engineer: power and signal PCBs, wiring harness and kill-switch circuit; main contact for the University; Bosch Future Mobility Challenge experience.</li>
<li><b>Dhairya Sanathara</b>, Vehicle Engineer: chassis and suspension design, CAD in SolidWorks and Fusion 360, drivetrain and vehicle dynamics.</li>
<li><b>Philip Ryan Rocha</b>, Perception Engineer: stereo cameras, visual-inertial odometry and track/obstacle detection.</li>
<li><b>Hirva Vekariya</b>, System Tester: runs and logs tests every day, keeps the test records and compares each real run with the simulation, so changes are judged on measured data.</li>
<li><b>Samarth Prashant Bankar</b>, Technical Mentor: full-stack robotics (BFMC 2026) and embedded systems engineer; reviews the team's work and reports.</li>
<li><b>Prof. Amol Gedam</b>, Faculty Mentor: Assistant Professor, Electrical Engineering (PhD, IIT Ropar); oversees power and battery safety and leads the travelling team.</li>
</ul></div><div>
<p><b>Strategy.</b> A camera-based car (no LiDAR, suited to the 3D track) built on a Traxxas Slash 4x4 Ultimate, inside the size limits. We test the stock chassis against our own aluminium plate chassis on the lab track and race the better one. Safety is built in: a kill switch and a watchdog that stops the car within 100 ms if the computer stops responding.</p>
<p><b>Weekly routine.</b> Targets set on Monday, integration mid-week, track tests on Friday and Saturday, and a weekly review with the mentors. Progress is measured by lap time, clean laps, ramp completion and repairs needed.</p>
<p><b>End goal.</b> Qualify first time, reach the top 4 of our cup and aim to win, and leave a car, code and lab track that stay with the University.</p>
</div></div>

<h2>10. What the University already has</h2>
<table><tr><th style="width:26%">Asset</th><th>What it is and why it matters</th></tr>
<tr><td>Bosch Future Mobility Challenge 2026 car and code</td><td>The team "Odysiix" car (Jetson + STM32, RealSense camera) reached the BFMC 2026 semi-finals. Its software, written by Samarth Prashant Bankar, is the starting point for our race software. Samarth and Diyan bring this Bosch experience to RoboRacer.</td></tr>
<tr><td>Owned compute and sensors</td><td>Jetson Nano, 2× Intel RealSense D435i, BNO085 IMU, STM32 Nucleo-F401RE, URM37 ultrasonic, Bosch power board (about ₹1 lakh of equipment not requested again).</td></tr>
<tr><td>Facilities</td><td>Tinkers' Lab (fabrication, 3D printing) and University HPC for simulation and training.</td></tr>
<tr><td>Knowledge base</td><td>Official rules, 57 open-source repositories, a 91-paper literature survey, CAD of the car, a 3D race simulator and a dated project log.</td></tr>
</table>
<div class=callout style="margin-top:6pt"><b>Ahmedabad University in autonomous car competitions.</b> AU teams have taken part in the <b>Bosch Future Mobility Challenge in 2021, 2022, 2024, 2025 and 2026</b>. RoboRacer at ICRA 2027 is the next step: an IEEE competition at the world's largest robotics conference.</div>
<h2>11. Value to the University</h2>
<ul class='tight two'>
<li><b>Exposure.</b> Students compete and present at ICRA beside teams from ETH Zürich, TU Wien, UPenn and Korean universities, and meet sponsors and researchers. A top-4 finish puts the University's name on the workshop programme.</li>
<li><b>Continuity.</b> RoboRacer runs several races a year at IEEE conferences, so the same car and code can enter again at lower cost. Samarth and Diyan pass on their BFMC experience, and the testing role can be taken over by junior students, so each batch trains the next.</li>
<li><b>Lasting assets.</b> The car, spares, lab track, code, data and reports remain University property; unused money is returned.</li>
</ul>
</section>

<section class=page>
<h2>12. Research and publications</h2>
<div class=fig>{svg.research()}<div class=cap>Fig. 6. Research areas: each one uses the same car and the same logged data.</div></div>
<h2>13. Risks and safeguards</h2>
<table><tr><th style="width:24%">Risk</th><th style="width:9%">Level</th><th>Safeguard</th></tr>
<tr><td>Organiser rules or dates change (race-specific rules are still "To be announced")</td><td>Medium</td><td>Car built with margin on every limit; official pages checked weekly; plan updated within a week of any change.</td></tr>
<tr><td>Registration not made final (video/list late)</td><td>Low</td><td>Internal deadline 15 Mar, one month before the 18 Apr close.</td></tr>
<tr><td>Visa delay or refusal</td><td>Medium</td><td>Apply from late February with complete University letters; express option; no non-refundable booking before visas except fares with change options.</td></tr>
<tr><td>Cost overrun (exchange rate, fares, customs)</td><td>Medium</td><td>Ranges in Section 6; 10% contingency; FedEx quote before purchase; prices re-checked at order.</td></tr>
<tr><td>Car damaged in testing or transit</td><td>Medium</td><td>₹25,000 spare budget; crash-spares kit; hard case; spare motor.</td></tr>
<tr><td>Student safety abroad; exam clash</td><td>Low</td><td>Faculty and technical mentors travel with the team; insurance; dates 22-30 May checked against the academic calendar now.</td></tr>
</table>
<p class=small><b>Not yet announced:</b> team entry fee; ICRA early-bird deadline; final race-specific rules and track; whether the US$5,000 cost cap applies in 2027; FedEx freight quote; Cinerigs quote; 2027 IEEE dues.</p>

<h2>14. Approvals requested from the University</h2>
<table class=kv>
<tr><td>1. Hardware</td><td>Approve the purchase list, ₹2,07,507 (net ₹1,82,507 + ₹25,000 spare budget), and the import of the UK order on the University's FedEx account (freight and customs est. ₹1.2-1.8 lakh).</td></tr>
<tr><td>2. Memberships and registration</td><td>IEEE + RAS student memberships (US$36 each) in January; ICRA 2027 registration for the travellers by mid-March (inside the refund window); team entry fee when announced.</td></tr>
<tr><td>3. Travel</td><td>In-principle sanction for 6 travellers (4 students, technical mentor Samarth Prashant Bankar, faculty mentor Prof. Amol Gedam), typical ₹8.5 lakh, capped at the high case; final sanction once registration is confirmed.</td></tr>
</table>
<p class=small>Attachments: (A) Car import vs India comparison (Excel); (B) Final purchase list (Excel). Sources: icra2027-race.roboracer.ai (rules, registration, timeline), 2027.ieee-icra.org (registration, visa), f1tenth.github.io, BLS International Korea visa pages, IATA lithium battery guidance.</p>
<div class=sign><div>Diyan Patel<br><span>Team Lead, IEEE RoboRacer Team</span></div><div>Prof. Amol Gedam<br><span>Faculty Mentor, Assistant Professor (EE)</span></div><div>Prof. Sanjay Chaudhary<br><span>Associate Dean, SEAS (Approval)</span></div></div>
</section>
</body></html>"""
open("../AU_RoboRacer_ICRA2027_Competition_Document.html","w").write(H)
print(f"low {tl:.2f} typ {tt:.2f} high {th:.2f}")
