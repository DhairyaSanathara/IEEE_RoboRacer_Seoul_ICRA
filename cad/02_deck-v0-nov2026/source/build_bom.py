"""Builds RoboRacer_BOM.xlsx from the CAD outputs (fastener tally, part volumes)."""
import csv, glob, math, os, sys
import trimesh
from openpyxl import Workbook
from openpyxl.styles import Font, PatternFill, Alignment, Border, Side
from openpyxl.utils import get_column_letter

OUT = sys.argv[1]
wb = Workbook()
HDR = PatternFill("solid", fgColor="1F3864"); HF = Font(bold=True, color="FFFFFF")
NOTE = Font(italic=True, color="595959"); BOLD = Font(bold=True)
thin = Side(style="thin", color="BFBFBF")

def sheet(ws, headers, rows, widths, money_cols=(), total_col=None, qty_col=None, price_col=None):
    ws.append(headers)
    for c in range(1, len(headers) + 1):
        cell = ws.cell(row=1, column=c); cell.fill = HDR; cell.font = HF
        cell.alignment = Alignment(wrap_text=True, vertical="center")
    for r in rows:
        ws.append(r)
    n = ws.max_row
    if total_col:
        for r in range(2, n + 1):
            ws.cell(row=r, column=total_col).value = f"={get_column_letter(qty_col)}{r}*{get_column_letter(price_col)}{r}"
        ws.cell(row=n + 1, column=total_col - 1).value = "Total (USD)"; ws.cell(row=n + 1, column=total_col - 1).font = BOLD
        ws.cell(row=n + 1, column=total_col).value = f"=SUM({get_column_letter(total_col)}2:{get_column_letter(total_col)}{n})"
        ws.cell(row=n + 1, column=total_col).font = BOLD
    for c in money_cols:
        for r in range(2, ws.max_row + 1):
            ws.cell(row=r, column=c).number_format = '"$"#,##0.00'
    for i, w in enumerate(widths, 1):
        ws.column_dimensions[get_column_letter(i)].width = w
    for row in ws.iter_rows(min_row=2):
        for cell in row:
            cell.alignment = Alignment(wrap_text=True, vertical="top"); cell.border = Border(bottom=thin)
    ws.freeze_panes = "A2"
    return n

# ---------------------------------------------------------------- 1. Car (bought parts)
car = [
 # cat, item, part no / example, qty, unit USD, where used, rule / note
 ("Chassis", "Traxxas Slash 4x4 VXL (brushless, includes Velineon 3500 kV motor + 2075 servo)", "TRA68086-4", 1, 520, "Lower level", "Rule 2.1.3 recommended chassis; Velineon 3500 = rule 2.1.7 max motor"),
 ("Chassis", "Front foam bumper set (bumper + mount + foam)", "TRA7436 + TRA7437 + TRA7415X", 1, 35, "Front", "Rule: >= 5 cm soft material, mandatory for practice + H2H"),
 ("Chassis", "Spare spur + pinion gears, 1 set", "TRA6843R / TRA6842R (check pitch)", 1, 20, "Spares", ""),
 ("Chassis", "Spare front + rear suspension arms", "TRA6832X / TRA6833X", 1, 25, "Spares", "the most common crash breakage"),
 ("Sensing", "Hokuyo UST-10LX 2D LiDAR (Ethernet)", "UST-10LX", 1, 1200, "P03 sensor mast", "Rule 2.1.5: UST-30LX or lower spec allowed"),
 ("Sensing", "Intel RealSense D435i depth camera (or D455)", "82635DSD435IMP", 1, 335, "P03 camera arm (1/4-20)", "Rule 2.1.6 allows stereo/depth cameras; optional for first car"),
 ("Compute", "NVIDIA Jetson Orin Nano Super Developer Kit (carrier + 8 GB module)", "945-13766-0005-000", 1, 249, "P04/P05 compute bridge", "Bring-up computer; carrier keeps the same footprint for the NX upgrade"),
 ("Compute", "NVIDIA Jetson Orin NX 16 GB module (upgrade, plugs into the same carrier)", "900-13767-0000-000", 1, 699, "Compute bridge", "Team bible choice; buy once the stack runs on the Nano"),
 ("Compute", "NVMe M.2 2280 SSD, 500 GB", "e.g. Samsung 980 / WD SN770", 1, 45, "Jetson", "rosbags fill fast"),
 ("Compute", "Compact USB 3.0 hub, 4-port", "e.g. Anker A7516", 1, 15, "Jetson", "VESC + gamepad + camera"),
 ("Drive", "Trampa VESC 6 MkVI motor controller (built-in IMU)", "VESC 6 MkVI", 1, 275, "P06 VESC tray", "Replaces the Traxxas ESC; servo output drives the steering"),
 ("Power", "3S 11.1 V 5000 mAh LiPo with Traxxas iD plug", "TRA2872X", 2, 90, "Battery bay, P12 bar", "Rule 2.1.10: at most 4S on the motor; 2 = one charging, one running"),
 ("Power", "LiPo balance charger, 2-4S, >= 50 W", "e.g. ISDT 608AC / Traxxas EZ-Peak", 1, 80, "Pit", ""),
 ("Power", "LiPo fire-safe charging bag", "", 2, 12, "Pit", "Rule safety; charge only inside it"),
 ("Power", "DC-DC buck-boost converter, 8-36 V in, 12 V 5 A (60 W) out, enclosed", "e.g. DROK 12V 5A buck-boost", 1, 22, "P07 buck tray", "3S drops below 12 V, so a buck-only module will brown out the Jetson; measure it and set BUCK in the CAD"),
 ("Power", "Traxxas iD to XT90 (or XT60) adapter", "TRA3029 style / third party", 2, 10, "Battery to VESC", ""),
 ("Power", "16 mm latching metal push switch, LED ring 12 V", "", 1, 7, "P08 switch panel", "Cuts 12 V logic power"),
 ("Power", "12 mm momentary push button (soft E-stop input to VESC/Jetson GPIO)", "", 1, 4, "P08 switch panel", ""),
 ("Power", "Inline blade fuse holder + 5 A fuse (12 V rail)", "", 1, 6, "Under deck", ""),
 ("Wiring", "Silicone wire 14 AWG red + black, 1 m each", "", 1, 10, "Battery/VESC", ""),
 ("Wiring", "Silicone wire 20 AWG red + black, 2 m each", "", 1, 8, "12 V rail", ""),
 ("Wiring", "4 mm to 3.5 mm bullet adapters", "", 3, 2, "Motor to VESC", "official build step"),
 ("Wiring", "DC barrel pigtail 5.5 x 2.5 mm, centre positive", "", 1, 5, "Jetson power", "Orin dev kit jack"),
 ("Wiring", "Servo extension / PPM lead 30 cm, 3-pin", "", 1, 4, "Servo to VESC", ""),
 ("Wiring", "Flat Cat6 Ethernet cable 0.3 m", "", 1, 6, "LiDAR to Jetson", ""),
 ("Wiring", "Wago 221 lever connectors, 5-pack", "", 1, 8, "12 V / GND distribution", ""),
 ("Wiring", "Heat-shrink assortment", "", 1, 8, "", ""),
 ("Control", "Logitech F710 wireless gamepad", "940-000117", 1, 40, "Manual drive + dead-man switch", "standard RoboRacer teleop"),
 ("Body", "4 mm corrugated plastic (Coroplast) sheet, ~600 x 450 mm, matte, not reflective", "", 1, 10, "Signature box panels (4 x 117 x 219 mm)", "Rule: >= 12 x 12 cm LiDAR signature 10-30 cm above ground"),
 ("Deck", "Laser-cut deck, 5 mm cast acrylic (or 3 mm carbon / G10)", "P01 DXF", 1, 40, "Upper deck", "Preferred over the printed deck; e.g. Ponoko or university laser cutter"),
]
ws = wb.active; ws.title = "Car BOM"
sheet(ws, ["Category", "Item", "Part no. / example", "Qty", "Unit price (USD, approx.)", "Line total", "Where it goes", "Rule / note"],
      [list(r[:5]) + [None] + list(r[5:]) for r in car], [11, 52, 28, 6, 12, 12, 26, 52], money_cols=(5, 6), total_col=6, qty_col=4, price_col=5)

# ---------------------------------------------------------------- 2. Fasteners
req = {}
with open(f"{OUT}/fasteners_from_cad.csv") as f:
    for row in csv.DictReader(f):
        req[row["item"]] = int(row["qty_required"])
# merge by purchasable item
def key(item):
    i = item.split(" (")[0]
    i = i.replace(" + M3 washer", "")
    return i
merged = {}
for item, q in req.items():
    merged.setdefault(key(item), []).append((item, q))
pack = {
 "M3 heat-set insert, M3 x 5.7 mm": (50, 10), "M3 nylon-insert lock nut": (50, 5),
 "M3 flat washer": (50, 3), "Hook-and-loop strap 20 mm x 200 mm": (10, 6), "Cable tie 2.5 x 100 mm": (100, 3),
}
rows = []
for k, lst in sorted(merged.items()):
    total = sum(q for _, q in lst)
    spare = max(2, math.ceil(total * 0.25))
    uses = "; ".join(f"{q} x {i.split(' (')[1][:-1] if ' (' in i else 'general'}" for i, q in lst)
    pk, pr = pack.get(k, (None, None))
    if pk is None:
        if "standoff" in k: pk, pr = (10, 6)
        elif k.startswith("M3 x") or k.startswith("1/4-20"): pk, pr = (25, 4)
        else: pk, pr = (1, 6)
    if pk == 1: spare = 0; rows_note = None
    if "reuse stock" in k or "Body clip" in k: pk, pr = (0, 0)
    if "Body clip" in k: spare = 2
    packs = 0 if pk == 0 else math.ceil((total + spare) / pk)
    rows.append([k, total, spare, total + spare, uses, pk or "reuse stock", packs, pr])
ws2 = wb.create_sheet("Fasteners")
n = sheet(ws2, ["Fastener / small part", "Qty needed (from CAD)", "Spares", "Qty to have", "Used for", "Pack size", "Packs to buy", "Price per pack (USD, approx.)", "Line total"],
          rows, [46, 10, 8, 9, 70, 10, 9, 12, 12], money_cols=(8, 9), total_col=9, qty_col=7, price_col=8)
ws2.cell(row=n + 3, column=1).value = ("Screws are ISO 7380 button head or ISO 4762 socket head, A2 stainless or 10.9 black steel. "
    "Easiest route: one M3 button/socket head assortment (6-20 mm) + one M3 F-F standoff assortment + one heat-set insert pack. "
    "Blue thread locker on every screw that goes into metal.")
ws2.cell(row=n + 3, column=1).font = NOTE

# ---------------------------------------------------------------- 3. Printed parts
info = {
 "P01a_deck_front_half": ("Only if no laser cutter. Flat on bed.", "PETG", 5, 25, 1),
 "P01b_deck_rear_half": ("Only if no laser cutter. Flat on bed.", "PETG", 5, 25, 1),
 "P02_deck_splice_plate": ("Flat. Only with the printed deck.", "PETG", 4, 40, 1),
 "P03_sensor_mast": ("On its SIDE (the C-profile flat on the bed) so layers run along the arm. No supports.", "PETG or ASA", 5, 40, 1),
 "P04_bridge_leg_L": ("On its side (big face down).", "PETG", 4, 30, 1),
 "P04_bridge_leg_R": ("On its side (big face down).", "PETG", 4, 30, 1),
 "P05_bridge_top_transmitter_plate": ("Flat, engraved outline up.", "PETG", 3, 20, 1),
 "P06_vesc_tray": ("Flat. ASA if the VESC runs hot.", "ASA or PETG", 4, 30, 1),
 "P07_buck_tray": ("Flat.", "PETG", 3, 25, 1),
 "P08_switch_panel": ("Foot flat on bed.", "PETG", 4, 30, 1),
 "P09_sigbox_base_ring": ("Flat, groove up.", "PETG", 3, 20, 1),
 "P10_sigbox_post_1": ("Standing up, brim 5 mm. Print all 4 at once.", "PETG", 3, 20, 1),
 "P10_sigbox_post_2": ("Standing up, brim 5 mm.", "PETG", 3, 20, 1),
 "P10_sigbox_post_3": ("Standing up, brim 5 mm.", "PETG", 3, 20, 1),
 "P10_sigbox_post_4": ("Standing up, brim 5 mm.", "PETG", 3, 20, 1),
 "P11_sigbox_top_ring": ("Flat, groove DOWN (groove faces the posts).", "PETG", 3, 20, 1),
 "P12_battery_hold_down_bar": ("Flat, relief pocket down, supports off (bridges).", "PETG", 4, 40, 1),
 "P13_cable_clip_x6": ("Tab flat on bed. Print 6 (+2 spare).", "PETG or TPU", 3, 100, 8),
}
rows = []
for f in sorted(glob.glob(f"{OUT}/stl/*.stl")):
    name = os.path.basename(f)[:-4]
    m = trimesh.load(f); e = m.extents
    how, mat, walls, inf, q = info[name]
    shell_frac = min(1.0, 0.35 + inf / 100 * 0.65)
    grams = m.volume / 1000 * 1.27 * shell_frac * q
    rows.append([name, q, mat, f"{e[0]:.0f} x {e[1]:.0f} x {e[2]:.0f}", walls, f"{inf}% gyroid", round(grams), how, f"stl/{name}.stl"])
ws3 = wb.create_sheet("Printed parts")
n = sheet(ws3, ["Part", "Qty", "Material", "Size in assembly orientation (mm)", "Walls", "Infill", "Est. filament (g, all qty)", "Print orientation / notes", "File"],
          rows, [34, 6, 12, 18, 7, 11, 11, 60, 40])
ws3.cell(row=n + 1, column=6).value = "Total g"; ws3.cell(row=n + 1, column=6).font = BOLD
ws3.cell(row=n + 1, column=7).value = f"=SUM(G2:G{n})"; ws3.cell(row=n + 1, column=7).font = BOLD
ws3.cell(row=n + 3, column=1).value = ("Common settings: 0.4 mm nozzle, 0.2 mm layers, PETG 240 C / bed 80 C. Any printer with a >= 220 mm bed (Prusa MK4, Bambu P1S/X1C/A1). "
    "Heat-set inserts: soldering iron at 245 C for PETG, press straight, stop flush. "
    "Files are exported in car (assembly) position; the slicer's 'lay on face' puts each part in the orientation above.")
ws3.cell(row=n + 3, column=1).font = NOTE

# ---------------------------------------------------------------- 4. Tools & consumables
tools = [
 ("Hex drivers 1.5 / 2.0 / 2.5 mm (M3 button = 2.0, M3 socket = 2.5)", 1, 15), ("T3 Torx driver (official build)", 1, 6),
 ("Soldering iron with heat-set insert tip set", 1, 35), ("Digital calipers 150 mm (for every VERIFY value)", 1, 20),
 ("Blue thread locker (Loctite 243)", 1, 8), ("PETG filament 1 kg", 1, 22), ("Hook-and-loop tape roll 20 mm", 1, 6),
 ("Multimeter", 1, 25), ("Wire stripper + crimper", 1, 25), ("XT90 / XT60 solder connectors spare pairs", 2, 4),
]
ws4 = wb.create_sheet("Tools & consumables")
sheet(ws4, ["Item", "Qty", "Unit price (USD, approx.)", "Line total"], [list(t) + [None] for t in tools], [60, 6, 14, 12],
      money_cols=(3, 4), total_col=4, qty_col=2, price_col=3)

# ---------------------------------------------------------------- 5. Measure before printing
verify = [
 ("Chassis standoff hole centres (4)", "CHASSIS_STANDOFFS", "Deck slots give +/-10 mm along X; measure, set, re-run"),
 ("Chassis standoff seat height above ground", "CHASSIS_STANDOFF_SEAT_Z", "only changes the sensor heights in the sim file"),
 ("Wheelbase", "WHEELBASE", "Traxxas spec 324 mm"),
 ("UST-10LX bottom thread pattern", "LIDAR['holes']", "check Hokuyo drawing; mast has a locating pocket too"),
 ("UST-10LX scan-plane height above its base", "LIDAR['scan_plane_above_base']", "needed for the simulation URDF"),
 ("Jetson carrier hole pattern + height with fan", "JETSON", "Orin Nano/NX dev kit; bridge clearance follows"),
 ("VESC 6 MkVI body size", "VESC", "tray is strap-held, 1 mm clearance"),
 ("Buck-boost module size", "BUCK", "depends on the module you buy"),
 ("Battery hold-down post spacing", "BATT_POST_SPACING", "slots allow +/-2 mm"),
]
ws5 = wb.create_sheet("Measure before printing")
sheet(ws5, ["What to measure", "Parameter in build_parts.py", "Why / tolerance"], verify, [46, 32, 60])

# Summary
ws0 = wb.create_sheet("Summary", 0)
ws0["A1"] = "RoboRacer 2027 car: bill of materials"; ws0["A1"].font = Font(bold=True, size=14)
ws0["A3"] = "Car parts (USD)"; ws0["B3"] = "='Car BOM'!F" + str(len(car) + 2)
ws0["A4"] = "Fasteners (USD)"; ws0["B4"] = "=Fasteners!I" + str(len(rows) + 2 if False else ws2.max_row - 2)
ws0["A5"] = "Tools & consumables (USD)"; ws0["B5"] = "='Tools & consumables'!D" + str(len(tools) + 2)
ws0["A6"] = "Total (USD)"; ws0["B6"] = "=SUM(B3:B5)"; ws0["A6"].font = BOLD; ws0["B6"].font = BOLD
for r in range(3, 7): ws0.cell(row=r, column=2).number_format = '"$"#,##0'
ws0["A8"] = ("Prices are estimates (Nov 2026), not quotes: confirm each one before ordering. "
             "The 2026 draft rules cap production cost at about $5,000 from 2027: the car without tools stays under that.")
ws0["A9"] = "Fastener quantities are counted by the CAD script itself, so they match the printed parts exactly."
ws0["A8"].font = NOTE; ws0["A9"].font = NOTE
ws0.column_dimensions["A"].width = 32; ws0.column_dimensions["B"].width = 14
wb.save(f"{OUT}/RoboRacer_BOM.xlsx")
print("ok")
