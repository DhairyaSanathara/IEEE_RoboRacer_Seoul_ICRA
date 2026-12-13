# Data for the RoboRacer chassis purchase workbook (13 Dec 2026).
# Prices are what the pages showed on 12-13 Dec 2026. None = not found / not shown.

R3 = "Report 3"
SD = "Seller doc 13 Dec"
NS = "New search 13 Dec"

# ---------------- FULL CHASSIS (one row per model + vendor offer) ----------------
# fields: id, option, partno, type, material, metal, L, W, H, wb, mass, drive, motor, kv, cells,
#         vendor, vtype, genuine, link, price, cur, ship_inr, duty, stock, spares_india, configB,
#         scores[rule,3d,cog,spares,time,cost,learn], notes, source
CHASSIS = [
 ["C01","Traxxas Slash 4x4 VXL HD","68386-4 (was 68086-4)","RTR","Plastic composite tub (6822)","No",568,296,193,324,2.64,"4WD","Velineon 3500 + VXL-3s",3500,3,
  "Cinerigs, Mumbai","India dealer (Traxxas locator)","Yes","https://cinerigs.in/product/traxxas-slash-4x4-vxl-heavy-duty-rc-truck/",58000,"INR",1500,0,"Sold out 13 Dec","Best (same dealer)","Yes: this IS the Config B donor",
  [5,4,3,5,5,4,2],"Report 3 option A, team decision PO-01. Exactly nominal rule size. Call +91 93722 16165 for backorder. Traxxas page no longer shows a price: model may be ending.",R3+" + "+SD],
 ["C02","Traxxas Slash 4x4 VXL HD","68386-4","RTR","Plastic composite tub","No",568,296,193,324,2.64,"4WD","Velineon 3500 + VXL-3s",3500,3,
  "Amazon.in (third-party importer)","India online","Check seller","https://www.amazon.in/Traxxas-Slash-4X4-VXL-HD/dp/B0DKLKMGWS",None,"INR",0,0,"Unknown","Good","Yes",
  [5,4,3,5,4,2,2],"Price not readable (Amazon blocks Claude). Grey-market risk; check seller and warranty.",SD],
 ["C03","Traxxas Slash 4x4 VXL HD","68386-4","RTR","Plastic composite tub","No",568,296,193,324,2.64,"4WD","Velineon 3500 + VXL-3s",3500,3,
  "Dollar Hobbyz (USA) via forwarder","Import","Yes","https://www.dollarhobbyz.com/collections/traxxas-4x4-vxl-sale/products/traxxas-68386-4-red-slash-4x4-vxl-hd-1-10-short-course-truck-rtr-red",439.95,"USD",9500,1.1,"Mostly sold out; US-only shipping","Good","Yes",
  [5,4,3,5,2,1,2],"Landed about Rs 1.05 lakh. India customs may refuse the TQi transmitter; BIS toy order risk. Not recommended.",SD],
 ["C04","Traxxas Slash 4X4 Brushless (VX3)","68454-4","RTR","Plastic composite Low-CG chassis","No",568,296,193,324,2.64,"4WD","Velineon VX3 ESC + V3200 motor",3200,3,
  "Cinerigs, Mumbai","India dealer (Traxxas locator)","Yes","https://cinerigs.in/product/traxxas-slash-4x4-vx3-brushless-rtr/",59000,"INR",1500,0,"Sold out 13 Dec","Good (check VX3 part numbers 6822X/7421X)","Yes, but bulkhead/tub numbers differ from VXL: check",
  [5,4,4,4,5,4,2],"Already Low-CG (no 7421 kit needed). Motor V3200 = 3200 KV (rchobbyshop listing): just above the ~3184 KV minimum at 100 A; VERIFY KV on the can. Same envelope and wheelbase as VXL.",SD+" + "+NS],
 ["C05","Traxxas Slash 4X4 Brushless (VX3)","68454-4","RTR","Plastic composite Low-CG chassis","No",568,296,193,324,2.64,"4WD","VX3 + V3200",3200,3,
  "Traxxas.com / US dealers via forwarder","Import","Yes","https://traxxas.com/slash-4x4-brushless-68454-4",429.95,"USD",9500,1.1,"Available in US","Good","Yes",
  [5,4,4,4,2,1,2],"Same transmitter/BIS/110% duty problem as any imported RTR.",NS],
 ["C06","Traxxas Slash 4x4 BL-2S HD","68154-4","RTR","Plastic composite tub","No",568,296,193,324,None,"4WD","BL-2s brushless (2S only ESC)",None,2,
  "Cinerigs, Mumbai","India dealer (Traxxas locator)","Yes","https://cinerigs.in/product/traxxas-slash-4-x-4-1-10-scale-brushless-short-course-truck-hd-kit/",48000,"INR",1500,0,"Sold out 13 Dec","Good","Yes",
  [4,4,3,5,5,5,2],"Cheapest genuine Slash 4x4. 2S-only ESC (we replace ESC with VESC anyway). Motor KV not confirmed: VERIFY before torque check.",SD],
 ["C07","Traxxas Slash 4x4 Ultimate","68077-4","RTR","Plastic composite tub","No",568,296,None,324,None,"4WD","Velineon 3500 + VXL-3s",3500,3,
  "MRC Hobbies, Mumbai","India online (not on Traxxas locator)","Claimed","https://mrchobbies.com/product/traxxas-slash-4x4-ultimate-green-edition",58000,"INR",1500,0,"Out of stock","Good","Yes",
  [5,4,3,5,4,4,2],"Older premium model; seller not on Traxxas dealer locator.",SD],
 ["C08","Traxxas Slash 4x4 BL-2S / Ultimate","68154-4 / 68077-4","RTR","Plastic composite tub","No",568,296,None,324,None,"4WD","varies",None,3,
  "Havoc Hobby","India online","Not claimed","https://havochobby.in/collections/traxxas",78423,"INR",0,0,"Sold out","Good","Yes",
  [4,4,3,5,3,2,2],"Rs 78,423 (BL-2S) / Rs 99,375 (Ultimate). Expensive.",SD],
 ["C09","Traxxas Slash 4x4 Platinum LCG","6804R","RTR","Plastic Low-CG reinforced monocoque (alu hubs only)","No",568,296,214,324,2.28,"4WD","Velineon 3500 + VXL-3s",3500,3,
  "Traxxas (back-ordered)","Import","Yes","https://beta.traxxas.com/6804r-slash-4x4-platinum",None,"USD",9500,1.1,"Back-ordered, older","Good","Yes",
  [5,4,4,3,3,3,2],"Report 3 option B, score 74. Rule-recommended chassis. Hard to buy.",R3],
 ["C10","Traxxas Ford Fiesta ST Rally VXL","74276-4","RTR","Plastic (Slash 4x4 LCG platform)","No",535,281,206,324,2.77,"4WD","Velineon 3500 + VXL-3s",3500,3,
  "Traxxas / F1TENTH BOM price","Import","Yes","https://traxxas.com/ford-fiesta-st-rally-vxl-74276-4",429.95,"USD",9500,1.1,"Check","Good (shares Slash 4x4 parts)","Yes",
  [5,2,3,4,4,4,1],"Report 3 option C, score 70. Most-used car at ICRA 2026 (14 of 29) but 21 mm ground clearance: marginal on 3D terrain.",R3],
 ["C11","Traxxas Ford Fiesta ST Rally (brushed)","74054-4","RTR","Plastic (Slash 4x4 LCG platform)","No",535,281,206,324,2.77,"4WD","Titan 12T 550 brushed + XL-5",None,3,
  "AMain Hobbies","Import","Yes","https://www.amainhobbies.com/traxxas-ford-fiesta-st-rtr-1-10-4wd-rally-car-tra74054-4/p696016",269.95,"USD",9500,1.1,"Discontinued","Good","Yes",
  [4,2,3,4,3,4,1],"Rule-named chassis. Brushed motor: torque rule needs a check; we would swap to Velineon + VESC.",R3],
 ["C12","Team plate chassis on Slash running gear (Config B)","RR27 rev D/E CP01-CP15","Own build (parts route)","6061-T6 3 mm bottom plate + CF decks (Report 3 rec.)","Yes",598,298,310,324,3.9,"4WD","Velineon 3500 (from donor Slash)",3500,3,
  "Our design + Indian waterjet/CNC vendor","Own build","n/a","https://github.com/DhairyaSanathara/IEEE_RoboRacer_Seoul_ICRA",59400,"INR",0,0,"After Slash is measured (V2 5 Feb)","Same Traxxas parts","This is Config B",
  [5,4,5,4,3,3,5],"Report 3 option D, score 83. Rs 59.4k parts route + plates Rs 12-20k. 598 x 298 x 310 mm with foam and mast, ~3.9 kg est. Must beat Config A in measured tests (V4 10 Mar).",R3],
 ["C13","Fully custom arms, uprights, suspension","own","Own design","Own","Yes",None,None,None,None,None,"4WD","n/a",None,None,
  "n/a","Own build","n/a","",None,"INR",0,0,"Not this season","None","n/a",
  [4,4,5,2,1,2,5],"Report 3 option E, score 65: a 2028 project.",R3],
 ["C14","Losi Tenacity TT Pro 4WD SCT","LOS03019V2","RTR","4 mm 6061-T6 aluminium plate","Yes",536,297,None,333,None,"4WD","Losi brushless (KV VERIFY)",None,3,
  "HobbyTown (USA)","Import","Yes","https://www.hobbytown.com/losi-tenacity-tt-pro-sct-rtr-1-10-4wd-brushless-short-course-truck-brenthel-los03019v2t1/p1356745",499.99,"USD",9500,1.1,"Mostly discontinued","Poor in India","n/a (different car)",
  [5,4,4,2,2,1,3],"Only aluminium-plate RTR in our size band. Landed ~Rs 1.1-1.2 lakh. Manual saved in folder.",SD],
 ["C15","Losi Tenacity DB Pro (desert buggy)","LOS03027T1","RTR","Aluminium (Tenacity Pro platform)","Yes",None,None,None,None,None,"4WD","Losi brushless",None,3,
  "Havoc Hobby","India online","Not claimed","https://havochobby.in/products/losi-loso3027t1-tenacity-1-10-db-pro-lucas-oil-4wd-desert-buggy-brushless-rtr-with-smart",63744,"INR",0,0,"Sold out","Poor","n/a",
  [3,4,4,2,3,3,3],"Width/length not checked: measure before considering.",SD],
 ["C16","Losi Tenacity SCT (non-Pro)","LOS03027","RTR","Plastic composite","No",None,None,None,None,None,"4WD","Losi brushless",None,3,
  "Havoc Hobby","India online","Not claimed","https://havochobby.in/collections/cars-models/products/losi-tenacity-sct-1-10scale-4wd-brushless-car",50000,"INR",0,0,"Sold out","Poor","n/a",
  [3,4,3,2,3,4,2],"Plastic; dims not checked.",SD],
 ["C17","Team Associated Pro4 SC10 RTR","ASC20530","RTR","Composite plastic","No",565,292,None,329,1.85,"4WD","Reedy brushless (KV VERIFY)",None,3,
  "Ubuy India (reshipper, duty incl.)","India online (reshipper)","Yes (US stock)","https://www.ubuy.co.in/productjp/4XI8J2Q00-team-associated-1-10-pro4-sc10-4-wheel-drive-short-course-truck-rtr-battery-charger-not-included-asc20530",62607,"INR",0,0,"Check","Poor in India","n/a (different car)",
  [5,4,3,2,3,3,2],"NEW option. Inside size band (565 x 292, wb 329). 3 sealed gear diffs. US price $339.99 (Trainz). Manual saved in folder.",NS],
 ["C18","Arrma Senton 4x4 223S BLX","ARA4303V4T2","RTR","Composite plastic","No",558,305,208,None,None,"4WD","Spektrum brushless (KV VERIFY)",None,3,
  "Amazon.in","India online","Check seller","https://www.amazon.in/ARRMA-BRUSHLESS-Battery-Included-ARA4303V4T2/dp/B0DN3R8BSQ",74206,"INR",0,0,"Listed (delivery shown)","Fair (Havoc Hobby stocks Arrma parts)","n/a (different car)",
  [5,4,3,3,4,2,2],"NEW option. 558 x 305 mm (V3 spec, AMain). In stock on Amazon.in but expensive; not a rule-named chassis; no F1TENTH mounts.",NS],
 ["C19","Tekno SCT410 2.0 kit (aluminium chassis)","TKR9500","Kit (no electronics)","4 mm machined aluminium chassis (7075 per review)","Yes",501.65,292.1,None,328.93,None,"4WD","none (add Velineon/3652SD)",None,4,
  "Tekno RC (USA)","Import","Yes","https://www.teknorc.com/shop/tkr9500-sct410-2.0-1-10th-4x4-short-course-truck-kit/",469.99,"USD",4000,0.5,"In stock (US)","Poor in India","n/a (different car)",
  [4,5,4,1,2,2,3],"NEW option. Race-grade metal chassis, 2-4S. Kit only: add motor, ESC, servo, radio, wheels, body. Stock length 501.65 mm < 511.2: needs bumper/foam to reach band. Instructions saved in folder.",NS],
 ["C20","Team Associated SC10 4x4 RTR","ASC7066","RTR","Composite modular","No",None,None,None,None,None,"4WD","brushless",None,3,
  "Ubuy India","India online (reshipper)","Yes","https://www.ubuy.co.in/product/1CODMXG06-team-associated-factory-team-sc10-4x4-rtrtruck-1-10-electric-econo-power-bearings",None,"INR",0,0,"Out of stock","Poor","n/a",
  [3,4,3,1,2,3,2],"Older model; out of stock.",NS],
 ["C21","Remo Hobby 1025 9EMU","1025","RTR","Plastic","No",568,296,195,None,None,"4WD","Remo brushless",None,2,
  "Alibaba / eBay","Import","Yes (Chinese brand)","https://www.alibaba.com/product-detail/1-10-Brushless-RC-Car-1025_1600102152988.html",217,"USD",4000,1.1,"Available","Poor","No: interfaces differ from Slash",
  [4,3,3,2,4,5,2],"Report 3 option F, score 67. Alibaba lists 568 x 296 x 195; eBay lists 560 x 345 with body. Measure width without body.",R3],
 ["C22","ZD Racing Thunder SC-10","SC-10","RTR","Plastic","No",540,300,None,None,None,"4WD","brushless",None,3,
  "(hard to buy)","Import","Yes (Chinese brand)","",None,"USD",0,0,"Hard to find","Poor","No",
  [4,3,3,1,2,4,2],"Passes size, old and hard to buy.","Master plan 9 Dec"],
 ["C23","ZD Racing DBX-10","DBX-10","RTR","Plastic","No",470,None,None,None,None,"4WD","brushless",None,3,
  "Daddy Drones (India)","India online","Yes","",34990,"INR",0,0,"Check","Poor","No",
  [1,3,3,2,4,5,1],"470-520 mm long: fails length.","Master plan 9 Dec"],
 ["C24","HSP 94170 Pro SCT","94170","RTR","Plastic","No",470,265,None,None,None,"4WD","brushless",None,3,
  "various","Import","Yes","",None,"USD",0,0,"Check","Poor","No",
  [1,2,2,2,4,5,1],"470 x 265 mm: fails length and width.","Master plan 9 Dec"],
 ["C25","Reely Deathwatcher EVO (touring, aluminium)","FS53113CEI / 1406735","ARR/RTR","Aluminium plate","Yes",420,195,135,260,1.275,"4WD","brushless",None,2,
  "digitec / Conrad","Import","Yes","https://www.digitec.ch/en/s1/product/reely-onroad-chassis-110-rc-modella-rtr-ready-to-run-rc-car-8477972",73.95,"CHF",3000,1.1,"Listed","Poor","No",
  [1,1,3,1,3,5,1],"On-road touring car, 10 mm clearance; fails length and width.",R3],
 ["C26","BFMC 2026 car (Car1, owned)","Odysiix build","Owned","Touring chassis","Mixed",443,194,None,260,None,"4WD","QuicRun Fusion SE 1800 KV",1800,2,
  "Owned","Owned","n/a","",0,"INR",0,0,"Owned","n/a","No",
  [1,1,3,3,5,5,2],"Test mule until 1 Feb 2027. Fails size band and torque rule.","Report 3 sec. 3"],
]

# ---------------- PARTS (one row per item + vendor offer) ----------------
# fields: id, category, item, partno, fits, qty, genuine, vendor, vtype, link, price, cur, ship_inr, duty, stock,
#         rule_rel, rule_chk, priority, po, datasheet, scores[fit,quality,cost,avail,support], notes, source
P = []
def p(*a): P.append(list(a))

CS="1 Chassis structure"; MF="2 Plate material and fabrication (Config B aluminium)"; DT="3 Drivetrain"; SU="4 Suspension and steering"
MO="5 Motor"; ES="6 ESC (motor controller)"; BA="7 Battery"; CH="8 Charger and LiPo safety"; RC="9 Radio and kill switch"
BU="10 Bumper and signature box"; SE="11 Sensors and encoders"; PW="12 Power electronics"; SV="13 Steering servo"; CO="14 Compute and cameras (owned, cost-cap only)"

p("P001",CS,"Slash 4x4 chassis tub","TRA6822","Slash 4x4 VXL (VX3 uses 6822X)",1,"Genuine Traxxas","Amazon.in","India online","https://www.amazon.in/TRA6822-Traxxas-6822-Slash-Chassis/dp/B002U5DSDE",3856,"INR",0,0,"Listed","Spare tub to keep Config A rebuildable","N/A","Should","","manuals/chassis_traxxas",[5,4,5,4,4],"MRP Rs 6,170. Check seller is genuine (Traxxas label).",SD)
p("P002",CS,"Slash 4x4 chassis tub","TRA6822","Slash 4x4 VXL",1,"Genuine Traxxas","Nankin Hobby (USA)","Import","https://nankinhobby.com/products/tra6822-chassis-for-slash-4x4",20,"USD",2850,0.5,"Listed","","N/A","Could","","",[5,4,3,2,4],"US$20 + shipping.",R3)
p("P003",CS,"Slash 4x4 chassis tub","TRA6822","Slash 4x4 VXL",1,"Genuine Traxxas","eBay cheapest to India","Import","https://www.ebay.com/sch/i.html?_nkw=traxxas+6822&LH_PrefLoc=2&_sop=15",17.99,"USD",2860,0.5,"Listed","","N/A","Could","","",[5,4,2,3,4],"US$17.99 + 30.10 shipping.",SD)
p("P004",CS,"Low-CG chassis conversion kit","TRA7421","Slash 4x4 VXL (not needed with VX3 68454-4)",1,"Genuine Traxxas","ADHD RC on eBay","Import","https://www.ebay.com/p/Traxxas-Chassis-Conversion-Kit-Low-CG-Slash-4x4-Tra7421/691268882",68,"USD",2610,0.5,"Listed","","N/A","Could","","",[4,4,2,3,4],"US$68 + 27.46 shipping. Skip if we buy the VX3.",R3+" + "+SD)
p("P005",CS,"STRC aluminium Slash 4x4 LCG chassis conversion","ST6822LCG v2","Slash 4x4",1,"Aftermarket (ST Racing Concepts)","LiveRC news (no seller)","Import","https://www.liverc.com/news/revised-slash-4x4-lcg-conversion-kit-from-st-racing-concepts/",109.99,"USD",0,0.5,"Discontinued","Only metal Slash chassis ever sold","N/A","Reject","","",[5,4,3,0,1],"No longer sold anywhere (0 eBay listings). Reason we make our own 6061 plate.",SD)
p("P006",CS,"GPM 6061-T6 motor plate for Slash 4x4 LCG","GPM","Slash 4x4 LCG",1,"Aftermarket (GPM)","eBay","Import","https://www.ebay.com/itm/404751069123",8.01,"USD",2000,0.5,"Listed","","N/A","Could","","",[3,3,4,3,2],"Cheap aluminium bolt-on; check fit on VX3.",R3)
p("P007",CS,"Aluminium bolt-ons for stock tub (tie bars, brace, motor mount)","various","Slash 4x4",1,"Aftermarket","eBay search (ships to India)","Import","https://www.ebay.com/sch/i.html?_nkw=slash+4x4+aluminum+chassis&LH_PrefLoc=2&_sop=15&LH_ItemCondition=1000",30,"USD",1900,0.5,"Listed","Stiffens Config A","N/A","Could","","",[3,3,3,3,2],"US$14-55 each + US$14-26 shipping.",SD)

p("P010",MF,"6061-T6 aluminium plate 3 mm (per kg)","6061-T6","CP01 bottom plate, CP03 motor mount, CP05 servo blocks",3,"Mill material, ask for test cert","IndiaMART suppliers","India online","https://m.indiamart.com/impcat/aluminium-plate-6061.html",500,"INR",300,0,"Listed","Config B metal chassis","N/A","Must","","",[5,3,5,5,3],"Rs 350-500/kg. 3 kg covers several plates. Report 3: 6061-T6 3 mm bottom plate.",NS)
p("P011",MF,"6061-T6 aluminium plate 3 mm (per kg)","6061-T6 2500x1250x3","Config B plates",3,"Mill material","Maharashtra Metal","India online","https://www.maharashtrametal.co.in/aluminium-plates.html",382,"INR",500,0,"Listed","","N/A","Should","","",[5,3,5,4,3],"Rs 382/kg, full sheets; ask for cut pieces.",NS)
p("P012",MF,"6061-T6 plate 3 mm, cut piece 300 x 300","01820","Trial/fit plates",1,"Retail","3D Printronics","India online","https://www.3dprintronics.com/products/aluminium-plate-3-mm-6061-t6-grade",880,"INR",100,0,"Listed","","N/A","Could","","",[4,3,4,5,3],"Rs 880 is the 100 x 100 size; larger sizes cost more. VERIFY size/price on page.",NS)
p("P013",MF,"Carbon fibre plate 3 mm 500 x 1000","CF 3K","CP02 top deck, CP08 electronics deck, CP15 bumper plate",1,"Unverified layup","IndiaMART (New Delhi)","India online","https://m.indiamart.com/impcat/carbon-fiber-sheet.html",2600,"INR",300,0,"Listed","","N/A","Should","","",[4,2,5,4,2],"Quality unverified; ask for layup/thickness tolerance.",R3)
p("P014",MF,"Carbon fibre plate 3 mm 500 x 500","CF 3K","Decks",1,"Retail","Robu.in","India online","https://robu.in/product-category/sheets/",3339,"INR",100,0,"Listed","","N/A","Should","","",[4,3,4,5,4],"Listing shows 500 x 500 x 2/3 mm from Rs 3,339: VERIFY thickness for that price.",NS)
p("P015",MF,"Carbon fibre plate 3 mm 500 x 500","CF 3K","Decks",1,"Retail","IndiaMART seller","India online","https://www.indiamart.com/proddetail/carbon-fiber-sheet-500mm-x-500mm-x-3mm-23385972188.html",6200,"INR",300,0,"Listed","","N/A","Could","","",[4,3,3,4,2],"",NS)
p("P016",MF,"DragonPlate EconomyPlate 3 mm 12 x 12 in","EconomyPlate","Benchmark only",1,"Genuine","DragonPlate (USA)","Import","https://dragonplate.com/economyplate-solid-carbon-fiber-sheet-3mm-x-12-x-12",96.58,"USD",2500,0.5,"Listed","","N/A","Could","","",[4,5,1,2,3],"US benchmark price.",R3)
p("P017",MF,"DragonPlate EconomyPlate 3 mm 24 x 48 in","EconomyPlate","Benchmark only",1,"Genuine","DragonPlate (USA)","Import","https://dragonplate.com/economyplate-solid-carbon-fiber-sheet-3mm-x-24-x-48-2",542.6,"USD",5000,0.5,"Listed","","N/A","Reject","","",[4,5,0,2,3],"Too expensive.",R3)
p("P018",MF,"Waterjet cutting service (per hour)","service","Cut 6061 plates from DXF",2,"Service","IndiaMART waterjet vendors (Ahmedabad listings)","India service","https://m.indiamart.com/impcat/waterjet-cutting-services.html",4500,"INR",0,0,"Listed","","N/A","Must","","",[5,3,4,4,3],"Rs 3,200-4,500 per hour listed. Get 2-3 quotes with our DXF (cad/dxf in folder).",R3)
p("P019",MF,"Vacuum bagging starter kit with pump","EC4 kit","Wet layup (not needed)",1,"Genuine","Easy Composites (UK)","Import","https://www.easycomposites.co.uk/vacuum-bagging-starter-kit",312.5,"GBP",4000,0.5,"Listed","","N/A","Reject","","",[2,4,1,2,3],"Report 3: no schedule dependency; covers only.",R3)
p("P020",MF,"Prepreg carbon starter kit (XC110)","XC110","Out-of-autoclave prepreg",1,"Genuine","Easy Composites (UK)","Import","https://www.easycomposites.co.uk/prepreg-carbon-fibre-starter-kit",192.5,"GBP",4000,0.5,"Listed","","N/A","Reject","","",[1,4,1,1,3],"Needs 120 C oven + freezer. Rejected for 2027.",R3)

p("P030",DT,"Front differential, complete (Pro-Built)","TRA6788","Slash 4x4 (FRONT; Report 3 had 6788/6789 swapped)",1,"Genuine Traxxas","Atlanta Hobby (USA)","Import","https://atlantahobby.com/products/diff-front-complete-4x4-6789",34.95,"USD",2400,0.5,"Listed","Crash spare","N/A","Should","","",[5,5,3,3,4],"URL says 6789 but the item is the front diff 6788 per HobbyTown. VERIFY part no. on page.",R3+" + "+SD)
p("P031",DT,"Front differential, complete (Pro-Built)","TRA6788","Slash 4x4 front",1,"Genuine Traxxas","eBay cheapest to India","Import","https://www.ebay.com/sch/i.html?_nkw=traxxas+6788+front+differential&LH_PrefLoc=2&_sop=15&LH_ItemCondition=1000",15.99,"USD",2990,0.5,"Listed","","N/A","Should","","",[5,5,3,3,4],"US$15.99 + 31.44 shipping.",SD)
p("P032",DT,"Rear differential, complete (Pro-Built)","TRA6789","Slash 4x4 rear",1,"Genuine Traxxas","HobbyTown (USA)","Import","https://www.hobbytown.com/traxxas-slash-4x4-parts/c40347",34.95,"USD",2400,0.5,"Check","","N/A","Should","","",[5,5,3,3,4],"Price assumed same as 6788: VERIFY.",SD)
p("P033",DT,"Front differential housing","TRA6881","Slash 4x4",1,"Genuine Traxxas","Vortex Hobbies (USA)","Import","https://vortexhobbies.com/traxxas-housings-differential-front-tra6881-p-814.html",None,"USD",2400,0.5,"Listing only","","N/A","Could","","",[5,5,2,2,4],"Price not captured.",R3)
p("P034",DT,"HD front driveshaft (each)","TRA6851X","Slash 4x4",2,"Genuine Traxxas","Adrenaline RC (USA)","Import","https://www.adrenalinercracing.com/products/traxxas-heavy-duty-front-driveshaft-assembly",10,"USD",2400,0.5,"Listed","Crash spare","N/A","Should","","",[5,5,4,3,4],"US$10 may be clearance: VERIFY.",R3)
p("P035",DT,"HD rear driveshaft (each)","TRA6852X","Slash 4x4",2,"Genuine Traxxas","Adrenaline RC (USA)","Import","https://www.adrenalinercracing.com/products/traxxas-6852x-hd-rear-driveshaft-assembly",10,"USD",2400,0.5,"Listed","","N/A","Should","","",[5,5,4,3,4],"",R3)
p("P036",DT,"HD rear driveshaft (each)","TRA6852X","Slash 4x4",2,"Genuine Traxxas","eBay cheapest to India","Import","https://www.ebay.com/sch/i.html?_nkw=traxxas+6852X&LH_PrefLoc=2&_sop=15&LH_ItemCondition=1000",11.49,"USD",1340,0.5,"Listed","","N/A","Should","","",[5,5,4,3,4],"US$11.49 + 14.12 shipping.",SD)
p("P037",DT,"Steel-spline CV driveshafts, front (pair)","TRA6851R","Slash 4x4",1,"Genuine Traxxas","Hobby City (AU)","Import","https://hobby-city.com.au/products/traxxas-6851r-2x-driveshafts-front-steel-spline-constant-velocity",None,"AUD",2400,0.5,"Listing only","","N/A","Could","","",[5,5,2,2,4],"",R3)
p("P038",DT,"Steel-spline CV driveshafts, front (pair)","TRA6851R","Slash 4x4",1,"Genuine Traxxas","eBay cheapest to India","Import","https://www.ebay.com/sch/i.html?_nkw=traxxas+6851R&LH_PrefLoc=2&_sop=15&LH_ItemCondition=1000",69.95,"USD",2320,0.5,"Listed","","N/A","Could","","",[5,5,1,3,4],"US$69.95 + 24.47.",SD)

p("P050",SU,"Suspension arms L/R","TRA3655X","Slash 4x4, Rally, Stampede 4x4",2,"Genuine Traxxas","RC Superstore (USA)","Import","https://rcsuperstore.com/traxxas-suspension-arms-for-slash-4x4-stampede-rustler-rally-xo-1",10,"USD",2400,0.5,"Out of stock","Crash spare","N/A","Should","","",[5,5,4,1,4],"",R3)
p("P051",SU,"RPM arms front/rear (black)","RPM80702","Slash 4x4",2,"Aftermarket (RPM, real brand)","HobbyTown (USA)","Import","https://www.hobbytown.com/traxxas-slash-parts-cars-trucks/c40344",11.99,"USD",2400,0.5,"Backorder","","N/A","Could","","",[5,4,4,2,3],"Tougher than stock.",SD)
p("P052",SU,"RPM arms front/rear (black)","RPM80702","Slash 4x4",2,"Aftermarket (RPM)","Vortex Hobbies (USA)","Import","https://vortexhobbies.com/rpm-front-rear-arms-for-traxxas-slash-4x4-and-rustler-4x4-blac-rpm80702-p-40073.html",None,"USD",2400,0.5,"Listing only","","N/A","Could","","",[5,4,2,2,3],"",R3)
p("P053",SU,"Steering blocks L/R, 6061-T6 aluminium","TRA6837R","Slash 4x4",1,"Genuine Traxxas","Vortex Hobbies (USA)","Import","https://vortexhobbies.com/traxxas-steering-blocks-6061-aluminum-left-right-tra6837r-p-68887.html",26.95,"USD",2400,0.5,"Listed","","N/A","Could","","",[5,5,3,3,4],"",R3)
p("P054",SU,"Steering blocks L/R (stock)","TRA6837","Slash 4x4",1,"Genuine Traxxas","eBay cheapest to India","Import","https://www.ebay.com/sch/i.html?_nkw=traxxas+6837&LH_PrefLoc=2&_sop=15&LH_ItemCondition=1000",8.15,"USD",1330,0.5,"Listed","","N/A","Should","","",[5,5,4,3,4],"US$8.15 + 14.02.",SD)
p("P055",SU,"Caster blocks, aluminium","TRA6832X","Slash 4x4",1,"Genuine Traxxas","Walmart (USA)","Import","https://www.walmart.com/ip/TRA6832X-Traxxas-Caster-Blocks-Aluminum-Blue-4X4-TRA6832X/37287779",None,"USD",2400,0.5,"Listing only","","N/A","Could","","",[5,5,2,2,4],"",R3)
p("P056",SU,"Suspension pin set, front and rear","TRA6834","Slash 4x4",1,"Genuine Traxxas","Big Boys With Cool Toys (CA)","Import","https://www.bigboyswithcooltoys.ca/products/tra6834-suspension-pin-set-complete-front-and-rear",None,"CAD",2400,0.5,"Listing only","","N/A","Should","","",[5,5,2,2,4],"",R3)
p("P057",SU,"GTR long shocks, hard-anodised (pair, no springs)","TRA7461X","Slash/Rustler/Stampede 4x4",2,"Genuine Traxxas","Atlanta Hobby (USA)","Import","https://atlantahobby.com/products/shocks-gtr-long-hard-anodized-ptfe-coated-bodies-with-tin-shafts-assembled-2-without-springs",36.95,"USD",2400,0.5,"Listed","","N/A","Could","","",[5,5,3,3,4],"Upgrade, not needed for Config A.",R3)
p("P058",SU,"GTR XX-Long Ti-Nitride shocks (pair)","TRA7462","Slash 4x4",2,"Genuine Traxxas","HobbyTown (USA)","Import","https://www.hobbytown.com/traxxas-slash-4x4-parts/c40347",36.95,"USD",2400,0.5,"Check","","N/A","Could","","",[4,5,3,2,4],"",SD)

p("P070",MO,"Velineon 3500 KV sensorless 540","TRA3351R","Slash 4x4 VXL (in the box)",1,"Genuine Traxxas","In Slash 4x4 VXL box (PO-01)","Included","https://traxxas.com/3351r-velineon-3500-kv-brushless-motor",0,"INR",0,0,"With car","Torque: 3500 KV >= ~3184 KV minimum; cap motor current in VESC","PASS","Must","PO-01","datasheets/motor_esc",[5,5,5,4,5],"Rule-recommended motor. ~96 A reaches the torque cap (textbook Kt), so set VESC motor current limit.",R3)
p("P071",MO,"Velineon 3500 KV (spare)","TRA3351R","Slash 4x4",1,"Genuine Traxxas","Amazon.in","India online","https://www.amazon.in/Traxxas-Velineon-Brushless-Motor-3500Kv/dp/B00XWTXOCC",20382,"INR",0,0,"Listed, delivery 14-16 Dec","","PASS","Could","","datasheets/motor_esc",[5,5,2,5,5],"Spare only after V4.",NS)
p("P072",MO,"Velineon 3500 KV (spare)","TRA3351R","Slash 4x4",1,"Genuine Traxxas","Desertcart India (duty incl.)","India online (reshipper)","https://www.desertcart.in/products/23283058-velineon-3500-brushless-motor-3500kv",16108,"INR",0,0,"In stock","","PASS","Could","","",[5,5,3,4,4],"",NS)
p("P073",MO,"Hobbywing EZRUN 3652SD G3 3300 KV sensored","HWA30402603","540-size, 1/10 SCT; 3.175 mm shaft",1,"Genuine Hobbywing","Hobbywing Direct (USA)","Import","https://www.hobbywingdirect.com/products/ezrun-3652-g3-motor",65.99,"USD",2400,0.5,"Listed","3300 KV >= ~3184 KV minimum (thin margin): PASS with current limit","PASS","Could","","",[4,5,4,3,4],"Mentor suggestion: sensored = smooth start on ramps. Evaluate in Phase 4.",R3+" + "+NS)
p("P074",MO,"Hobbywing EZRUN MAX10 G2 80 A + 3652SD 3300 KV combo","HWI38020346","Sensored combo (ESC has no current-limit proof)",1,"Genuine Hobbywing","Hobby Pros Depot (CA)","Import","https://www.hobbyprosdepot.com/product-p/hwi38020346.htm",189.98,"CAD",2400,0.5,"Listed","ESC current limit not provable: prefer VESC","CHECK","Could","","",[3,4,3,3,4],"Only if we drop VESC; organisers recommend VESC.",NS)
p("P075",MO,"Hobbywing QuicRun Fusion SE 1800 KV (owned, Car1)","30404317","Crawler FOC combo",1,"Genuine Hobbywing","Owned / Lindinger (EU)","Owned","https://lindinger.at/en/CARS-BOATS/CAR-TRUCK-POWERPLANTS/Motor-Combos/HOBBYWING-Quicrun-Fusion-SE-for-Rock-Crawler-1800kV/9794440",84.99,"EUR",0,0,"Owned","1800 KV: ~0.46 N.m at 100 A, no current-limit setting","FAIL","Reject","","datasheets/motor_esc",[1,4,5,5,3],"Car1 only. Fails torque rule unless current < ~49 A, which this ESC cannot be set to.",R3)

p("P080",ES,"Trampa VESC 6 MkVI (80 A cont / 120 A burst, 3S-12S)","VESC6-MkVI","Race ESC; f1tenth/vesc ROS driver",1,"Genuine Trampa","Trampa Boards (UK)","Import","https://trampaboards.com/vesc-6-mkvi--trampa-gives-you-maximum-power-p-34848.html",185,"GBP",2500,0.3,"Listed","Programmable motor current limit = how we prove torque compliance","PASS","Must","PO-02","",[5,5,3,3,5],"GBP 185 ex VAT (US$249.75). Report 3 allocation Rs 23-30k. Order after organiser torque reply (latest 10 Jan). Duty % is an estimate: VERIFY.",R3+" + "+NS)
p("P081",ES,"Flipsky Mini FSESC 4.20 50 A","FSESC4.20","Bench/lab VESC only",1,"Flipsky","Flipsky (CN)","Import","https://flipsky.net/products/mini-fsesc4-20-50a-with-anodized-heat-sink",72,"USD",1500,0.3,"Listed","50 A cont. too low for race","CHECK","Could","","",[3,3,4,3,3],"Not for a race/fallback car.",R3)
p("P082",ES,"Flipsky Mini FSESC 6.7 PRO 70 A","FSESC6.7PRO","4S minimum",1,"Flipsky","Flipsky (CN)","Import","https://flipsky.net/products/mini-fsesc6-7-pro-70a",57,"USD",1500,0.3,"Listed","Needs 4S (14 V min): does not run on our 3S","FAIL","Reject","","",[1,3,5,3,3],"Reject unless we move to 4S.",R3)
p("P083",ES,"Flipsky Mini V6 MK5 VESC with power button","Mini V6 MK5","Small VESC, India stock",1,"Flipsky","Technobotix (India)","India online","https://www.technobotix.in/products/flipsky-mini-v6-mk5-vesc-with-power-button/1781252000000067291",10249,"INR",100,0,"Listed","VERIFY current rating and 3S support","CHECK","Could","","",[3,3,4,5,3],"India-stock backup/bench VESC. VERIFY specs before buying.",NS)
p("P084",ES,"Flipsky 75100 Pro V2.0 (VESC based)","75100 Pro V2","Large e-skate VESC",1,"Flipsky","IndiaMART (Bhusawal)","India online","https://www.indiamart.com/proddetail/flipsky-75100-pro-v2-0-based-on-vesc-2854023601562.html",13499,"INR",300,0,"Listed","Size/weight large for 1/10; VERIFY min voltage","CHECK","Could","","",[2,3,4,4,3],"",NS)

p("P090",BA,"3S 5200 mAh 45C hardcase LiPo (Pro-Range)","SKU 1219039","Slash battery bay (check 139 x 47 x 26 fit)",1,"Pro-Range","Robu.in","India online","https://robu.in/product/orange-5200mah-3s-45c-11-1-v-hard-case-lithium-polymer-battery-pack-li-po/",4839,"INR",100,0,"In stock","Drive pack <= 4S","PASS","Must","PO-03","",[4,3,5,5,4],"Report 3 PO-03 (~Rs 4,779), 1 now + 2 more later (full programme). Check dimensions and connector (XT60/Deans).",R3+" + "+NS)
p("P091",BA,"HRB 3S 5000 mAh 50C LiPo","HRB 3S 5000","Slash bay (155 x 48 x 24 per maker)",3,"HRB","Indian Robo Store","India online","https://indianrobostore.com/",5899,"INR",100,0,"Listed","","PASS","Should","","",[3,3,4,4,3],"155 mm long: may not fit 139 mm bay. VERIFY.",NS)
p("P092",BA,"Traxxas 2872X 3S 5000 mAh 25C iD","TRA2872X","Slash bay 139 x 47 x 26",3,"Genuine Traxxas","Traxxas / Vortex (USA)","Import","https://vortexhobbies.com/traxxas-5000mah-111v-25c-lipo-tra2872x-p-143943.html",79.95,"USD",3000,0.5,"Listed","","PASS","Could","","",[5,5,2,2,4],"LiPo shipping by air is restricted. UN38.3 papers needed to fly to Seoul.",R3)
p("P093",BA,"Spektrum 3S 5000 mAh 30C Smart G2 hardcase","SPMX53S30H5","",3,"Genuine Spektrum","Amazon.in","India online","https://www.amazon.in/",16929,"INR",0,0,"Listed","","PASS","Reject","","",[3,5,1,4,4],"Too expensive.",NS)
p("P094",BA,"Traxxas 2889X 4S 5000 mAh","TRA2889X","",1,"Genuine Traxxas","Walmart (USA)","Import","https://www.walmart.com/ip/Traxxas-2889X-14-8V-5000mAh-4-Cell-LiPo-Long-Battery/241227018",None,"USD",3000,0.5,"Listing only","4S = rule maximum","PASS","Reject","","",[2,5,1,2,4],"Report 3: 4S not needed (torque cap).",R3)

p("P100",CH,"SkyRC T100 2 x 50 W dual balance charger","SK-100151","2 packs at once",1,"Genuine SkyRC","Robu.in","India online","https://robu.in/product/skyrc-t100-5a-2x50w-dual-balance-charger/",4959,"INR",100,0,"Listed","Safety","N/A","Must","PO-05","manuals/charger",[5,5,5,5,4],"Report 3 PO-05 (~Rs 5,366). Manual link in Links sheet.",R3+" + "+NS)
p("P101",CH,"SkyRC T100 2 x 50 W dual balance charger","SK-100151","",1,"Genuine SkyRC","Indian Robo Store","India online","https://indianrobostore.com/product/skyrc-t100-5a-2x50w-dual-balance-charger",None,"INR",100,0,"Listed","","N/A","Could","","",[5,5,3,4,4],"Price not captured.",NS)
p("P102",CH,"LiPo safe bag / fire box","generic","Charging and storage",2,"Generic","Robu.in / Amazon.in","India online","https://robu.in/",600,"INR",100,0,"Listed","Mandatory safety item (Report 3)","N/A","Must","PO-07","",[4,3,5,5,3],"Price is an estimate: VERIFY.",R3)

p("P110",RC,"FlySky FS-i6X transmitter + FS-iA10B receiver","FS-i6X","RC driving + kill channel to STM32/VESC",1,"Genuine FlySky","Robu.in","India online","https://robu.in/product/flysky-fs-i6x-2-4ghz-10ch-afhds-2a-rc-transmitter-with-fs-ia10b-2-4ghz-10ch-receiver/",6499,"INR",100,0,"Listed","Remote kill-switch is mandatory","PASS","Must","PO-04","",[5,4,5,5,4],"Report 3 PO-04 lists FS-iA6B; robu bundle comes with FS-iA10B (also fine, iBus).",R3+" + "+NS)
p("P111",RC,"FlySky FS-i6X + FS-iA10B","FS-i6X","",1,"Genuine FlySky","Robocraze","India online","https://robocraze.com/products/fly-sky-fs-i6x-2-4ghz-6ch-afhds-2a-rc-transmitter-with-fs-ia10b-2-4ghz-10ch-receiver",8399,"INR",100,0,"Listed","","PASS","Could","","",[5,4,3,5,4],"",NS)
p("P112",RC,"FlySky FS-iA6B receiver (spare / 2nd car)","FS-iA6B","",1,"Genuine FlySky","Robu.in","India online","https://robu.in/product/fly-sky-fs-ia6b-rf-2-4ghz-6ch-ppm-output-ibus-port-receiver/",1599,"INR",100,0,"In stock","","PASS","Should","","",[5,4,5,5,4],"",NS)
p("P113",RC,"433 MHz 1-ch relay module with remote","generic","Secondary e-stop helper only",1,"Generic","Robu.in","India online","https://robu.in/product/433mhz-5v-1-channel-relay-module-wireless-remote-control-switch-without-battery/",429,"INR",100,0,"In stock","Not a substitute for RC-channel kill + VESC cut","CHECK","Could","PO-07","",[2,2,5,5,2],"Optional. Kill chain per Report 5: RC channel -> STM32 -> VESC, 100 ms deadman.",NS)

p("P120",BU,"Traxxas foam body bumper (Rally/LCG Slash)","TRA7436","Rule-named example",1,"Genuine Traxxas","Power Hobby (USA)","Import","https://www.powerhobby.com/products/traxxas-7436-body-bumper-foam-1-10-rally-vxl",6,"USD",1500,0.5,"In stock","Only 23 mm thick: alone it FAILS the >= 5 cm rule","FAIL","Reject","","",[2,5,4,3,4],"195 x 23 mm. Needs stacking or custom foam.",R3+" + "+NS)
p("P121",BU,"Front skid plate / foam bumper mount","TRA7437","Slash 4x4 / Rally",1,"Genuine Traxxas","Nankin Hobby (USA)","Import","https://nankinhobby.com/products/tra7437-front-skid-plate-foam-bumper-mount-for-rally-slash-4x4",6,"USD",1500,0.5,"Listed","Mount so the bumper never falls off","PASS","Should","","",[5,5,4,3,4],"Or our CP15 bumper plate.",R3)
p("P122",BU,"EVA foam sheet 50 mm, 1200 x 1800","EVA 50","Custom soft bumper 55 x 200 x 40 (rev D FOAM)",1,"Generic","Kampun Polymers via IndiaMART","India online","https://www.indiamart.com/proddetail/50-mm-eva-foam-sheet-22793119233.html",1298,"INR",500,0,"Listed","Soft front bumper >= 5 cm","PASS","Must","","",[5,3,5,4,3],"One sheet makes many bumpers + spares.",NS)
p("P123",BU,"EVA foam 50 mm, 1 x 1 ft","EVA 50","Small quantity",2,"Generic","Amazon.in","India online","https://www.amazon.in/eva-foam-sheet-50mm/s",249,"INR",0,0,"Listed","Soft front bumper >= 5 cm","PASS","Should","","",[5,3,5,5,3],"Quick buy for Config A.",NS)
p("P124",BU,"PVC foam board 3 mm matte white (signature box panels)","Forex/Sintra","CP11c-f, 12 x 12 cm box from 10-30 cm height",1,"Generic","Local sign/print shop","India local","",400,"INR",0,0,"Local","Signature box 12 x 12 cm at 10-30 cm","PASS","Must","","",[5,3,5,5,3],"Estimate: VERIFY locally.","Rev D parts list")

p("P130",SE,"Hall two-channel magnetic encoder","SKU 300738","Wheel speed (centre shaft / rear wheels)",1,"Generic","Robu.in","India online","https://robu.in/product-tag/hall-effect-encoder/",471,"INR",100,0,"Listed","Must be on hardware list","N/A","Should","PO-06","",[3,3,5,5,3],"PO-06 encoder set total Rs 5-8k incl. magnets/hub.",R3+" + "+NS)
p("P131",SE,"AS5600 magnetic angle encoder (Seeed Grove)","AS5600","Alternative encoder",1,"Seeed","Robu.in","India online","https://robu.in/product/seeedstudio-grove-12bit-magnetic-rotary-position-sensor-as5600/",749,"INR",100,0,"In stock","","N/A","Could","PO-06","",[3,4,4,5,4],"Absolute angle; slower than quadrature hall at high rpm.",NS)

p("P140",PW,"DFRobot DFR0946 buck-boost 6-35 V in, 5 A","DFR0946","19 V rail for Jetson from 3S",1,"DFRobot","DFRobot","Import","https://www.dfrobot.com/product-2539.html",8.9,"USD",1500,0.3,"Listed","","N/A","Could","","",[4,4,5,3,4],"",R3)
p("P141",PW,"F1TENTH powerboard (Ambimat)","Powerboard","Original F1TENTH board",1,"Ambimat","F1TENTH BOM","Import","https://docs.google.com/spreadsheets/d/1WT-UdjLTnyrb7CvHcuCxKLnRIN8DWroQ/edit",125,"USD",2000,0.3,"Check","","N/A","Could","","",[4,4,2,2,4],"",R3)
p("P142",PW,"CTU open-source F1TENTH powerboard (fabricate)","open design","Race configuration (Phase 4)",1,"Open source","Fabricate (JLCPCB etc.)","Own build","https://antoninpvr.github.io/hardware/f1tenth_powerboard",6000,"INR",0,0,"Design available","","N/A","Could","","",[4,3,3,3,3],"Report 3: Rs 6-12k if BFMC board fails validation.",R3)

p("P150",SV,"SRT DL3017 LV digital servo 17 kg.cm (owned)","DL3017 LV","Carry-over from Car1",1,"SRT","Wheelspin Models (UK)","Owned","https://wheelspinmodels.co.uk/i/srt-dl3017-lv-digital-servo-372826/",14.39,"GBP",0,0,"Owned","Use 6 V BEC setting","N/A","Must","","",[4,4,5,5,3],"Check servo-saver spline and mount on Slash.",R3)
p("P151",SV,"Traxxas 2075 digital waterproof servo (stock)","TRA2075","Comes in Slash",1,"Genuine Traxxas","In Slash box","Included","https://traxxas.com/2075-digital-waterproof-servo",0,"INR",0,0,"With car","","N/A","Should","PO-01","",[5,4,5,4,4],"125 oz-in. Keep as spare.",NS)

p("P160",CO,"Jetson Orin Nano 8 GB Super (owned)","945-13766","Main computer",1,"NVIDIA","SparkFun 22098 (retail for cost list)","Owned","https://docs.nvidia.com/jetson/orin-nano-devkit/user-guide/latest/quick_start.html",249,"USD",0,0,"Owned","All race computation onboard","PASS","Must","","datasheets/compute",[5,5,5,5,5],"Counts toward ~US$5,000 cost cap at retail.",R3)
p("P161",CO,"Intel RealSense D435i (owned)","D435i","Front depth camera + IMU",1,"Intel","F1TENTH BOM retail","Owned","https://f1tenth.readthedocs.io/en/main/getting_started/build_car/bom.html",334,"USD",0,0,"Owned","Cameras unlimited","PASS","Must","","datasheets/camera",[5,5,5,5,5],"Counts toward cost cap.",R3)
p("P162",CO,"STM32 NUCLEO-F401RE (owned)","NUCLEO-F401RE","Low-level control",1,"ST","Owned","Owned","",15,"USD",0,0,"Owned","","N/A","Must","","datasheets/mcu_stm32",[5,5,5,5,5],"",R3)

# ---------------- Config B: aluminium/own plate chassis ----------------
CONFIGB = [
 # part, name, replaces (stock), rev D material, Report 3 recommended, thickness, process, vendor route, est cost INR, notes
 ["CP01","Bottom plate (main chassis)","6822 tub (moulded composite)","CF 3K 3.0 mm (alt 6061-T6 4 mm)","6061-T6 3.0 mm with weight pockets","3","Waterjet or CNC + countersinks","Waterjet vendor (P018) from 6061 (P010)",3500,"260 x 164 mm plate (rev D). ~345 g before pockets. Same Slash bulkhead/skid hole pattern: measure the stock tub first."],
 ["CP02","Top deck / upper brace","6823 bulkhead tie bars F+R","CF 3K 2.5 mm","CF 2.5-3 mm cured sheet","2.5","CNC router (not laser)","CF sheet (P013/P014) + CNC shop",1500,"Closes the box beam (57 mm separation)."],
 ["CP03","Motor mount, L bracket","Stock motor mount","6061-T6 (or 7075-T6)","7075-T6","-","CNC milled, 2 setups","CNC job shop",2500,"Bearing seat 15 H7 for 5119 slipper-shaft bearing."],
 ["CP05a","Servo mount blocks (x2)","Stock servo mounts","6061-T6","7075-T6","-","CNC milled","CNC job shop",1500,"Standard servo 20 mm wide."],
 ["CP06","Battery hold-down strap","5827 battery hold-down","CF 2.0 mm","CF or 6061 2 mm","2","CNC routed","CF sheet",300,""],
 ["CP08","Electronics deck","F1TENTH-style platform deck","CF 3.0 mm","CF 2.5-3 mm","3","CNC routed","CF sheet",1200,"Jetson carrier 86 x 58 / 92 x 58 holes: VERIFY with carrier."],
 ["CP09","Camera mast","-","7075-T6 6 mm","7075 or CF, light","6","CNC milled","CNC job shop",2000,"Rigid IMU+camera structure (team decision: no isolation)."],
 ["CP11","Signature box (floor, top, panels, posts)","-","CF 2 mm + PVC foam + 8 x 8 posts","G10/FR4 or PVC foam","2","CNC + knife","Local",800,"Must fill 12 x 12 cm at every plane 10-30 cm above ground."],
 ["CP14","Encoder sensor bracket","-","PA12/PETG printed","Printed PA-CF","-","3D print","In-house",100,""],
 ["CP15","Front bumper plate","7437 skid/bumper mount","CF 3.0 mm","CF or Al with EVA","3","CNC routed","CF sheet",500,"Carries >= 5 cm EVA foam; must never fall off."],
]
GEOM = [  # stock Slash geometry to keep identical on the aluminium chassis
 ["Wheelbase","324 mm","Traxxas 68386-4 spec","Keep identical (same arms, bulkheads, centre shafts)"],
 ["Track width","296 mm","Traxxas spec","Set by arms/hubs: unchanged"],
 ["Overall length / width","568 x 296 mm (stock)","Traxxas spec","Rule band 511.2-624.8 x 266.4-325.6 mm with bumper fitted"],
 ["Ground clearance","72 mm (stock tub)","Traxxas spec","Plate must not lower it below ~60 mm for 3D terrain: VERIFY"],
 ["Battery bay","139 x 47 x 26 mm pack (2872X)","Report 3","Keep a 3S hardcase bay; adjustable rail"],
 ["Centre driveshaft line","from 6822 tub","MEASURE","Measure on the bought Slash before V2 (5 Feb)"],
 ["Bulkhead / skid bolt pattern","from 6822 tub","MEASURE","Copy exactly: caliper + scan of tub"],
 ["Gear ratio","11.82:1 internal, 32 pitch","Traxxas spec","Same transmission"],
 ["Height limit","<= 400 mm at all times","Rules","Rev D 310 mm with mast"],
 ["Mass","<= 5 kg fully equipped","Rules","Rev D est. ~3.9 kg"],
]

CHECKS = ["Stock confirmed with vendor","Price/quote in writing","Genuine (dealer locator / brand)","Part number matches our model (VXL vs VX3)","Dimensions measured / datasheet checked","Rule check done (size, torque, battery)","Datasheet/manual saved in folder","Team approved","Mentor (Samarth) approved","Ordered (PO no.)"]
FINALISTS = ["C01 Slash 4x4 VXL HD @ Cinerigs","C04 Slash 4X4 VX3 68454-4 @ Cinerigs","C12 Own 6061 plate chassis (Config B)","P080 VESC 6 MkVI","P090 3S 5200 hardcase LiPo","P110 FlySky FS-i6X","P100 SkyRC T100","P122 EVA 50 mm bumper foam","P010 6061-T6 plate","P018 Waterjet cutting"]

PO = [
 ["PO-01","Traxxas Slash 4x4 VXL 68386-4 (incl. Velineon 3500) - or VX3 68454-4","Now, after stock and model confirmation","58,000-62,000","C01 / C04"],
 ["PO-02","Trampa VESC 6 MkVI","After organiser torque reply; latest 10 Jan","23,000-30,000","P080"],
 ["PO-03","3S 5000-5200 mAh hardcase LiPo","After connector and compartment check","4,500-5,500","P090"],
 ["PO-04","FlySky FS-i6X + receiver","Now","7,000-12,000","P110"],
 ["PO-05","SkyRC T100 charger (if no suitable charger owned)","Now","5,000-9,000 with LiPo bag","P100"],
 ["PO-06","Hall encoder set (board, magnets, hub)","With the wiring design","5,000-8,000 with e-stop and wiring","P130"],
 ["PO-07","RC-controlled e-stop switch + LiPo bag","Now","in the two lines above","P102 / P113"],
]

# ---------------- INDIA ALTERNATIVES (added 13 Dec 2026, evening) ----------------
# Sd asked for every genuine alternative that is available in India. Sellers checked 13 Dec:
# Cinerigs/The Stockist (Mumbai), Havoc Hobby (Bengaluru), MRC Hobbies, CrazyRC.in, Daddy Drones, Ubuy India.
# Amazon.in blocks Claude's browsers (C02/C18 rows unverified). Ubuy prices EXCLUDE shipping and customs
# (page text "Excluding Shipping & Custom charges"): duty here = 110% estimate (HS 9503: BCD 70% + SWS + IGST 18%), VERIFY at checkout.
IN = "India search 13 Dec"
CHASSIS += [
 ["C27","Traxxas Slash 4X4 Brushless (VX3)","68454-4","RTR","Plastic composite Low-CG chassis","No",568,296,193,324,2.64,"4WD","VX3 ESC + Velineon V3200",3200,3,
  "Ubuy India (US store, imported)","India online (importer)","Yes (Traxxas, US stock)","https://www.ubuy.co.in/product/UCHLREXG0-slash-4x4-brushless-short-course-truck-orange",51207,"INR",3000,1.1,"In stock (Ubuy, 13 Dec)","Good (Slash parts)","Yes (same 68454 platform)",
  [5,4,4,4,3,3,2],"SAME CAR as backup C04, IN STOCK via Ubuy India. Listed Rs 51,207 excl. shipping + customs; landed est. ~Rs 1.1 lakh at 110% duty. Customs may hold the 2.4 GHz transmitter: ask Ubuy before paying. Model 68454-4 confirmed on the page.",IN],
 ["C28","Traxxas Ford Fiesta ST Rally BL-2S","74154-4","RTR","Plastic (Slash 4x4 LCG platform)","No",535,281,206,324,2.77,"4WD","BL-2S ESC + 3300 KV brushless",3300,2,
  "Ubuy India (US store, imported)","India online (importer)","Yes (Traxxas, US stock)","https://www.ubuy.co.in/product/IITKPQDRC-ford-fiesta-st-rally-1-10-scale-4x4-rally-car",45186,"INR",3000,1.1,"In stock (Ubuy, 13 Dec)","Good (Slash 4x4 LCG parts)","Yes (Slash 4x4 LCG running gear)",
  [4,3,4,4,3,3,2],"Rule-named rally car on the Slash 4x4 LCG platform. Same 324 mm wheelbase, narrower (281). 2S-only ESC (we fit VESC anyway). Listed excl. shipping + customs.",IN],
 ["C29","Traxxas Ford Fiesta ST Rally VXL","74276-4","RTR","Plastic (Slash 4x4 LCG platform)","No",535,281,206,324,2.77,"4WD","Velineon 3500 + VXL-3s",3500,3,
  "CrazyRC (India)","India dealer (pre-order)","Yes","https://crazyrc.in/products/ford-fiesta-st-rally-vxl",83299,"INR",0,0,"Pre-order 4-8 weeks","Good","Yes (Slash 4x4 LCG running gear)",
  [5,3,4,4,2,2,2],"Indian seller, price in INR, pre-order (4-8 weeks per CrazyRC). Velineon 3500 = rule motor. Confirm GST-inclusive price and delivery date in writing.",IN],
 ["C30","Traxxas Ford Fiesta ST Rally BL-2S","74154-4","RTR","Plastic (Slash 4x4 LCG platform)","No",535,281,206,324,2.77,"4WD","BL-2S 3300 KV",3300,2,
  "CrazyRC (India)","India dealer (pre-order)","Yes","https://crazyrc.in/products/ford-fiesta-st-rally-bl-2s",63799,"INR",0,0,"Pre-order 4-8 weeks","Good","Yes",
  [4,3,4,4,2,3,2],"Indian seller, pre-order. Cheaper Fiesta; 2S ESC.",IN],
 ["C31","Arrma Senton 4x4 223S BLX (V4)","ARA4303V4T2","RTR","Composite plastic","No",558,305,210,327,3.55,"4WD","Spektrum 3100 KV brushless + SLT 80 A",3100,3,
  "Ubuy India (US store, imported)","India online (importer)","Yes (Arrma, US stock)","https://www.ubuy.co.in/product/MVC0ZHGRK-arrma-1-10-senton-4x4-223s-blx-brushless-short-course-truck-rtr-with-dsc-red-ara4303v4t2",40923,"INR",3000,1.1,"In stock (Ubuy, 13 Dec)","Fair (Havoc stocks Arrma parts)","n/a (different car)",
  [5,4,3,3,3,3,2],"FAILS MASS: 3.55 kg stock + 1.7 kg kit = 5.25 kg > 5 kg. Cheapest in-band brushless SCT in India. 3100 KV is just under ~3184 KV, so the torque check says SWAP MOTOR (or prove compliance with the VESC current limit). Heavier (3.55 kg). Dimensions from AMain (558 x 305, wb 327).",IN],
 ["C32","Losi Baja Rey 1/10 Ford Raptor (v1)","LOS03020 (Havoc SKU 05996)","RTR","Plastic + aluminium (desert truck)","Partly",540,320,190,370,2.8,"4WD","Dynamite Fuze 550 3800 KV",3800,3,
  "Havoc Hobby, Bengaluru","India dealer","Yes","https://havochobby.in/products/losi-1-10-ford-raptor-baja-rey-4wd-rc-desert-truck-brushless-2-4ghz-rtr",118750,"INR",0,0,"IN STOCK (Add to cart, 13 Dec)","Poor-fair (Havoc carries some Losi parts)","n/a (different car)",
  [3,5,3,2,5,1,2],"ONLY in-band 4x4 found IN STOCK at an Indian dealer today. Long-travel desert truck (good for 3D terrain), 370 mm wheelbase. Width 320 = only 5.6 mm margin to 325.6: measure. Expensive and not on the F1TENTH/RoboRacer path; Losi spares are hard in India.",IN],
 ["C33","Losi Baja Rey 1/10 Ford Raptor (v1)","LOS03020","RTR","Plastic + aluminium","Partly",540,320,190,370,2.8,"4WD","Fuze 550 3800 KV",3800,3,
  "Ubuy India (US store, imported)","India online (importer)","Check seller","https://www.ubuy.co.in/search/?q=losi%20baja%20rey",65900,"INR",3000,1.1,"Listed (search page)","Poor","n/a",
  [3,5,3,2,3,2,2],"Listed on Ubuy at Rs 65,900 excl. customs. Stock not confirmed on the product page. Check that it is the 1/10 v1 (540 x 320), not the 2.0 (632 x 455, fails).",IN],
 ["C34","Losi Baja Rey 2.0 Ford F100","LOS03046 family","RTR","Plastic + aluminium","Partly",632,455,201,371,None,"4WD","3660/3800 KV brushless",3800,3,
  "CrazyRC (India)","India dealer (pre-order)","Yes","https://crazyrc.in/products/1-10-losi-baja-rey-2-0-ford-f100-brushless-car",114799,"INR",0,0,"Pre-order 4-8 weeks","Poor","n/a",
  [0,5,2,2,2,1,2],"FAILS: 632 mm long and 455 mm wide (2.0 is much bigger than v1). Listed so nobody orders it by mistake.",IN],
 ["C35","Traxxas Slash 4x4 VXL (older 68086-4)","68086-4","RTR","Plastic composite tub (6822)","No",568,296,193,324,2.28,"4WD","Velineon 3500 + VXL-3s",3500,3,
  "Havoc Hobby, Bengaluru","India dealer","Yes","https://havochobby.in/collections/traxxas?page=3",86865,"INR",0,0,"Sold out","Best","Yes",
  [5,4,3,5,1,2,2],"Same tub 6822 as our design. Sold out; ask Havoc for restock date.",IN],
 ["C36","Traxxas Slash 4x4 VXL Ultimate","68277-4","RTR","Plastic composite tub","No",568,296,193,324,2.28,"4WD","Velineon 3500 + VXL-3s",3500,3,
  "Havoc Hobby, Bengaluru","India dealer","Yes","https://havochobby.in/products/traxxas-slash-1-10-ultimate-4x4-rtr-short-course-truck-tra68277-4-orange",99375,"INR",0,0,"Sold out","Best","Yes",
  [5,4,3,5,1,1,2],"Ultimate = VXL + alloy/telemetry upgrades. Same tub. Sold out; most expensive Slash in India.",IN],
 ["C37","Arrma Senton 4x4 Mega 550 (brushed)","ARA4203V3T1","RTR","Composite plastic","No",558,305,210,327,None,"4WD","Mega 550 brushed",None,2,
  "Havoc Hobby, Bengaluru","India dealer","Yes","https://havochobby.in/search?q=arrma&type=product",34682,"INR",0,0,"Sold out","Fair","n/a",
  [3,4,3,3,1,4,2],"Brushed: needs motor + ESC swap for the torque rule. Sold out.",IN],
 ["C38","Traxxas Rustler 4x4 Brushless (VX3)","67464-4","RTR","Plastic","No",477,329,161,295,2.32,"4WD","VX3 + V3200",3200,3,
  "Ubuy India (US store, imported)","India online (importer)","Yes","https://www.ubuy.co.in/product/UID7J9Q9C-traxxas-rustler-4x4-1-10-scale-brushless-stadium-tr",54012,"INR",3000,1.1,"In stock (Ubuy)","Good","n/a",
  [0,3,4,4,3,3,2],"FAILS: 477 mm long (min 511) and 329 mm wide (max 325.6). Traxxas spec page.",IN],
 ["C39","Arrma Vorteks 4x4 223S BLX","ARA4305V4","RTR","Composite plastic","No",470,334,169,284,3.43,"4WD","Spektrum 3100 KV",3100,3,
  "Ubuy India (US store, imported)","India online (importer)","Yes","https://www.ubuy.co.in/search/?q=arrma%20vorteks%20223s",40923,"INR",3000,1.1,"In stock (Ubuy)","Fair","n/a",
  [0,3,3,3,3,3,2],"FAILS: 470 x 334 mm (arrma-rc.com).",IN],
 ["C40","Arrma Granite 4x4 223S BLX","ARA4302V4","RTR","Composite plastic","No",470,340,204,284,None,"4WD","Spektrum 3100 KV",3100,3,
  "Havoc Hobby, Bengaluru","India dealer","Yes","https://havochobby.in/search?q=arrma&type=product",51469,"INR",0,0,"IN STOCK","Fair","n/a",
  [0,4,2,3,5,3,2],"FAILS: 470 x 340 mm monster truck (Horizon spec). In stock in India but cannot race.",IN],
 ["C41","Traxxas Ford Raptor R 4x4 (VXL / Ultimate)","101076-4 / 101177-4","RTR","Plastic (extended Slash-style chassis)","No",637,289,226,384,2.74,"4WD","Velineon 3500",3500,3,
  "Ubuy India (US store, imported)","India online (importer)","Yes","https://www.ubuy.co.in/search/?q=traxxas%20raptor%20r%204x4",82529,"INR",3000,1.1,"In stock (Ubuy)","Good","No (longer chassis)",
  [0,4,3,4,3,2,2],"FAILS: 637 mm long (max 624.8). Close: a shorter bumper would not be enough without chassis change.",IN],
]

# Ranked India list for the "India alternatives" sheet: (tier, id, why)
INDIA_RANK = [
 ("A India dealer, backorder", "C01", "Final pick (Slash VXL HD) @ Cinerigs Rs 58k: sold out. Call +91 93722 16165 for the next batch date. Half the price of any import."),
 ("A India dealer, backorder", "C04", "Backup (VX3) @ Cinerigs Rs 59k: sold out. Same call."),
 ("B India importer, in stock", "C27", "Same VX3 car, IN STOCK on Ubuy India. Best fallback if Cinerigs has no date. Landed ~Rs 1.1 lakh (customs est.): check duty at checkout and whether the transmitter clears customs."),
 ("B India importer, in stock", "C28", "Fiesta ST Rally BL-2S, IN STOCK on Ubuy. Rule-named, Slash 4x4 LCG platform (same running gear and wheelbase), 281 mm wide."),
 ("C India dealer, pre-order", "C29", "Fiesta ST Rally VXL from an Indian dealer, price in rupees, 4-8 week pre-order. Velineon 3500 = rule motor."),
 ("C India dealer, pre-order", "C30", "Fiesta BL-2S from the same dealer; cheaper; 2S ESC (we fit VESC anyway)."),
 ("A India dealer, in stock", "C32", "Losi Baja Rey 1/10: the ONLY in-band 4x4 in stock at an Indian dealer today. But Rs 1.19 lakh, width margin only 5.6 mm, Losi spares hard in India."),
 ("B India importer, listed", "C17", "Team Associated Pro4 SC10 via Ubuy (earlier search): in band; confirm stock and duty."),
 ("D India, sold out", "C06", "Slash BL-2S HD kit @ Cinerigs - sold out."),
 ("D India, sold out", "C35", "Slash VXL 68086-4 @ Havoc - sold out."),
 ("D India, sold out", "C36", "Slash Ultimate 68277-4 @ Havoc - sold out."),
 ("D India, sold out", "C07", "Slash Ultimate @ MRC Hobbies - out of stock."),
 ("D India, sold out", "C08", "Slash BL-2S @ Havoc - sold out."),
 ("D India, sold out", "C16", "Losi Tenacity SCT @ Havoc - sold out."),
 ("D India, sold out", "C37", "Senton Mega (brushed) @ Havoc - sold out."),
 ("X Fails the rules (do not buy)", "C31", "Arrma Senton 223S (in stock on Ubuy): right size, but 3.55 kg stock + 1.7 kg kit = 5.25 kg > 5 kg limit, and 3100 KV < 3184."),
 ("X Fails the rules (do not buy)", "C38", "Rustler 4x4: too short (477) and too wide (329)."),
 ("X Fails the rules (do not buy)", "C39", "Vorteks 223S: too short and too wide."),
 ("X Fails the rules (do not buy)", "C40", "Granite 223S: too short and too wide (in stock at Havoc)."),
 ("X Fails the rules (do not buy)", "C41", "Raptor R: too long (637 mm)."),
 ("X Fails the rules (do not buy)", "C34", "Baja Rey 2.0: too long and too wide."),
 ("E Import only (no India seller)", "C05", "VX3 from US dealers via forwarder."),
 ("E Import only (no India seller)", "C14", "Losi Tenacity TT Pro (aluminium chassis), mostly discontinued."),
 ("E Import only (no India seller)", "C19", "Tekno SCT410 2.0 kit (aluminium), add electronics."),
]
