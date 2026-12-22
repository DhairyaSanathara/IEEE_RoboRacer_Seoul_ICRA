# How to use and update the vehicle knowledge base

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
