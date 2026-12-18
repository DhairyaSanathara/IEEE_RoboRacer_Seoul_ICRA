"""RR27 vehicle knowledge base: the data.

One row per item on (or for) the car. IDs:
  RRP-NNN   physical part you buy, get in the Slash kit, own, or a standard part (Parts Library numbering, 14 Dec 2026)
  RR27-M-NN our printed / machined mount (SolidWorks car, mount standard RR27-MS1)
  RR27-IMUB-xx laser-cut acrylic IMU base plates (17 Dec 2026)
  RR27-AERO-NN aero body shell study parts (16 Dec 2026)
New bought/standard items continue RRP numbering from RRP-097.
"""
import json, os

PL = "/mnt/project-files/rr27-new-car-real-parts-2026-12-16/parts_list.json"

SYSTEMS = [
    ("01", "chassis-structure", "Chassis and structure"),
    ("02", "suspension-steering", "Suspension and steering"),
    ("03", "drivetrain", "Drivetrain"),
    ("04", "wheels-tyres-bearings", "Wheels, tyres and bearings"),
    ("05", "power-motor-control", "Power, motor control and safety"),
    ("06", "wiring-connectors", "Wiring and connectors"),
    ("07", "compute-sensors", "Compute and sensors"),
    ("08", "printed-mounts", "Printed mounts (RR27-M)"),
    ("09", "machined-cf-laser", "Machined, carbon and laser-cut parts"),
    ("10", "body-aero", "Body, bumper and aero"),
    ("11", "fasteners-hardware", "Fasteners, inserts and hardware"),
    ("12", "tools-consumables", "Tools, consumables and raw material"),
]
SYS = {s[0]: s for s in SYSTEMS}

STATUS = {
    "OWNED": "Team already has it",
    "IN-KIT": "Comes fitted in the Slash 4x4 VXL Ultimate (68277-4)",
    "ON-LIST": "On the 16 Dec FINAL purchase list, not bought yet",
    "NOT-ON-LIST": "Needed but NOT on the purchase list yet (gap: add or confirm in stock)",
    "PRINT-NOW": "Our design, checked, print it now (Drive PRINT NOW 17 Dec 2026)",
    "MEASURE-FIRST": "Our design, print after measuring the real part (sizes from listings)",
    "WAIT": "Our design, touches the real Slash, wait for the car / calipers",
    "MAKE": "Our design, machine / cut / bond (not printed)",
    "STUDY": "Design study, not frozen",
    "BENCH-ONLY": "Valid part for bench tests only, not on the race car",
    "WITHDRAWN": "Do not make or use (kept for history)",
    "OPTION": "Optional / recommended, not decided",
}

CADQ = {"A": "maker model or our own design", "B": "3rd-party model of the real part",
        "C": "our datasheet envelope (outline only)", "S": "ISO standard part, generated",
        "D": "NO CAD: measure the real part", "-": "not applicable"}

# where the big sources live (repo path on PR branch, project files, Drive)
SRC = {
    "cad07": ("cad/07_rr27-new-car-real-parts/", 14, "16Ov1_yTwH5AkMkP65lPaqh-FQ1M9yw5b"),
    "cad09": ("cad/09_rr27-solidworks-native/", 14, "109w86itc3td1Dk-FH5mBhrzDHozY0bYo"),
    "cad12": ("cad/12_PRINT_NOW_17_Dec_2026/", 14, "1tDyXWW-FYG3X59s7RHPHt4GIWWW1wQNx"),
    "cad10": ("cad/10_rr27-aero-body/", 16, "1l6n6GwtsHNtLV_-a-RYgUb2L5lw-zZfb"),
    "cad13": ("cad/13_imu-laser-base-2026-12-17/", 19, "1TEi9NZ4FbNHaaRfmRWfD0xWoPn_2pOkG"),
    "dlp": ("planning/vehicle/design-lead-package-2026-12-16/", 15, "1Q7QKIGpP9W8L84Fq5vauheSFLKKS3x8z"),
    "sv": ("planning/vehicle/structural-validation-2026-12-16/", 17, "10vdjnJO9cvbxKc2KbZ16b_JKqyKVhhtp"),
    "buy": ("planning/purchasing/traxxas-order-wheelspin-2026-12-14/final/", 11, "142vBieDCU4lHDYOJecdTNfu5vif0dDdn"),
}

KBDS = "knowledge-base/03_datasheets/pdfs/"  # on main
SLASH_DS = [KBDS + "chassis_traxxas/traxxas_slash_4x4_vxl_68086-4_owners_manual_EN.pdf",
            KBDS + "chassis_traxxas/traxxas_slash_4x4_vxl_68286-4_parts_exploded.pdf"]
ULT_PL = "68277-4_parts_list.pdf"  # copied into RRP-001

# ---------------------------------------------------------------- purchase lines (16 Dec FINAL)
# (where, line, part no, qty, price each, currency, link) mapped to an ID; spares point at their parent part
UK = "Wheelspin Models UK"
BUY = [
 ("RRP-001", UK, "TRX68277-4-GRN", 1, 559.00, "GBP", "https://wheelspinmodels.co.uk/i/traxxas-slash-ultimate-4x4-v", "car"),
 ("RRP-044", UK, "L-T3223SBTR Louise SC Uphill (pair)", 2, 18.99, "GBP", "https://wheelspinmodels.co.uk/i/louise-rc-sc-uphill-tyres-mo", "tyres high grip"),
 ("RRP-044", UK, "L-T3146SBTR Louise SC Groove (pair)", 2, 17.58, "GBP", "https://wheelspinmodels.co.uk/i/louise-rc-sc-groove-tyres-mo", "tyres low grip"),
 ("RRP-044", UK, "L-T3145SBTR Louise SC Maglev (pair)", 4, 17.58, "GBP", "https://wheelspinmodels.co.uk/i/louise-rc-sc-maglev-tyres-mo", "tyres race set"),
 ("RRP-044", UK, "TRX5878-BLK SCT wheels + BFG tyres (pair)", 2, 29.40, "GBP", "https://wheelspinmodels.co.uk/i/traxxas-sct-black-wheels-bfg", "stock-type spare"),
 ("RRP-015", UK, "TRX6967 latch, body mounts", 1, 9.26, "GBP", "https://wheelspinmodels.co.uk/i/traxxas-latch-body-mounts-fr", "spare"),
 ("RRP-015", UK, "TRX6966 latch mounts / retainers", 1, 8.31, "GBP", "https://wheelspinmodels.co.uk/i/traxxas-latch-mounts-retaine", "spare"),
 ("RRP-022", UK, "TRX5525 rod ends (12) / hollow balls (12)", 1, 10.40, "GBP", "https://wheelspinmodels.co.uk/i/traxxas-rod-ends-12-hollow-b", "spare, all links"),
 ("RRP-029", UK, "TRX7438 steering linkage", 1, 3.45, "GBP", "https://wheelspinmodels.co.uk/i/traxxas-linkage-steering-177", "spare"),
 ("RRP-028", UK, "TRX6845X bellcranks / servo saver", 1, 14.01, "GBP", "https://wheelspinmodels.co.uk/i/traxxas-steering-bellcranks-", "spare"),
 ("RRP-007", UK, "TRX6838 shock tower rear", 1, 7.08, "GBP", "https://wheelspinmodels.co.uk/i/traxxas-shock-tower-rear-743", "spare"),
 ("RRP-006", UK, "TRX6839 shock tower front", 1, 7.08, "GBP", "https://wheelspinmodels.co.uk/i/traxxas-shock-tower-front-74", "spare"),
 ("RRP-004", UK, "TRX7429 bulkhead rear", 1, 7.08, "GBP", "https://wheelspinmodels.co.uk/i/traxxas-bulkhead-rear-177834", "spare"),
 ("RRP-003", UK, "TRX7430X bulkhead front", 1, 7.08, "GBP", "https://wheelspinmodels.co.uk/i/traxxas-bulkhead-front-31048", "spare"),
 ("RRP-023", UK, "TRX3644 camber link 39 mm (2)", 1, 8.31, "GBP", "https://wheelspinmodels.co.uk/i/traxxas-turnbuckles-camber-l", "spare (plastic-end steel)"),
 ("RRP-022", UK, "TRX3643 camber link 49 mm (2)", 1, 8.79, "GBP", "https://wheelspinmodels.co.uk/i/traxxas-turnbuckles-camber-l", "spare"),
 ("RRP-021", UK, "TRX1952 stub axle carriers rear, plastic (2)", 1, 3.56, "GBP", "https://wheelspinmodels.co.uk/i/traxxas-carriers-stub-axle-r", "spare"),
 ("RRP-020", UK, "TRX6837 steering blocks L+R, plastic", 1, 5.94, "GBP", "https://wheelspinmodels.co.uk/i/traxxas-steering-blocks-left", "spare"),
 ("RRP-019", UK, "TRX6832 caster blocks L+R, plastic", 1, 5.94, "GBP", "https://wheelspinmodels.co.uk/i/traxxas-caster-blocks-chubs-", "spare"),
 ("RRP-018", UK, "TRX6834 suspension pin set", 1, 4.70, "GBP", "https://wheelspinmodels.co.uk/i/traxxas-suspension-pin-set-c", "spare"),
 ("RRP-017", UK, "TRX3655X suspension arms L+R", 3, 11.64, "GBP", "https://wheelspinmodels.co.uk/i/traxxas-suspension-arms-1-le", "spare (6 arms)"),
 ("RRP-042", UK, "TRX1654 12 mm hex hubs + pins", 2, 2.33, "GBP", "https://wheelspinmodels.co.uk/i/traxxas-12mm-hex-wheel-hubs-", "spare"),
 ("RRP-025", UK, "TRX5469 rod ends GTR shocks (6)", 1, 2.33, "GBP", "https://wheelspinmodels.co.uk/i/traxxas-rod-ends-gtr-shocks-", "spare"),
 ("RRP-111", UK, "TRX5034 silicone shock oil 50 wt 60 ml", 1, 8.98, "GBP", "https://wheelspinmodels.co.uk/i/traxxas-silicone-shock-oil-5", "consumable (was out of stock 15 Dec)"),
 ("RRP-026", UK, "TRX7449 springs GTR xx-long 1.004 (pair)", 1, 5.94, "GBP", "https://wheelspinmodels.co.uk/i/traxxas-spring-shock-white-g", "stiffer rear"),
 ("RRP-026", UK, "TRX7448 springs GTR long 0.892 (pair)", 1, 5.94, "GBP", "https://wheelspinmodels.co.uk/i/traxxas-spring-shock-white-g", "stiffer front"),
 ("RRP-025", UK, "TRX7463 GTR shock rebuild kit", 2, 5.94, "GBP", "https://wheelspinmodels.co.uk/i/traxxas-rebuild-kit-gtr-long", "spare"),
 ("RRP-030", UK, "TRX2072X servo metal gear set", 1, 20.85, "GBP", "https://wheelspinmodels.co.uk/i/traxxas-gear-set-metal-for-2", "spare"),
 ("RRP-045", UK, "TRX5116 bearings 5x11x4 sealed (2)", 2, 4.23, "GBP", "https://wheelspinmodels.co.uk/i/traxxas-ball-bearings-rubber", "spare"),
 ("RRP-042", UK, "TRX2754 stub axle pins (4)", 2, 1.19, "GBP", "https://wheelspinmodels.co.uk/i/traxxas-stub-axle-pins-4-456", "spare"),
 ("RRP-032", UK, "TRX3945X pinion 15T 32P", 1, 8.31, "GBP", "https://wheelspinmodels.co.uk/i/traxxas-32dp-hardened-pinion", "spare, VERIFY bore"),
 ("RRP-032", UK, "TRX3944X pinion 14T 32P", 1, 8.31, "GBP", "https://wheelspinmodels.co.uk/i/traxxas-32dp-hardened-pinion", "option, cooler motor"),
 ("RRP-033", UK, "TRX3956R spur 54T 0.8 module", 2, 3.56, "GBP", "https://wheelspinmodels.co.uk/i/traxxas-spur-gear-54tooth-0.", "spare"),
 ("RRP-038", UK, "TRX5381 diff gaskets / x-rings", 1, 4.99, "GBP", "https://wheelspinmodels.co.uk/i/traxxas-carrier-differential", "spare front/rear diffs"),
 ("RRP-038", UK, "TRX6882X diff gear set", 1, 17.53, "GBP", "https://wheelspinmodels.co.uk/i/traxxas-gear-set-differentia", "spare front/rear diffs"),
 ("RRP-037", UK, "TRX6855 centre driveshaft 6061", 1, 11.64, "GBP", "https://wheelspinmodels.co.uk/i/traxxas-driveshaft-center-60", "spare"),
 ("RRP-040", UK, "TRX9059X cross pins / drive pins", 1, 7.08, "GBP", "https://wheelspinmodels.co.uk/i/traxxas-cross-pin-2-pcs-driv", "spare"),
 ("RRP-041", UK, "TRX6754 stub axle front CV", 1, 8.79, "GBP", "https://wheelspinmodels.co.uk/i/traxxas-stub-axle-front-stee", "spare"),
 ("RRP-041", UK, "TRX6753 stub axle rear CV", 1, 8.79, "GBP", "https://wheelspinmodels.co.uk/i/traxxas-stub-axle-rear-steel", "spare"),
 ("RRP-040", UK, "TRX6757 CV driveshaft rebuild kit", 1, 18.76, "GBP", "https://wheelspinmodels.co.uk/i/traxxas-rebuild-kit-steelspl", "spare"),
 ("RRP-031", UK, "TRX3351R Velineon 3500 (spare)", 1, 106.35, "GBP", "https://wheelspinmodels.co.uk/i/velineon-3500-motor-brushles", "race-day spare"),
 ("RRP-058", UK, "RDNAC010140 Radient 12 AWG 1.2 m red+black", 1, 6.26, "GBP", "https://wheelspinmodels.co.uk/i/radient-silicone-wire-12awg-", "drive harness"),
 ("RRP-055", UK, "SCH-MK2980M XT60 male (4)", 1, 1.89, "GBP", "https://wheelspinmodels.co.uk/i/xt60-male-only-plugs-4pcs-30", ""),
 ("RRP-055", UK, "SCH-MK2980F XT60 female (4)", 1, 1.89, "GBP", "https://wheelspinmodels.co.uk/i/xt60-plug-female-only-4pcs-3", ""),
 ("RRP-100", UK, "OL-3257 Traxxas female to XT60 male", 1, 1.70, "GBP", "https://wheelspinmodels.co.uk/i/overlander-traxxas-female-to", ""),
 ("RRP-112", UK, "FAST632 Fastrax 7 mm (M4) nut driver", 1, 6.64, "GBP", "https://wheelspinmodels.co.uk/i/fastrax-team-tool-7mm-m4-nut", ""),
 ("RRP-113", UK, "FAST615 Fastrax metric hex/driver set", 1, 20.89, "GBP", "https://wheelspinmodels.co.uk/i/fastrax-team-tools-metric-se", ""),
 ("RRP-047", "Flipsky (direct)", "FSESC 6.7 PRO alu case + anti-spark", 1, 107.00, "USD", "https://flipsky.net/products/flipsky-fsesc-6-7-pro-based-upo", ""),
 ("RRP-070", "Robu.in", "SanDisk Ultra GO 512 GB", 1, 10709, "INR", "https://robu.in/product/sandisk-ultra-go-512gb-microsdxc-uhs", ""),
 ("RRP-065", "Robu.in", "Honeywell SS451A", 4, 89, "INR", "https://robu.in/product/honeywell-board-mount-hall-effect-ma", ""),
 ("RRP-066", "Flipkart", "Neodymium 6x2 mm (100)", 1, 574, "INR", "https://www.flipkart.com/jinsa-100pcs-dia-6x2mm-round-disc-n", ""),
 ("RRP-102", "Robu.in", "Jumper wires F-F 20 cm (20)", 1, 39, "INR", "https://robu.in/product/bread-board-jumper-wire-20-cm-x-20-f", ""),
 ("RRP-057", "Robu.in", "25 V voltage sensor module", 2, 18, "INR", "https://robu.in/product/voltage-sensor-module/", "1 + 1 spare"),
 ("RRP-069", "Robu.in", "WS2812B 4x4 RGB module", 1, 99, "INR", "https://robu.in/product/ws2812b-4-x-4-rgb-led-module/", ""),
 ("RRP-049", "Robu.in", "Bonka 3S 5200 mAh 45C hard case XT60", 1, 4779, "INR", "https://robu.in/product/bonka-11-1v-5200mah-45c-3s-hardcase-", "buy 1, check fit, then 3 more"),
 ("RRP-097", "Robu.in", "SkyRC T100 dual charger", 1, 4959, "INR", "https://robu.in/product/skyrc-t100-5a-2x50w-dual-balance-cha", ""),
 ("RRP-068", "Robu.in", "FlySky FS-i6X + FS-iA10B", 1, 6499, "INR", "https://robu.in/product/flysky-fs-i6x-2-4ghz-10ch-afhds-2a-r", "set incl. RRP-098 transmitter"),
 ("RRP-053", "Robu.in", "10 A RC relay switch (PWM)", 2, 370, "INR", "https://robu.in/product/10a-rc-tx-controlled-relay-switch-pw", "1 + 1 spare"),
 ("RRP-101", "Robu.in", "SafeConnect XT60 pair + JST-BEC tap", 2, 197, "INR", "https://robu.in/product/safeconnect-xt60-w-jst-parallel-batt", ""),
 ("RRP-054", "Robu.in", "Blade fuse holder PCB medium", 2, 32, "INR", "https://robu.in/product/medium-pcb-car-automotive-blade-fuse", ""),
 ("RRP-054", "Robu.in", "Littelfuse 0287005 5 A blade fuse", 4, 14, "INR", "https://robu.in/product/0287005-pxcn-littlefuse-32v-1ka-blad", "2 + 2 spare"),
 ("RRP-058", "Flipkart", "17 AWG silicone wire 1 m", 1, 628, "INR", "https://www.flipkart.com/inventosales-1mtr-17-awg-1-sq-mm-28", "compute harness"),
 ("RRP-050", "Robu.in", "Pro-Range 3S 2500 mAh 3C", 2, 1699, "INR", "https://robu.in/product/orange-11-1v-2500mah-3c-3s-tx-lithiu", ""),
 ("RRP-052", "Robu.in", "UBEC 5 V 7 A", 2, 532, "INR", "https://robu.in/product/ubec-5v-7a/", "1 + 1 spare"),
 ("RRP-056", "Robu.in", "Amass 3.5 mm female bullet", 6, 18, "INR", "https://robu.in/product/amass-3-5mm-bullet-female-connector-", ""),
 ("RRP-099", "Robu.in", "LiPo cell checker 1-8S", 2, 149, "INR", "https://robu.in/product/lipo-battery-voltage-checker-1s-8s-w", ""),
 ("RRP-059", "Robu.in", "Pro-Range 30 cm LiPo strap", 3, 56, "INR", "https://robu.in/product/pro-range-30cm-lipo-battery-strap-be", ""),
 ("RRP-106", "Robu.in", "Creality CR-PETG 1.75 mm 1 kg black", 2, 1079, "INR", "https://robu.in/product/creality-cr-petg-3d-filament-1-75mm-", ""),
 ("RRP-107", "Robu.in", "Numakers TPU 95A 1.75 mm 1 kg", 1, 1120, "INR", "https://robu.in/product/numakers-tpu-95a-filament-white-175m", ""),
 ("RRP-108", "IndiaMART", "EVA foam sheet 50 mm 1200x1800", 1, 1298, "INR", "https://www.indiamart.com/proddetail/50-mm-eva-foam-sheet-22", "bumper stock"),
 ("RRP-084", "Robu.in", "M3 12.9 socket cap screw kit (100)", 1, 359, "INR", "https://robu.in/product/100pcs-m3-12-9-grade-alloy-steel-hex", "covers RRP-084..089 lengths (check kit lengths)"),
 ("RRP-091", "Robu.in", "Pro-Range 200 pcs assorted screw kit", 1, 1099, "INR", "https://robu.in/product/pro-range-200pcs-screw-kit-for-robot", "assorted"),
 ("RRP-095", "Robu.in", "M3 brass standoff + screw kit (120)", 1, 499, "INR", "https://robu.in/product/pro-range-120pcs-m3-hexagon-copper-p", ""),
 ("RRP-092", "Robu.in", "M4 SS nyloc nuts (25)", 1, 69, "INR", "https://robu.in/product/easymech-ss304-m4-ss-nyloc-nut-25-pc", "spare wheel nuts"),
 ("RRP-092", "Flipkart", "M3 SS nyloc nuts (10)", 1, 207, "INR", "https://www.flipkart.com/metaprint-creations-nut-stainless-s", ""),
 ("RRP-094", "Robu.in", "M3 SS washers (50)", 1, 109, "INR", "https://robu.in/product/easymech-m3-ss-plain-washer-50pcs/", ""),
 ("RRP-093", "Robu.in", "M2.5 SS hex nuts (50)", 1, 144, "INR", "https://robu.in/product/easymech-m2-5-ss-hex-nut-50-pcs/", ""),
 ("RRP-096", "Robu.in", "Brass heat-set inserts M2/M2.5/M3 (500)", 1, 1129, "INR", "https://robu.in/product/brass-heat-set-insert-nut-hot-melt-k", "kept by Sd's card 16 Dec"),
 ("RRP-114", "Robu.in", "10-in-1 RC tool kit", 1, 2899, "INR", "https://robu.in/product/10in1-rc-tools-kits-box-set-screwdri", ""),
 ("RRP-109", "Flipkart", "Loctite 243 50 ml", 1, 646, "INR", "https://www.flipkart.com/loctite-243-threadlocker-adhesive/p", ""),
 ("RRP-110", "Flipkart", "Lithium grease spray 150 ml", 1, 227, "INR", "https://www.flipkart.com/pl-super-palco-lithium-grease-spray", ""),
 ("RRP-105", "Robu.in", "Cable ties 100 mm (100)", 1, 30, "INR", "https://robu.in/product/nylon-cable-zip-ties-100mm-100pcs-ba", ""),
 ("RRP-115", "Robu.in", "Hugong needle file set (10)", 1, 259, "INR", "https://robu.in/product/hugong-10-pcs-precision-needle-file-", ""),
 ("RRP-103", "Robu.in", "3:1 heat shrink kit (139)", 1, 319, "INR", "https://robu.in/product/31-heat-shrink-tube-kit-139pcs-tripl", ""),
 ("RRP-116", "Robu.in", "Travel adapter EU/Korea 10 A", 2, 77, "INR", "https://robu.in/product/Universal%202%20Pin%20Travel%20Adapt", ""),
 ("RRP-104", "Robu.in", "PVC insulation tape 19 mm", 1, 181, "INR", "https://robu.in/product/electrical-insulation-multicomp-pro-", ""),
 ("RRP-072", "Local laser shop", "Electronics deck, acrylic laser cut (+1 spare)", 1, 1800, "INR", "", "list says acrylic; current design M-31 is 3 mm carbon: reconcile"),
 ("RRP-073", "Lab 3D printer", "Camera mast + sensor mounts", 1, 0, "INR", "", "current design: CF tube + 6061, see M-26"),
 ("RRP-075", "Local", "Signature box 12 x 12 cm", 1, 800, "INR", "", "current design 126 mm box"),
]

# ---------------------------------------------------------------- items not in parts_list.json
NEW = [
 # id, sys, name, type, status, qty, maker, pn, spec, notes, datasheet_url, cad_q
 ("RRP-097", "05", "Balance charger SkyRC T100 (dual, 2x50 W)", "BUY", "ON-LIST", 1, "SkyRC", "T100", "2 x 50 W, 5 A, 1-6S LiPo, AC input", "Charge 2 packs at once. Korea: 220 V, needs RRP-116 adapter.", "", "-"),
 ("RRP-098", "07", "RC transmitter FlySky FS-i6X (comes with FS-iA10B)", "BUY", "ON-LIST", 1, "FlySky", "FS-i6X", "2.4 GHz AFHDS 2A, 10 ch", "Manual drive and remote kill. Set receiver failsafe = kill (design-lead kill chain).", "", "-"),
 ("RRP-099", "05", "LiPo cell checker 1-8S with buzzer", "BUY", "ON-LIST", 2, "generic", "", "1-8S, low-voltage alarm", "Check packs before every run; LVC on VESC 9.9 V for 3S.", "", "-"),
 ("RRP-100", "06", "Adapter Traxxas female to XT60 male", "BUY", "ON-LIST", 1, "Overlander", "OL-3257", "Traxxas iD/TRX -> XT60", "Lets the stock VXL-3s ESC (RRP-048) run on our XT60 packs (fallback only).", "", "-"),
 ("RRP-101", "06", "SafeConnect XT60 pair with JST-BEC tap lead", "BUY", "ON-LIST", 2, "SafeConnect", "", "XT60 M/F + JST-BEC parallel tap", "Compute pack -> Bosch power board + charge lead.", "", "-"),
 ("RRP-102", "06", "Jumper wires female-female 20 cm", "BUY", "ON-LIST", 20, "generic", "", "2.54 mm Dupont, 20 cm", "Sensor wiring to Nucleo headers. Replace with crimped JST-XH before the race (vibration).", "", "-"),
 ("RRP-103", "12", "Heat-shrink 3:1 kit (139 pcs)", "BUY", "ON-LIST", 1, "generic", "", "3:1 adhesive-lined", "", "", "-"),
 ("RRP-104", "12", "PVC insulation tape 19 mm x 20 m", "BUY", "ON-LIST", 1, "Multicomp Pro", "", "", "Tape LiPo leads for flights.", "", "-"),
 ("RRP-105", "12", "Nylon cable ties 100 mm (100)", "BUY", "ON-LIST", 1, "generic", "", "100 x 2.5 mm", "Never as a structural mount (VESC zip-tie failed the strength check).", "", "-"),
 ("RRP-106", "12", "PETG filament 1.75 mm black, 1 kg", "BUY", "ON-LIST", 2, "Creality", "CR-PETG", "240/80 C, 0.4 nozzle, 0.2 layers", "All rigid printed mounts. Design allowables 40/20 MPa XY/Z, max 55 C (structural validation).", "", "-"),
 ("RRP-107", "12", "TPU 95A filament 1.75 mm, 1 kg", "BUY", "ON-LIST", 1, "Numakers", "", "225/50 C, print slow 20-25 mm/s", "Cable clips M-06, antenna holder M-07, pads M-20.", "", "-"),
 ("RRP-108", "10", "EVA foam sheet 50 mm (raw stock for bumper)", "BUY", "ON-LIST", 1, "IndiaMART seller", "", "1200 x 1800 x 50 mm", "Rule: front bumper soft, >= 5 cm. Cut to RRP-078 shape.", "", "-"),
 ("RRP-109", "12", "Threadlocker Loctite 243 (medium, oil tolerant)", "BUY", "ON-LIST", 1, "Loctite", "243", "", "Every metal-into-metal screw (motor, motor plate, pinion grub). NOT into PETG/inserts plastic side.", "", "-"),
 ("RRP-110", "12", "Lithium grease spray 150 ml", "BUY", "ON-LIST", 1, "Palco", "", "", "Gears and bearings.", "", "-"),
 ("RRP-111", "12", "Silicone shock oil 50 wt, 60 ml", "BUY", "ON-LIST", 1, "Traxxas", "5034", "50 wt", "Out of stock at Wheelspin 15 Dec: re-check.", "", "-"),
 ("RRP-112", "12", "Nut driver 7 mm (M4 wheel nuts)", "BUY", "ON-LIST", 1, "Fastrax", "FAST632", "", "Slash wheel nuts are M4 (7 mm), not 17 mm.", "", "-"),
 ("RRP-113", "12", "Metric hex driver set 1.5/2.0/2.5/3.0 + nut drivers", "BUY", "ON-LIST", 1, "Fastrax", "FAST615", "", "", "", "-"),
 ("RRP-114", "12", "10-in-1 RC tool kit", "BUY", "ON-LIST", 1, "generic", "", "", "", "", "-"),
 ("RRP-115", "12", "Needle file set (10 pcs)", "BUY", "ON-LIST", 1, "Hugong", "", "", "Clean up printed parts and insert holes.", "", "-"),
 ("RRP-116", "12", "Travel adapter EU/Korea 2-pin 10 A", "BUY", "ON-LIST", 2, "generic", "", "Type C/F, 250 V 10 A", "Chargers in Korea.", "", "-"),
 ("RRP-117", "11", "Steel dowel pin 3 x 8 mm (ISO 8734 / ISO 2338 m6)", "STD", "NOT-ON-LIST", 8, "any", "ISO 8734 3x8", "d 3 m6, L 8, hardened", "Mount standard RR27-MS1: every removable mount = 2 thumb screws + steel dowels (M-33, M-35b, M-26a, M-27a, M-10). NOT on the purchase list.", "", "S"),
 ("RRP-118", "11", "Metal compression sleeve 3.2 ID x 5 OD x 4 mm", "STD", "NOT-ON-LIST", 2, "any (brass/steel tube)", "", "3.2 x 5 x 4", "Pressed into M-26e camera holes so the PETG cannot creep and tilt the camera. NOT on the purchase list (cut from 5 mm OD brass tube).", "", "S"),
 ("RRP-119", "11", "Countersunk screw ISO 10642 M3 x 12", "STD", "NOT-ON-LIST", 1, "any", "ISO 10642", "d 3, L 12", "M-38b rear corner under the receiver tray. RRP-090 covers M3x10 only.", "", "S"),
 ("RRP-120", "11", "Socket head cap screw ISO 4762 M3 x 30", "STD", "NOT-ON-LIST", 4, "any 12.9", "ISO 4762", "d 3, L 30", "M-26e clamp into the camera bar (2), M-11b bench clamp (2). Longest in the 081-089 set is M3x25.", "", "S"),
 ("RRP-121", "11", "Socket head cap screw ISO 4762 M2 x 6 + M2 heat-set insert", "STD", "NOT-ON-LIST", 3, "any", "ISO 4762", "d 2, L 6; insert hole 3.2", "BFMC power board on M-12b (3 holes from the BFMC CAD, VERIFY on the real board). M2 inserts are in the RRP-096 kit, M2 screws are not.", "", "S"),
 ("RRP-122", "09", "Carbon square tube 20 x 20 x 2 mm (camera mast + bar stock)", "BUY", "NOT-ON-LIST", 1, "any (3K, pultruded or roll-wrapped)", "", "20 x 20 x 2, >= 200 mm", "M-26b mast 80 mm + M-26c bar 88 mm. Fallback 6061 tube 20 x 20 x 1.5. Structural verdict: CF spine 502 Hz, 58 g. NOT on the purchase list.", "", "-"),
 ("RRP-123", "09", "Aluminium 6061-T6 plate 2 mm + 10-20 mm block stock", "BUY", "NOT-ON-LIST", 1, "local metal shop", "6061-T6", "2 mm plate ~120 x 110; blocks for M-26a/e, M-27a", "FSESC plate M-37a (case runs 60-85 C, no plastic under it), mast foot, clamp block, rear camera bracket. NOT on the purchase list.", "", "-"),
 ("RRP-124", "09", "Carbon fibre plate 3 mm (deck), 2 mm (box walls)", "BUY", "NOT-ON-LIST", 1, "local / online", "", "3K twill 0/90; deck ~ 200 x 150", "Deck M-31 and signature box walls. Purchase list has an ACRYLIC deck (Rs 1,800): decide CF vs acrylic. CF Tg ~80 C.", "", "-"),
 ("RRP-125", "09", "Acrylic (PMMA) sheet 3 mm, clear or black", "BUY", "OPTION", 1, "local laser shop", "", "3 mm cast acrylic", "IMU laser base (RR27-IMUB), acrylic plate pack, test coupons.", "", "-"),
 ("RRP-126", "11", "Neodymium disc magnet 10 x 3 mm (body posts)", "BUY", "NOT-ON-LIST", 4, "generic N35+", "", "d 10, t 3", "Magnetic body posts M-25a/b (no holes in the shell). Only 6x2 magnets are on the list.", "", "S"),
 ("RRP-127", "10", "Polycarbonate sheet 0.5 mm (vacuum-formed body)", "BUY", "OPTION", 1, "any", "", "0.5 mm PC, ~600 x 400", "Aero shell rev B ~136 g. Body choice still open (full-width shell vs open-wheel aero).", "", "-"),
 ("RRP-128", "05", "Hobbywing QuicRun Fusion SE 1800 KV (motor + ESC)", "OWNED", "BENCH-ONLY", 1, "Hobbywing", "30404317", "40/120 A, 2-3S, sensored FOC, XT60", "FAILS the ICRA 2027 torque rule by the organisers' formula: bench only.", "", "-"),
 ("RRP-129", "06", "USB isolator (Jetson <-> VESC USB)", "BUY", "OPTION", 1, "any (ADuM3160 based)", "", "USB 2.0 full speed isolator", "Design-lead flag: ground loop via VESC USB. Or run VESC over UART via STM32. Not on the list.", "", "-"),
 ("RRP-130", "12", "Accelerometer ADXL375 (+/-200 g) breakout for drop/crash tests", "BUY", "OPTION", 1, "Analog Devices (breakout)", "ADXL375", "+/-200 g, SPI/I2C", "Structural validation test plan: measure real crash/landing g before trusting the 50/100 g design loads.", "", "-"),
 ("RRP-131", "11", "Washer large M3, 9 mm OD (ISO 7093)", "STD", "NOT-ON-LIST", 10, "any", "ISO 7093-1", "3.2 x 9 x 0.8", "Mount standard: clamp M3 at 0.4 N.m on 9 mm washers (M-33, M-36). RRP-094 is the small 7 mm washer.", "", "S"),
 ("RRP-132", "11", "Socket head cap screw ISO 4762 M3 x 6", "STD", "NOT-ON-LIST", 18, "any", "ISO 4762", "d 3, L 6", "Cable clips M-06 (12), antenna holder M-07, URM37 board (4). Not in the RRP-081..089 set.", "", "S"),
 ("RRP-133", "11", "Socket head cap screw ISO 4762 M2.5 x 12", "STD", "NOT-ON-LIST", 2, "any", "ISO 4762", "d 2.5, L 12", "Split magnet collar M-17b (2 per pair).", "", "S"),
 ("RRP-134", "11", "M3 hex nut ISO 4032 for deck nut rails", "STD", "ON-LIST", 36, "any", "ISO 4032", "M3, 5.5 AF", "36 nuts epoxied into M-08a (4x5) + M-08b (2x8). Count from the assorted kits (RRP-091/093).", "", "S"),
]

# ---------------------------------------------------------------- printed / machined mounts
# id, name, material, sys, status, qty, size, mass_g, time, holds, screws(list of (fid,qty)), inserts, file dir, notes
# fastener ids: TS=thumb screw M3x12 SHCS (RRP-086)+knob M-09
M = [
 ("RR27-M-05", "XT60 double holder", "PETG", "PRINT-NOW", 2, "", "", "25 min", "RRP-055", [("RRP-085", 4)], "", "cad12", "2x M3 per holder into the deck grid; CA glue if loose"),
 ("RR27-M-06", "Cable clip, snap (12 AWG pair / USB-C)", "TPU 95A", "PRINT-NOW", 12, "", "", "9 min", "RRP-058, RRP-071", [("RRP-132", 12), ("RRP-094", 12)], "", "cad12", ""),
 ("RR27-M-07", "Antenna tube holder (2 tubes, 90 deg)", "TPU 95A", "PRINT-NOW", 1, "", "", "17 min", "RRP-068", [("RRP-132", 1)], "", "cad12", "3 mm antenna tubes"),
 ("RR27-M-08a", "Deck nut rail, 5 holes", "PETG", "PRINT-NOW", 4, "", "", "12 min", "RR27-M-31", [("RRP-134", 20)], "", "cad12", "Epoxy under the CF deck along the 20 mm grid"),
 ("RR27-M-08b", "Deck nut rail, 8 holes", "PETG", "PRINT-NOW", 2, "", "", "17 min", "RR27-M-31", [("RRP-134", 16)], "", "cad12", ""),
 ("RR27-M-09", "Thumb knob for M3 x 12 SHCS", "PETG", "PRINT-NOW", 16, "", "", "6 min", "", [], "", "cad12", "Makes any M3x12 a thumb screw. The car needs ~25 (see fastener roll-up): print 28."),
 ("RR27-M-10", "IMU BNO085 rigid deck mount", "PETG", "BENCH-ONLY", 1, "60 x 40", "12", "45 min", "RRP-063", [("RRP-081", 4), ("RRP-086", 2), ("RRP-117", 1)], "4x M2.5", "cad12", "Bench only: no 60x40 free on the deck. Car uses M-36."),
 ("RR27-M-11a", "IMU spine clamp, lower (20x20 tube)", "PETG", "BENCH-ONLY", 1, "", "15", "53 min", "RRP-063", [("RRP-134", 2)], "", "cad12", "Front of the bar is taken by the camera."),
 ("RR27-M-11b", "IMU spine clamp, cap with BNO085 pad", "PETG", "BENCH-ONLY", 1, "", "10", "39 min", "RRP-063", [("RRP-120", 2), ("RRP-081", 4)], "4x M2.5", "cad12", ""),
 ("RR27-M-12b", "BFMC power board tray, stiffened (side cheeks)", "PETG", "PRINT-NOW", 1, "86 x 84 x 20", "28", "75 min", "RRP-051", [("RRP-121", 3), ("RRP-086", 2)], "3x M2 (hole 3.2)", "cad12", "Replaces M-12 (26 Hz upright). Check 3 board holes on the real board first."),
 ("RR27-M-13a", "Voltage sensor tray", "PETG", "MEASURE-FIRST", 1, "20 x 60 x 3", "4", "15 min", "RRP-057", [("RRP-086", 2)], "", "cad09p2", "Board 28 x 14 x 11 assumed"),
 ("RR27-M-13b", "Voltage sensor bridge", "PETG", "MEASURE-FIRST", 1, "50 x 12 x 9", "2", "10 min", "RRP-057", [], "", "cad09p2", ""),
 ("RR27-M-15", "URM37 bracket (rear wall of the box)", "PETG", "MEASURE-FIRST", 1, "70 x 26 x 14", "6", "20 min", "RRP-067", [("RRP-085", 2), ("RRP-132", 4)], "2x M3", "cad09p2", "Sensor centres 26 apart, board holes 45 x 16"),
 ("RR27-M-16", "Status LED bezel (lid)", "PETG", "MEASURE-FIRST", 1, "38 x 58 x 3", "3", "10 min", "RRP-069", [("RRP-084", 2)], "", "cad09p2", "LED board 32 x 32"),
 ("RR27-M-17a", "Hall sensor bracket S1", "PETG", "WAIT", 1, "10 x 12 x 31", "1", "6 min", "RRP-065", [], "", "cad09p3", "Glued to the tub; position needs the real centre shaft"),
 ("RR27-M-17b", "Split magnet collar (half, print 2)", "PETG", "WAIT", 2, "21 x 16 x 10", "3", "10 min", "RRP-066", [("RRP-133", 2)], "", "cad09p3", "Centre shaft 8.0 mm assumed: VERIFY"),
 ("RR27-M-18a", "Drive pack clamp", "PETG", "WAIT", 1, "59 x 23 x 36", "8", "30 min", "RRP-049", [("RRP-086", 2)], "2x M3 in added tub blocks", "cad09p3", "Pack 138 x 46 x 37 assumed"),
 ("RR27-M-18b", "Battery end stop", "PETG", "WAIT", 1, "5 x 29 x 22", "3", "15 min", "RRP-049", [("RRP-084", 2)], "", "cad09p3", "Print on its side (upright failed)"),
 ("RR27-M-19", "Compute pack clamp", "PETG", "WAIT", 1, "41 x 10 x 32", "4", "15 min", "RRP-050", [("RRP-086", 2)], "2x M3", "cad09p3", "Pack 105 x 34 x 24"),
 ("RR27-M-20a", "Soft pad clamp/pack (print 2)", "TPU 95A", "WAIT", 2, "24 x 30 x 1", "1", "10 min", "RRP-049, RRP-050", [], "", "cad09p3", "Glued"),
 ("RR27-M-20b", "End pad, drive pack 3 mm", "TPU 95A", "WAIT", 1, "40 x 28 x 3", "4", "25 min", "RRP-049", [], "", "cad09p3", ""),
 ("RR27-M-20c", "End pad, compute pack 3 mm", "TPU 95A", "WAIT", 1, "30 x 20 x 3", "2", "15 min", "RRP-050", [], "", "cad09p3", ""),
 ("RR27-M-24", "Bumper foam carrier (ribbed C-beam)", "PETG", "WAIT", 1, "192 x 47 x 14", "45", "140 min", "RRP-078", [("RRP-086", 4)], "", "cad09p3", "2 screws into skid plate, 2 into Traxxas bumper"),
 ("RR27-M-25a", "Body post front, magnetic (print 2)", "PETG", "WAIT", 2, "19 x 24 x 16", "6", "20 min", "RRP-016", [("RRP-084", 2), ("RRP-126", 2)], "2x M3", "cad09p3", "Front tower thickness 5 mm assumed"),
 ("RR27-M-25b", "Body post rear, magnetic (print 2)", "PETG", "WAIT", 2, "19 x 22 x 16", "5", "20 min", "RRP-016", [("RRP-084", 2), ("RRP-126", 2)], "2x M3", "cad09p3", ""),
 ("RR27-M-26a", "Camera mast foot (CP10)", "Al 6061", "MAKE", 1, "", "", "", "RRP-073", [("RRP-086", 2), ("RRP-117", 2)], "", "cad09", "Machined. Whole camera pod comes off and back to the same place"),
 ("RR27-M-26b", "Camera mast tube 80 mm", "CF 20x20x2", "MAKE", 1, "80", "", "", "RRP-073", [], "", "cad09", "Cut from RRP-122"),
 ("RR27-M-26c", "Camera bar tube 88 mm", "CF 20x20x2", "MAKE", 1, "88", "", "", "RRP-073", [], "", "cad09", "Cut from RRP-122"),
 ("RR27-M-26e", "Front D435i clamp plate, sleeved", "PETG", "PRINT-NOW", 1, "86 x 36 x 4", "13", "45 min", "RRP-062", [("RRP-120", 2), ("RRP-084", 2), ("RRP-118", 2)], "", "cad12", "NAME CLASH: SolidWorks mounts.csv calls the clamp M-26d and the aluminium bar-to-mast block M-26e. Print files call the clamp M-26e. See GAPS."),
 ("RR27-M-27a", "Rear D435i bracket (inside the box)", "Al 6061", "MAKE", 1, "", "", "", "RRP-062", [("RRP-084", 2), ("RRP-117", 2)], "", "cad09", "Machined. Rear camera glass at x -158.5, z 230 (aero rev B)"),
 ("RR27-M-27b", "Rear camera visor", "PETG", "WAIT", 1, "120 x 58 x 6", "16", "50 min", "RRP-062", [], "", "cad09p3", "Print with the signature box"),
 ("RR27-M-31", "Electronics deck, 20 mm M3 grid", "CF 3 mm", "MAKE", 1, "", "", "", "RRP-072", [], "", "cad09", "Waterjet/CNC. Must fit |y|<=88 (x -32..95) and <=70 (x>100) under the aero cowl"),
 ("RR27-M-33", "Jetson Nano B01 tray", "PETG", "PRINT-NOW", 1, "80 x 140 x 8", "22", "70 min", "RRP-060", [("RRP-081", 4), ("RRP-086", 2), ("RRP-117", 2), ("RRP-131", 2)], "4x M2.5", "cad12", ""),
 ("RR27-M-34", "Jetson fan guard", "PETG", "PRINT-NOW", 1, "40 x 40 x 2", "2", "10 min", "RRP-061", [], "", "cad12", "Shares the 4 fan screws (length VERIFY)"),
 ("RR27-M-35b", "Nucleo F401RE tray (bosses OD 8)", "PETG", "PRINT-NOW", 1, "80 x 120 x 12", "21", "65 min", "RRP-064", [("RRP-085", 2), ("RRP-083", 1), ("RRP-086", 2), ("RRP-117", 2)], "2x M3, 1x M2.5", "cad12", "Hole by the pin header is M2.5"),
 ("RR27-M-36", "IMU mount on the camera bar (THE car IMU mount)", "PETG", "PRINT-NOW", 1, "40 x 28 x 7", "5", "20 min", "RRP-063", [("RRP-089", 2), ("RRP-081", 4), ("RRP-131", 2)], "4x M2.5 (hole 3.4)", "cad12", "Rigid (13 Dec team decision), board level with the lens, +X arrow = forward"),
 ("RR27-M-37a", "FSESC plate 2 mm", "Al 6061", "MAKE", 1, "", "", "", "RRP-047", [("RRP-084", 4)], "", "cad09", "Case runs 60-85 C: no plastic under it. Screw length into case VERIFY"),
 ("RR27-M-37b", "FSESC corner guide (print 4)", "PETG", "WAIT", 4, "13 x 13 x 9", "0.5", "6 min", "RRP-047", [], "", "cad09p3", "Bonded to M-37a, locates only"),
 ("RR27-M-38b", "Box shelf, ribbed (over the FSESC)", "PETG", "PRINT-NOW", 1, "119 x 119 x 8", "51", "150 min", "RRP-075", [("RRP-086", 3), ("RRP-119", 1)], "M3, 1 per used grid hole (16 max)", "cad12", "Replaces M-38 (60 Hz, failed). Fit all 4 corner screws"),
 ("RR27-M-39a", "Receiver tray", "PETG", "MEASURE-FIRST", 1, "40 x 80 x 3", "11", "35 min", "RRP-068", [("RRP-086", 2)], "", "cad09p2", "Receiver 47 x 26.2 x 15 assumed"),
 ("RR27-M-39b", "Receiver bridge", "PETG", "MEASURE-FIRST", 1, "70 x 16 x 9", "3", "10 min", "RRP-068", [], "", "cad09p2", ""),
 ("RR27-M-40a", "UBEC tray", "PETG", "MEASURE-FIRST", 1, "20 x 80 x 3", "5", "20 min", "RRP-052", [("RRP-086", 2)], "", "cad09p2", "UBEC 43 x 17 x 8 assumed"),
 ("RR27-M-40b", "UBEC bridge", "PETG", "MEASURE-FIRST", 1, "70 x 9 x 14", "3", "15 min", "RRP-052", [], "", "cad09p2", ""),
 ("RR27-M-41a", "Kill relay tray", "PETG", "MEASURE-FIRST", 1, "20 x 80 x 3", "5", "20 min", "RRP-053", [("RRP-086", 2)], "", "cad09p2", "Relay 38 x 16 x 17 assumed"),
 ("RR27-M-41b", "Kill relay bridge", "PETG", "MEASURE-FIRST", 1, "70 x 18 x 9", "3", "10 min", "RRP-053", [], "", "cad09p2", ""),
 ("RR27-M-42a", "Fuse holder tray (print 2)", "PETG", "MEASURE-FIRST", 2, "20 x 60 x 3", "4", "15 min", "RRP-054", [("RRP-086", 4)], "", "cad09p2", "Holder 25 x 9 x 17 assumed"),
 ("RR27-M-42b", "Fuse holder bridge (print 2)", "PETG", "MEASURE-FIRST", 2, "50 x 18 x 9", "2", "10 min", "RRP-054", [], "", "cad09p2", ""),
 # withdrawn / superseded
 ("RR27-M-01", "Jetson tray (print pack v1)", "PETG", "WITHDRAWN", 0, "", "", "", "RRP-060", [], "", "", "Board sits where the mast stands. Use M-33"),
 ("RR27-M-02", "Receiver tray (print pack v1)", "PETG", "WITHDRAWN", 0, "", "", "", "RRP-068", [], "", "", "Too big for the box shelf. Use M-39"),
 ("RR27-M-03", "UBEC tray (print pack v1)", "PETG", "WITHDRAWN", 0, "", "", "", "RRP-052", [], "", "", "Use M-40"),
 ("RR27-M-04", "Relay tray (print pack v1)", "PETG", "WITHDRAWN", 0, "", "", "", "RRP-053", [], "", "", "Use M-41"),
 ("RR27-M-12", "Power board tray (first version)", "PETG", "WITHDRAWN", 0, "", "", "", "RRP-051", [], "", "", "Floppy upright (26-38 Hz). Use M-12b"),
 ("RR27-M-35", "Nucleo tray (first version)", "PETG", "WITHDRAWN", 0, "", "", "", "RRP-064", [], "", "", "Use M-35b"),
 ("RR27-M-38", "Box shelf (flat)", "PETG", "WITHDRAWN", 0, "", "", "", "RRP-075", [], "", "", "Shook at 60 Hz on the 62 Hz driveshaft line. Use M-38b"),
]

IMUB = [
 ("RR27-IMUB-P1", "IMU laser base, P1 base plate", "Acrylic 3 mm", 1),
 ("RR27-IMUB-P2a", "IMU laser base, P2a (4 captive M3 nut pockets)", "Acrylic 3 mm", 1),
 ("RR27-IMUB-P2b", "IMU laser base, P2b spacer (glued to P1+P2a)", "Acrylic 3 mm", 1),
 ("RR27-IMUB-P3", "IMU laser base, P3 removable deck (holds BNO085)", "Acrylic 3 mm", 1),
 ("RR27-IMUB-C1", "IMU laser base, C1 test coupon (cut first)", "Acrylic 3 mm", 1),
]

AERO = [
 ("RR27-AERO-01", "Aero shell, main body OML (rev B)", "RR27_AERO_01_main_body_OML.step"),
 ("RR27-AERO-02", "Aero shell, front camera pod OML", "RR27_AERO_02_camera_pod_OML.step"),
 ("RR27-AERO-03", "Aero shell, camera pylon NACA 0025", "RR27_AERO_03_pylon_NACA0025.step"),
 ("RR27-AERO-04", "Signature box OML (reference only)", "RR27_AERO_04_signature_box_OML_reference.step"),
 ("RR27-AERO-90", "Front camera keep-out volume (reference)", "RR27_AERO_90_camera_keepout_REFERENCE.step"),
]

# Current design replacing the rev C CP part, for RRP-072..080
CURRENT = {
 "RRP-072": ("RR27-M-31", "MAKE", "Rev C CP08 STEP kept for history. Current: 3 mm CF deck M-31 with 20 mm M3 grid + nut rails M-08. CP08 was sized for Orin, not Nano."),
 "RRP-073": ("RR27-M-26a/b/c/e", "MAKE", "Rev C CP09 superseded. Current: CF 20x20x2 tube spine + 6061 foot/block (PETG pod failed at 129 Hz). 1 front + 1 rear D435i (Sd 16 Dec)."),
 "RRP-074": ("RR27-M-26a", "MAKE", "Rev C CP10a/b superseded. Current: 6061 mast foot M-26a, keep metal (printed CP10 failed)."),
 "RRP-075": ("SolidWorks BX_signature_box / BX_lid / M-38b", "MAKE", "Rule box 12 x 12 cm; make 126 mm (120 = zero margin). Rear D435i, URM37, FSESC, receiver/UBEC/relay inside. Ask organisers if rear-face openings are allowed."),
 "RRP-076": ("RR27-M-36 (car) / RR27-IMUB (acrylic option)", "PRINT-NOW", "Rev C CP12/CP13 isolated cradle superseded by the 13 Dec rigid decision. Car: M-36 on the camera bar. Option: acrylic base on the 19 mm alu bracket (RR27-IMUB)."),
 "RRP-077": ("RR27-M-17a", "WAIT", "Rev C CP14 superseded by M-17a."),
 "RRP-078": ("RR27-M-24 + RRP-108 foam", "WAIT", "Rev C CP15 superseded. EVA 50 mm on the ribbed C-beam carrier M-24 (flat carrier failed)."),
 "RRP-079": ("RR27-M-17b", "WAIT", "Designed as split collar M-17b."),
 "RRP-080": ("RR27-M-15", "MEASURE-FIRST", "Designed as M-15 on the rear wall of the box."),
}

OWNED = {"RRP-051", "RRP-060", "RRP-062", "RRP-063", "RRP-064", "RRP-067"}

# official datasheet / documentation pages (maker sites; the cloud cannot download them, links work for people)
DSURL = {
 "RRP-001": "https://traxxas.com/slash-4x4-vxl-ultimate-68277-4 (Support tab: owner's manual, exploded views, parts list)",
 "RRP-030": "https://servodatabase.com/servo/traxxas/2075x",
 "RRP-031": "https://cdn.shopify.com/s/files/1/0024/8617/3749/files/TRA-3351R_manual.pdf",
 "RRP-047": "https://flipsky.net/products/flipsky-fsesc-6-7-pro-based-upon-vesc-6-6 (specs) ; VESC hardware: https://github.com/vedderb/bldc-hardware",
 "RRP-048": "https://traxxas.com (VXL-3s ESC 3355R instructions, in the Slash manual)",
 "RRP-049": "https://robu.in/product/bonka-11-1v-5200mah-45c-3s-hardcase-lithium-polymer-battery-pack-lipo/",
 "RRP-054": "https://www.littelfuse.com (ATOF 287 series blade fuse datasheet, part 0287005)",
 "RRP-055": "https://www.amass.top (XT60 product datasheet)",
 "RRP-056": "https://www.amass.top (3.5 mm gold bullet GC3510)",
 "RRP-060": "https://developer.nvidia.com/embedded/jetson-nano-developer-kit",
 "RRP-062": "https://www.intel.com/content/www/us/en/products/sku/190004/intel-realsense-depth-camera-d435i/downloads.html",
 "RRP-063": "https://learn.adafruit.com/adafruit-9-dof-orientation-imu-fusion-breakout-bno085 ; CEVA BNO08X datasheet (ceva-ip.com)",
 "RRP-064": "https://www.st.com/en/evaluation-tools/nucleo-f401re.html",
 "RRP-065": "https://www.farnell.com/datasheets/3154558.pdf (SS400 series; check SS451A pin order before soldering)",
 "RRP-067": "https://wiki.dfrobot.com/URM37_V5.0_Ultrasonic_Sensor_SKU_SEN0001_",
 "RRP-068": "https://www.rcscomponents.kiev.ua/datasheets/FS-IA10B-inf.pdf",
 "RRP-069": "WS2812B datasheet V2.0 (Worldsemi), local copy in this folder",
 "RRP-097": "https://www.skyrc.com (T100 manual)",
 "RRP-098": "https://www.flysky-cn.com (FS-i6X manual)",
 "RRP-117": "ISO 8734 dowel pin dimensions: any supplier catalogue (Misumi, McMaster 98381A)",
 "RRP-130": "https://www.analog.com/en/products/adxl375.html",
}

# local datasheet files: id -> list of (repo path on main or local file to copy)
DSLOCAL = {
 "RRP-001": [("copy", "/mnt/project-files/rr27-new-car-real-parts-2026-12-16/68277-4_parts_list.pdf")] + [("main", p) for p in SLASH_DS],
 "RRP-031": [("main", KBDS + "motor_esc/traxxas_velineon_3500_3351R_manual.pdf"), ("main", KBDS + "motor_esc/traxxas_velineon_3500_rebuild_KC2326.pdf")],
 "RRP-060": [("main", KBDS + "compute/jetson_nano_module_datasheet_DA-09366_v1.2.pdf"), ("main", KBDS + "compute/jetson_nano_developer_kit_user_guide.pdf")],
 "RRP-062": [("main", KBDS + "camera/realsense_D400_series_datasheet_Mar2026.pdf")],
 "RRP-064": [("main", KBDS + "mcu_stm32/stm32_nucleo64_UM1724_user_manual.pdf"), ("main", KBDS + "mcu_stm32/nucleo-f401re_data_brief.pdf"), ("main", KBDS + "mcu_stm32/stm32f401re_datasheet.pdf"), ("main", KBDS + "mcu_stm32/stm32f401_reference_manual_RM0368.pdf")],
 "RRP-069": [("copy", "/home/user/dl/WS2812B.pdf")],
 "RRP-128": [("main", KBDS + "motor_esc/hobbywing_quicrun_fusion_se_manual.pdf"), ("main", KBDS + "motor_esc/hobbywing_quicrun_fusion_se_leaflet.pdf")],
}


def load_pl():
    return json.load(open(PL))
