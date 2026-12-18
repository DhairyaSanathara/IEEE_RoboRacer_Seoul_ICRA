"""Write vehicle-kb/README.md (index), GAPS_AND_VERIFY.md, HOW_TO_USE.md from the built register."""
import sys, os, json, csv, shutil
sys.path.insert(0, os.path.dirname(__file__))
from kbdata import SYSTEMS, STATUS, CADQ, SRC

OUT, W14 = sys.argv[1], sys.argv[2]
R = f"{OUT}/00_REGISTER"
st = json.load(open(f"{R}/stats.json"))
reg = json.load(open(f"{R}/register.json"))
rows = list(csv.DictReader(open(f"{R}/RR27_master_parts_register.csv")))
roll = list(csv.DictReader(open(f"{R}/RR27_fastener_rollup.csv")))
GH = "https://github.com/DhairyaSanathara/IEEE_RoboRacer_Seoul_ICRA"
DF = "https://drive.google.com/drive/folders/"

os.makedirs(f"{R}/img", exist_ok=True)
for f in ["body_off_iso_front.png", "body_on_iso_front.png"]:
    shutil.copy2(f"{W14}/cad/09_rr27-solidworks-native/renders/{f}", f"{R}/img/{f}")

bs = st["by_status"]
sysrows = "\n".join(f"| [{s[0]} {s[2]}]({s[0]}_{s[1]}/README.md) | {st['counts'][s[0]]} |" for s in SYSTEMS)
status_rows = "\n".join(f"| `{k}` | {v} | {bs.get(k, 0)} |" for k, v in STATUS.items())
notlist = [r for r in rows if r["Status"] == "NOT-ON-LIST"]
nl = "\n".join(f"| {r['ID']} | {r['Name']} | {r['Notes'][:110]} |" for r in notlist)

readme = f"""# RR27 Vehicle Knowledge Base — START HERE

Everything about the **physical car** for IEEE RoboRacer ICRA 2027 (Seoul), from the base Traxxas Slash down to every screw, insert, connector and socket. One folder per part, one master register, one ID per item. Owner: Vehicle Engineering (chassis, suspension, CAD, drivetrain). Built 18 Dec 2026.

**Drive copy:** [00 RR27 Vehicle KB - START HERE](https://docs.google.com/document/d/1KunlchwvAw6tGZEQCAQ1RU9L1HIZU6Dv_t-eIYPLEyM) and folder [05_VEHICLE_KB](https://drive.google.com/drive/folders/1uRRZxJ53XXj7cvBizqdcgoEVMN-4MgrH) (one zip per system + register + gaps doc) in *RoboRacer Parts Library*.

![RR27 car, SolidWorks stage 2, body off](00_REGISTER/img/body_off_iso_front.png)

**{st['total']} items · {st['files']} files (CAD, drawings, datasheets, images) · {st['gaps']} items with an open gap.**

## 1. Where to look first
| I want to… | Go to |
|---|---|
| See every part in one table (filter by system, status, gaps) | [`00_REGISTER/RR27_Vehicle_Master_Parts_Register_2026-12-18.xlsx`](00_REGISTER/RR27_Vehicle_Master_Parts_Register_2026-12-18.xlsx) (also `.csv`, and the live Google Sheet [RR27 Vehicle Master Parts Register](https://docs.google.com/spreadsheets/d/11OQ8Xg24mgri-FdQSPtSCAfmAtUi1rVGfit16y_nFf0)) |
| Know what is still missing (no CAD, no datasheet, not bought, not measured) | [`00_REGISTER/GAPS_AND_VERIFY.md`](00_REGISTER/GAPS_AND_VERIFY.md) |
| Know how many screws / inserts / dowels the car needs | [`00_REGISTER/RR27_fastener_rollup.csv`](00_REGISTER/RR27_fastener_rollup.csv) and the "Fastener roll-up" sheet |
| Print something | [08 Printed mounts](08_printed-mounts/README.md): status `PRINT-NOW` = safe today; STL + STEP + 3MF + SolidWorks + preview image in each folder |
| Send a part to a machinist or laser shop | [09 Machined, carbon and laser-cut](09_machined-cf-laser/README.md) |
| Find a datasheet | the part's `datasheet/` folder or its PART.md "Links" (maker PDFs that the cloud could not download are linked) |
| Add or change a part | [`00_REGISTER/HOW_TO_USE.md`](00_REGISTER/HOW_TO_USE.md) |

## 2. Systems
| System | Items |
|---|---|
{sysrows}

## 3. IDs (one scheme, no new numbering)
- **RRP-NNN**: anything we buy, get in the Slash kit, already own, or a standard part. Same numbers as the Drive *RoboRacer Parts Library* (RRP-001 = the car, RRP-002..096 from the 16 Dec real-parts collection, RRP-097+ added 18 Dec).
- **RR27-M-NN[a-e]**: our mounts and brackets (SolidWorks car, mount standard RR27-MS1). A letter = a part of a set or a fixed revision (M-38 → M-38b).
- **RR27-IMUB-xx**: laser-cut acrylic IMU base plates. **RR27-AERO-NN**: aero shell study.
- The chassis document numbers **RR27-CH-xxx** (team Drive *car_2*) are document/package numbers, not part numbers; they stay as they are.

Each part folder: `PART.md` (spec, status, files, links, buying, fasteners, VERIFY) + `cad/` + `drawing/` + `datasheet/` + `images/` (only the subfolders that have files).

## 4. Status codes
| Code | Meaning | Items |
|---|---|---|
{status_rows}

CAD quality: A maker model or our design · B 3rd-party model of the real part · C our envelope from the datasheet · S ISO standard part · D **no CAD, measure the real part** (all 48 Traxxas parts: Traxxas publishes no CAD).

## 5. Rules for this knowledge base
1. **Authority for dimensions:** design-lead package sheet "1 Master dims" ([Drive]({DF}1Q7QKIGpP9W8L84Fq5vauheSFLKKS3x8z), repo `planning/vehicle/design-lead-package-2026-12-16/`, PR #15). Physical truth beats everything: if calipers disagree, fix Master dims first, then the CAD, then this register.
2. **Authority for buying:** the 16 Dec FINAL purchase list ([Drive 02_ORDERS]({DF}142vBieDCU4lHDYOJecdTNfu5vif0dDdn)). Prices here are copied from it for planning; order from the list.
3. **Never delete.** Superseded parts stay with status `WITHDRAWN` and a pointer to the replacement.
4. **One part, one folder, one ID.** New revision of our part = new letter (M-38 → M-38b), old one marked `WITHDRAWN`.
5. Regenerate after any change: edit `tools/kbdata.py`, run `tools/build_kb.py` and `tools/mk_index.py` (see HOW_TO_USE).

## 6. Not on the purchase list but needed ({len(notlist)})
| ID | Item | Why |
|---|---|---|
{nl}

Also: the car needs about **{st['thumb']} M3 x 12 thumb screws** but only 16 thumb knobs (M-09) are in the print pack: print about 28.

## 7. Where the source packages live
| Package | Repo (branch / PR) | Drive |
|---|---|---|
| Real-parts collection (16 Dec) | `cad/07_rr27-new-car-real-parts/` · PR #14 | [folder]({DF}16Ov1_yTwH5AkMkP65lPaqh-FQ1M9yw5b) |
| SolidWorks native car (stage 2) | `cad/09_rr27-solidworks-native/` · PR #14 | [renders]({DF}109w86itc3td1Dk-FH5mBhrzDHozY0bYo) (SLDPRT in repo) |
| PRINT NOW 17 Dec | `cad/12_PRINT_NOW_17_Dec_2026/` · PR #14 | [folder]({DF}1tDyXWW-FYG3X59s7RHPHt4GIWWW1wQNx) |
| Aero body rev B | `cad/10_rr27-aero-body/` · PR #16 | [folder]({DF}1l6n6GwtsHNtLV_-a-RYgUb2L5lw-zZfb) |
| IMU laser base | `cad/13_imu-laser-base-2026-12-17/` · PR #19 | [folder]({DF}1TEi9NZ4FbNHaaRfmRWfD0xWoPn_2pOkG) |
| Design-lead package | `planning/vehicle/design-lead-package-2026-12-16/` · PR #15 | [folder]({DF}1Q7QKIGpP9W8L84Fq5vauheSFLKKS3x8z) |
| Strength validation + mount standard RR27-MS1 | `planning/vehicle/structural-validation-2026-12-16/` · PR #17 | [folder]({DF}10vdjnJO9cvbxKc2KbZ16b_JKqyKVhhtp) |
| Final purchase list | `planning/purchasing/traxxas-order-wheelspin-2026-12-14/final/` · PR #11 | [02_ORDERS]({DF}142vBieDCU4lHDYOJecdTNfu5vif0dDdn) |
| Maker datasheets (Jetson, D435i, Nucleo, Velineon, Slash manuals) | `knowledge-base/03_datasheets/pdfs/` (main) | [Knowledge base]({DF}1PpXtB7ZkzoaoV2yj16-H9uqQc8WoZFra) |

These PRs are still open, so their paths exist on the PR branches until Sd merges them. This knowledge base carries its own copy of every small CAD file, so it works on its own.
"""
open(f"{OUT}/README.md", "w").write(readme)

# ---------------- GAPS
by = {}
for r in rows:
    for g in [x.strip() for x in r["Gaps"].split(";") if x.strip()]:
        by.setdefault(g, []).append(r)
order = ["Not on purchase list", "No CAD: measure", "CAD is an envelope only", "No datasheet", "No 2D drawing for the shop", "No STEP (STL/SLDPRT only)", "VERIFY open"]
G = ["# Gaps and VERIFY list (vehicle)", "", "Generated from the master register. Close a gap by adding the file to the part folder (or measuring), then regenerate.", "",
     "## Top 12 to close first", "",
     "1. **Weigh and measure the real Slash Ultimate** when it arrives: weight (model 5.29-5.31 kg vs the 5 kg limit), length (~618 vs 625 mm), battery bay, tub holes. This unlocks every `WAIT` mount and 48 `D` parts.",
     "2. **Caliper sizes of receiver, UBEC, kill relay, fuse holder, voltage sensor** (owed by Sd): unlocks the 12 `MEASURE-FIRST` trays/bridges.",
     "3. **Check the 3 BFMC power-board holes** on the real board before printing M-12b; buy M2 x 6 screws (RRP-121).",
     "4. **Buy the missing hardware** (section below): steel dowels 3x8, M3x30, M3x6, M2.5x12, M3x12 flat-head, 9 mm washers, 3.2x5x4 sleeves, 10x3 magnets, CF tube 20x20x2, 6061 plate/blocks, CF plate.",
     "5. **Print ~28 thumb knobs (M-09)**, not 16: the car uses about 27 thumb screws.",
     "6. **Resolve the M-26d / M-26e name clash**: print files call the camera clamp M-26e, SolidWorks calls it M-26d and uses M-26e for the aluminium block. Proposal: clamp = M-26d (printed), block = M-26e (6061); rename the STL on the next print-pack revision.",
     "7. **Deck material**: purchase list has an acrylic deck (Rs 1,800), the SolidWorks car and strength check use 3 mm carbon (M-31). Decide and update one of them.",
     "8. **2D drawings (PDF with tolerances) for the machined parts** M-26a, M-26e block, M-27a, M-31, M-37a before going to a shop. Export from SolidWorks on the laptop/HPC.",
     "9. **STEP exports** for every RR27-M part (many have STL + SLDPRT only): one SolidWorks batch export on the HPC.",
     "10. **Maker datasheets** the cloud could not download (FSESC 6.7 PRO, BNO085, SS451A, URM37, FS-iA10B, XT60, Bonka pack, UBEC, relay): download on the laptop into each part's `datasheet/` folder. Links are in each PART.md.",
     "11. **Which BNO085 board do we own** (Adafruit 4754 assumed; GY-BNO085 clone also modelled) and Jetson Nano revision (B01 assumed).",
     "12. **Signature box openings**: ask the organisers whether a rear camera window / vents in the 126 mm box are allowed.",
     ""]
for k in order:
    if k in by:
        G += [f"## {k} ({len(by[k])})", "", "| ID | Name | Status | VERIFY / note |", "|---|---|---|---|"]
        for r in by[k]:
            G.append(f"| {r['ID']} | {r['Name'].replace('|','/')} | {r['Status']} | {(r['VERIFY'] or r['Notes'])[:140].replace('|','/')} |")
        G.append("")
open(f"{R}/GAPS_AND_VERIFY.md", "w").write("\n".join(G))

# ---------------- HOW TO USE
H = """# How to use and update the vehicle knowledge base

## For any teammate
- Start at `vehicle-kb/README.md` (GitHub) or the Drive doc **00 RR27 Vehicle KB - START HERE** in *RoboRacer Parts Library*.
- Find a part by ID in the register (Excel, or the live Google Sheet "RR27 Vehicle Master Parts Register") → its folder → `PART.md`.
- In Drive the same tree is in *RoboRacer Parts Library / 05_VEHICLE_KB*: one zip per system plus the register.

## Add a new part
1. Pick the ID: next free **RRP-NNN** for anything bought or standard; next **RR27-M-NN** for our own mount.
2. Add one line to `tools/kbdata.py` (`NEW` list for bought/standard, `M` list for mounts, `BUY` list if it is on the purchase list).
3. Put its files in the source folder the line points to (or add a copy rule in `build_kb.py`).
4. Run:
```bash
cd vehicle-kb/tools
python3 build_kb.py ../ <path-to-a-checkout-of-branch-claude/project-thread-2bb07e>   # needs trimesh + matplotlib + openpyxl
python3 mk_index.py ../ <same path>
```
5. Commit with a message like `vehicle-kb: add RRP-135 <name>`; add a line to `PROJECT_LOG.md`.

## Change a part
- New revision of our mount: new letter (M-12 → M-12b). Set the old one to `WITHDRAWN` with the reason. Never delete files.
- Measured a real part: put the measurement in VERIFY → notes, change Master dims first (design-lead package), then CAD, then here.
- Bought something: the purchase register (Google Sheet "Purchases" tab) gets the invoice; here only the status changes (`ON-LIST` → `OWNED`).

## File naming inside a part folder
`<ID>_<Short-name>_<MATERIAL>_x<qty>.<ext>` for printed parts (already used by the print packs); maker files keep their maker names; datasheets `<ID>_<maker>_<doc>.pdf` when downloaded.

## Drive layout (RoboRacer Parts Library)
`00 RR27 Vehicle KB - START HERE` (Doc) · `RR27 Vehicle Master Parts Register (live)` (Sheet) · `RoboRacer Parts & Purchases Register` (purchases, invoices) · `01_PARTS` (RRP folders, existing) · `02_ORDERS` · `03_OUR_DESIGNS` · `04_REFERENCE` · `05_VEHICLE_KB` (system zips + register xlsx + gaps).
"""
open(f"{R}/HOW_TO_USE.md", "w").write(H)
os.makedirs(f"{OUT}/tools", exist_ok=True)
for f in ["kbdata.py", "build_kb.py", "mk_index.py"]:
    shutil.copy2(os.path.join(os.path.dirname(__file__), f), f"{OUT}/tools/{f}")
print("index ok", len(notlist))
