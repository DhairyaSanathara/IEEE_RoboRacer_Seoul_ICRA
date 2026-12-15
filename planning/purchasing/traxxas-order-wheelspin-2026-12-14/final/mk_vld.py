from data5 import *
from reasons import get
from qa import QA
import html,json
e=html.escape
XL=dict(json.load(open('/home/user/final/ukx.json')))
t=totals(); t['uk_inr']=sum(XL[r['code']] for r in UK); net=t['uk_inr']+t['fl_inr']+t['india']
inr=lambda v:f"₹{v:,.0f}"
FIG='file:///home/user/final/fig/'; ENC='file:///mnt/project-files/traxxas-order-wheelspin-2026-12-14/encoder/'
def tbl(head,rows,cls="",w=None):
    s=f"<table class='{cls}'>"+("<colgroup>"+"".join(f"<col style='width:{x}%'>" for x in w)+"</colgroup>" if w else "")+"<tr>"+"".join(f"<th>{h}</th>" for h in head)+"</tr>"
    for r in rows: s+="<tr>"+"".join(f"<td>{c}</td>" for c in r)+"</tr>"
    return s+"</table>"
def fig(src,cap=""): return f"<div class='fig'><img src='{src}'>{'<div class=cap>'+cap+'</div>' if cap else ''}</div>"
PB="<div class='pb'></div>"
uk_rows=[[n,e(r['code']),e(r['item']),r['q'],inr(XL[r['code']]),e(get(r['code'])[0]),e(get(r['code'])[1])] for n,r in enumerate(UK,1)]
in_rows=[[n,e(x['item']),x['q'],inr(x['q']*x['p']),e(x['seller']),e(get(x['item'])[0]),e(get(x['item'])[1])] for n,x in enumerate(IN,1)]
qa_html=""; sec=None; n=0
for s_,q,a in QA:
    n+=1
    if s_!=sec: qa_html+=f"<h3>{e(s_)}</h3>"; sec=s_
    qa_html+=f"<div class='qa'><b>Q{n}. {e(q)}</b><br>{e(a)}</div>"
H=f"""<!DOCTYPE html><html><head><meta charset='utf-8'><style>
@page{{size:A4;margin:13mm 12mm 15mm}} body{{font-family:'DejaVu Sans',Arial,sans-serif;font-size:9pt;color:#222;line-height:1.4}}
h1{{font-size:24pt;color:#1F3864;margin:30mm 0 4mm}} h2{{font-size:13pt;color:#1F3864;border-bottom:2px solid #1F3864;margin:10px 0 6px;padding-bottom:2px;page-break-after:avoid}}
h3{{font-size:10pt;color:#1F3864;margin:9px 0 3px;page-break-after:avoid}} .pb{{page-break-after:always}}
.tag{{display:inline-block;background:#c00;color:#fff;font-weight:bold;padding:2px 8px;border-radius:3px;font-size:9pt}}
table{{border-collapse:collapse;width:100%;margin:4px 0 8px}} tr{{page-break-inside:avoid}}
th{{background:#1F3864;color:#fff;font-size:7.8pt;padding:3px 4px;text-align:left}} td{{border:1px solid #ccc;padding:2.5px 4px;vertical-align:top;font-size:7.7pt}}
tr:nth-child(even) td{{background:#f5f7fa}} .kpi td{{font-size:9.5pt;padding:4px 6px}} .kpi td:nth-child(2){{text-align:right;font-weight:bold}}
.box{{border:1px solid #c9d3e3;background:#f3f6fb;padding:6px 9px;margin:6px 0}} .warn{{border-color:#e0b252;background:#fff8e6}}
.fig{{text-align:center;margin:6px 0;page-break-inside:avoid}} .fig img{{max-width:100%;max-height:205mm}} .cap{{font-size:8pt;color:#555;margin-top:2px}}
.qa{{margin:0 0 5px;page-break-inside:avoid;font-size:8.6pt}} ul,ol{{margin:3px 0 4px 18px;padding:0}} li{{margin:1.5px 0}}
.formula{{font-family:'DejaVu Sans Mono',monospace;background:#f7f7f7;border:1px solid #ddd;padding:5px 8px;font-size:8.3pt;white-space:pre-wrap}}
</style></head><body>
<span class='tag'>TEAM USE ONLY</span>
<h1>RoboRacer ICRA 2027<br>Vehicle Lead Document</h1>
<div style='font-size:12pt;color:#444'>Every part on the car: where it goes, why we buy it, what happens without it.<br>From first principles, with the physics.</div>
<div style='margin-top:14mm'>{tbl(["",""],[["Car","Traxxas Slash 4x4 VXL Ultimate 68277-4"],["Net purchase",inr(net)+" (limit ₹2,00,000)"],["Spare budget","₹35,000"],["Total requested",inr(net+35000)],["Companion file","Final_IEEE_ICRA_2027_RoboRacer_Purchase_List.xlsx (submit this)"],["Wheelspin cart","https://wheelspinmodels.co.uk/basket/FWlRMgpF98/ ("+str(len(UK))+" lines, "+str(sum(r['q'] for r in UK))+" items, £"+f"{t['uk_vat']:,.2f}"+" incl VAT)"],["Prepared","15 Dec 2026, Ahmedabad University RoboRacer team"],["Rates","£1 = ₹120.73, US$1 = ₹92.10; plain shop prices, no customs or freight"]],"kpi",[28,72])}</div>
<div class='box warn' style='margin-top:10mm'><b>How to read this.</b> Numbers marked VERIFIED come from a manufacturer page or the official rules; ESTIMATE means a calculation from stated inputs; VERIFY / MEASURE means we must check it on the real car before relying on it. Positions in the layout drawings are schematic, based on the stock Slash layout.</div>
<div class='box'><b>Contents.</b> 1 Summary · 2 Rules to requirements · 3 Whole-car layout · 4 Wheel-speed sensors · 5 Power system · 6 Data system (6b every sensor end to end) · 7 Safety and kill chain · 8 Motor and torque rule · 9 Batteries and charging · 10 Spares strategy · 11 Tyres · 12 Every part, line by line · 12b Physics cheat sheet · 13 What changed and why · 14 Spare budget plan · 15 112 questions answered · 16 Verify before ordering and bench checklist · 18 Failure modes · 19 Build sequence · 20 Sources</div>
{PB}
<h2>1. Summary: the car in one page</h2>
<ul>
<li><b>Base car:</b> Slash 4x4 Ultimate, 568 x 296 mm stock, inside the 511-625 x 266-326 mm size bands. Velineon 3500 motor (named in the rules), centre diff, steel CV driveshafts, metal-gear servo.</li>
<li><b>Drive:</b> 3S 5200 mAh pack -> VESC 6.7 PRO with built-in 300 A anti-spark switch -> Velineon. VESC current limit 80-90 A keeps torque under the 0.237 N·m (+10%) rule.</li>
<li><b>Compute:</b> separate 3S 2500 mAh pack -> 5 A fuse -> Bosch power board -> Jetson Nano, STM32, sensors. Separate packs stop motor surges from resetting the computer.</li>
<li><b>Sensing:</b> D435i front depth camera with built-in IMU (second D435i = spare/rear later), 2 wheel-speed hall sensors (SS451A), 2 voltage sensors, 1 rear URM37, VESC telemetry.</li>
<li><b>Split of work:</b> Jetson does perception, VIO, planning; STM32 does the 100 Hz real-time loop, reads simple sensors, drives the servo and VESC, and stops the car if the Jetson goes silent for 100 ms.</li>
<li><b>Safety:</b> three independent kill layers (radio switch, watchdog, relay into the VESC switch loop), 50 mm EVA bumper, fuses, fire bags, straps.</li>
<li><b>Spares:</b> chosen by what breaks in crashes (arms, hubs, towers, bulkheads, links) and what wears (spur, pinion, diff gears, bearings, shocks), plus a spare motor and 6 tyre sets.</li>
<li><b>Budget:</b> UK Wheelspin {inr(t['uk_inr'])} + VESC {inr(t['fl_inr'])} + India {inr(t['india'])} = <b>{inr(net)}</b> net, plus ₹35,000 spare budget = <b>{inr(net+35000)}</b>.</li>
</ul>
{fig(FIG+'f8_budget.png')}
<h2>2. Rules to requirements</h2>
{tbl(["Rule (General Rules v3.2026-draft)","What it forces us to buy or do","Status"],[
["Width 266-326 mm, length 511-625 mm","Slash 4x4 (568 x 296); bumper limited to ~50 mm","OK; MEASURE length"],
["Height ≤ 400 mm","Camera mast ~250 mm","OK; MEASURE"],["Weight ≤ 5 kg","Light acrylic deck, printed mounts; estimate ~4.4 kg","MEASURE"],
["One motor, torque ≤ 0.237 N·m +10%","VESC with current limit (stock ESC cannot limit)","Confirm method with organisers"],
["Drive pack ≤ 4S LiPo; other batteries unlimited","3S drive pack + separate compute pack","OK"],
["Soft front bumper ≥ 5 cm","EVA foam 50 mm","OK, at minimum"],["Signature box 12 x 12 cm at 10-30 cm","Box at rear of deck","CHECK height"],
["Kill switch","3-layer kill chain","OK"],["All compute onboard, no GPS","Jetson + STM32 onboard","OK"],["Lights","Not required; status LED optional","OK"]],w=[32,48,20])}
{PB}
<h2>3. Whole-car layout</h2>
{fig(FIG+'f1a_chassis.png','Chassis level: everything that carries motor current sits low on the chassis, close to the battery bay.')}
{PB}{fig(FIG+'f1b_deck.png','Deck level: compute side on the acrylic deck, camera at the front on the mast, URM37 at the rear.')}
{PB}
{fig(FIG+'f1c_side.png')}
<h3>Why things sit where they sit</h3>
{tbl(["Component","Position","Reason (first principles)"],[
["Drive pack","Centre battery bay, low","Heaviest item: low and central keeps the centre of gravity low (less roll-over) and balanced front/rear."],
["VESC","Chassis, next to motor","Short 12 AWG phase wires: less resistance, less radiated noise."],
["UBEC","Chassis, near servo","Short servo power leads; isolated from the compute rail."],
["Jetson Nano","Centre of deck","Shortest USB runs to the camera and VESC; fan has free air above."],
["STM32","Deck, near receiver","Short signal wires to receiver, servo, hall sensors."],
["D435i #1","Front, mast ~250 mm high","Sees over the bumper and track edges; mast foot over the front axle keeps the mass near the wheels."],
["URM37","Rear","Covers the cameras' blind spot behind the car."],
["Compute pack","Rear of deck, strapped","Away from the motor heat; easy to swap."],
["Signature box","Rear of deck","Rule height 10-30 cm; also shields the Bosch board."],
["Hall S1 / S2","Front centre shaft / spur gear","Only places with a free rotating part and room for a bracket (rear centre shaft is ~2 cm)."],
["Bumper","Front","Rule; absorbs wall hits before the bulkhead and camera."]],w=[18,24,58])}
{PB}
<h2>4. Wheel-speed sensors: positions and wiring</h2>
{fig(ENC+'RoboRacer_sensor_positions_on_chassis.png','S1 on the front centre driveshaft collar, S2 facing magnets in the spur gear (drawn on the team chassis photo; verify on the bench).')}
{fig(ENC+'RoboRacer_hall_sensor_SS451A_wiring.png')}
{PB}
<h2>5. Power system</h2>
{fig(FIG+'f2_power.png')}
<h3>Power budget (compute side)</h3>
{tbl(["Load","Power","Source"],[["Jetson Nano (10 W mode)","10 W","NVIDIA mode spec (VERIFIED)"],["D435i #1 + #2 (USB powered)","~7 W","ESTIMATE ~3.5 W each"],["STM32 + halls + URM37 + voltage sensors","~1 W","ESTIMATE"],["Fan + LED","~1-2 W","ESTIMATE"],["Total at the board output","~20 W","ESTIMATE"],["From the pack at 90% efficiency","~22 W ≈ 2 A at 11.1 V","so a 5 A fuse has margin"]],w=[45,25,30])}
<div class='formula'>Compute pack energy  = 2.5 Ah x 11.1 V = 27.75 Wh; usable 80% = 22.2 Wh
Runtime              = 22.2 Wh / 22 W ≈ 1.0 h  (ESTIMATE; measure)
Servo UBEC input     = 5 V x 7 A / 0.85 / 11.1 V ≈ 3.7 A peak  -> 5 A fuse
Drive pack energy    = 5.2 Ah x 11.1 V = 57.7 Wh  (< 100 Wh airline limit)</div>
<h3>Wire and connector choices</h3>
{tbl(["Path","Current","Wire / connector","Why"],[["Drive pack -> VESC","peaks 80-90 A","12 AWG silicone, XT60","Low resistance; XT60 rated ~60 A continuous, bursts OK"],["VESC -> motor","same","12 AWG (supplied), 3.5 mm bullets","VERIFY bullet size on the motor"],["Drive pack -> UBEC","≤ 3.7 A","18-20 AWG + 5 A fuse","Fuse protects the thin lead"],["Compute pack -> Bosch board","~2 A","XT60/JST lead + 5 A fuse","JST rated for low current only"],["Signals","mA","jumpers, soldered harness","Twist signal + ground pairs to reduce noise"]],w=[24,14,28,34])}
{PB}
<h2>6. Data system</h2>
{fig(FIG+'f3_data.png')}
{tbl(["Link","Data rate","Capacity","Margin"],[["D435i depth 848x480 Z16 @30","24.4 MB/s","",""],["D435i colour 640x480 YUYV @30","18.4 MB/s","",""],["Per camera","43 MB/s = 0.35 Gb/s","",""],["Two cameras","0.7 Gb/s","Nano USB 3 hub, 5 Gb/s shared (~3.2 usable)","~4x"],["STM32 <-> Jetson","32 B x 100 Hz = 25.6 kbit/s","921,600 baud","~36x (3%)"],["Logging raw, 2 cameras","~86 MB/s","microSD UHS-I ~90 MB/s max","NONE: log compressed"]],w=[34,24,28,14])}
<div class='box'>Conclusion: bandwidth is not the limit for the cameras; the Jetson's CPU/GPU load and the SD write speed are. Record compressed images and the processed outputs, not raw streams.</div>
{PB}<h2>6b. Every sensor, end to end</h2>
{tbl(["Sensor","Where on the car","Mount","Power","Wire / interface","Goes to","Rate","Used for"],[
["D435i #1 depth+RGB+IMU","Front mast, ~250 mm","Printed PETG mast + 1/4-20 screw","USB 5 V (~3.5 W)","USB-C to USB 3 (short cable)","Jetson USB 3","30 fps, IMU 200-400 Hz","Obstacles, track edges, visual-inertial odometry"],
["D435i #2","Spare now; rear after gate V4","Same mast design","USB","USB 3","Jetson USB 3","30 fps","Backup camera / rear view"],
["Hall S1 (SS451A)","Front centre shaft, 2-3 mm from collar","Printed bracket on tub floor","STM32 3.3 V","3 wires soldered, heat shrink","STM32 timer input (pull-up)","pulses, ~100s/s at speed","Front shaft speed"],
["Hall S2 (SS451A)","Gear cover, facing spur magnets","Printed bracket on cover","STM32 3.3 V","3 wires","STM32 timer input","pulses","Rear speed = 2 x S2 - S1"],
["Voltage sensor x2","Drive and compute pack leads","Zip-tied to harness","passive divider","2 wires + signal","STM32 ADC","10 Hz","Low-battery stop, logging"],
["URM37","Rear, facing back","Printed bracket","5 V","3-4 wires (PWM or serial)","STM32","~10-20 Hz","Blind spot behind the car"],
["VESC (telemetry)","Chassis","Strapped","drive pack","micro-USB (supplied)","Jetson USB","50-100 Hz","Motor rpm, current, voltage"],
["FS-iA10B receiver","Deck","Double-sided tape + strap","5 V from STM32/board","PWM/iBUS","STM32","~50 Hz","Manual drive, kill switch"],
["BNO085 IMU","Spare","-","-","I2C","STM32 or Jetson","-","Backup if the D435i IMU fails"]],w=[12,13,12,9,13,11,10,20])}
<div class='box'>Rule of thumb used: anything above ~1 Mbit/s (cameras, VESC logs) goes to the Jetson; anything that must react within milliseconds (pulses, kill, PWM) goes to the STM32.</div>
{PB}
<h2>7. Safety and kill chain</h2>\n{fig(FIG+'f4_kill.png')}
{PB}
<h2>8. Motor and the torque rule</h2>
{fig(FIG+'f5_torque.png')}
<div class='formula'>Kt (ideal) = 60 / (2π x Kv) = 60 / (2π x 3500) = 0.00273 N·m/A
Current at 0.237 N·m          = 0.237 / 0.00273 ≈ 87 A
Current at 0.261 N·m (+10%)   ≈ 96 A
Planned VESC motor current max = 80-90 A  -> 0.22-0.25 N·m
No-load speed at 11.1 V       = 3500 x 11.1 ≈ 38,900 rpm</div>
<div class='box warn'>The Kv-to-Kt conversion and the VESC's current convention can differ by ~10-15%. Confirm the organisers' measurement method, and check with a locked-rotor lever test (Q107).</div>
{PB}<h2>9. Batteries and charging</h2>
{fig(FIG+'f6_charge.png')}
{tbl(["Pack","Qty","Energy","Run time","Use"],[["Bonka 3S 5200 45C (drive)","4","57.7 Wh","8-12 min (ESTIMATE)","2 run, 2 charge"],["Pro-Range 3S 2500 3C (compute)","2","27.75 Wh","~1 h (ESTIMATE)","1 runs, 1 charges"]],w=[34,8,14,22,22])}
{PB}
<h2>10. Spares strategy</h2>
{fig(FIG+'f7_spares.png')}
<div class='box'>Rule we used: buy a spare for every part that (a) breaks in a normal crash or wears within weeks, and (b) stops the car when it fails. Expensive assemblies that rarely fail (whole diff, servo, CV shafts) were cut; their cheap rebuild parts were kept.</div>
<h2>11. Tyres</h2>
{fig(FIG+'f9_tyres.png')}
{tbl(["Set","Tyre","Use"],[["A","Stock BFGoodrich (on the car)","Lab driving, data collection"],["B","TRX5878 BFGoodrich spare set","Backup of A"],["C","Louise Maglev (2 pairs)","Practice, medium grip"],["D","Louise Maglev (2 pairs, kept new)","RACE ONLY"],["E","Louise Groove","Low grip: smooth floors, slip testing"],["F","Louise Uphill","High grip: ramps, loose surfaces"]],w=[8,42,50])}
{PB}
<h2>12. Every part, line by line</h2>
<h3>12.1 UK - Wheelspin Models (authorised Traxxas dealer)</h3>
{tbl(["#","Part","Item","Qty","₹","Why we buy it","Without it"],uk_rows,w=[3,9,20,4,7,37,20])}
<h3>12.2 Import - VESC (Flipsky)</h3>
{tbl(["Item","Qty","₹","Why we buy it","Without it"],[[e(FL[0]['item']),FL[0]['q'],inr(t['fl_inr']),"Limits motor current to prove the torque rule, reports rpm/current/voltage to the Jetson, runs on 3S, built-in 300 A anti-spark switch that the kill relay controls. One only (Sd); the stock ESC is the fallback.","No torque compliance, no telemetry, no clean kill layer 3."]],w=[25,4,7,44,20])}
{PB}<h3>12.3 India (Robu first; Flipkart only where Robu has no stock)</h3>
{tbl(["#","Item","Qty","₹","Seller","Why we buy it","Without it"],in_rows,w=[3,20,4,7,8,38,20])}
<h3>12.4 Owned by the team (₹0)</h3>
{tbl(["Area","Item","Qty","Role"],[[e(a),e(i),q,e(r)] for a,i,q,r in OWN+[('Storage','256 GB microSD card',1,'Backup OS image')]],w=[12,40,6,42])}
<h3>12.5 From the lab (not bought)</h3>
<ul>{''.join('<li>'+e(x['item'])+'</li>' for x in LAB)}<li>Resistors (1 kΩ for the LED, optional 10 kΩ pull-ups), IR thermometer if available.</li></ul>
<h3>12.6 Tools: which problem each one solves</h3>
{tbl(["Tool / consumable","Problem it solves","When it is used","If missing"],[
["10-in-1 RC tool kit","Every Traxxas screw is hex (1.5/2/2.5 mm)","Every repair","Cannot strip or rebuild anything"],
["7 mm nut driver (FAST632)","Wheel nuts are M4 flanged nylon (7 mm)","Every tyre change","Tyre swaps take minutes with pliers and round the nuts"],
["Noel 60 W iron + solder + flux","Connectors, sensor leads, heat-set inserts","Build, repairs","No wiring; inserts melt crooked with a non-controlled iron"],
["Wire stripper","Clean strip without nicking strands","Harness build","Nicked strands break under vibration"],
["Heat shrink","Insulates every solder joint","Harness build","Shorts against the carbon/aluminium parts"],
["Loctite 243","Metal screws into metal loosen with vibration","Motor mount, pinion grub screw","Pinion slips, motor mount loosens"],
["Fevikwik CA glue","Tyre bead to rim, quick plastic fixes","Tyre repairs","Tyre peels off the rim at speed"],
["Lithium grease","Gear mesh, steering pivots","Rebuilds","Faster wear, noisy steering"],
["Needle files, knife, sandpaper","Printed parts need supports removed and faces trued","Every print","Parts do not fit or crack when forced"],
["Cable ties, straps","Wires and packs must not move","Every build","Wires caught in the driveshaft"],
["Cell checker","Pack health in seconds","Before every run","A weak cell cuts the car mid-run"],
["Insulation tape","Taping terminals for flights","Travel","Airline refusal, short risk"],
["Travel adapters","Korean C/F sockets","At the event","Cannot charge"],
["Multimeter, caliper (lab)","Voltage checks; measuring parts for CAD","Bench","Borrowed from the lab, not bought"]],w=[22,34,18,26])}
{PB}
<h2>12b. Physics cheat sheet (all formulas used in this document)</h2>
<div class='formula'>MOTOR
  Kt = 60 / (2π·Kv)            Velineon: 0.00273 N·m/A
  Torque = Kt · I              0.237 N·m at 87 A; limit with VESC at 80-90 A
  No-load rpm = Kv · V         3500 x 11.1 ≈ 38,900 rpm

ENERGY AND RUNTIME
  E = Ah · V                   drive 57.7 Wh, compute 27.75 Wh
  t = 0.8·Ah / I_avg           drive 8-12 min at 20-30 A (ESTIMATE)
  Charge time ≈ Ah_needed / I_charge + 15 min balance    I_charge = 50 W / 12.3 V ≈ 4 A

WIRES AND FUSES
  V_drop = I · R · L           12 AWG: 5.2 mΩ/m ; 17 AWG: 16.6 mΩ/m
  P_heat = I² · R · L          90 A, 0.3 m, 12 AWG ≈ 13 W during a burst
  Fuse ≥ 1.25 x normal current and below the wire rating  -> 5 A for 2-3.7 A loads

DATA
  Rate = width · height · bytes/pixel · fps     848x480x2x30 = 24.4 MB/s depth
  Serial load = bytes · Hz · 10 bits / baud     32 x 100 x 10 / 921,600 ≈ 3.5%

WHEEL SPEED
  shaft rev/s = 1 / (N_magnets · Δt)            N = 4
  rear shaft = 2·S2 - S1 (centre differential)
  slip = (wheel speed - ground speed) / ground speed   ground speed from VIO

VEHICLE DYNAMICS
  Grip:      μ = tan(θ_slip) from a tilt test
  Max cornering: a_y ≤ μ·g ; roll-over when a_y > g · (track/2) / h_CG
  Braking distance d = v² / (2·μ·g)              5 m/s, μ = 0.8 -> 1.6 m
  Crash energy E = ½ m v²                        4.8 kg, 5 m/s -> 60 J
  Bumper force ≈ E / crush distance              60 J / 0.05 m -> 1,200 N average</div>
<div class='box'>Every result that depends on an assumed input is marked ESTIMATE in the text; replace the inputs with measured values from the VESC logs and the scale as soon as the car is running.</div>
{PB}
<h2>13. What changed and why</h2>
<h3>Cuts to fit ₹2,00,000</h3>
{tbl(["From","Item","Saves","Why it is safe"],[[e(a),e(b),inr(c),e(d)] for a,b,c,d in CUT],w=[8,30,10,52])}
<h3>Fixes after two independent reviews and the official 68277-4 parts list</h3>
<ul>{''.join('<li>'+e(x)+'</li>' for x in FIX+AUD)}
<li>Stub axles 6854X/6853X, output yokes 6828X and body clips 1834 removed (not Ultimate parts); CV stub axles 6754/6753 added.</li></ul>
<h2>14. Spare budget plan (₹35,000)</h2>
{tbl(["Planned use","₹","Basis"],[[e(a),inr(b) if b else "-",e(c)] for a,b,c in SPARE_PLAN]+[["Kept for breakages and last-minute needs",inr(35000-sum(b for _,b,_ in SPARE_PLAN)),"remainder"]],w=[60,15,25])}
{PB}
<h2>15. {len(QA)} questions answered</h2>
{qa_html}
{PB}
<h2>16. Verify before ordering, and bench checklist</h2>
{tbl(["#","Check","How","Before"],[[i+1,e(a),e(b),e(c)] for i,(a,b,c) in enumerate([
("Bosch board accepts 3S (12.6 V) and supplies ~4 A at 5 V","Datasheet or bench supply","connecting a pack"),
("Bonka 3S 5200 fits the battery bay with the strap","Buy one pack, test fit","buying the other 3"),
("Driveshaft type is steel CV (6754/6753 fit)","Look at the car; if 'A' extreme HD, use 6854A/6853A","first crash"),
("Motor bullet size 3.5 mm","Measure motor leads","wiring the VESC"),
("Servo rated voltage vs 5 V UBEC","Traxxas 2075 spec","final wiring"),
("Nano Wi-Fi (M.2 card or dongle) available","Check team kit","first field test"),
("VXL-3s fallback legality; torque measurement method","E-mail organisers","race registration"),
("Louise wheel offset fits","Fit one wheel","practice"),
("SS451A pinout (1 supply, 2 ground, 3 output)","Honeywell datasheet","soldering"),
("STM32 LED pin is 5 V tolerant","STM32F401 datasheet pin table","wiring the LED"),
("Weight ≤ 5 kg, length ≤ 625 mm, height ≤ 400 mm, box 10-30 cm","Scale, tape","registration video")])],w=[4,46,30,20])}
<h3>Before every session</h3>
<ol><li>Cell-check every pack; drive pack ≥ 3.8 V/cell, compute ≥ 3.7 V/cell.</li><li>Straps tight, wheel nuts tight, no loose wires near the driveshaft or spur.</li><li>Kill layer 1: flip the switch, motor must stop. Layer 2: kill the Jetson node, car must go neutral within 100 ms. Layer 3: relay opens the VESC switch.</li><li>Push the car: both hall sensors and the VESC report speed.</li><li>Jetson fan running; log recording to SD.</li><li>After the run: log minutes and Ah used, motor temperature, any damage, tyre set used.</li></ol>
{PB}
<h2>18. What happens when something fails (failure modes and effects)</h2>
{tbl(["Failure","What the car does","How we detect it","What saves us"],[
["Jetson crashes or hangs","Last command held","STM32 sees no message for 100 ms","Watchdog sets neutral; car stops (layer 2)"],
["STM32 hangs","Servo/VESC signal frozen","Jetson sees no 100 Hz reply","Radio relay opens VESC switch (layer 3)"],
["Radio link lost","No manual control","Receiver failsafe","Failsafe programmed to kill"],
["Drive pack sags under load","Slower acceleration","Voltage sensor + VESC","Separate compute pack keeps the Jetson alive"],
["Compute pack low","Jetson shuts down","Voltage sensor","STM32 stops the car at 3.3 V/cell; swap pack"],
["Short in servo wiring","Servo stops","Fuse blows","5 A fuse protects the harness; spare fuses"],
["Motor overheats","Power drops, magnets weaken","VESC current/temp logs","Lower pinion (14T), lower current limit, spare motor"],
["Arm / hub breaks in crash","Wheel hangs, car pulls","Visual","Spare arms, carriers, blocks (section 10)"],
["Spur strips","No drive","Noise, no S2 pulses","Spare spur gears"],
["Hall sensor misses pulses","Speed reads low","S1 vs VESC rpm disagree","Check gap 2-3 mm; spare sensors"],
["Camera USB drops to USB 2","Depth stream fails","RealSense driver warnings","Short locking cables (spare budget)"],
["Jetson overheats","Frame rate drops","tegrastats temperature","Fan; check airflow under the body"],
["Bumper too short / car too long","Fails scrutineering","Tape measure","Trim bumper, keep ≥ 50 mm"],
["LiPo puffs or is punctured","Fire risk","Cell checker, visual","Fire bags, straps, retire the pack"],
["Charger fails at the event","No charged packs","-","2nd charger from the spare budget"]],w=[20,22,24,34])}
<h2>19. Build sequence (recommended order)</h2>
<ol><li>Unbox, weigh and measure the stock car; check driveshaft type, motor bullet size, battery bay with one Bonka pack.</li>
<li>Bench-test the Bosch board with a bench supply at 12.6 V; measure its 5 V current capacity.</li>
<li>Fit the VESC with 12 AWG leads and XT60; set current limit 80-90 A and low-voltage cut-off 9.9 V; run the motor on the bench.</li>
<li>Wire the kill chain (receiver -> STM32, relay -> VESC switch loop) and test all three layers with the wheels off the ground.</li>
<li>Print and fit the S1 collar and both hall brackets; calibrate with a 10 m push.</li>
<li>Laser-cut the deck; mount Jetson (+fan), STM32, receiver, compute pack, signature box; route and strap wiring away from the driveshaft.</li>
<li>Mount the D435i mast and the URM37; check camera height and the 400 mm limit.</li>
<li>Fit the 50 mm EVA bumper; measure final length, width, height and weight against the rules.</li>
<li>Drive manually, log current and temperatures, then start autonomous testing.</li></ol>
<h2>20. Sources</h2>
<ul><li>IEEE RoboRacer General Rules v3.2026-draft (event repo, unchanged since 8 Dec 2026).</li><li>Traxxas 68277-4 parts list (Drive copy) and Wheelspin product pages, 15 Dec 2026.</li><li>Flipsky FSESC 6.7 PRO product page (variants and specs), 15 Dec 2026.</li><li>Robu.in, Flipkart, IndiaMART product pages (stock checked 15 Dec 2026).</li><li>NVIDIA Jetson Nano and Intel RealSense D435i public specifications.</li><li>Independent reviewer audits (two runs, 15 Dec 2026).</li></ul>
</body></html>"""
open('/home/user/final/vld.html','w').write(H)
