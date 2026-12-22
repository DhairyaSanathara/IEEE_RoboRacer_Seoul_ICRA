import openpyxl
from openpyxl.styles import Font, PatternFill, Alignment, Border, Side
from openpyxl.utils import get_column_letter

OUT = "/mnt/project-files/slash-import-landed-cost-2026-12-14/Slash_4x4_Worldwide_Landed_Cost_2026-12-14.xlsx"
wb = openpyxl.Workbook()

# ---------------- Inputs ----------------
inp = wb.active
inp.title = "Inputs"
H = Font(bold=True, color="FFFFFF"); HF = PatternFill("solid", fgColor="1F3864")
BLUE = Font(color="0000FF")
inputs = [
    ("FX USD->INR", 92.78, "ECB ref 10 Dec 2026 via Banca d'Italia (EUR/INR 100.7088 / EUR/USD 1.0855)"),
    ("FX EUR->INR", 100.71, "ECB ref 10 Dec 2026"),
    ("FX AUD->INR", 61.09, "ECB ref 10 Dec 2026 (100.7088/1.6486)"),
    ("FX GBP->INR", 120.73, "ECB ref 10 Dec 2026 (100.7088/0.83418)"),
    ("FX CHF->INR", 107.0, "approx, VERIFY (rcxx only)"),
    ("FedEx freight, CONTRACT estimate (INR)", 14000, "Assumed university FedEx contract rate, one boxed Slash ~10.5 kg chargeable. Replace with FedEx quote."),
    ("FedEx freight, LIST estimate (INR)", 26000, "FedEx IP import rate card India (Jan 2025): 10-10.5 kg row ~Rs 23,975-25,115 in mid zones; zone map not confirmed. Excl. fuel surcharge + GST."),
    ("Freight scenario used (1=contract, 2=list)", 1, "Switch to 2 for worst case"),
    ("Insurance % of FOB (customs default)", 0.01125, "Customs Valuation Rules: 1.125% when not known"),
    ("BCD rate, HS 9503 00 10", 0.70, "CBIC tariff, ch. 95 (as read 1 Oct 2026). No exemption found for complete toys."),
    ("SWS rate (on BCD)", 0.0, "Nil: Notif. 03/2026-Cus amends 11/2018 Sl.59 'All goods under heading 9503' from 2 Feb 2026"),
    ("IGST rate", 0.18, "Electronic toys excluded from 5% toys entry (GST 2.0, 22 Sep 2025) -> 18%. If broker classifies as 5%, factor drops to 1.785"),
    ("FedEx disbursement fee %", 0.025, "FedEx India: 2.5% of duties/taxes advanced, min Rs 500"),
    ("FedEx disbursement minimum (INR)", 500, ""),
    ("GST on FedEx fees", 0.18, ""),
]
inp.append(["Input", "Value", "Source / note"])
for c in inp[1]:
    c.font = H; c.fill = HF
for r in inputs:
    inp.append(list(r))
for row in inp.iter_rows(min_row=2, max_col=2, min_col=2):
    for c in row:
        c.font = BLUE
inp.column_dimensions["A"].width = 44; inp.column_dimensions["B"].width = 12; inp.column_dimensions["C"].width = 110
inp.append([])
inp.append(["Duty factor on assessable value = BCD + SWS + IGST x (1 + BCD + SWS)", "=B11+B11*B12+B13*(1+B11+B11*B12)", "=> about 100.6% of (price + freight + insurance)"])
inp["B18"].number_format = "0.0%"
for r in (10, 11, 12, 13, 14, 16):
    inp[f"B{r}"].number_format = "0.0%"
inp["B10"].number_format = "0.000%"
# names
FX = {"USD": "Inputs!$B$2", "EUR": "Inputs!$B$3", "AUD": "Inputs!$B$4", "GBP": "Inputs!$B$5", "CHF": "Inputs!$B$6", "INR": "1"}

# ---------------- Offers ----------------
ws = wb.create_sheet("Ranked comparison")
hdr = ["Rank (overall)", "Seller", "Country", "Model", "Part no.", "Listed price", "Cur", "Local tax in price", "Export price (ex tax, local cur)",
       "Export price INR", "Stock (checked 14 Dec 2026 IST)", "Ships to India itself?", "Route", "Freight INR", "Insurance INR",
       "Assessable value INR", "Customs duty+IGST INR", "FedEx fees INR", "LANDED INR", "vs cheapest", "Link", "Notes", "Buyable now?", "Rank (buyable now)"]
ws.append(hdr)
for c in ws[1]:
    c.font = H; c.fill = HF; c.alignment = Alignment(wrap_text=True, vertical="top")

# kind: "import" = FedEx import, "domestic" = Indian dealer price incl GST, "ubuy" = Ubuy price + its own import
offers = [
    ("New Sun Racing", "USA", "Slash 4x4 VXL HD", "68386-4", 399.95, "USD", 0.0, "Listed available, all 4 colours (site shows 'Just 1 left')", "No (US/MX only)", "FedEx import pickup on university account", "import",
     "https://newsunracing.com/products/68386-4-slash-4x4-vxl-1-10-scale-brushless-short-course-truck", "Cheapest genuine VXL HD found. info@newsunracing.com, (956) 322-3599. Quote request already drafted (PR #6)."),
    ("Modellbau Lindinger", "Austria", "Slash 4x4 VXL HD", "TRX68386-4", 449.95, "EUR", 0.20, "In stock: 'only a few left', 1-3 working days", "Not listed (ships to US, UAE, JP, HK, AU...; India not on list)", "FedEx import pickup; ask B2B export invoice without VAT", "import",
     "https://www.lindinger.at/en/CARS-BOATS/MODELS/Offroad-4x4-Cars/TRAXXAS-Slash-4x4-VXL-Clipless-rot-1-10-Short-Course-RTR-Brushless-HD-ohne-Akku-und-Ladegeraet/9802665", "Red colour checked live. Hotline +43 7582 813 130. Export to India is VAT-free (20% AT VAT removed)."),
    ("Modellbau-Profi", "Germany", "Slash 4x4 VXL HD", "TRX68386-4", 449.95, "EUR", 0.19, "Lead time 'on request' (not in stock)", "No (EU, UK, CH only)", "FedEx import pickup", "import",
     "https://www.modellbau-profi.de/e-vendo.php?a=search&SearchStr=Slash+4x4", "shop@modellbau-profi.de"),
    ("New Sun Racing", "USA", "Slash 4x4 VX3", "68454-4", 429.95, "USD", 0.0, "Listed available, all 5 colours", "No (US/MX only)", "FedEx import pickup", "import",
     "https://newsunracing.com/products/68454-4-slash-4x4-brushless", "Same seller as rank 1; could ship both in one box if two cars are bought."),
    ("Friendly Hobbies", "USA", "Slash 4x4 VXL HD", "68386-4", 429.99, "USD", 0.0, "Green: 2 in stock; orange listed; red/blue sold out (page copy, not live-checked)", "Not stated", "FedEx import pickup", "import",
     "https://www.friendlyhobbies.com/products/traxxas-slash-4x4-vxl-hd-68386-4-multiple-colors-available", "702-790-2600"),
    ("Wheelspin Models", "UK", "Slash 4x4 VXL HD", "TRX68386-4", 399.00, "GBP", 0.20, "OUT OF STOCK (pre-order 'On Order')", "Yes, worldwide at checkout", "Seller ships, or FedEx import", "import",
     "https://wheelspinmodels.co.uk/i/traxxas-slash-4x4-vxl-ehd-371556/", "Only seller found that ships worldwide itself; no stock today."),
    ("Modellbau-Profi", "Germany", "Slash 4x4 VX3", "TRX68454-4", 479.95, "EUR", 0.19, "IN STOCK orange + green, 2-3 working days (checked live)", "No (EU, UK, CH only)", "FedEx import pickup", "import",
     "https://www.modellbau-profi.de/e-vendo.php?a=search&SearchStr=Slash+4x4", "shop@modellbau-profi.de. Quote request already drafted (PR #6)."),
    ("Hobbies Direct", "Australia", "Slash 4x4 VX3", "68454-4", 743.75, "AUD", 0.10, "1 in stock (green), other colours sold out (checked live)", "No (AU/NZ only, per their FAQ)", "FedEx import pickup", "import",
     "https://hobbiesdirect.com.au/products/traxxas-slash-4x4-vx3-rc-short-course-truck-electric-brushless-4wd-110-scale-rtr-68454-4-64295", "info@hobbiesdirect.com.au, 03 5292 1101. AU GST refunded on export."),
    ("RCXX.shop", "Switzerland", "Slash 4x4 VXL HD", "68386", 450.95, "EUR", 0.081, "Backorder (procured on demand)", "Yes, FedEx worldwide (India not named)", "Seller ships FedEx", "import",
     "https://rcxx.shop/en-eu/products/traxxas-slash-4x4-vxl-clipless-1-10-short-course-rtr-brushless-hd-ohne-akku-und-ladegerat-68386", "Swiss VAT 8.1% assumed included; VERIFY."),
    ("Ubuy India (US store)", "USA -> India", "Slash 4x4 VX3", "68454-4", 51207, "INR", 0.0, "IN STOCK, 10 left, delivery ~30 Dec (checked live)", "Yes (Ubuy imports and delivers)", "Ubuy's own courier, customs charged at Ubuy checkout", "ubuy",
     "https://www.ubuy.co.in/product/UCHLREXG0-slash-4x4-brushless-short-course-truck-orange", "Price excludes shipping and customs (shown at checkout). Has a 'Quotation Request' form for institutions. Not FedEx."),
    ("Cinerigs / The Stockist (official Traxxas dealer)", "India", "Slash 4x4 VXL HD", "68386-4", 58000, "INR", 0.0, "SOLD OUT (checked live)", "Domestic", "Domestic GST invoice, no customs", "domestic",
     "https://cinerigs.in/product/traxxas-slash-4x4-vxl-heavy-duty-rc-truck/", "+91 93722 16165, info@cinerigs.in. Duty already paid by dealer: about half the cost of importing. Ask for backorder ETA."),
    ("Cinerigs / The Stockist (official Traxxas dealer)", "India", "Slash 4x4 VX3", "68454-4", 59000, "INR", 0.0, "SOLD OUT (checked live)", "Domestic", "Domestic GST invoice, no customs", "domestic",
     "https://cinerigs.in/product/traxxas-slash-4x4-vx3-brushless-rtr/", "As above."),
]
# Not ranked, reference only
reference = [
    ("Havoc Speed", "USA", "VXL HD 68386-4", "$399.95", "Not in stock, call for ETA"),
    ("HobbyTown", "USA", "VX3 68454-4", "$429.95", "Back-order only"),
    ("Hobby Sports", "USA", "VXL HD 68386-4", "$439.95", "All colours sold out"),
    ("EuroRC", "EU", "VXL HD TRX68386-4", "EUR 459.95", "Temporarily out of stock; India not in country list"),
    ("Hobbies Direct", "Australia", "VXL HD 68386-4", "AUD 755.98", "Sold out"),
    ("MAS Hobbies", "Australia", "VXL HD 68386-4", "AUD 789.99", "Out of stock"),
    ("RC Team", "France (EU)", "VX3 68454-4", "EUR 449.90", "Stock not shown"),
    ("Big Boys With Cool Toys", "Canada", "VX3 68454-4", "CAD 629.98", "Stock count not shown"),
    ("desertcart", "UAE", "VXL HD 68386-4", "AED 3,525", "In stock but ~US$960, far above MSRP"),
    ("RC Corner", "UAE", "OLDER Slash VXL 68086-4 (not HD)", "AED 2,348 ex VAT", "In stock; not one of our two models"),
    ("AMain Hobbies", "USA", "-", "-", "Search for Slash VXL HD returns nothing (no Traxxas listing found)"),
    ("eBay", "global", "-", "-", "Blocked by bot check from our browser; team can check manually for sellers with 'ships to India'"),
    ("Modellbau Berlinski", "Germany", "Ultimate 68277-4", "EUR 479.95 (13 Dec)", "Site blocked by Cloudflare today; not re-checked"),
]

start = 2
BUY=[True,True,False,True,True,False,True,True,False,True,False,False]
for i, o in enumerate(offers):
    r = start + i
    seller, country, model, pn, price, cur, tax, stock, ships, route, kind, link, note = o
    ws.cell(r, 2, seller); ws.cell(r, 3, country); ws.cell(r, 4, model); ws.cell(r, 5, pn)
    ws.cell(r, 6, price).font = BLUE; ws.cell(r, 7, cur); ws.cell(r, 8, tax).font = BLUE
    ws.cell(r, 9, f"=F{r}/(1+H{r})")
    fx = FX[cur]
    ws.cell(r, 10, f"=I{r}*{fx}")
    ws.cell(r, 11, stock); ws.cell(r, 12, ships); ws.cell(r, 13, route)
    if kind == "import":
        ws.cell(r, 14, "=IF(Inputs!$B$9=1,Inputs!$B$7,Inputs!$B$8)")
        ws.cell(r, 15, f"=J{r}*Inputs!$B$10")
        ws.cell(r, 16, f"=J{r}+N{r}+O{r}")
        ws.cell(r, 17, f"=P{r}*Inputs!$B$18")
        ws.cell(r, 18, f"=MAX(Inputs!$B$15,Q{r}*Inputs!$B$14)*(1+Inputs!$B$16)")
        ws.cell(r, 19, f"=J{r}+N{r}+Q{r}+R{r}")
    elif kind == "ubuy":
        # Ubuy declares roughly the US price; estimate shipping 6000 and duty on (US MSRP 429.95 + shipping)
        ws.cell(r, 14, 6000)
        ws.cell(r, 15, 0)
        ws.cell(r, 16, f"=429.95*Inputs!$B$2+N{r}")
        ws.cell(r, 17, f"=P{r}*Inputs!$B$18")
        ws.cell(r, 18, 0)
        ws.cell(r, 19, f"=J{r}+N{r}+Q{r}+R{r}")
        ws.cell(r, 22, note + " ESTIMATE: shipping ~Rs 6,000 and customs on ~US$430 declared value; real figures only at checkout.")
    else:
        for c in (14, 15, 16, 17, 18):
            ws.cell(r, c, 0)
        ws.cell(r, 19, f"=J{r}")
    ws.cell(r, 21, link)
    if ws.cell(r, 22).value is None:
        ws.cell(r, 22, note)
end = start + len(offers) - 1
for r in range(start, end + 1):
    ws.cell(r, 1, f"=RANK(S{r},$S${start}:$S${end},1)")
    ws.cell(r, 20, f"=S{r}-MIN($S${start}:$S${end})")
    ws.cell(r, 23, "YES" if BUY[r-start] else "no")
    ws.cell(r, 24, f'=IF(W{r}="YES",COUNTIFS($W${start}:$W${end},"YES",$S${start}:$S${end},"<"&S{r})+1,"-")')
    for c in (10, 14, 15, 16, 17, 18, 19, 20):
        ws.cell(r, c).number_format = '#,##0'
    ws.cell(r, 9).number_format = '#,##0.00'
    ws.cell(r, 8).number_format = '0.0%'
    ws.cell(r, 19).font = Font(bold=True)
    for c in range(1, 23):
        ws.cell(r, c).alignment = Alignment(wrap_text=True, vertical="top")
widths = [8, 26, 12, 18, 12, 11, 6, 9, 12, 12, 34, 22, 26, 10, 10, 12, 13, 10, 13, 11, 40, 60, 10, 10]
for i, w in enumerate(widths, 1):
    ws.column_dimensions[get_column_letter(i)].width = w
ws.freeze_panes = "C2"

rr = end + 3
ws.cell(rr, 2, "Also checked (not ranked: no stock, wrong model, or blocked)").font = Font(bold=True)
ws.cell(rr + 1, 2, "Seller"); ws.cell(rr + 1, 3, "Country"); ws.cell(rr + 1, 4, "Model"); ws.cell(rr + 1, 6, "Price"); ws.cell(rr + 1, 11, "Status")
for c in (2, 3, 4, 6, 11):
    ws.cell(rr + 1, c).font = Font(bold=True)
for j, ref in enumerate(reference):
    r = rr + 2 + j
    ws.cell(r, 2, ref[0]); ws.cell(r, 3, ref[1]); ws.cell(r, 4, ref[2]); ws.cell(r, 6, ref[3]); ws.cell(r, 11, ref[4])

# ---------------- Customs ----------------
cs = wb.create_sheet("Customs & rules")
rows = [
    ("Topic", "Finding", "Source"),
    ("HS code", "9503 00 10 - Toys / reduced-size working models, electronic. Hobby-grade RC car is classified here (not 8703 motor cars).", "https://indiacode.ecourtsindia.com/customs-tariff/chapter/95/"),
    ("BCD", "70% tariff rate. Budget 2025 cut only PARTS of electronic toys (9503 00 91) to 20%; complete toys stay 70%.", "https://taxguru.in/custom-duty/union-budget-2025-analysis-changes-customs-excise-service-tax.html"),
    ("SWS", "Nil for all goods under heading 9503 from 2 Feb 2026 (Notif. 03/2026-Customs amending 11/2018, Sl. 59).", "https://taxguru.in/custom-duty/budget-2026-cbic-revises-sws-aidc-select-imports-notification-amendments.html"),
    ("IGST", "18% assumed: GST 2.0 moved toys to 5% but excludes electronic toys (18%). Broker may argue 5% for a scale model; then duty factor is 78.5% instead of 100.6%.", "https://taxclue.in/hsn-code/9503"),
    ("Effective duty", "70% + 18% x 170% = 100.6% of CIF (price + freight + insurance). Freight is dutiable too, so cheap freight saves twice.", "calc"),
    ("Research-institution concession", "Old 51/96-Customs (BCD 5%) was superseded by 45/2025-Customs from 1 Nov 2025. It needs DSIR registration + certificate that goods are for research. Ahmedabad University is NOT in the DSIR directory (Oct 2025 PDF). IGST exemption for these imports was withdrawn in July 2022 (Notif. 42/2022). Not usable for this order unless AU is DSIR-registered; ask AU's R&D office.", "https://www.dsir.gov.in/static/uploads/2025/10/8ea36977d89b812ba2485a2b2bfe5fc2.pdf ; https://a2ztaxcorp.net/consolidation-of-customs-notifications-applicable-w-e-f-november-01-2025/ ; https://a2ztaxcorp.net/pac-calls-for-clearer-gst-customs-exemption-notifications-government-confirms-correct-application-of-igst-exemption-on-eligible-research-imports/"),
    ("Personal-import rate (9804, cut to 10% in Budget 2026)", "Applies only to goods for an individual's personal use. A university purchase for a team project is not personal use; do not declare it that way.", "https://www.khaitanco.com/sites/default/files/2026-02/KCO%20-%20Budget%202026-Indirect%20Tax%20Proposals%20-%202%20February%202026.pdf"),
    ("2.4 GHz radio (TQi transmitter + receiver)", "2.4 GHz is licence-exempt, so no WPC import licence, but Customs can ask for an ETA (Equipment Type Approval) by self-declaration on the Saral Sanchar portal (needs an accredited test report + Rs 10,000 fee per model). Courier shipments of RTR cars with radios are sometimes held. Options: (a) FedEx broker confirms whether they clear it without ETA; (b) ask the seller to ship WITHOUT the transmitter (we use our own FlySky FS-i6X); the TQi receiver also talks back (telemetry), so it may still be queried.", "https://dot.gov.in/sites/default/files/Clarification%20irt%20Import%20of%20licensefree%20wireless%20equipment%20matter%20reg.pdf?download=1"),
    ("BIS / Toys QCO", "Toys (Quality Control) Order covers toys for children under 14. Traxxas Slash is labelled 14+ (Ubuy listing: 'Manufacturer recommended age 14 years and up'). Keep the box/manual page showing 14+ for the officer.", "https://www.ubuy.co.in/product/UCHLREXG0-slash-4x4-brushless-short-course-truck-orange"),
    ("Batteries", "We buy vehicle only (no LiPo). This keeps it a normal air shipment (no dangerous-goods surcharge).", ""),
    ("FedEx fees", "Disbursement fee: 2.5% of duties/taxes advanced, min Rs 500 (+GST). FedEx 10 kg Box import rate (5 Jan 2026): Zone A (UAE, SG) Rs 10,928; B (AU, HK, JP) Rs 14,353; C (USA, DE, AT, UK, CH) Rs 16,479; but the box is 40x33x26 cm and a boxed Slash (~60 cm long) does not fit, so normal IP weight rates apply (~10-11 kg volumetric).", "https://www.fedex.com/content/dam/fedex/international/rates/fedex-rates-box-ip-imp-en-in.pdf"),
    ("US export", "Value under US$2,500, EAR99 consumer item: no EEI filing needed. US sellers charge no sales tax on export.", ""),
    ("EU/UK/AU export", "Shipping outside the EU/UK/AU removes VAT/GST (AT 20%, DE 19%, UK 20%, AU 10%). Seller needs FedEx export proof (AWB).", ""),
]
for r in rows:
    cs.append(list(r))
for c in cs[1]:
    c.font = H; c.fill = HF
cs.column_dimensions["A"].width = 34; cs.column_dimensions["B"].width = 110; cs.column_dimensions["C"].width = 60
for row in cs.iter_rows(min_row=2):
    for c in row:
        c.alignment = Alignment(wrap_text=True, vertical="top")

wb.save(OUT)
print("saved", OUT)
