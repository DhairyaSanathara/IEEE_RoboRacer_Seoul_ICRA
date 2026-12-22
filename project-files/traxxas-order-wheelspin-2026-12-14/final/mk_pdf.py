from data4 import *
from reasons import get
import html,subprocess
t=totals(); import json; XL=dict(json.load(open('/home/user/final/ukx.json'))); t['uk_inr']=sum(XL[r['code']] for r in UK); net=t['uk_inr']+t['fl_inr']+t['india']
e=html.escape
def tbl(head,rows,cls=""):
    s=f"<table class='{cls}'><tr>"+"".join(f"<th>{h}</th>" for h in head)+"</tr>"
    for r in rows: s+="<tr>"+"".join(f"<td>{c}</td>" for c in r)+"</tr>"
    return s+"</table>"
inr=lambda v:f"₹{v:,.0f}"
uk_rows=[[n,e(r['code']),e(r['item']),r['q'],inr(XL[r['code']]),e(get(r['code'])[0]),e(get(r['code'])[1])] for n,r in enumerate(UK,1)]
in_rows=[[n,e(x['item']),x['q'],inr(x['q']*x['p']),e(x['seller']),e(get(x['item'])[0]),e(get(x['item'])[1])] for n,x in enumerate(IN,1)]
fl_rows=[[1,e(FL[0]['item']),FL[0]['q'],inr(round(FL[0]['q']*FL[0]['usd']*USD)),"Sets motor current (about 90 A) to stay inside the torque rule, gives motor rpm/current telemetry to the Jetson over USB, runs on 3S (8-60 V; the Mini 6.7/6.8 need 4S). One only, per Sd: the car's stock VXL-3s ESC is the fallback.","No torque limit control and no motor telemetry."]]
own=[[n,e(a),e(i),q,e(r)] for n,(a,i,q,r) in enumerate(OWN+[('Storage','256 GB microSD card',1,'Backup OS image')],1)]
cuts=[[e(a),e(b),inr(c),e(d)] for a,b,c,d in CUT]
H=f"""<!DOCTYPE html><html><head><meta charset='utf-8'><style>
@page{{size:A4;margin:12mm 11mm 14mm}} body{{font-family:'DejaVu Sans',Arial,sans-serif;font-size:8.6pt;color:#222;line-height:1.35}}
h1{{font-size:17pt;color:#1F3864;margin:0 0 2px}} h2{{font-size:11.5pt;color:#1F3864;border-bottom:1.5px solid #1F3864;margin:14px 0 5px;padding-bottom:2px;page-break-after:avoid}}
h3{{font-size:9.5pt;margin:8px 0 3px}} .sub{{color:#555;font-size:8.5pt}} .tag{{display:inline-block;background:#c00;color:#fff;font-weight:bold;padding:1px 6px;border-radius:3px;font-size:8pt}}
table{{border-collapse:collapse;width:100%;margin:4px 0 6px;page-break-inside:auto}} tr{{page-break-inside:avoid}}
th{{background:#1F3864;color:#fff;font-size:7.8pt;padding:3px 4px;text-align:left}} td{{border:1px solid #ccc;padding:2.5px 4px;vertical-align:top;font-size:7.6pt}}
tr:nth-child(even) td{{background:#f5f7fa}} .kpi td{{font-size:9pt;padding:4px 6px}} .kpi td:nth-child(2){{text-align:right;font-weight:bold}}
.box{{border:1px solid #c9d3e3;background:#f3f6fb;padding:6px 8px;margin:5px 0}} .warn{{border-color:#e0b252;background:#fff8e6}}
ul{{margin:3px 0 3px 16px;padding:0}} li{{margin:1px 0}} pre{{font-family:'DejaVu Sans Mono',monospace;font-size:7.6pt;background:#f7f7f7;border:1px solid #ddd;padding:6px;white-space:pre-wrap}}
</style></head><body>
<span class='tag'>TEAM USE ONLY - NOT FOR SUBMISSION</span>
<h1>RoboRacer ICRA 2027: why we buy each part</h1>
<div class='sub'>Ahmedabad University team. Companion to "RoboRacer_Purchase_List_for_Approval_2026-12-15.xlsx". Prepared 15 Dec 2026. Plain shop prices (no customs, no freight). £1 = ₹120.73, US$1 = ₹92.10.</div>

<h2>1. Budget at a glance</h2>
{tbl(["Part","Amount"],[["Wheelspin UK: car, Traxxas spares, tyres, spare motor, 7 mm drivers ("+str(len(UK))+" lines, "+str(sum(r['q'] for r in UK))+" items, £"+f"{t['uk_vat']:,.2f}"+" incl VAT, VAT removed for export)",inr(t['uk_inr'])],["Flipsky: 1 VESC",inr(t['fl_inr'])],["India: electronics, batteries, charger, hardware, tools ("+str(len(IN))+" lines)",inr(t['india'])],["<b>NET EXPENSE</b>","<b>"+inr(net)+"</b>"],["Spare budget for last-minute orders","₹35,000"],["<b>TOTAL REQUESTED</b>","<b>"+inr(net+35000)+"</b>"],["Margin under the ₹2,00,000 net limit",inr(200000-net)]],"kpi")}
<div class='box'>Figures match the approval Excel. Wheelspin cart (live): https://wheelspinmodels.co.uk/basket/tDpv6upiPj/ ({len(UK)} lines, {sum(r['q'] for r in UK)} items, £{t['uk_vat']:,.2f} incl VAT). Sd does checkout; FedEx collects on the university account, so do not pay Wheelspin's own shipping.</div>

<h2>2. What changed in this version and why</h2>
<h3>Cut to get under ₹2,00,000 net</h3>
{tbl(["From","Item","Saves","Why it is safe to cut"],cuts)}
<h3>Fixes after the independent review and the official Ultimate 68277-4 parts list</h3>
<ul>{''.join('<li>'+e(f)+'</li>' for f in FIX)}
<li>Stub axles 6854X/6853X and output yokes 6828X removed: they are not in the official 68277-4 parts list. The Ultimate's driveline is the steel-splined CV type (our CV rebuild kit 6757 matches it), so the correct spares are CV stub axles TRX6754 (front) and TRX6753 (rear).</li>
<li>Body clips 1834 removed: the Ultimate body is clipless (latches 6966/6967 are listed).</li>
<li>512 GB microSD (one card) replaces 2 x 64 GB, per Sd. 7 items moved from Flipkart to Robu; Flipkart remains only for magnets, 17 AWG wire, M3 nylocs, Loctite, Fevikwik, grease and sandpaper, which Robu does not stock.</li></ul>
<h3>Taken from the lab, not bought</h3>
<ul>{''.join('<li>'+e(x['item'])+'</li>' for x in LAB)}</ul>

<h2>3. How the car is wired (power, data, safety)</h2>
<pre>POWER (two isolated sides, one common ground point)
  Drive pack 3S 5200 -> XT90-S key -> VESC (Flipsky 6.7 PRO) -> Velineon 3500 motor
                     -> fuse 7.5 A -> UBEC -> steering servo
  Compute pack 3S 2500 -> XT60/JST lead -> fuse 7.5 A -> Bosch board -> Jetson Nano, STM32, sensors
DATA
  2 x D435i (USB 3) ----------------------------> Jetson Nano (uses its USB 3 ports)
  VESC (USB) -----------------------------------> Jetson  (motor rpm, current)
  Halls S1/S2, voltage, URM37, RC rx -> STM32 --USB serial (32 B @ 100 Hz, ~3%)--> Jetson
  Jetson -> STM32 -> servo PWM + VESC command
KILL CHAIN (3 layers)
  1 FS-i6X switch -> STM32 sends zero current to VESC
  2 STM32 watchdog: 100 ms without Jetson -> throttle neutral
  3 RC relay cuts the drive circuit, independent of all computers</pre>
<div class='box'>Why the STM32 is not jammed: the cameras, their IMUs and the VESC go straight to the Jetson. The STM32 only reads two hall pulses, an ADC, one URM37 and the receiver, and drives the servo, LED and watchdog.</div>

<h3>Wheel-speed sensor build and wiring</h3><img src='file:///mnt/project-files/traxxas-order-wheelspin-2026-12-14/encoder/RoboRacer_hall_sensor_SS451A_wiring.png' style='width:100%'>
<h2>4. UK - Wheelspin (every line)</h2>
{tbl(["#","Part","Item","Qty","₹ (ex VAT)","Purpose and reasoning","Without it"],uk_rows)}
<h2>5. Import - VESC</h2>
{tbl(["#","Item","Qty","₹","Purpose and reasoning","Without it"],fl_rows)}
<h2>6. India (every line)</h2>
{tbl(["#","Item","Qty","₹","Seller","Purpose and reasoning","Without it"],in_rows)}
<h2>7. Already owned (₹0)</h2>
{tbl(["#","Area","Item","Qty","Role"],own)}

<h2>8. Tyres: practice vs race</h2>
{tbl(["Set","Tyre","Use"],[["A","Stock BFGoodrich (on the car)","Lab driving, data collection"],["B","TRX5878 BFGoodrich spare set","Backup of A"],["C","Louise Maglev (2 pairs)","Practice, medium grip"],["D","Louise Maglev (2 pairs, kept new)","RACE ONLY"],["E","Louise Groove","Low grip: hard smooth floors, slip testing"],["F","Louise Uphill","High grip: ramps, loose or dusty surfaces"]])}
<div class='box'>Measure grip on the real track surface with a tilt test: μ = tan(angle at which the car starts sliding). Pick the race set from the measured μ, not from the tread name.</div>
<h3>Race-day box (take to Seoul)</h3>
<ul><li>Spare Velineon motor, diff gear set, servo gear set, 6 arms, towers, bulkheads, steering/caster blocks, axles, CV kit, spur gears, pinions, shock rebuild kits, hinge pins, rod ends.</li>
<li>Sets B and D (D unused until the race), 4 drive packs + 2 compute packs, charger, LiPo bags, cell checkers, travel adapters.</li>
<li>Tool kit, 7 mm drivers, Loctite, CA glue, zip ties, tape, spare fuses, spare fasteners, printed spare mounts (2 sets).</li></ul>

<h2>9. Rule and physics checks (General Rules v3.2026-draft, event repo unchanged since 8 Dec)</h2>
{tbl(["Rule","Our car","Status"],[
["Width 266-326 mm","Slash ~296 mm","OK"],["Length 511-625 mm","~618 mm with bumper","OK, tight: MEASURE"],["Height ≤ 400 mm","Camera mast to be set below 400 mm","MEASURE"],
["Weight ≤ 5 kg","Estimate 4.6-4.9 kg","MEASURE on scale"],["Soft front bumper ≥ 5 cm","50 mm EVA","At the minimum: make it 55-60 mm"],
["Single motor, torque ≤ 0.237 N·m (+10%)","Velineon 3500 (recommended motor), VESC current limit ~90 A","CONFIRM with organisers"],
["Drive pack ≤ 4S LiPo","3S","OK"],["Kill switch","3-layer chain above","OK"],["All compute onboard, no GPS","Jetson onboard, no GPS","OK"],
["Signature box","12 x 12 cm box; must sit within the required height band","CHECK position on the car"],["Lights","Not required by the rules","Optional status LED only"]])}

<h2>10. To verify before ordering or on the bench (no assumptions)</h2>
{tbl(["#","Item","How to check"],[[i+1,e(a),e(b)] for i,(a,b) in enumerate([
("Bosch board input voltage accepts 3S (12.6 V full) and its 5 V output current covers Jetson + STM32 + sensors","Read the BFMC board datasheet or measure with a bench supply"),
("Ultimate driveline type (CV vs extreme heavy-duty)","Look at the car's driveshafts on arrival; if they are the 'A' extreme HD type, swap 6754/6753 for 6854A/6853A (both £7.08 at Wheelspin)"),
("Motor bullet size (3.5 mm assumed)","Measure on the motor leads"),
("Servo rated voltage vs 5 V UBEC","Traxxas 2075 spec sheet"),
("Flipsky VESC leads and USB cable type","Check the box contents on arrival"),
("Wi-Fi on the Jetson Nano (dev kit has none built in)","Check whether the team already has a Wi-Fi card or dongle"),
("Fallback stock VXL-3s ESC is legal under the torque rule","Ask the organisers"),
("Weight, length, height of the finished car","Measure after the deck and mast are mounted"),
("Wheelspin stock on order day (Maglev 2 of 4 pairs due 18 Dec)","Open the cart link before checkout"),
("Charging plan: 6 packs on one T100 takes about 4-5 h","Plan overnight charging; the ₹35,000 spare budget covers a 2nd charger if needed"),
])])}

<h2>11. How this list was checked</h2>
<ul><li>Every UK line was matched against the official Traxxas 68277-4 parts list (Drive copy) and the live Wheelspin cart.</li>
<li>Every India link was opened on 15 Dec 2026 and the in-stock status read from the product page.</li>
<li>A separate reviewer agent audited the list independently; it found the hall-sensor sampling problem, the 12 V-into-Jetson risk, the missing fuses and the wrong axle/yoke part numbers, all fixed above. Its other points are in section 10.</li></ul>
</body></html>"""
open('/home/user/final/internal.html','w').write(H)
