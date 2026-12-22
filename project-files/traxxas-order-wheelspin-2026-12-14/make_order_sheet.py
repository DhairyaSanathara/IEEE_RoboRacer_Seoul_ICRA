"""Order sheet: Traxxas Slash 4x4 Ultimate + 6-month spares, one authorised dealer (Wheelspin Models UK).
Prices/stock read live from wheelspinmodels.co.uk on 14 Dec 2026 (IST). Run: python3 make_order_sheet.py out.xlsx
"""
import sys
from openpyxl import Workbook
from openpyxl.styles import Font, PatternFill, Alignment, Border, Side
from openpyxl.utils import get_column_letter

WS = "https://wheelspinmodels.co.uk/i/"
T, N, E17 = "In stock - ships today", "In stock - ships next day", "Expected Thu 17 Dec"

# section, part, description, why / what breaks, qty, unit GBP incl UK VAT, stock, url slug
CAR = [
    ("Car", "TRX68277-4-GRN", "Traxxas Slash 4X4 VXL Ultimate, 1/10 RTR, green (no battery, no charger)",
     "The car. Low-CG chassis, Velineon 3500 brushless, GTR aluminium PTFE shocks, sway bars, TSM, TQi radio + Link module", 1, 559.00, T,
     "traxxas-slash-ultimate-4x4-vxl-362063"),
]
SPARES = [
    # Chassis
    ("Chassis", "TRX7421", "Slash 4x4 Low-CG chassis conversion kit (spare LCG tub + parts)", "Spare tub; also our measuring template for the plate chassis", 1, 66.45, T, "traxxas-slash-4x4-low-cg-chassis-conversion-196757"),
    ("Chassis", "TRX6730X", "Chassis brace kit, blue (LCG chassis)", "Bends in roll-overs", 1, 26.55, T, "traxxas-chassis-brace-kit-blue-fits-rustler-332408"),
    ("Chassis", "TRX7430X", "Bulkhead, front (LCG)", "Cracks in frontal hits", 2, 7.08, T, "traxxas-bulkhead-front-310487"),
    ("Chassis", "TRX7429", "Bulkhead, rear (LCG)", "Cracks in rear hits", 2, 7.08, T, "traxxas-bulkhead-rear-177834"),
    ("Chassis", "TRX6839", "Shock tower, front (plastic)", "Breaks in cartwheels", 1, 7.08, N, "traxxas-shock-tower-front-74345"),
    ("Chassis", "TRX6838", "Shock tower, rear (plastic)", "Breaks in cartwheels", 1, 7.08, N, "traxxas-shock-tower-rear-74344"),
    # Suspension
    ("Suspension", "TRX3655X", "Suspension arms, 1 left + 1 right (front or rear)", "No.1 crash part: A-arms. 4 packs = 8 arms = 2 full sets", 4, 11.64, T, "traxxas-suspension-arms-1-left-1-right-fit-74373"),
    ("Suspension", "TRX6834", "Suspension pin set, complete (front + rear)", "Hinge pins bend", 2, 4.70, T, "traxxas-suspension-pin-set-complete-front-and-74340"),
    ("Suspension", "TRX6832", "Caster blocks (C-hubs), left + right (plastic)", "Cheap crash spare for the stock aluminium ones", 2, 5.94, T, "traxxas-caster-blocks-chubs-left-right-74339"),
    ("Suspension", "TRX6832X", "Caster blocks, 6061-T6 aluminium, blue (as fitted on Ultimate)", "Aluminium bends rather than snaps", 1, 39.85, N, "traxxas-6061t6-aluminum-caster-blocks-74391"),
    ("Suspension", "TRX6837", "Steering blocks, left + right (plastic)", "Cheap crash spare", 2, 5.94, T, "traxxas-steering-blocks-left-right-74343"),
    ("Suspension", "TRX6837X", "Steering blocks, 6061-T6 aluminium, blue (as fitted on Ultimate)", "Bends in wall hits", 1, 31.30, N, "traxxas-6061t6-aluminum-steering-blocks-74392"),
    ("Suspension", "TRX1952", "Stub axle carriers, rear (plastic) (2)", "Cheap crash spare", 2, 3.56, T, "traxxas-carriers-stub-axle-rear-2-10011"),
    ("Suspension", "TRX1952X", "Stub axle carriers, rear, 6061-T6 aluminium, blue (as fitted on Ultimate)", "Bends in rear hits", 1, 29.40, N, "traxxas-6061t6-aluminum-stub-axle-carriers-18739"),
    ("Suspension", "TRX3643", "Turnbuckles, camber link 49 mm, assembled (2)", "Bend / rod ends pop", 2, 8.79, T, "traxxas-turnbuckles-camber-link-49mm-82mm-8634"),
    ("Suspension", "TRX3644", "Turnbuckles, camber link 39 mm, assembled (2)", "Bend / rod ends pop", 2, 8.31, T, "traxxas-turnbuckles-camber-link-39mm-69mm-8633"),
    ("Suspension", "TRX6742X", "Toe links, 7075-T6 aluminium tubes, blue (2)", "Bend in rear hits", 1, 34.15, N, "traxxas-toe-links-tubes-blueanodized-7075t6-319749"),
    ("Suspension", "TRX6732", "Suspension arm guards, front (2)", "Protect front arms", 1, 8.31, T, "traxxas-suspension-arm-guards-front-2-guard-97754"),
    ("Suspension", "TRX6895", "Sway bar linkage, front (2), assembled", "Pop off / bend", 1, 11.64, N, "traxxas-linkage-front-sway-bar-2-assembled-79561"),
    ("Suspension", "TRX6897", "Sway bar linkage, rear (2), assembled", "Pop off / bend", 1, 3.89, T, "traxxas-linkage-rear-sway-bar-2-assembled-with-79563"),
    ("Suspension", "TRX5525", "Rod ends (12) / hollow balls (12)", "Wear out", 2, 10.40, T, "traxxas-rod-ends-12-hollow-balls-12-525"),
    # Driveline
    ("Driveline", "TRX6851R", "Steel constant-velocity driveshafts, front (complete)", "Pins shear / cups wear", 1, 51.99, T, "traxxas-steel-constant-velocity-shafts-front-79547"),
    ("Driveline", "TRX6852R", "Steel constant-velocity driveshafts, rear (complete)", "Pins shear / cups wear", 1, 70.25, T, "traxxas-steel-constant-velocity-shafts-rear-171187"),
    ("Driveline", "TRX6757", "Rebuild kit, steel-splined CV driveshafts (pins, boots, lube)", "Routine CV service", 2, 18.76, T, "traxxas-rebuild-kit-steelsplined-124944"),
    ("Driveline", "TRX6854X", "Stub axles, front, heavy duty (2) / yokes / pins", "Twist / pin holes wear", 2, 9.26, T, "traxxas-stub-axles-front-heavy-duty-2-yokes-2-109686"),
    ("Driveline", "TRX6853X", "Stub axles, rear, heavy duty (2) / pins", "Twist / pin holes wear", 2, 7.08, T, "traxxas-stub-axles-rear-heavy-duty-2pins-2-74354"),
    ("Driveline", "TRX6758", "Differential output shafts, for steel CV driveshafts (2)", "Splines wear", 1, 11.64, T, "traxxas-differential-output-shaft-for-steel-124945"),
    ("Driveline", "TRX6828X", "Differential output yokes, heavy duty (2)", "Strip", 2, 4.70, T, "traxxas-differential-output-yokes-heavy-duty-109682"),
    ("Driveline", "TRX6855", "Centre driveshaft, 6061-T6 aluminium, blue", "Bends in hard landings", 2, 11.64, T, "traxxas-driveshaft-center-6061t6-aluminum-74356"),
    ("Driveline", "TRX6788", "Differential, front, complete (with pinion + plastics)", "Swap-in spare diff", 1, 34.15, T, "traxxas-differential-front-complete-with-335059"),
    ("Driveline", "TRX6789", "Differential, rear, complete (with pinion + plastics)", "Swap-in spare diff", 1, 34.15, T, "traxxas-differential-rear-complete-with-335060"),
    ("Driveline", "TRX6882X", "Differential gear set (output gears, spider gears, shaft)", "Diff rebuild", 2, 17.53, T, "traxxas-gear-set-differential-output-gears-2-123174"),
    ("Driveline", "TRX5379X", "Ring gear / pinion gear, differential (front)", "Teeth strip", 1, 17.53, T, "traxxas-ring-gear-differential-pinion-gear-17534"),
    ("Driveline", "TRX6879", "Ring gear / pinion gear, differential (rear)", "Teeth strip", 1, 17.53, T, "traxxas-ring-gear-differential-pinion-gear-74363"),
    ("Driveline", "TRX5381", "Differential carrier / x-ring gaskets / ring gear gasket", "Diff rebuild (leaks)", 2, 4.99, T, "traxxas-carrier-differential-xring-gaskets-2-696"),
    ("Driveline", "TRX6780", "Centre differential, complete", "Swap-in spare centre diff", 1, 66.45, T, "traxxas-differential-kit-center-complete-314449"),
    ("Driveline", "TRX6783", "Centre differential gear set", "Centre diff rebuild", 2, 8.54, T, "traxxas-gear-set-center-differential-output-314452"),
    ("Driveline", "TRX3956R", "Spur gear 54T, 0.8 metric (32P), for centre diff", "Strips if pinion mesh is off", 3, 3.56, T, "traxxas-spur-gear-54tooth-0.8-metric-pitch-79501"),
    ("Driveline", "TRX3956X", "Spur gear 54T, STEEL, for centre diff", "Long-life spur for heavy testing", 1, 17.53, T, "traxxas-spur-gear-steel-54tooth-0.8-metric-314447"),
    ("Driveline", "TRX3945X", "Pinion 15T, 32P, hardened, 3.2 mm shaft", "Stock-size pinion (VERIFY vs manual gear chart)", 2, 8.31, T, "traxxas-32dp-hardened-pinion-gear-gear-3.2mm-299300"),
    ("Driveline", "TRX3944X", "Pinion 14T, 32P, hardened", "Lower gearing for heavier car (~4 kg) / cooler motor", 1, 8.31, T, "traxxas-32dp-hardened-pinion-gear-gear-3.2mm-298345"),
    ("Driveline", "TRX3946X", "Pinion 16T, 32P, hardened", "Gearing tuning", 1, 8.31, T, "traxxas-32dp-hardened-pinion-gear-gear-3.2mm-299301"),
    ("Driveline", "TRX2754", "Stub axle pins (4)", "Shear in crashes", 4, 1.19, T, "traxxas-stub-axle-pins-4-456"),
    ("Driveline", "TRX9059X", "Cross pins (2) / drive pins (2) - repairs 2 axle shafts", "Shear", 2, 7.08, T, "traxxas-cross-pin-2-pcs-drive-pin-2-pcs-repairs-2-335079"),
    # Bearings
    ("Bearings", "TRX6786", "Ball bearing kit, Slash 4X4 (complete car set)", "Full replacement set after dust / water", 2, 29.40, T, "traxxas-ball-bearing-kit-slash-4x4stampede-364408"),
    ("Bearings", "TRX5116", "Ball bearings, rubber sealed 5x11x4 mm (2)", "Most-used size (wheels, diffs)", 4, 4.23, T, "traxxas-ball-bearings-rubber-sealed-5x11x4mm-336"),
    ("Bearings", "TRX5119", "Ball bearings, blue rubber sealed 10x15x4 mm (2)", "Diff / centre", 2, 8.31, T, "traxxas-ball-bearings-blue-rubber-sealed-338"),
    # Steering
    ("Steering", "TRX6845X", "Steering bellcranks / servo saver / spring / horn", "Servo saver wears, bellcranks crack", 2, 14.01, T, "traxxas-steering-bellcranks-servo-saver-74350"),
    ("Steering", "TRX7438", "Steering linkage (LCG)", "Bends", 2, 3.45, T, "traxxas-linkage-steering-177838"),
    ("Steering", "TRX2075X", "Servo, waterproof digital high-torque, metal gear", "Spare servo (our controller drives it via PWM)", 1, 50.36, T, "traxxas-2075x-waterproof-digital-high-torque-293877"),
    ("Steering", "TRX2072X", "Servo metal gear set (for 2070/2075)", "Servo gears strip in hits", 1, 20.85, T, "traxxas-gear-set-metal-for-2070-2075-servos-295908"),
    # Shocks
    ("Shocks", "TRX7463", "Rebuild kit, GTR long / xx-long shocks (x-rings, bladders, pistons, rod ends)", "Shocks leak in heavy use", 4, 5.94, T, "traxxas-rebuild-kit-gtr-longxxlong-shocks-207654"),
    ("Shocks", "TRX7464T", "Shock shafts, GTR long, TiN coated (2)", "Bend", 1, 11.64, T, "traxxas-shaft-gtr-long-tincoated-2-207655"),
    ("Shocks", "TRX7465T", "Shock shafts, GTR xx-long, TiN coated (2)", "Bend", 1, 11.64, T, "traxxas-shaft-gtr-xxlong-tincoated-2-207656"),
    ("Shocks", "TRX7461", "Shocks, GTR long, blue, assembled, no springs (2)", "Spare front pair", 1, 34.15, T, "traxxas-shocks-gtr-long-blueanodized-310490"),
    ("Shocks", "TRX7462", "Shocks, GTR xx-long, blue, assembled, no springs (2)", "Spare rear pair", 1, 34.15, T, "traxxas-shocks-gtr-xxlong-blueanodized-310491"),
    ("Shocks", "TRX7468", "Caps + spring retainers, GTR long / xx-long", "Caps crack", 2, 5.94, T, "traxxas-caps-and-spring-retainers-gtr-207659"),
    ("Shocks", "TRX5469", "Rod ends, GTR shocks (6)", "Snap", 2, 2.33, T, "traxxas-rod-ends-gtr-shocks-6-710"),
    ("Shocks", "TRX7448", "Springs, GTR long 0.892 rate (stiffest front), pair", "Car will weigh ~4 kg with compute + camera, stock springs too soft", 1, 5.94, T, "traxxas-spring-shock-white-gtr-long-0.892-rate-207650"),
    ("Shocks", "TRX7449", "Springs, GTR xx-long 1.004 rate (stiffest rear), pair", "Same reason, rear", 1, 5.94, T, "traxxas-spring-shock-white-gtr-xxlong-1.004-207651"),
    ("Shocks", "TRX5032", "Silicone shock oil 30 wt, 60 ml", "Rebuild oil", 1, 8.98, T, "traxxas-silicone-shock-oil-30wt-350cst-60ml-334720"),
    ("Shocks", "TRX5034", "Silicone shock oil 50 wt, 60 ml", "Heavier car tuning", 1, 8.98, T, "traxxas-silicone-shock-oil-50wt-600cst-60ml-334722"),
    # Wheels
    ("Wheels & hex", "TRX5878-BLK", "SCT black wheels + BFGoodrich tyres, glued, 12 mm hex (pair)", "Tyres wear / wheels crack. 4 pairs = 2 full sets", 4, 29.40, T, "traxxas-sct-black-wheels-bfgoodrich-tyres-2-388808"),
    ("Wheels & hex", "TRX1654X", "12 mm hex wheel hubs, aluminium, blue (2) + axle pins (4)", "Hex rounds out", 2, 10.40, T, "traxxas-lightweight-blueanodized-aluminum-444"),
    ("Wheels & hex", "TRX1654R", "12 mm hex wheel hubs, steel (2) / axle pins (2)", "Hardened backup hex", 1, 5.94, T, "traxxas-wheel-hubs-hex-steel-2-axle-pins-2-346527"),
    ("Wheels & hex", "TRX1747", "Nuts 4 mm nylon locking (6) (wheel nuts)", "Lost / worn", 2, 2.33, T, "traxxas-nuts-4mm-nylon-locking-6-445"),
    # Body
    ("Body", "TRX1834", "Body clips (12), standard", "Lost constantly", 4, 2.33, T, "traxxas-body-clips-12-standard-size-110"),
    ("Body", "TRX3934", "Heavy duty body clips, silver (12)", "For sensor/bumper mounts", 2, 3.56, T, "traxxas-heavy-duty-body-clips-silver-12-189"),
    ("Body", "TRX6966", "Latch mounts / retainers (clipless body)", "Break in roll-overs", 1, 8.31, T, "traxxas-latch-mounts-retainers-front-rear-361317"),
    ("Body", "TRX6967", "Latch, body mounts (front + rear)", "Break in roll-overs", 1, 9.26, T, "traxxas-latch-body-mounts-front-rear-361318"),
    ("Body", "TRX6965R", "Body, Slash 4X4, heavy duty, clear (needs paint)", "Spare / cut-down body for sensor openings", 1, 44.60, T, "traxxas-body-slash-4x4-heavy-duty-also-fits-364412"),
    # Power
    ("Power", "TRX3351R", "Velineon 3500 brushless motor", "Spare motor (also our rule-safe motor for the torque limit)", 1, 106.35, T, "velineon-3500-motor-brushless-bullet-231747"),
    ("Power", "TRX3355R", "VXL-3s waterproof ESC", "Spare ESC", 1, 109.76, T, "traxxas-vxl3s-waterproof-esc-231748"),
    ("Power", "TRX3352R", "Velineon 3500 motor rebuild kit (endbell, bearings)", "Motor bearings wear", 1, 15.15, T, "traxxas-velineon-3500-motor-rebuild-kit-267660"),
    # Hardware
    ("Hardware", "TRX6787", "Hardware kit, Slash 4X4 (every screw on the car)", "Stripped / lost screws", 1, 31.30, E17, "traxxas-hardware-kit-hoss-4x4-vxlslash-364410"),
]
OPTIONAL = [
    ("Upgrade", "TRX9080X", "Outer driveline + suspension upgrade kit, extreme heavy duty, blue", "Turns the outer driveline into the VXL HD's Extreme HD spec. Fit only if CVs/stub axles keep failing", 1, 105.40, T, "traxxas-outer-driveline-suspension-upgrade-346592"),
    ("Upgrade", "TRX6553X", "Telemetry expander 2.0 + GPS module 2.0 (TQi)", "Speed logging in the lab only (GPS banned in races)", 1, 123.45, T, "traxxas-telemetry-expander-2.0-and-gps-module-312094"),
    ("Second car", "TRX68454-4", "Slash 4WD VX3 (Brushless HD), RTR", "Second LCG car as test mule / parts donor, same tub family", 1, 439.00, T, "traxxas-slash-4wd-vx3-394677"),
]
COMPARE = [
    ("TRX68277-4", "Slash 4X4 VXL Ultimate (our pick)", 559.00, "In stock - ships today (green)", "Low-CG tub, Velineon 3500 (3S), GTR aluminium PTFE shocks, sway bars, aluminium caster/steering/stub-axle carriers, steel CV shafts, metal-gear servo, TSM, TQi + Link module", "traxxas-slash-ultimate-4x4-vxl-362063"),
    ("TRX68386-4", "Slash 4x4 VXL (Extreme HD)", 399.00, "On order (not in stock)", "Stock (high) tub, 72 mm clearance, Ultra Shocks (plastic), Extreme HD driveline factory-fitted, Velineon 3500", "traxxas-slash-4x4-vxl-ehd-371556"),
    ("TRX68454-4", "Slash 4WD VX3 (Brushless HD)", 439.00, "In stock - ships today", "Low-CG tub, 47 mm clearance, composite GTR shocks, V3200 motor, 2S/3S ESC", "traxxas-slash-4wd-vx3-394677"),
]

hdr_font = Font(bold=True, color="FFFFFF"); hdr_fill = PatternFill("solid", fgColor="1F3864")
sec_fill = PatternFill("solid", fgColor="D9E1F2"); inp_fill = PatternFill("solid", fgColor="FFF2CC")
thin = Side(style="thin", color="BFBFBF"); box = Border(left=thin, right=thin, top=thin, bottom=thin)
wrap = Alignment(wrap_text=True, vertical="top")

def header(ws, row, cols):
    for i, c in enumerate(cols, 1):
        x = ws.cell(row=row, column=i, value=c); x.font = hdr_font; x.fill = hdr_fill; x.alignment = wrap; x.border = box

def widths(ws, w):
    for i, v in enumerate(w, 1): ws.column_dimensions[get_column_letter(i)].width = v

wb = Workbook()

# --- Assumptions (inputs) ---
asm = wb.active; asm.title = "Inputs"
inputs = [
    ("GBP to INR", 120.73, "ECB reference rate 10 Dec 2026 (same as the earlier landed-cost workbook). Update on order day."),
    ("UK VAT removed on export", 0.20, "Wheelspin: 'UK VAT is removed for delivery outside the UK'. Export price = listed price / 1.2"),
    ("Freight to Ahmedabad, INR (ESTIMATE)", 30000, "FedEx International Priority UK->India, ~2 boxes, ~15-18 kg chargeable. Replace with FedEx's real quote."),
    ("Insurance, % of FOB", 0.01125, "Customs default (1.125%) when no insurance invoice is given"),
    ("Basic customs duty (BCD)", 0.70, "Heading 9503, all lines (verified 14 Dec in the earlier import brief)"),
    ("Social welfare surcharge", 0.0, "Nil for heading 9503 since 2 Feb 2026 (Notification 03/2026-Customs)"),
    ("IGST", 0.18, "Electronic toys stay at 18% after GST 2.0"),
    ("FedEx disbursement fee, % of duty", 0.025, "Min Rs 500, plus GST"),
]
asm["A1"] = "Inputs (yellow cells can be changed; every total updates)"; asm["A1"].font = Font(bold=True, size=13)
header(asm, 3, ["Input", "Value", "Source / note"])
for r, (k, v, s) in enumerate(inputs, 4):
    asm.cell(row=r, column=1, value=k); c = asm.cell(row=r, column=2, value=v); c.fill = inp_fill
    asm.cell(row=r, column=3, value=s).alignment = wrap
    if isinstance(v, float) and v < 1: c.number_format = "0.00%" if v not in (0.0,) else "0%"
asm["B4"].number_format = "0.00"; asm["B6"].number_format = "#,##0"
widths(asm, [38, 14, 90])
FX, VAT, FRT, INS, BCD, SWS, IGST, DISB = ("Inputs!$B$4", "Inputs!$B$5", "Inputs!$B$6", "Inputs!$B$7", "Inputs!$B$8", "Inputs!$B$9", "Inputs!$B$10", "Inputs!$B$11")

# --- Order sheet ---
ws = wb.create_sheet("Order - Wheelspin", 0)
ws["A1"] = "ORDER SHEET: Traxxas Slash 4X4 VXL Ultimate + 6-month spares, one authorised Traxxas dealer"
ws["A1"].font = Font(bold=True, size=14)
ws["A2"] = ("Dealer: Wheelspin Models, Unit 9 The Cedars Business Centre, Avon Road, Cannock WS11 1QJ, United Kingdom "
            "(listed on traxxas.com/findadealer). Prices and stock read live from wheelspinmodels.co.uk on 14 Dec 2026 (IST). "
            "Listed prices include 20% UK VAT, which Wheelspin removes for export.")
ws["A2"].alignment = wrap; ws.merge_cells("A2:M2"); ws.row_dimensions[2].height = 45
cols = ["#", "Section", "Traxxas part no.", "Description", "Why we need it / what breaks", "Qty",
        "Unit GBP (incl UK VAT, as listed)", "Line GBP (incl VAT)", "Unit GBP export (ex VAT)", "Line GBP export",
        "Line INR export (before freight/duty)", "Stock on 14 Dec 2026", "Link"]
header(ws, 4, cols)
row = 5; n = 0; first = row
def put(items, ws, row, n):
    last_sec = None
    for sec, pn, desc, why, q, price, stock, slug in items:
        n += 1
        vals = [n, sec, pn, desc, why, q, price, f"=F{row}*G{row}", f"=G{row}/(1+{VAT})", f"=F{row}*I{row}",
                f"=J{row}*{FX}", stock, WS + slug + "/"]
        for i, v in enumerate(vals, 1):
            c = ws.cell(row=row, column=i, value=v); c.border = box; c.alignment = wrap
        for col in (7, 8, 9, 10): ws.cell(row=row, column=col).number_format = '"£"#,##0.00'
        ws.cell(row=row, column=11).number_format = '"Rs "#,##0'
        ws.cell(row=row, column=6).fill = inp_fill
        ws.cell(row=row, column=13).hyperlink = WS + slug + "/"; ws.cell(row=row, column=13).font = Font(color="0563C1", underline="single")
        if not stock.startswith("In stock"): ws.cell(row=row, column=12).font = Font(bold=True, color="C00000")
        row += 1
    return row, n
row, n = put(CAR, ws, row, n)
car_row = first
spares_first = row
row, n = put(SPARES, ws, row, n)
spares_last = row - 1
row += 1
def total(label, rng_rows, row):
    ws.cell(row=row, column=4, value=label).font = Font(bold=True)
    a, b = rng_rows
    for col, L in ((8, "H"), (10, "J"), (11, "K")):
        c = ws.cell(row=row, column=col, value=f"=SUM({L}{a}:{L}{b})"); c.font = Font(bold=True)
        c.number_format = '"Rs "#,##0' if col == 11 else '"£"#,##0.00'
    ws.cell(row=row, column=6, value=f"=SUM(F{a}:F{b})").font = Font(bold=True)
    return row
r_car = total("Car subtotal", (car_row, car_row), row); row += 1
r_sp = total("Spares subtotal", (spares_first, spares_last), row); row += 1
r_all = total("ORDER TOTAL (car + spares)", (car_row, spares_last), row); row += 2
ws.cell(row=row, column=4, value="Items not in stock today: only TRX6787 hardware kit (expected Thu 17 Dec). Everything else ships today or next day.").font = Font(italic=True)
row += 2
ws.cell(row=row, column=1, value="OPTIONAL (not in the total above; add only if wanted)").font = Font(bold=True, size=12); row += 1
header(ws, row, cols); row += 1
opt_first = row
row, n2 = put(OPTIONAL, ws, row, 0)
widths(ws, [4, 12, 16, 46, 40, 6, 12, 12, 12, 12, 14, 18, 40])
ws.freeze_panes = "A5"

# --- Landed cost ---
lc = wb.create_sheet("Landed cost & customs", 1)
lc["A1"] = "Landed cost estimate in Ahmedabad (INR) and customs lines"; lc["A1"].font = Font(bold=True, size=13)
header(lc, 3, ["Line", "Car (HS 9503 00 10)", "Spares (HS 9503 00 91)", "Whole order", "Note"])
O = "'Order - Wheelspin'!"
rows = [
    ("Export price, GBP (ex UK VAT)", f"={O}J{r_car}", f"={O}J{r_sp}", "=B4+C4", "What goes on the commercial invoice"),
    ("Export price, INR", f"=B4*{FX}", f"=C4*{FX}", "=B5+C5", ""),
    ("Freight, INR (split by value)", f"={FRT}*B5/$D$5", f"={FRT}*C5/$D$5", "=B6+C6", "Estimate on Inputs sheet"),
    ("Insurance, INR", f"=B5*{INS}", f"=C5*{INS}", "=B7+C7", "1.125% of FOB if no policy"),
    ("Assessable value (CIF)", "=B5+B6+B7", "=C5+C6+C7", "=B8+C8", ""),
    ("BCD 70%", f"=B8*{BCD}", f"=C8*{BCD}", "=B9+C9", ""),
    ("SWS (nil for 9503)", f"=B9*{SWS}", f"=C9*{SWS}", "=B10+C10", ""),
    ("IGST 18% on (CIF + BCD + SWS)", f"=(B8+B9+B10)*{IGST}", f"=(C8+C9+C10)*{IGST}", "=B11+C11", "IGST may be claimable as input credit if the university is GST-registered for this activity: ask accounts"),
    ("Total customs duty + IGST", "=B9+B10+B11", "=C9+C10+C11", "=B12+C12", "Equals 100.6% of CIF"),
    ("FedEx disbursement fee (2.5% of duty, min 500) + 18% GST", f"=MAX(500,B12*{DISB})*1.18", f"=MAX(500,C12*{DISB})*1.18", "=B13+C13", "Only if FedEx pays the duty for us"),
    ("LANDED COST, INR", "=B5+B6+B7+B12+B13", "=C5+C6+C7+C12+C13", "=B14+C14", "Price + freight + insurance + duty + fee"),
]
for r, vals in enumerate(rows, 4):
    for i, v in enumerate(vals, 1):
        c = lc.cell(row=r, column=i, value=v); c.border = box; c.alignment = wrap
        if i in (2, 3, 4): c.number_format = '"£"#,##0.00' if r == 4 else '"Rs "#,##0'
for i in range(1, 5): lc.cell(row=14, column=i).font = Font(bold=True)
widths(lc, [44, 20, 20, 20, 70])
notes = [
    "CUSTOMS AND CLEARANCE NOTES (check each with the FedEx broker before the dealer ships)",
    "1. HS codes: car = 9503 00 10 (electronic toys / working scale models); spare parts = 9503 00 91 (parts of electronic toys). BCD 70% applies to the whole heading. Do not let anyone use 8703 (real motor cars).",
    "2. Rates: BCD 70% + SWS nil (since 2 Feb 2026) + IGST 18% = 100.6% of CIF. Freight and insurance are part of CIF, so cheaper freight also cuts duty.",
    "3. Research concession (45/2025-Customs, old 51/96, BCD 5%): needs DSIR registration. Ahmedabad University is NOT in DSIR's Oct 2025 directory, so it does not apply now; the IGST part was withdrawn in 2022 anyway. Worth one question to the R&D office for future orders only.",
    "4. Radio: the Ultimate ships with a TQi 2.4 GHz transmitter, a receiver with TSM, and a Traxxas Link Bluetooth module. 2.4 GHz is licence-exempt (no WPC licence), but Customs can ask for an ETA self-declaration for wireless gear. The team already has a FlySky FS-i6X, so ask Wheelspin to REMOVE the transmitter and the Link module and ship them separately or not at all. The receiver sits sealed in the car; ask the broker whether it needs an ETA too.",
    "5. Declared value per item = the 'Unit GBP export (ex VAT)' column. Ask for an itemised commercial invoice in the university's name with part numbers, HS code per line, country of origin as printed on each pack.",
    "6. No LiPo batteries in the order (Wheelspin cannot export them anyway), so no dangerous-goods charges. Buy batteries in India.",
    "7. BIS / Toys QCO applies to toys for under-14s. The Slash is marked 14+; keep the box and manual page showing it.",
    "8. Split shipment option: ship the car (with radio removed) and the spares as two invoices / two airway bills if the broker prefers clean lines per HS code. One shipment is cheaper on freight and fees.",
    "9. Cheaper route for spares only: the authorised Indian dealer Cinerigs sells many of the same Traxxas spares duty-paid at roughly the UK pre-duty price (e.g. 6882X diff gear set Rs 2,000; 6879 ring/pinion Rs 2,050). Their shelf stock is small, so use them for top-ups after this order.",
]
r = 17
for t in notes:
    c = lc.cell(row=r, column=1, value=t); c.alignment = wrap; lc.merge_cells(start_row=r, start_column=1, end_row=r, end_column=5)
    lc.row_dimensions[r].height = 18 if r == 17 else 48
    if r == 17: c.font = Font(bold=True)
    r += 1

# --- Car comparison ---
cc = wb.create_sheet("Car comparison", 2)
cc["A1"] = "Which car: Ultimate vs VXL HD vs VX3 (same dealer, 14 Dec 2026)"; cc["A1"].font = Font(bold=True, size=13)
header(cc, 3, ["Part no.", "Model", "GBP (incl VAT)", "GBP export", "INR export", "Stock at Wheelspin", "What you get", "Link"])
for r, (pn, m, p, st, what, slug) in enumerate(COMPARE, 4):
    vals = [pn, m, p, f"=C{r}/(1+{VAT})", f"=D{r}*{FX}", st, what, WS + slug + "/"]
    for i, v in enumerate(vals, 1):
        c = cc.cell(row=r, column=i, value=v); c.border = box; c.alignment = wrap
    cc.cell(row=r, column=3).number_format = cc.cell(row=r, column=4).number_format = '"£"#,##0.00'
    cc.cell(row=r, column=5).number_format = '"Rs "#,##0'
rec = ("RECOMMENDATION: buy the Ultimate (68277-4). The 14 Dec ranking put the VXL HD first mainly because it has more ground clearance "
       "(72 mm), the Extreme HD driveline and a lower price. With funding open, price no longer counts. We are also moving the running gear "
       "onto our own plate chassis, so the tub's ride height matters less. The Ultimate's extras all carry over to our car: GTR aluminium shocks, "
       "sway bars, aluminium hubs and blocks, steel CV shafts and a metal-gear servo. It is in stock today, while the VXL HD is on order. "
       "If the CVs or stub axles keep failing in testing, the optional TRX9080X kit brings the outer driveline to the VXL HD's Extreme HD spec.")
cc["A8"] = rec; cc["A8"].alignment = wrap; cc.merge_cells("A8:H8"); cc.row_dimensions[8].height = 95
widths(cc, [14, 30, 12, 12, 12, 22, 60, 40])

# --- Dealers ---
dl = wb.create_sheet("Dealers checked", 3)
dl["A1"] = "Authorised dealers checked on 14 Dec 2026"; dl["A1"].font = Font(bold=True, size=13)
header(dl, 3, ["Rank", "Dealer", "Country", "Authorised?", "Ultimate 68277-4", "Spares depth", "Ships to India?", "Verdict"])
D = [
    ("1 (PRIMARY)", "Wheelspin Models, Cannock", "UK", "Yes: listed on traxxas.com/findadealer (Cannock search, 14 Dec)", "GBP 559 incl VAT, in stock, ships today", "573 Slash 4x4 Ultimate spares listed; every spare in our list in stock except hardware kit (17 Dec)", "Yes: ships internationally, VAT removed, no LiPo. Ask them to hand the box to FedEx on the university's account", "Buy everything here, one order, one shipment"),
    ("2 (BACKUP, India)", "Cinerigs / The Stockist, Mumbai", "India", "Yes: the only Indian dealers on traxxas.com/findadealer", "Not listed; Slash 4x4 models sold out", "Some spares on shelf (diff gears, bearings, GTR shafts) at duty-paid prices", "Domestic: GST invoice, no customs for us", "Easiest customs (they import). Ask for a special order of the Ultimate + list; ETA unknown"),
    ("3 (BACKUP, EU)", "Modellbau Lindinger", "Austria", "Large Traxxas range (verify on findadealer)", "EUR 499.95 incl 20% VAT; NOT in stock, ETA 10-24 Jan 2027", "Large", "India not on their shipping list (earlier check)", "Only if Wheelspin falls through and Lindinger agrees to a FedEx collection"),
    ("-", "Traxxas.com (direct)", "USA", "Manufacturer", "USD 529.95, out of stock", "Full", "US only", "Not usable"),
    ("-", "AMain Hobbies", "USA", "Traxxas dealer", "USD 529.95, back order", "Large", "Traxxas items generally US-only", "Not usable"),
    ("-", "New Sun Racing", "USA", "Not confirmed", "-", "-", "US/MX only", "Not usable"),
]
for r, vals in enumerate(D, 4):
    for i, v in enumerate(vals, 1):
        c = dl.cell(row=r, column=i, value=v); c.border = box; c.alignment = wrap
widths(dl, [16, 28, 10, 34, 30, 34, 36, 36])

# --- Sources ---
sr = wb.create_sheet("Sources", 4)
src = [
    ("Wheelspin Ultimate page", "https://wheelspinmodels.co.uk/i/traxxas-slash-ultimate-4x4-vxl-362063/"),
    ("Wheelspin Slash 4x4 Ultimate spares (573 items)", "https://wheelspinmodels.co.uk/c/traxxas-slash-4x4-ultimate-spares-1120/"),
    ("Wheelspin delivery (export VAT, no LiPo)", "https://wheelspinmodels.co.uk/p/delivery-2/"),
    ("Traxxas dealer locator", "https://traxxas.com/findadealer"),
    ("Traxxas Ultimate 68277-4 page", "https://traxxas.com/slash-4x4-vxl-ultimate-68277-4"),
    ("Lindinger Ultimate search", "https://www.lindinger.at/en/search?search=traxxas+slash+ultimate"),
    ("AMain Ultimate", "https://www.amainhobbies.com/traxxas-slash-4x4-ultimate-brushless-rtr-4wd-short-course-truck-orange-tra68277-4-orng/p1525600"),
    ("Cinerigs Traxxas spares", "https://cinerigs.in/?s=slash&post_type=product"),
    ("India HS 9503 00 sub-lines", "https://eximpe.com/hsncode-finder/950300"),
    ("Earlier customs research (BCD/SWS/IGST/DSIR)", "Drive doc 1Mpsqs8W38ohHOioDj3c3wBdWsF77EG5FdVKlbW_5Li0 (Slash import brief, 14 Dec 2026)"),
]
header(sr, 1, ["Source", "URL"])
for r, (a, b) in enumerate(src, 2):
    sr.cell(row=r, column=1, value=a); c = sr.cell(row=r, column=2, value=b)
    if b.startswith("http"): c.hyperlink = b; c.font = Font(color="0563C1", underline="single")
widths(sr, [46, 110])

wb.save(sys.argv[1])
print("rows", len(CAR) + len(SPARES), "car_row", car_row, "spares", spares_first, spares_last, "totals", r_car, r_sp, r_all)
