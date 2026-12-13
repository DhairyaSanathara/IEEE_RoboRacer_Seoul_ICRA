import re, sys
from openpyxl import Workbook
from openpyxl.styles import Font, PatternFill, Alignment, Border, Side
from openpyxl.utils import get_column_letter as L
from openpyxl.worksheet.datavalidation import DataValidation
from openpyxl.formatting.rule import CellIsRule, FormulaRule
from openpyxl.comments import Comment
sys.path.insert(0, "/home/user/build")
from data import *

OUT = sys.argv[1]
F = "Arial"
NAVY = "1F3864"; TEAL = "0E7C7B"
hdr_fill = PatternFill("solid", fgColor=NAVY)
sub_fill = PatternFill("solid", fgColor="D9E2F3")
inp_fill = PatternFill("solid", fgColor="FFF2CC")
grey = PatternFill("solid", fgColor="F2F2F2")
thin = Side(style="thin", color="BFBFBF")
box = Border(left=thin, right=thin, top=thin, bottom=thin)
INR = '"₹"#,##0;-"₹"#,##0;"-"'

def font(**k):
    k.setdefault("name", F); k.setdefault("size", 10); return Font(**k)

wb = Workbook()

def title(ws, t, sub):
    ws["A1"] = t; ws["A1"].font = font(size=15, bold=True, color=NAVY)
    ws["A2"] = sub; ws["A2"].font = font(size=9, italic=True, color="595959")

def header(ws, row, cols, widths=None):
    for i, c in enumerate(cols, 1):
        cell = ws.cell(row=row, column=i, value=c)
        cell.font = font(bold=True, color="FFFFFF"); cell.fill = hdr_fill
        cell.alignment = Alignment(wrap_text=True, vertical="center", horizontal="center"); cell.border = box
    ws.row_dimensions[row].height = 45
    if widths:
        for i, w in enumerate(widths, 1): ws.column_dimensions[L(i)].width = w

def body(ws, r1, r2, c2):
    for r in range(r1, r2 + 1):
        for c in range(1, c2 + 1):
            cell = ws.cell(row=r, column=c)
            cell.border = box
            if cell.font is None or cell.font.name != F or not cell.font.b:
                cell.font = font(color=cell.font.color.rgb if cell.font and cell.font.color and isinstance(cell.font.color.rgb, str) else None, bold=cell.font.b if cell.font else False, underline=cell.font.u if cell.font else None)
            cell.alignment = Alignment(vertical="top", wrap_text=True)

def passfail_cf(ws, rng):
    ws.conditional_formatting.add(rng, CellIsRule(operator="equal", formula=['"PASS"'], fill=PatternFill("solid", fgColor="C6EFCE"), font=Font(color="006100", name=F)))
    ws.conditional_formatting.add(rng, CellIsRule(operator="equal", formula=['"FAIL"'], fill=PatternFill("solid", fgColor="FFC7CE"), font=Font(color="9C0006", name=F)))
    for v in ['"CHECK"', '"SWAP MOTOR"']:
        ws.conditional_formatting.add(rng, CellIsRule(operator="equal", formula=[v], fill=PatternFill("solid", fgColor="FFEB9C"), font=Font(color="9C5700", name=F)))

def yesno_cf(ws, rng):
    ws.conditional_formatting.add(rng, CellIsRule(operator="equal", formula=['"Yes"'], fill=PatternFill("solid", fgColor="C6EFCE")))
    ws.conditional_formatting.add(rng, CellIsRule(operator="equal", formula=['"No"'], fill=PatternFill("solid", fgColor="FFC7CE")))
    ws.conditional_formatting.add(rng, CellIsRule(operator="equal", formula=['"Pending"'], fill=PatternFill("solid", fgColor="FFEB9C")))

def link(cell, url):
    if url:
        cell.value = url; cell.hyperlink = url; cell.font = font(color="0563C1", underline="single")

# ============ README ============
ws = wb.active; ws.title = "README"
title(ws, "RoboRacer ICRA 2027 - Chassis and parts purchase comparison", "IEEE RoboRacer team (India). Built 13 Dec 2026 from Report 3 Rev 1.1, the 13 Dec seller research and new searches. Read-only research: nothing was bought.")
rows = [
 ("What this file is for", "Compare every chassis and part option against the ICRA 2027 rules, price them landed in India, score and rank them, tick them off as verified, and agree the final purchase list."),
 ("Sheets", "Summary & Decision (top picks, PO list, totals) | Full chassis (complete cars and our own build) | Parts (by category, one row per vendor offer) | Aluminium chassis (Config B) (our 6061 plate version of the Slash) | Rules (competition limits) | Verification checklist | Cost cap | Links (every Report 3 link + new ones) | Folder index | Assumptions"),
 ("How to edit", "Yellow cells are inputs: prices, shipping, duty, scores 0-5, Verified, Notes. Everything grey/white with black text is a formula. Change exchange rates, duty, bumper length and weights only on the Assumptions sheet."),
 ("Rule check", "PASS / FAIL / CHECK (missing data or needs a test) / SWAP MOTOR (car is legal once the motor is swapped or current-limited). The Full chassis 'Overall' column is FAIL if size, height, mass or battery fail; FAIL rows score 0 and get no rank."),
 ("Scores and ranking", "Full chassis uses Report 3's 7 weighted criteria (rule margin 20, 3D/off-road 20, CoG/packaging 15, spares 15, time to first drive 15, cost 10, learning 5) = score out of 100. Parts use 5 criteria (fit 30, quality/genuine 20, cost 20, availability 20, support 10). Rank in category: 1 = best. Re-score after calls with vendors."),
 ("Verified column", "Set to Yes only after a person has checked the row (call/WhatsApp vendor, measured, datasheet read). Put your name and the date. 'Pending' while waiting for a reply."),
 ("Landed cost", "Landed INR = (price x exchange rate + shipping INR) x (1 + duty). India listings: duty 0. Imported parts: 50% (low case) to 110% (if customs calls them toys). Imported RTR cars: 110% plus transmitter/BIS risk."),
 ("Team decisions this file follows", "One Slash 4x4 VXL first, run stock (Config A); then the same running gear on our own 6061 plate chassis (Config B); A/B compare at V4 (10 Mar 2027). If we buy a plastic-chassis car we make our own chassis to the same specification in aluminium (see 'Aluminium chassis (Config B)')."),
 ("Key corrections", "6788 = FRONT Pro-Built diff, 6789 = REAR (Report 3 had them swapped). The VX3 68454-4 is already Low-CG (no 7421 kit) but uses 6822X/7421X-family parts: check numbers before ordering spares. Slash VX3 motor is V3200 (3200 KV): just above the ~3184 KV minimum."),
 ("Sources", "Report 3 Rev 1.1 (13 Dec 2026), its research notes (67 links), 'Genuine chassis sellers' and 'Metal chassis options' docs (13 Dec), General Rules v3.2026-draft, Google search results 13 Dec 2026. Prices change weekly: re-check before ordering."),
 ("Folder on the laptop", "C:\\Users\\Dhairya_Sd\\Downloads\\RoboRacer_Chassis_Purchase\\ (see Folder index sheet)."),
]
for i, (a, b) in enumerate(rows, 4):
    ws.cell(row=i, column=1, value=a).font = font(bold=True, color=NAVY)
    c = ws.cell(row=i, column=2, value=b); c.font = font(); c.alignment = Alignment(wrap_text=True, vertical="top")
    ws.cell(row=i, column=1).alignment = Alignment(vertical="top", wrap_text=True)
ws.column_dimensions["A"].width = 26; ws.column_dimensions["B"].width = 140
ws["A17"] = "Legend"; ws["A17"].font = font(bold=True, color=NAVY)
ws["A18"] = "Input cell"; ws["A18"].fill = inp_fill; ws["A18"].font = font()
ws["A19"] = "PASS"; ws["A19"].fill = PatternFill("solid", fgColor="C6EFCE"); ws["A19"].font = font(color="006100")
ws["A20"] = "CHECK / SWAP MOTOR"; ws["A20"].fill = PatternFill("solid", fgColor="FFEB9C"); ws["A20"].font = font(color="9C5700")
ws["A21"] = "FAIL"; ws["A21"].fill = PatternFill("solid", fgColor="FFC7CE"); ws["A21"].font = font(color="9C0006")

# ============ ASSUMPTIONS ============
wa = wb.create_sheet("Assumptions")
title(wa, "Assumptions and rule limits", "Change values here only. Blue = input. Every formula in the workbook reads these cells.")
header(wa, 3, ["Item", "Value", "Note / source"], [42, 14, 90])
A = [
 ("USD", 95, "INR per US$ (Wise mid-market, late Oct 2026; seller doc). Card forex adds 2-3.5%."),
 ("GBP", 120, "INR per GBP (estimate, VERIFY on payment day)"),
 ("EUR", 103, "INR per EUR (estimate)"),
 ("CAD", 68, "INR per CAD (estimate)"),
 ("AUD", 62, "INR per AUD (estimate)"),
 ("CHF", 107, "INR per CHF (estimate)"),
 ("INR", 1, "Indian listings"),
]
for i, (a, b, c) in enumerate(A, 4):
    wa.cell(row=i, column=1, value=a); wa.cell(row=i, column=2, value=b); wa.cell(row=i, column=3, value=c)
# rows 4-10 currency table
more = [
 (12, "Duty on imported parts (low case)", 0.5, "Parts of electronic toys 9503 00 91: 20% BCD + 7.5% AIDC + 18% IGST ~ 50% (KNN India, Budget 2025)."),
 (13, "Duty on imported RTR car / toy (high case)", 1.1, "9503 at 70% BCD + 10% SWS + 18% IGST ~ 110% (iWishBag duty table). Officer decides."),
 (14, "Duty on India listings", 0, "GST already in price"),
 (16, "Bumper adds to stock length (mm)", 30, "Soft front foam >= 5 cm, part of it overlaps the stock bumper. VERIFY when fitted."),
 (17, "Autonomy kit mass added to stock car (kg)", 1.7, "Jetson, D435i, deck, STM32, VESC, signature box, foam, wiring (Report 3 rev D ~3.9 kg total on a ~2.3 kg Slash)."),
 (19, "Rule: min length (mm)", 511.2, "568 mm -10% (General Rules v3.2026-draft)"),
 (20, "Rule: max length (mm)", 624.8, "568 mm +10%"),
 (21, "Rule: min width (mm)", 266.4, "296 mm -10%"),
 (22, "Rule: max width (mm)", 325.6, "296 mm +10%"),
 (23, "Rule: max height (mm)", 400, "at all times, incl. spring compression"),
 (24, "Rule: max mass (kg)", 5, "fully equipped"),
 (25, "Rule: torque limit (N.m)", 0.2607, "0.237 N.m (100 A @ 3500 KV) +10%"),
 (26, "Torque constant convention Kt x KV", 8.3, "Rules' implied 8.3/KV (ideal SI is 9.549/KV: ask organisers)"),
 (27, "Assumed peak motor current (A)", 100, "Rules' own convention"),
 (28, "Minimum motor KV at that current", "=B26*B27/B25", "Below this KV the motor needs a provable current limit"),
 (29, "Rule: max drive battery cells", 4, "LiPo up to 4S for the drive motor; other batteries unlimited"),
 (30, "Cost cap (US$, from 2027, estimate)", 5000, "at undiscounted retail, incl. custom parts"),
 (32, "Full-chassis weights (sum 100):", None, ""),
 (33, "  Rule compliance with margin", 20, "Report 3 sec. 6.1"),
 (34, "  3D / off-road capability", 20, ""),
 (35, "  CoG and packaging", 15, ""),
 (36, "  Spares and serviceability", 15, ""),
 (37, "  Time to first drive", 15, ""),
 (38, "  Cost", 10, ""),
 (39, "  Differentiation and learning", 5, ""),
 (41, "Parts weights (sum 100):", None, ""),
 (42, "  Fit / compatibility with our car", 30, ""),
 (43, "  Quality / genuine", 20, ""),
 (44, "  Cost (landed)", 20, ""),
 (45, "  Availability / lead time", 20, ""),
 (46, "  Support / spares", 10, ""),
]
for r, a, b, c in more:
    wa.cell(row=r, column=1, value=a); wa.cell(row=r, column=2, value=b); wa.cell(row=r, column=3, value=c)
wa["A11"] = "Currency table above (A4:B10) feeds every price conversion."
for r in list(range(4, 11)) + [m[0] for m in more]:
    for c in (1, 2, 3):
        cell = wa.cell(row=r, column=c); cell.font = font(); cell.border = box
    b = wa.cell(row=r, column=2)
    if isinstance(b.value, (int, float)):
        b.font = font(color="0000FF"); b.fill = inp_fill
for r in (12, 13, 14): wa.cell(row=r, column=2).number_format = "0%"
wa["B28"].number_format = "0"; wa["B28"].font = font()
wa["B39"].offset  # noop
wa["A47"] = "Check: weights"; wa["B47"] = "=SUM(B33:B39)&\" / \"&SUM(B42:B46)"; wa["A47"].font = font(italic=True); wa["B47"].font = font()
CUR = "Assumptions!$A$4:$B$10"
LMIN, LMAX, WMIN, WMAX, HMAX, MMAX = "Assumptions!$B$19", "Assumptions!$B$20", "Assumptions!$B$21", "Assumptions!$B$22", "Assumptions!$B$23", "Assumptions!$B$24"
MINKV, MAXCELL, BUMP, KIT = "Assumptions!$B$28", "Assumptions!$B$29", "Assumptions!$B$16", "Assumptions!$B$17"

# ============ FULL CHASSIS ============
wc = wb.create_sheet("Full chassis")
title(wc, "Full chassis options (complete cars, kits and our own build) - one row per model + vendor offer",
      "Sizes are stock maker figures. Equipped length adds the bumper allowance. Scores 0-5 (yellow) x weights (row 3) = score /100. FAIL rows score 0. Rank 1 = best.")
cols = ["ID","Option / model","Part no.","Type","Chassis material","Metal chassis?","Length mm","Width mm","Height mm","Wheelbase mm","Stock mass kg","Drive","Stock motor","Motor KV","Max cells","Figures already as raced? (Yes/No)",
        "Equipped length est. mm","Est. race mass kg","Length check","Width check","Height check","Mass check","Motor torque check","Battery check","OVERALL RULE RESULT",
        "Vendor","Vendor type","Genuine?","Link","Listed price","Currency","Price INR","Shipping INR","Duty %","LANDED COST INR","Stock (13 Dec)","Spares in India","Config B (same running gear, our Al plate)",
        "Rule margin (0-5)","3D/off-road (0-5)","CoG/packaging (0-5)","Spares (0-5)","Time to drive (0-5)","Cost (0-5)","Learning (0-5)","SCORE /100","RANK",
        "Verified? (Yes/No/Pending)","Verified by","Date verified","Notes","Source"]
widths = [6,30,16,12,24,8,8,8,8,9,8,6,22,8,7,9,10,9,9,9,9,9,11,9,12,26,18,10,40,10,8,11,10,7,13,16,18,24,7,7,7,7,7,7,7,9,7,11,12,11,50,18]
header(wc, 4, cols, widths)
wcols = {k: i+1 for i, k in enumerate(cols)}
sc0 = wcols["Rule margin (0-5)"]
for j in range(7):
    c = wc.cell(row=3, column=sc0 + j, value=f"=Assumptions!$B${33+j}"); c.font = font(bold=True); c.alignment = Alignment(horizontal="center")
wc.cell(row=3, column=sc0 - 1, value="Weights ->").font = font(bold=True, italic=True)
r0 = 5
for i, d in enumerate(CHASSIS):
    r = r0 + i
    (cid, opt, pn, typ, mat, metal, Lg, W, H, wbase, mass, drive, motor, kv, cells, vendor, vtype, gen, url, price, cur, ship, duty, stock, spares, cfgb, scores, notes, src) = d
    vals = [cid, opt, pn, typ, mat, metal, Lg, W, H, wbase, mass, drive, motor, kv, cells]
    for j, v in enumerate(vals, 1): wc.cell(row=r, column=j, value=v)
    flg = "Yes" if cid == "C12" else "No"
    wc.cell(row=r, column=wcols["Figures already as raced? (Yes/No)"], value=flg)
    FL = f"{L(wcols['Figures already as raced? (Yes/No)'])}{r}"
    g, h, ii, k, n, o = (f"{L(wcols[x])}{r}" for x in ["Length mm","Width mm","Height mm","Stock mass kg","Motor KV","Max cells"])
    P_, Q_ = f"{L(wcols['Equipped length est. mm'])}{r}", f"{L(wcols['Est. race mass kg'])}{r}"
    wc[P_] = f'=IF({g}="","",IF({FL}="Yes",{g},{g}+{BUMP}))'
    wc[Q_] = f'=IF({k}="","",IF({FL}="Yes",{k},{k}+{KIT}))'
    wc[f"{L(wcols['Length check'])}{r}"] = f'=IF({P_}="","CHECK",IF(AND({P_}>={LMIN},{P_}<={LMAX}),"PASS","FAIL"))'
    wc[f"{L(wcols['Width check'])}{r}"] = f'=IF({h}="","CHECK",IF(AND({h}>={WMIN},{h}<={WMAX}),"PASS","FAIL"))'
    wc[f"{L(wcols['Height check'])}{r}"] = f'=IF({ii}="","CHECK",IF({ii}<={HMAX},"PASS","FAIL"))'
    wc[f"{L(wcols['Mass check'])}{r}"] = f'=IF({Q_}="","CHECK",IF({Q_}<={MMAX},"PASS","FAIL"))'
    wc[f"{L(wcols['Motor torque check'])}{r}"] = f'=IF({n}="","CHECK",IF({n}>={MINKV},"PASS","SWAP MOTOR"))'
    wc[f"{L(wcols['Battery check'])}{r}"] = f'=IF({o}="","CHECK",IF({o}<={MAXCELL},"PASS","FAIL"))'
    chk = f"{L(wcols['Length check'])}{r}:{L(wcols['Battery check'])}{r}"
    ov = f"{L(wcols['OVERALL RULE RESULT'])}{r}"
    wc[ov] = f'=IF(COUNTIF({chk},"FAIL")>0,"FAIL",IF(COUNTIF({chk},"CHECK")+COUNTIF({chk},"SWAP MOTOR")>0,"CHECK","PASS"))'
    for key, v in [("Vendor", vendor), ("Vendor type", vtype), ("Genuine?", gen), ("Listed price", price), ("Currency", cur), ("Shipping INR", ship), ("Duty %", duty), ("Stock (13 Dec)", stock), ("Spares in India", spares), ("Config B (same running gear, our Al plate)", cfgb), ("Notes", notes), ("Source", src)]:
        wc.cell(row=r, column=wcols[key], value=v)
    link(wc.cell(row=r, column=wcols["Link"]), url)
    lp, cu, pi, sh, du = (f"{L(wcols[x])}{r}" for x in ["Listed price","Currency","Price INR","Shipping INR","Duty %"])
    wc[pi] = f'=IF({lp}="","",{lp}*VLOOKUP({cu},{CUR},2,FALSE))'
    wc[f"{L(wcols['LANDED COST INR'])}{r}"] = f'=IF({pi}="","",({pi}+{sh})*(1+{du}))'
    for j, s in enumerate(scores): wc.cell(row=r, column=sc0 + j, value=s)
    srng = f"{L(sc0)}{r}:{L(sc0+6)}{r}"; wrng = f"${L(sc0)}$3:${L(sc0+6)}$3"
    scc = f"{L(wcols['SCORE /100'])}{r}"
    wc[scc] = f'=IF({ov}="FAIL",0,SUMPRODUCT({srng},{wrng})/5)'
    wc.cell(row=r, column=wcols["Verified? (Yes/No/Pending)"], value="No")
rN = r0 + len(CHASSIS) - 1
SCOL = L(wcols["SCORE /100"]); RCOL = L(wcols["RANK"])
for r in range(r0, rN + 1):
    wc[f"{RCOL}{r}"] = f'=IF({SCOL}{r}=0,"-",RANK({SCOL}{r},${SCOL}${r0}:${SCOL}${rN})+COUNTIF(${SCOL}${r0}:{SCOL}{r},{SCOL}{r})-1)'
body(wc, r0, rN, len(cols))
for r in range(r0, rN + 1):
    for key in ["Figures already as raced? (Yes/No)","Listed price","Currency","Shipping INR","Duty %","Verified? (Yes/No/Pending)","Verified by","Date verified","Notes"] + cols[sc0-1:sc0+6]:
        c = wc.cell(row=r, column=wcols[key]); c.fill = inp_fill
        if key not in ("Notes",): c.font = font(color="0000FF")
    for key in ["Price INR","Shipping INR","LANDED COST INR","Listed price"]:
        wc.cell(row=r, column=wcols[key]).number_format = '#,##0.00' if key == "Listed price" else INR
    wc.cell(row=r, column=wcols["Duty %"]).number_format = "0%"
    wc.cell(row=r, column=wcols["SCORE /100"]).number_format = "0.0"
    wc.cell(row=r, column=wcols["SCORE /100"]).font = font(bold=True)
    wc.cell(row=r, column=wcols["LANDED COST INR"]).font = font(bold=True)
    wc.cell(row=r, column=wcols["Link"]).font = font(color="0563C1", underline="single") if wc.cell(row=r, column=wcols["Link"]).value else font()
passfail_cf(wc, f"{L(wcols['Length check'])}{r0}:{L(wcols['OVERALL RULE RESULT'])}{rN}")
yesno_cf(wc, f"{L(wcols['Verified? (Yes/No/Pending)'])}{r0}:{L(wcols['Verified? (Yes/No/Pending)'])}{rN}")
dv = DataValidation(type="list", formula1='"Yes,No,Pending"', allow_blank=True); wc.add_data_validation(dv)
dv.add(f"{L(wcols['Verified? (Yes/No/Pending)'])}{r0}:{L(wcols['Verified? (Yes/No/Pending)'])}{rN+20}")
dvs = DataValidation(type="whole", operator="between", formula1="0", formula2="5", allow_blank=True); wc.add_data_validation(dvs)
dvs.add(f"{L(sc0)}{r0}:{L(sc0+6)}{rN+20}")
wc.freeze_panes = "C5"; wc.auto_filter.ref = f"A4:{L(len(cols))}{rN}"
wc.cell(row=rN + 2, column=1, value="Add new options as new rows inside the table and copy the formula columns down. Sizes from maker pages (Traxxas, AMain, Tekno, Associated, Arrma, Losi). Report 3 option letters: A=C01, B=C09, C=C10, D=C12, E=C13, F=C21.").font = font(italic=True, size=9)

# ============ PARTS ============
wp = wb.create_sheet("Parts")
title(wp, "Parts by category - one row per item + vendor offer (online shop, Indian dealer, import or own build)",
      "Rank is within the category (1 = best). Line total = landed unit x qty. Rule check is the part's own check against the rules (N/A if the rules do not cover it).")
pcols = ["ID","Category","Item","Part no.","Fits / use on our car","Qty per car","Genuine / brand","Vendor","Vendor type","Link","Listed price","Currency","Unit price INR","Shipping INR","Duty %","LANDED UNIT INR","LINE TOTAL INR","Stock (13 Dec)",
         "Rule relevance","RULE CHECK","Priority (Must/Should/Could/Reject)","PO ref","Datasheet / manual in folder",
         "Fit (0-5)","Quality/genuine (0-5)","Cost (0-5)","Availability (0-5)","Support (0-5)","SCORE /100","RANK IN CATEGORY","key",
         "Verified? (Yes/No/Pending)","Verified by","Date verified","Notes","Source"]
pw = [6,26,34,14,28,6,18,26,16,40,10,8,11,10,7,12,12,14,30,10,12,8,18,6,7,6,7,6,9,9,4,11,12,11,46,16]
header(wp, 4, pcols, pw)
pc = {k: i+1 for i, k in enumerate(pcols)}
s0 = pc["Fit (0-5)"]
for j in range(5):
    c = wp.cell(row=3, column=s0 + j, value=f"=Assumptions!$B${42+j}"); c.font = font(bold=True); c.alignment = Alignment(horizontal="center")
wp.cell(row=3, column=s0 - 1, value="Weights ->").font = font(bold=True, italic=True)
pr0 = 5
for i, d in enumerate(P):
    r = pr0 + i
    (pid, cat, item, pn, fits, qty, gen, vendor, vtype, url, price, cur, ship, duty, stock, rel, rchk, prio, po, ds, scores, notes, src) = d
    for key, v in [("ID", pid), ("Category", cat), ("Item", item), ("Part no.", pn), ("Fits / use on our car", fits), ("Qty per car", qty), ("Genuine / brand", gen), ("Vendor", vendor), ("Vendor type", vtype),
                   ("Listed price", price), ("Currency", cur), ("Shipping INR", ship), ("Duty %", duty), ("Stock (13 Dec)", stock), ("Rule relevance", rel), ("RULE CHECK", rchk), ("Priority (Must/Should/Could/Reject)", prio),
                   ("PO ref", po), ("Datasheet / manual in folder", ds), ("Notes", notes), ("Source", src), ("Verified? (Yes/No/Pending)", "No")]:
        wp.cell(row=r, column=pc[key], value=v)
    link(wp.cell(row=r, column=pc["Link"]), url)
    lp, cu, up, sh, du, lu, qt = (f"{L(pc[x])}{r}" for x in ["Listed price","Currency","Unit price INR","Shipping INR","Duty %","LANDED UNIT INR","Qty per car"])
    wp[up] = f'=IF({lp}="","",{lp}*VLOOKUP({cu},{CUR},2,FALSE))'
    wp[lu] = f'=IF({up}="","",({up}+{sh})*(1+{du}))'
    wp[f"{L(pc['LINE TOTAL INR'])}{r}"] = f'=IF({lu}="","",{lu}*{qt})'
    for j, s in enumerate(scores): wp.cell(row=r, column=s0 + j, value=s)
    rc, pri = f"{L(pc['RULE CHECK'])}{r}", f"{L(pc['Priority (Must/Should/Could/Reject)'])}{r}"
    wp[f"{L(pc['SCORE /100'])}{r}"] = f'=IF(OR({rc}="FAIL",{pri}="Reject"),0,SUMPRODUCT({L(s0)}{r}:{L(s0+4)}{r},${L(s0)}$3:${L(s0+4)}$3)/5)'
prN = pr0 + len(P) - 1
SC, CA, RK = L(pc["SCORE /100"]), L(pc["Category"]), L(pc["RANK IN CATEGORY"])
for r in range(pr0, prN + 1):
    wp[f"{RK}{r}"] = (f'=IF({SC}{r}=0,"-",COUNTIFS(${CA}${pr0}:${CA}${prN},{CA}{r},${SC}${pr0}:${SC}${prN},">"&{SC}{r})'
                      f'+COUNTIFS(${CA}${pr0}:{CA}{r},{CA}{r},${SC}${pr0}:{SC}{r},{SC}{r}))')
    wp[f"{L(pc['key'])}{r}"] = f'={CA}{r}&"|"&{RK}{r}'
body(wp, pr0, prN, len(pcols))
for r in range(pr0, prN + 1):
    for key in ["Qty per car","Listed price","Currency","Shipping INR","Duty %","Priority (Must/Should/Could/Reject)","Verified? (Yes/No/Pending)","Verified by","Date verified","Notes"] + pcols[s0-1:s0+4]:
        c = wp.cell(row=r, column=pc[key]); c.fill = inp_fill
        if key != "Notes": c.font = font(color="0000FF")
    for key in ["Unit price INR","Shipping INR","LANDED UNIT INR","LINE TOTAL INR"]:
        wp.cell(row=r, column=pc[key]).number_format = INR
    wp.cell(row=r, column=pc["Listed price"]).number_format = "#,##0.00"
    wp.cell(row=r, column=pc["Duty %"]).number_format = "0%"
    wp.cell(row=r, column=pc["SCORE /100"]).number_format = "0.0"
    for key in ["SCORE /100","LANDED UNIT INR","LINE TOTAL INR"]: wp.cell(row=r, column=pc[key]).font = font(bold=True)
    wp.cell(row=r, column=pc["key"]).font = font(color="A6A6A6", size=8)
    if wp.cell(row=r, column=pc["Link"]).value: wp.cell(row=r, column=pc["Link"]).font = font(color="0563C1", underline="single")
passfail_cf(wp, f"{L(pc['RULE CHECK'])}{pr0}:{L(pc['RULE CHECK'])}{prN}")
yesno_cf(wp, f"{L(pc['Verified? (Yes/No/Pending)'])}{pr0}:{L(pc['Verified? (Yes/No/Pending)'])}{prN}")
wp.conditional_formatting.add(f"{RK}{pr0}:{RK}{prN}", CellIsRule(operator="equal", formula=["1"], fill=PatternFill("solid", fgColor="BDD7EE"), font=Font(bold=True, name=F)))
dv2 = DataValidation(type="list", formula1='"Yes,No,Pending"', allow_blank=True); wp.add_data_validation(dv2)
dv2.add(f"{L(pc['Verified? (Yes/No/Pending)'])}{pr0}:{L(pc['Verified? (Yes/No/Pending)'])}{prN+30}")
dv3 = DataValidation(type="list", formula1='"Must,Should,Could,Reject"', allow_blank=True); wp.add_data_validation(dv3)
dv3.add(f"{L(pc['Priority (Must/Should/Could/Reject)'])}{pr0}:{L(pc['Priority (Must/Should/Could/Reject)'])}{prN+30}")
dv4 = DataValidation(type="whole", operator="between", formula1="0", formula2="5", allow_blank=True); wp.add_data_validation(dv4)
dv4.add(f"{L(s0)}{pr0}:{L(s0+4)}{prN+30}")
wp.freeze_panes = "D5"; wp.auto_filter.ref = f"A4:{L(len(pcols))}{prN}"
wp.column_dimensions[L(pc["key"])].hidden = True
wp.cell(row=prN + 2, column=1, value="Shipping for US eBay = what eBay showed for delivery to India on 13 Dec. Bundle several parts from ONE seller to cut shipping (each eBay listing adds US$14-30). Ask Cinerigs (+91 93722 16165) for one quote on all Traxxas spares first.").font = font(italic=True, size=9)

# ============ ALUMINIUM CHASSIS (CONFIG B) ============
wb_ = wb.create_sheet("Aluminium chassis (Config B)")
title(wb_, "Our own chassis with the same specification as the Slash, in aluminium (Config B)",
      "If we buy a plastic-chassis Slash, we keep its running gear and replace the moulded tub with our 6061-T6 plate chassis (Report 3 sec. 7). Do not cut until the stock car is measured (gate V2, 5 Feb 2027).")
wb_["A4"] = "A. Geometry to keep identical to the stock Slash 4x4"; wb_["A4"].font = font(bold=True, color=NAVY, size=11)
header(wb_, 5, ["Parameter", "Stock value", "Source", "Rule for our aluminium chassis", "Measured on our car", "Verified? (Yes/No/Pending)"], [30, 30, 20, 60, 18, 14])
for i, g in enumerate(GEOM):
    r = 6 + i
    for j, v in enumerate(g, 1): wb_.cell(row=r, column=j, value=v)
    wb_.cell(row=r, column=6, value="No")
gN = 6 + len(GEOM) - 1
body(wb_, 6, gN, 6)
for r in range(6, gN + 1):
    for c in (5, 6): wb_.cell(row=r, column=c).fill = inp_fill
br = gN + 3
wb_.cell(row=br - 1, column=1, value="B. Plates and parts we make (from rev D parts list, material per Report 3 recommendation)").font = font(bold=True, color=NAVY, size=11)
bcols = ["Part", "Name", "Replaces stock part", "Rev D material", "Report 3 recommended material", "Thickness mm", "Process", "Vendor route (see Parts IDs)", "Est. cost INR", "Notes", "Quote received INR", "Verified? (Yes/No/Pending)"]
header(wb_, br, bcols)
for j, w in enumerate([8, 30, 26, 30, 30, 9, 22, 30, 11, 50, 12, 12], 1): wb_.column_dimensions[L(j)].width = max(wb_.column_dimensions[L(j)].width or 0, w)
for i, d in enumerate(CONFIGB):
    r = br + 1 + i
    for j, v in enumerate(d, 1): wb_.cell(row=r, column=j, value=v)
    wb_.cell(row=r, column=12, value="No")
bN = br + len(CONFIGB)
body(wb_, br + 1, bN, 12)
for r in range(br + 1, bN + 1):
    wb_.cell(row=r, column=9).number_format = INR; wb_.cell(row=r, column=11).number_format = INR
    for c in (9, 11, 12): wb_.cell(row=r, column=c).fill = inp_fill; wb_.cell(row=r, column=c).font = font(color="0000FF")
wb_.cell(row=bN + 1, column=8, value="Total (estimate)").font = font(bold=True)
wb_.cell(row=bN + 1, column=9, value=f"=SUM(I{br+1}:I{bN})").number_format = INR
wb_.cell(row=bN + 1, column=9).font = font(bold=True)
wb_.cell(row=bN + 1, column=11, value=f"=SUM(K{br+1}:K{bN})").number_format = INR
yesno_cf(wb_, f"F6:F{gN}"); yesno_cf(wb_, f"L{br+1}:L{bN}")
dv5 = DataValidation(type="list", formula1='"Yes,No,Pending"', allow_blank=True); wb_.add_data_validation(dv5)
dv5.add(f"F6:F{gN}"); dv5.add(f"L{br+1}:L{bN}")
nr = bN + 3
notes_b = [
 "C. Why aluminium 6061-T6 for the bottom plate (Report 3 table 7.2): bends rather than cracks, motor heat sink, easy to modify, waterjet or CNC in India. 3 mm 6061 = relative bending stiffness 1.00, ~345 g. CF 3 mm is lighter (~200 g) but brittle at impacts; acrylic is mock-up only.",
 "Design rules: holes >= 1.5 t from edges (Al), inside corners R >= 2 mm; 12.9 steel screws into Al threads; isolate CF from Al (anodise / nylon washers); crash order bumper -> arms -> hubs -> never plates.",
 "Bought Traxxas parts kept on Config B: 6788 front + 6789 rear diffs, 6880/6881 housings, 9051/9052 driveshafts, 9057 yokes, 9069 hubs, 3655 arms, 9032X caster blocks, 9037X steering blocks, 9050 carriers, 3760/3762A shocks, 6845X, 6878, 6893, 3956, 6855 (Report 3 sec. 7.1). Full list: rev D parts list in the folder (cad/rev_D).",
 "Steps: buy Slash (PO-01) -> measure tub, bulkheads, centre shaft line (calipers + photos) -> rev E CAD -> FEA + acrylic fit trial (already cut) -> 6061 waterjet quotes (2-3 vendors) -> cut -> assemble -> weigh, CoG -> A/B test at V4.",
]
for i, t in enumerate(notes_b):
    c = wb_.cell(row=nr + i, column=1, value=t); c.font = font(size=9); wb_.merge_cells(start_row=nr + i, start_column=1, end_row=nr + i, end_column=10)
    c.alignment = Alignment(wrap_text=True, vertical="top"); wb_.row_dimensions[nr + i].height = 30

# ============ RULES ============
wr = wb.create_sheet("Rules")
title(wr, "ICRA 2027 RoboRacer rules that decide what we can buy (General Rules v3.2026-draft, posted 8 Dec 2026)",
      "Source: https://icra2027-race.roboracer.ai/rules.html (draft, subject to change). Competition rules page still says 'To be announced'.")
header(wr, 4, ["Rule", "Limit", "Value used in this file", "How each sheet checks it", "Our plan", "Open question"], [24, 40, 22, 40, 44, 40])
RU = [
 ("Width", "296 mm +/-10%, fully equipped", "=Assumptions!B21&\" - \"&Assumptions!B22&\" mm\"", "Full chassis: Width check", "Slash 296 mm: centre of band", ""),
 ("Length", "568 mm +/-10%, fully equipped", "=Assumptions!B19&\" - \"&Assumptions!B20&\" mm\"", "Full chassis: stock length + bumper allowance", "Slash 568 + foam ~598 mm", "Measure with bumper fitted"),
 ("Height", "<= 400 mm at all times (incl. compression)", "=Assumptions!B23&\" mm\"", "Height check (stock); add mast", "Rev D 310 mm with mast", ""),
 ("Mass", "<= 5 kg fully equipped", "=Assumptions!B24&\" kg\"", "Stock mass + autonomy kit allowance", "~3.9-4.3 kg", ""),
 ("Motor", "One electric motor; torque <= 0.237 N.m (100 A @ 3500 KV) +10%", "=\"min KV \"&ROUND(Assumptions!B28,0)&\" at \"&Assumptions!B27&\" A\"", "Motor torque check: KV >= minimum, else SWAP MOTOR / current-limit", "Velineon 3500 + VESC current limit", "Which Kt convention (8.3 vs 9.549) scrutineering uses: e-mail organisers"),
 ("Drive battery", "LiPo up to 4S; other batteries unlimited", "=Assumptions!B29&\"S max\"", "Battery check; Parts RULE CHECK", "3S hardcase drive + 2S compute pack", ""),
 ("ESC", "No limit; VESC recommended", "-", "Parts: VESC rows", "VESC 6 MkVI", ""),
 ("Remote kill switch", "Mandatory", "-", "Parts: Radio and kill switch", "FlySky channel -> STM32 -> VESC, 100 ms deadman", ""),
 ("Front bumper", "Soft, >= 5 cm thick, must never fall off", "-", "Parts: Bumper rows (7436 alone FAILS at 23 mm)", "EVA 50-55 mm on CP15 plate", ""),
 ("Signature box", "Fill a 12 x 12 cm square at every plane 10-30 cm above ground", "-", "Config B CP11", "CP11 box at rear", ""),
 ("Tyres", "No limits; no sanding or traction compound", "-", "-", "Stock SCT tyres + spares", ""),
 ("Drivetrain / chassis", "No limits; Traxxas TRA74054, TRA6804R, TRA68086 recommended", "-", "Full chassis list", "Slash 4x4 family", ""),
 ("Sensors", "LiDAR optional (<=40 Hz, >=0.125 deg); cameras unlimited; no GPS / external localisation", "-", "-", "Camera-first (D435i)", "Vision-only eligibility: confirm"),
 ("Compute", "All race computation onboard; Jetson/NUC recommended", "-", "Compute rows (cost cap)", "Orin Nano Super (owned)", ""),
 ("Cost cap", "~US$5,000 from 2027 at undiscounted retail, incl. custom parts (estimate)", "=\"US$\"&Assumptions!B30", "Cost cap sheet", "~US$2,200-2,600 per car (Report 3)", ""),
 ("Registration", "Autonomous driving video + priced hardware list", "-", "Verified column = proof for the priced list", "Target 15 Mar 2027 (V5)", "Registration ~4 Feb - ~18 Apr 2027"),
]
for i, rrow in enumerate(RU):
    for j, v in enumerate(rrow, 1): wr.cell(row=5 + i, column=j, value=v)
body(wr, 5, 4 + len(RU), 6)

# ============ CHECKLIST ============
wk = wb.create_sheet("Verification checklist")
title(wk, "Verification checklist for the finalists - tick Yes / No / Pending / N/A before ordering", "One row per finalist. 'Ready to order' turns Yes when every check is Yes or N/A.")
kcols = ["Finalist"] + CHECKS + ["Checks done", "READY TO ORDER?", "Who", "Notes"]
header(wk, 4, kcols, [34] + [13] * len(CHECKS) + [10, 12, 12, 40])
for i, f_ in enumerate(FINALISTS):
    r = 5 + i
    wk.cell(row=r, column=1, value=f_)
    for j in range(len(CHECKS)): wk.cell(row=r, column=2 + j, value="No").fill = inp_fill
    rng = f"B{r}:{L(1+len(CHECKS))}{r}"
    wk.cell(row=r, column=2 + len(CHECKS), value=f'=COUNTIF({rng},"Yes")+COUNTIF({rng},"N/A")&" / {len(CHECKS)}"')
    wk.cell(row=r, column=3 + len(CHECKS), value=f'=IF(COUNTIF({rng},"Yes")+COUNTIF({rng},"N/A")={len(CHECKS)},"Yes","No")')
kN = 4 + len(FINALISTS)
body(wk, 5, kN, len(kcols))
dvk = DataValidation(type="list", formula1='"Yes,No,Pending,N/A"', allow_blank=True); wk.add_data_validation(dvk)
dvk.add(f"B5:{L(1+len(CHECKS))}{kN+10}")
yesno_cf(wk, f"B5:{L(3+len(CHECKS))}{kN}")
wk.cell(row=kN + 2, column=1, value="Example: when Cinerigs confirms stock and price on WhatsApp, set 'Stock confirmed' and 'Price/quote in writing' to Yes and paste the message date in Notes.").font = font(italic=True, size=9)

# ============ COST CAP ============
wq = wb.create_sheet("Cost cap")
title(wq, "Cost-cap view (undiscounted retail, US$) - one race car", "The planned 2027 cap is ~US$5,000 (estimate). Retail prices from Report 3 sec. 10.4; owned items count too.")
header(wq, 4, ["Item", "Retail US$", "Source / note"], [44, 14, 70])
CC = [("Traxxas Slash 4x4 VXL", 490, "Report 3 (US$429.95-489.95)"), ("VESC 6 MkVI", 250, "Trampa GBP 185 ~ US$249.75"), ("Jetson Orin Nano Super (owned)", 249, "SparkFun 22098"),
      ("RealSense D435i (owned)", 334, "F1TENTH BOM"), ("Drive + compute packs", 120, "Report 3"), ("Kill system (radio, e-stop)", 60, "Report 3"), ("Powerboard equivalent", 125, "Ambimat board"),
      ("Custom parts (plates, machining) quote", 300, "Report 3 estimate"), ("Sensors, wiring, spares on car", 300, "Report 3 estimate")]
for i, (a, b, c) in enumerate(CC):
    wq.cell(row=5 + i, column=1, value=a); x = wq.cell(row=5 + i, column=2, value=b); x.fill = inp_fill; x.font = font(color="0000FF"); x.number_format = "$#,##0"; wq.cell(row=5 + i, column=3, value=c)
cN = 4 + len(CC)
body(wq, 5, cN, 3)
for i, (a, f_) in enumerate([("Total retail (US$)", f"=SUM(B5:B{cN})"), ("Cost cap (US$)", "=Assumptions!B30"), ("Margin left (US$)", f"=B{cN+2}-B{cN+1}"), ("Within cap?", f'=IF(B{cN+1}<=B{cN+2},"PASS","FAIL")')]):
    wq.cell(row=cN + 1 + i, column=1, value=a).font = font(bold=True); c = wq.cell(row=cN + 1 + i, column=2, value=f_); c.font = font(bold=True)
    if i < 3: c.number_format = "$#,##0"
passfail_cf(wq, f"B{cN+4}")

# ============ LINKS ============
wl = wb.create_sheet("Links")
title(wl, "Every link from Report 3 (research notes, 67) plus the seller docs and new searches", "Category is a best guess from the address. Use the Verified column when someone has opened it and checked it is still live.")
header(wl, 4, ["#", "Category", "Link", "Origin", "Verified live? (Yes/No)", "Notes"], [5, 26, 100, 22, 12, 40])
def cat_of(u):
    rules = [("roboracer.ai", "Official rules / event"), ("f1tenth.readthedocs", "F1TENTH build docs"), ("docs.google.com/spreadsheets", "F1TENTH BOM"), ("github.com/Samarth", "Team BFMC repos"),
             ("traxxas", "Chassis (Traxxas)"), ("amainhobbies", "Chassis / motor (US shop)"), ("hobbiesdirect", "Chassis (AU shop)"), ("cinerigs", "Chassis (India dealer)"), ("mrchobbies", "Chassis (India)"), ("havochobby", "Chassis (India)"),
             ("dollarhobbyz", "Chassis (US shop)"), ("hobbytown", "Losi / spares (US shop)"), ("horizonhobby", "Losi"), ("losi", "Losi"), ("teknorc", "Tekno SCT410"), ("associatedelectrics", "Team Associated"), ("trainz", "Team Associated"), ("ubuy", "Reshipper India"), ("desertcart", "Reshipper India"),
             ("6822", "Spares: chassis"), ("7421", "Spares: chassis"), ("diff", "Spares: drivetrain"), ("driveshaft", "Spares: drivetrain"), ("6851", "Spares: drivetrain"), ("6852", "Spares: drivetrain"), ("6788", "Spares: drivetrain"),
             ("arms", "Spares: suspension"), ("steering", "Spares: suspension"), ("caster", "Spares: suspension"), ("6834", "Spares: suspension"), ("shocks", "Spares: suspension"), ("6837", "Spares: suspension"), ("rpm", "Spares: suspension"),
             ("ebay.com/itm/4047", "Spares: motor plate"), ("ebay", "eBay listing/search"), ("3351", "Motor"), ("velineon", "Motor"), ("hobbywing", "Motor / ESC"), ("quicrun", "Motor / ESC"), ("lindinger", "Motor / ESC"),
             ("vesc", "ESC"), ("trampa", "ESC"), ("flipsky", "ESC"), ("2872", "Battery"), ("2889", "Battery"), ("walmart.com/ip/44494313", "Battery"), ("lipo", "Battery"), ("robu.in/product/orange", "Battery"), ("skyrc", "Charger"),
             ("flysky", "Radio / kill switch"), ("relay", "Radio / kill switch"), ("bumper", "Bumper"), ("7436", "Bumper"), ("7437", "Bumper"), ("eva", "Bumper foam"),
             ("dfrobot", "Power electronics"), ("powerboard", "Power electronics"), ("nvidia", "Compute"), ("jetson", "Compute"), ("dl3017", "Servo"), ("ds3235", "Servo"),
             ("carbon", "Plate material (CF)"), ("dragonplate", "Plate material (CF)"), ("aluminium", "Plate material (Al)"), ("6061", "Plate material (Al)"), ("waterjet", "Fabrication"), ("easycomposites", "Composites"), ("toolstoday", "Fabrication"),
             ("laser", "Fabrication (laser cautions)"), ("mimowork", "Fabrication (laser cautions)"), ("vacuum", "Composites"), ("reely", "Reely touring car"), ("conrad", "Reely touring car"), ("digitec", "Reely touring car"), ("manuals", "Reely touring car"),
             ("encoder", "Sensors"), ("as5600", "Sensors"), ("arrma", "Arrma Senton"), ("alibaba", "Remo Hobby"), ("remohobby", "Remo Hobby"), ("cdn.shopify", "Motor / ESC manuals")]
    lu = u.lower()
    for k, v in rules:
        if k in lu: return v
    return "Other"
r3links = []
for ln in open("/mnt/project-files/reports/report3/source/research-notes/market_and_repos.md").read().split("\n") + open("/mnt/project-files/reports/report3/source/research-notes/car2_and_docs.md").read().split("\n"):
    for u in re.findall(r'https?://[^\s)>"`]+', ln):
        u = u.rstrip(".,;")
        if u not in r3links: r3links.append(u)
extra = []
for d in CHASSIS:
    if d[18] and d[18] not in r3links and d[18] not in extra: extra.append(d[18])
for d in P:
    if d[9] and d[9] not in r3links and d[9] not in extra: extra.append(d[9])
extra += ["https://traxxas.com/findadealer", "https://www.skyrc.com/files/161/T100_Instruction_Manual_EN_V1.30.pdf", "https://img2.associatedelectrics.com/pdf/cars_and_trucks/Pro4SC10/RTR/20530-Pro4-Manual-1-28-2021.pdf",
          "https://www.teknorc.com/wp-content/uploads/2023/10/SCT4102.0_instructions.pdf", "https://www.horizonhobby.com/on/demandware.static/Sites-horizon-us-Site/Sites-horizon-master/default/Manuals/LOS03019-Manual-EN.pdf",
          "https://www.amainhobbies.com/arrma-senton-4x4-3s-blx-brushless-rtr-1-10-short-course-truck-blue-ara4303v3bt1/p1353948", "https://www.amainhobbies.com/tekno-rc-sct410-2.0-competition-1-10-electric-4wd-short-course-truck-kit-tkr9500/p1527911",
          "https://www.trainz.com/products/team-associated-20530-pro4-sc10-rtr-4wd-brushless-short-course-truck", "https://www.horizonhobby.com/product/1-10-tenacity-tt-pro-3s-4wd-rtr-brushless-desert-truck/LOS03019V2.html",
          "https://www.rchobbyshop.com/products/traxxas-68454-4-grn-slash-4x4-brushless", "https://amainhobbies.com/shipping-restrictions/i50", "https://www.iwishbag.com/in/import-duty/toys",
          "https://knnindia.co.in/news/newsdetails/sectors/others/customs-duty-revisions-to-boost-indias-electronic-toy-manufacturing-sector-budget-2025",
          "https://docs.google.com/document/d/1lAzOR9ybeYH-_AGbvtf3jLOmdCANzi0vyGBBx7YrCOk/edit", "https://docs.google.com/document/d/1Ce8mHtJ7pzWqw2lKkiToKySU91pKiNfeJB7bjSYQxTo/edit"]
extra = [e for e in dict.fromkeys(extra) if e not in r3links]
n = 0
for origin, lst in [("Report 3 research notes", r3links), ("Seller docs / new search 13 Dec", extra)]:
    for u in lst:
        n += 1; r = 4 + n
        wl.cell(row=r, column=1, value=n); wl.cell(row=r, column=2, value=cat_of(u)); link(wl.cell(row=r, column=3), u); wl.cell(row=r, column=4, value=origin)
        c = wl.cell(row=r, column=5, value=""); c.fill = inp_fill
lN = 4 + n
body(wl, 5, lN, 6)
for r in range(5, lN + 1): wl.cell(row=r, column=3).font = font(color="0563C1", underline="single")
wl.auto_filter.ref = f"A4:F{lN}"; wl.freeze_panes = "A5"
print("links", len(r3links), len(extra))

# ============ FOLDER INDEX ============
wf = wb.create_sheet("Folder index")
title(wf, "What is in C:\\Users\\Dhairya_Sd\\Downloads\\RoboRacer_Chassis_Purchase\\", "Filled in by the folder build script; see READ_ME_FIRST.txt in the folder.")
header(wf, 4, ["Folder", "File", "What it is", "Size"], [36, 70, 60, 10])
FOLDER_ROWS = []  # filled by caller via json
import json, os
fi = "/home/user/build/folder_index.json"
if os.path.exists(fi):
    FOLDER_ROWS = json.load(open(fi))
for i, row in enumerate(FOLDER_ROWS):
    for j, v in enumerate(row, 1): wf.cell(row=5 + i, column=j, value=v)
if FOLDER_ROWS: body(wf, 5, 4 + len(FOLDER_ROWS), 4)

# ============ SUMMARY (first) ============
wsu = wb.create_sheet("Summary & Decision", 0)
title(wsu, "Summary & decision - what to buy for the ICRA 2027 car", "Live: updates when you change prices, scores or Verified on the other sheets. Last research 13 Dec 2026.")
wsu.column_dimensions["A"].width = 8
for col, w in zip("BCDEFGHI", [40, 30, 14, 10, 12, 12, 46, 12]): wsu.column_dimensions[col].width = w
wsu["B4"] = "1. Top full-chassis options (ranked)"; wsu["B4"].font = font(bold=True, color=NAVY, size=12)
hdr = ["Rank", "Option", "Vendor", "Landed INR", "Score /100", "Rule result", "Verified?", "Notes", "ID"]
for j, h in enumerate(hdr, 1):
    c = wsu.cell(row=5, column=j, value=h); c.font = font(bold=True, color="FFFFFF"); c.fill = hdr_fill; c.alignment = Alignment(horizontal="center", wrap_text=True)
FC = "'Full chassis'!"
rng = lambda key: f"{FC}${L(wcols[key])}${r0}:${L(wcols[key])}${rN}"
for k in range(1, 9):
    r = 5 + k
    wsu.cell(row=r, column=1, value=k)
    m = f"MATCH($A{r},{rng('RANK')},0)"
    for col, key in [(2, "Option / model"), (3, "Vendor"), (4, "LANDED COST INR"), (5, "SCORE /100"), (6, "OVERALL RULE RESULT"), (7, "Verified? (Yes/No/Pending)"), (8, "Notes"), (9, "ID")]:
        wsu.cell(row=r, column=col, value=f'=IFERROR(INDEX({rng(key)},{m}),"")')
    wsu.cell(row=r, column=4).number_format = INR; wsu.cell(row=r, column=5).number_format = "0.0"
body(wsu, 6, 13, 9)
passfail_cf(wsu, "F6:F13"); yesno_cf(wsu, "G6:G13")

s2 = 16
wsu.cell(row=s2, column=2, value="2. Best offer in each parts category (rank 1) and runner-up").font = font(bold=True, color=NAVY, size=12)
hdr2 = ["#", "Category", "Best: item", "Landed unit INR", "Score", "Rule check", "Verified?", "Best: vendor", "Runner-up: vendor"]
for j, h in enumerate(hdr2, 1):
    c = wsu.cell(row=s2 + 1, column=j, value=h); c.font = font(bold=True, color="FFFFFF"); c.fill = hdr_fill; c.alignment = Alignment(horizontal="center", wrap_text=True)
PS = "Parts!"
prng = lambda key: f"{PS}${L(pc[key])}${pr0}:${L(pc[key])}${prN}"
cats = list(dict.fromkeys(d[1] for d in P))
for i, catn in enumerate(cats):
    r = s2 + 2 + i
    wsu.cell(row=r, column=1, value=i + 1); wsu.cell(row=r, column=2, value=catn)
    m1 = f'MATCH($B{r}&"|1",{prng("key")},0)'; m2 = f'MATCH($B{r}&"|2",{prng("key")},0)'
    for col, key in [(3, "Item"), (4, "LANDED UNIT INR"), (5, "SCORE /100"), (6, "RULE CHECK"), (7, "Verified? (Yes/No/Pending)"), (8, "Vendor")]:
        wsu.cell(row=r, column=col, value=f'=IFERROR(INDEX({prng(key)},{m1}),"")')
    wsu.cell(row=r, column=9, value=f'=IFERROR(INDEX({prng("Vendor")},{m2}),"")')
    wsu.cell(row=r, column=4).number_format = INR; wsu.cell(row=r, column=5).number_format = "0.0"
cE = s2 + 1 + len(cats)
body(wsu, s2 + 2, cE, 9)
passfail_cf(wsu, f"F{s2+2}:F{cE}"); yesno_cf(wsu, f"G{s2+2}:G{cE}")

s3 = cE + 3
wsu.cell(row=s3, column=2, value="3. Minimum purchase list (Report 3 PO-01...PO-07, team decision 13 Dec)").font = font(bold=True, color=NAVY, size=12)
hdr3 = ["PO", "Item", "Order trigger", "Report 3 allocation INR", "Best row in this file", "Best price found INR", "Verified?", "Comment", ""]
for j, h in enumerate(hdr3, 1):
    if not h: continue
    c = wsu.cell(row=s3 + 1, column=j, value=h); c.font = font(bold=True, color="FFFFFF"); c.fill = hdr_fill; c.alignment = Alignment(horizontal="center", wrap_text=True)
best_rows = {"PO-01": ("C01", "chassis"), "PO-02": ("P080", "parts"), "PO-03": ("P090", "parts"), "PO-04": ("P110", "parts"), "PO-05": ("P100", "parts"), "PO-06": ("P130", "parts"), "PO-07": ("P102", "parts")}
comments = {"PO-01": "Call Cinerigs +91 93722 16165: VXL HD Rs 58k vs VX3 Rs 59k, both sold out 13 Dec. Prefer VX3 if KV confirmed >= 3184.",
            "PO-02": "Wait for organiser torque reply (latest 10 Jan).", "PO-03": "Check bay fit 139 x 47 x 26 and connector.", "PO-04": "Robu bundle has FS-iA10B (fine).",
            "PO-05": "Skip if a good balance charger is owned.", "PO-06": "Board + magnet ring + hub; total Rs 5-8k.", "PO-07": "RC e-stop through STM32 + VESC; LiPo bags."}
for i, po in enumerate(PO):
    r = s3 + 2 + i
    wsu.cell(row=r, column=1, value=po[0]); wsu.cell(row=r, column=2, value=po[1]); wsu.cell(row=r, column=3, value=po[2]); wsu.cell(row=r, column=4, value=po[3])
    rid, kind = best_rows[po[0]]
    wsu.cell(row=r, column=5, value=rid)
    if kind == "chassis":
        wsu.cell(row=r, column=6, value=f'=IFERROR(INDEX({rng("LANDED COST INR")},MATCH(E{r},{rng("ID")},0)),"")')
        wsu.cell(row=r, column=7, value=f'=IFERROR(INDEX({rng("Verified? (Yes/No/Pending)")},MATCH(E{r},{rng("ID")},0)),"")')
    else:
        wsu.cell(row=r, column=6, value=f'=IFERROR(INDEX({prng("LINE TOTAL INR")},MATCH(E{r},{prng("ID")},0)),"")')
        wsu.cell(row=r, column=7, value=f'=IFERROR(INDEX({prng("Verified? (Yes/No/Pending)")},MATCH(E{r},{prng("ID")},0)),"")')
    wsu.cell(row=r, column=8, value=comments[po[0]])
    wsu.cell(row=r, column=6).number_format = INR
pE = s3 + 1 + len(PO)
body(wsu, s3 + 2, pE, 8)
yesno_cf(wsu, f"G{s3+2}:G{pE}")
wsu.cell(row=pE + 1, column=5, value="Total of best prices").font = font(bold=True)
c = wsu.cell(row=pE + 1, column=6, value=f"=SUM(F{s3+2}:F{pE})"); c.number_format = INR; c.font = font(bold=True)
wsu.cell(row=pE + 1, column=8, value="Report 3 range: Rs 1,03,000-1,27,000 (excl. VESC duty uncertainty)").font = font(italic=True, size=9)
wsu.cell(row=pE + 2, column=5, value="Config B plates estimate").font = font(bold=True)
c = wsu.cell(row=pE + 2, column=6, value=f"='Aluminium chassis (Config B)'!I{bN+1}"); c.number_format = INR
wsu.cell(row=pE + 3, column=5, value="All 'Must' items (rank-1 offers)").font = font(bold=True)
c = wsu.cell(row=pE + 3, column=6, value=f'=SUMIFS({prng("LINE TOTAL INR")},{prng("RANK IN CATEGORY")},1,{prng("Priority (Must/Should/Could/Reject)")},"Must")'); c.number_format = INR

s4 = pE + 6
wsu.cell(row=s4, column=2, value="4. Recommendation (as of 13 Dec 2026) and what still needs checking").font = font(bold=True, color=NAVY, size=12)
REC = [
 "Buy ONE genuine Traxxas Slash 4x4 from Cinerigs / The Stockist, Mumbai (the only Indian dealers on Traxxas's locator). Importing a complete RTR costs ~Rs 1.05 lakh landed and customs may refuse the transmitter.",
 "VX3 68454-4 (Rs 59k) vs VXL HD 68386-4 (Rs 58k): VX3 is already Low-CG and same size; its V3200 motor is 3200 KV, just above the ~3184 KV minimum. Confirm KV and part numbers before choosing.",
 "Every Report 3 chassis is plastic. No aluminium Slash chassis is sold today (STRC kit discontinued). So: run it stock (Config A), then build our own 6061-T6 plate chassis to the same geometry (Config B, sheet 'Aluminium chassis (Config B)').",
 "Only ready-made aluminium options in the size band: Losi Tenacity TT Pro (4 mm 6061, discontinued, ~Rs 1.1-1.2 lakh landed) and Tekno SCT410 2.0 kit (4 mm aluminium, kit only, 501.65 mm long so it needs the bumper to reach 511.2 mm). Both have poor spares in India: not recommended.",
 "New in-band RTRs found: Team Associated Pro4 SC10 (565 x 292, Rs 62.6k on Ubuy) and Arrma Senton 4x4 223S (558 x 305, Rs 74.2k Amazon.in). Both plastic, no Indian spares network: backups only.",
 "Spares: ask Cinerigs for ONE quote on the spares list (with 6788 front diff, not 6789). Buy the 6822 tub on Amazon.in (Rs 3,856). Use one US eBay seller for anything else.",
 "13 Dec evening - India availability (sheet 'India alternatives'): no Slash 4x4 is in stock at any Indian dealer. In stock today: Slash VX3 68454-4 and Fiesta ST Rally BL-2S on Ubuy India (imported, ~Rs 1.0-1.1 lakh landed incl. est. customs) and Losi Baja Rey 1/10 at Havoc Hobby (Rs 1.19 lakh). Fiesta VXL/BL-2S on pre-order at CrazyRC (Rs 64-83k). Cheapest route is still a Cinerigs backorder (Rs 58-59k).",
 "Before ordering, every finalist must pass the 'Verification checklist' sheet (stock, written price, genuine, part numbers, rule check, team + mentor approval).",
]
for i, t in enumerate(REC):
    r = s4 + 1 + i
    wsu.cell(row=r, column=1, value=i + 1).font = font(bold=True)
    c = wsu.cell(row=r, column=2, value=t); c.font = font(); c.alignment = Alignment(wrap_text=True, vertical="top")
    wsu.merge_cells(start_row=r, start_column=2, end_row=r, end_column=9); wsu.row_dimensions[r].height = 30
s5 = s4 + len(REC) + 3
wsu.cell(row=s5, column=2, value="5. Decision log (fill in at team meetings)").font = font(bold=True, color=NAVY, size=12)
for j, h in enumerate(["#", "Date", "Decision", "Chosen row ID", "Decided by", "Verified? (Yes/No/Pending)", "Notes"], 1):
    c = wsu.cell(row=s5 + 1, column=j, value=h); c.font = font(bold=True, color="FFFFFF"); c.fill = hdr_fill
ex = [1, "13 Dec 2026", "One Slash 4x4 first, Config A stock then Config B own 6061 plate chassis", "C01/C04 + C12", "Team + mentor review", "Yes", "Report 3 Rev 1.1 final decisions"]
for j, v in enumerate(ex, 1): wsu.cell(row=s5 + 2, column=j, value=v)
for r in range(s5 + 3, s5 + 10):
    wsu.cell(row=r, column=1, value=r - s5 - 1)
    for j in range(2, 8): wsu.cell(row=r, column=j).fill = inp_fill
body(wsu, s5 + 2, s5 + 9, 7)
dv6 = DataValidation(type="list", formula1='"Yes,No,Pending"', allow_blank=True); wsu.add_data_validation(dv6); dv6.add(f"F{s5+2}:F{s5+9}")
yesno_cf(wsu, f"F{s5+2}:F{s5+9}")
wsu.freeze_panes = "A4"

# ============ INDIA ALTERNATIVES (13 Dec evening) ============
from data import INDIA_RANK
wi = wb.create_sheet("India alternatives", 1)
title(wi, "Every genuine alternative to the Slash 68386-4 that you can get in India (13 Dec 2026)",
      "Ranked by availability tier first (India stock > India importer in stock > India pre-order > sold out), then by fit for our car. Price, rule result and score are live from 'Full chassis'.")
for col, w in zip("ABCDEFGHIJKL", [6, 26, 7, 34, 28, 24, 13, 13, 12, 10, 9, 60]): wi.column_dimensions[col].width = w
hdi = ["#", "Tier", "ID", "Model", "Seller", "Stock (13 Dec)", "Listed INR", "LANDED INR (est.)", "Rule result", "Score /100", "Motor KV", "Why / what to check"]
for j, h in enumerate(hdi, 1):
    c = wi.cell(row=4, column=j, value=h); c.font = font(bold=True, color="FFFFFF"); c.fill = hdr_fill; c.alignment = Alignment(horizontal="center", wrap_text=True)
for i, (tier, cid, why) in enumerate(INDIA_RANK):
    r = 5 + i
    wi.cell(row=r, column=1, value=i + 1); wi.cell(row=r, column=2, value=tier); wi.cell(row=r, column=3, value=cid)
    m = f"MATCH($C{r},{rng('ID')},0)"
    for col, key in [(4, "Option / model"), (5, "Vendor"), (6, "Stock (13 Dec)"), (7, "Price INR"), (8, "LANDED COST INR"), (9, "OVERALL RULE RESULT"), (10, "SCORE /100"), (11, "Motor KV")]:
        wi.cell(row=r, column=col, value=f'=IFERROR(IF(INDEX({rng(key)},{m})="","",INDEX({rng(key)},{m})),"")')
    wi.cell(row=r, column=12, value=why).alignment = Alignment(wrap_text=True, vertical="top")
    wi.cell(row=r, column=7).number_format = INR; wi.cell(row=r, column=8).number_format = INR; wi.cell(row=r, column=10).number_format = "0.0"
iE = 4 + len(INDIA_RANK)
body(wi, 5, iE, 12)
passfail_cf(wi, f"I5:I{iE}")
notes_i = [
 "Sellers checked 13 Dec: Cinerigs / The Stockist (Mumbai, Traxxas locator), Havoc Hobby (Bengaluru), MRC Hobbies, CrazyRC.in, Daddy Drones, Ubuy India. Amazon.in blocks Claude's browsers: check C02/C18 yourself.",
 "Ubuy India prices EXCLUDE shipping and customs. Landed = (price + Rs 3,000 shipping) x (1 + 110% duty estimate, HS 9503). Ubuy shows the real duty at checkout: VERIFY before paying. Ask them whether the 2.4 GHz transmitter clears customs.",
 "Size band: 511.2-624.8 mm long (incl. ~30 mm bumper allowance), 266.4-325.6 mm wide, height <= 400 mm. Torque rule: motor KV >= ~3184 (or prove with the VESC current limit).",
 "Not found in India at all (import only): Slash 4x4 Platinum, Losi Tenacity TT Pro, Tekno SCT410, TA SC10 4x4, Kyosho/HPI/Redcat 4WD SCTs, Remo 1025.",
]
for k, t in enumerate(notes_i):
    c = wi.cell(row=iE + 2 + k, column=2, value=t); c.font = font(italic=True, size=9); c.alignment = Alignment(wrap_text=True)
    wi.merge_cells(start_row=iE + 2 + k, start_column=2, end_row=iE + 2 + k, end_column=12); wi.row_dimensions[iE + 2 + k].height = 28
wi.freeze_panes = "A5"

for s in wb.worksheets:
    s.sheet_view.zoomScale = 90
    s.sheet_properties.tabColor = {"Summary & Decision": "C00000", "Full chassis": NAVY, "Parts": NAVY, "Aluminium chassis (Config B)": TEAL, "Verification checklist": "70AD47", "India alternatives": "C00000"}.get(s.title, "A6A6A6")
wb.save(OUT)
print("saved", OUT, "chassis rows", len(CHASSIS), "parts rows", len(P))
