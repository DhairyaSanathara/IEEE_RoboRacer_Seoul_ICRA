# Design reference (CAD / chassis) — for Sd

Version 1, 9 Dec 2026. Every number has a source. **VERIFY** = estimate or community number; measure with calipers before you cut or print anything that depends on it.

Sources used (short names):
- **RULES** = RoboRacer General Rules v3.2026-draft as posted on icra2027-race.roboracer.ai (copy: `01_official_sites/rules/roboracer-general-rules-3.2026-draft_as-posted-2026-12-08.txt`)
- **IROS26** = IROS 2026 competition rules (`02_github_repos/past_races/iros2026/competition_rules.md`), latest example of a competition-rules page
- **TRX** = Traxxas spec pages (Slash 4x4 Platinum 6804R on beta.traxxas.com; Slash 4x4 VXL on amainhobbies.com) and the owner's manuals in `03_datasheets/pdfs/chassis_traxxas/`
- **DECK** = official F1TENTH platform deck V3 drawing (Kim Luong, 2020-09-02), via GNU F1TENTH repo (MIT), files in `f1tenth_platform_deck/`
- **DS** = maker datasheets in `03_datasheets/pdfs/`

---

## 1. Rule envelope (what the finished car must fit)

| Limit | Rule value | Design target (our margin) | Source |
|---|---|---|---|
| Width | 296 mm ± 10 % → **266.4-325.6 mm** | 290-315 mm incl. bumper/body | RULES §Vehicle size |
| Length | 568 mm ± 10 % → **511.2-624.8 mm** | 540-600 mm incl. front foam bumper | RULES |
| Height | **≤ 400 mm** at all times (springs must not push it over) | ≤ 360 mm at full droop | RULES |
| Weight | **≤ 5 kg** fully equipped | ≤ 4.0 kg (Slash VXL RTR is 2.64 kg) | RULES |
| Motor | one motor; **≤ 0.237 N·m (100 A @ 3500 RPM/V) + 10 %** = 0.2607 N·m | Velineon 3500 or ≥ 3184 KV | RULES; see `03_datasheets/motor_torque_rule_check.md` |
| Drive battery | ≤ 4S LiPo for the motor; extra batteries for other parts unlimited | 4S drive pack + separate compute pack allowed | RULES |
| Front bumper | soft material, **≥ 5 cm thick**, must never fall off. Example kit TRA7436 + TRA7437 + TRA7415X | 50-60 mm foam, bolted (not glued only) | RULES |
| Signature box | the car must occupy **a 12 × 12 cm square at every horizontal plane from 10 cm to 30 cm above the ground**, LiDAR-visible material (cardboard OK), any colour that LiDARs see | 120 × 120 × ≥200 mm box, bottom face ≤ 100 mm, top ≥ 300 mm above ground, at the rear | RULES §Vehicle parameters |
| Reflectivity | must not hinder opponents' detection (no stealth materials/colours) | matte, non-black surfaces | RULES |
| LiDAR (if any) | ≤ 40 Hz, angular resolution ≥ 0.125° | not planned (3D race is camera-based) | RULES |
| External localisation | GPS / indoor positioning not allowed | - | RULES |
| Cost cap | ~US$5,000 from 2027 (estimate), retail price incl. custom-part manufacturing estimate | keep BOM < $3,000 | RULES |
| Sticker | space 40 × 15 mm, visible (front or top) | reserve on the body/deck | IROS26 |
| Transponder | free flat spot on the **bottom** of the car for the lap-timing transponder | flat 40 × 30 mm pad on chassis underside (VERIFY size with organisers) | IROS26 |
| Starting grid box | 570 × 300 mm (IROS 2026) | car must fit inside it | IROS26 |

Track facts from past competition rules (for clearance and sensor placement): delimiters ≥ 30 cm high; minimum track width 1 m (organisers aim for ≥ 1.5 m); delimiters are 25 ft air tubes (event toolkit `tube_layout`); ICRA 2026 added a bridge (slope) section, profile in `02_github_repos/tracks_and_maps/past_competition_tracks/icra2026_bridge_side_profile_V3.pdf`. ICRA 2027 is a non-planar off-road track (no numbers published yet).

## 2. Traxxas Slash 4x4 (the recommended base)

### 2.1 Published dimensions

| Item | Value | Source |
|---|---|---|
| Length | 568 mm (22.36") | TRX |
| Width | 296 mm (11.65") | TRX (6804R page) |
| Front / rear track | 296 mm / 296 mm (Traxxas quotes track = overall width) | TRX |
| Height (with body) | 193 mm (7.60") | TRX |
| Wheelbase | 324 mm (12.75") | TRX |
| Ground clearance | 72 mm (VXL, amainhobbies) / 47 mm (Platinum LCG) | TRX |
| Weight | 2.64 kg (VXL RTR) / 2.28 kg (Platinum) | TRX |
| Gear pitch | 32 pitch (≈ module 0.794) | TRX |
| Internal transmission ratio | 2.85:1 (manual: final ratio = spur × 2.85 ÷ pinion) | 68454-4 manual |
| Stock spur options | 50 T or 54 T; pinions 11-18 T; out-of-box 54/13 (68454-4) | 68454-4 manual |
| Tyres | 2.2"/3.0" short-course, ~105-109 mm OD (teams list 100-109 mm) | ICRA 2026 hardware lists |
| Wheel hex | 12 mm hex (Traxxas 1/10 standard, VERIFY) | community |
| Servo | Traxxas 2075 (VXL) digital waterproof | TRX |
| Our own Fusion model envelope | 540 × 298 × 186 mm (no body) | `/rr27-chassis/slash_detailed`, estimated |

### 2.2 Traxxas part numbers you will need (from project research 9 Dec 2026; check prices again)
| Part | Number | Note |
|---|---|---|
| Slash 4x4 VXL RTR | 68386-4 (was 68086-4; parts manual 68286-4) | rules-recommended family |
| Slash 4x4 Platinum LCG | 6804R | 568 × 296 × 214 |
| Ford Fiesta ST Rally (Slash 4x4 family) | 74054 | wb 324, L 535, track 281; most-used chassis at ICRA 2026 (14 of 29 cars) |
| Stock chassis tub | 6822 | Rs 3,856 Amazon.in (9 Dec) |
| Low-CG conversion kit | 7421 | replaces tub |
| Front bumper kit (rules example) | 7436 + 7437 + 7415X | 7415X is the foam |
| Velineon 3500 motor | 3351R | rebuild kit 3352R, bearings 5×11×4 |
| Motor mounting screws | 3931 (3×8 mm flat-head, hex) | 2 per motor |
| Bullet connectors 3.5 mm | 3342 | |
Full spares list (82 lines, estimated): `/mnt/project-files/rr27-chassis/slash_detailed/Slash_4x4_VXL_parts_and_spares.xlsx`. Exploded views with every part number: `03_datasheets/pdfs/chassis_traxxas/traxxas_slash_4x4_vxl_68286-4_parts_exploded.pdf`.

### 2.3 Fasteners (from the Traxxas manuals)
Hex drivers 1.5 / 2.0 / 2.5 mm; screw sizes used on the Slash: 2.5×10, 2.5×12, 3×4, 3×12, 3×15, 3×20, 4×10, 4×12, 4×14 mm (68454-4 manual). Body posts and shock towers are the usual places to pick up a deck.

### 2.4 Measure list before any CAD of mounts (VERIFY with calipers on the real car)
1. Body-post / standoff positions on the tub (x, y from rear axle and centreline) and post diameter.
2. Top of tub height at those posts above ground at ride height.
3. Shock tower top hole spacing, front and rear.
4. Battery bay inner L × W × H (decides 4S pack size).
5. Motor plate: motor bolt circle and slot range; pinion/spur centre distance.
6. Steering servo bay and servo horn position.
7. Free underside area for the transponder.
8. Wheel hex size and tyre OD under load.

## 3. F1TENTH platform deck (official design, MIT)
Files: `f1tenth_platform_deck/` (`platform_deck_original.dxf`, drawing PDF, modified 2025-10-12 DXF from the GNU team, bracer STEP, MIT licence). Hole tables exported from the DXFs: `platform_deck_original_holes.csv`, `platform_deck_modified_251012_holes.csv` (x, y from the lower-left of the outline, mm).

| Item | Original V3 | GNU modified 2025-10-12 |
|---|---|---|
| Outline | **310.0 × 183.7 mm** | 293.85 × 145.0 mm |
| Material | 0.25" (6.35 mm) acrylic | as original (we suggest 3 mm carbon or 5 mm polycarbonate for an off-road track) |
| Tolerance | ±0.01 (drawing note) | - |

Hole groups on the original drawing (labels as printed on the drawing):

| Group | Holes | Pattern (centre-to-centre) | Purpose |
|---|---|---|---|
| TX2 / Jetson devkit | 4 × Ø2.75 thru | **86.00 × 58.00 mm** | Jetson TX2/Nano/Orin Nano carrier (M2.5) |
| NX | 4 × Ø3.30 thru | 53.00 × ~40 (VERIFY on drawing) | Jetson Xavier NX devkit |
| LIDAR | 8 × Ø3.40 thru | two squares 40.00 and 53.00 (34.10 noted) | Hokuyo UST-10LX/20LX bolt patterns (M3) |
| VESC & power board | 3 × Ø3.30 thru | 66.04 / 40.64 spacing | VESC 6 + F1TENTH power board |
| Antenna | 2 × Ø4.50 thru | 34.10 | Wi-Fi antennas |
| Chassis attach | 4 × Ø5.50 thru | 40.00 × 67.00 | standoffs to the Slash body posts (VERIFY against the real car) |
| General | 8 × Ø3.30 thru | rows at 29.60 / 64.65 | standoffs / cable ties |
Interpretations of the purpose column come from the drawing labels; the exact pairing of each Ø3.3/Ø3.4 hole to a device should be checked against the PDF drawing.

Also in `/mnt/project-files/ready-made-chassis/`: TUM Slash platform mounts (MIT, STEP: replace glued standoffs), TUM camera/LiDAR mount, Sagol-Jengban printed deck (BSD-2, 183 × 187 mm).

## 4. Sensor and compute mounting data

| Device | Size | Mounting | Other design data | Source |
|---|---|---|---|---|
| RealSense D435/D435i | 90 × 25 × 25 mm, 75 g | 1 × ¼-20 UNC (bottom); 2 × M3 (back), 0.4 N·m; M3 spacing 45 mm (**VERIFY**) | depth origin = left imager, 17.5 mm from ¼-20 centreline; depth FOV 87° × 58°; min-Z 280 mm; USB-C cable needs ~30 mm bend room; aluminium bracket recommended for cooling | DS RealSense Tables 3-49, 3-52, 4-20, Fig.10-9 |
| Jetson Orin Nano devkit | carrier 100.00 × 79.00 mm (1.57 mm PCB, 16.7 mm max above / 4.3 mm below board); devkit 103.0 × 90.5 × 34.8 mm, 0.175 kg | 4 holes on 86 × 58 mm (M2.5, **VERIFY**) | 5.5 × 2.5 mm DC jack (devkit PSU 19 V); fan on module: keep ≥ 10 mm air gap above | DS SP-11324 Fig. 4-1, 4-2 |
| Jetson Nano devkit (B01) | 100 × 80 mm carrier | 86 × 58 mm (M2.5, VERIFY) | 5 V 4 A barrel J25 needs J48 jumper; passive heatsink good to 10 W at 25 °C | DS Jetson Nano devkit guide |
| Jetson module (Nano / Orin Nano) | 69.6 × 45 mm, 260-pin SO-DIMM | for a custom carrier | max mounting force 4.0 kgf (Nano) | DS |
| Nucleo-F401RE | 82.5 × 70 mm (VERIFY) | 4 × Ø3.2 holes (VERIFY on UM1724 mechanical figure) | USB mini-B at one end; morpho pins both sides: leave 15 mm clearance below if headers soldered | DS UM1724 |
| VESC 6 MkVI | ~ 70 × 40 mm board (VERIFY) | M3 (VERIFY) | phase wires 3.5/4 mm bullets; needs airflow | Trampa |
| Velineon 3500 | Ø36 × 56.1 mm can | 2 × M3 × 8 flat-head (3931) | 12 AWG leads | DS 3351R |
| Hokuyo UST-10LX (if used for the 2D test car) | 50 × 50 × 70 mm, 130 g | M3 pattern on base (on DECK LIDAR holes) | scan plane height ≈ 40 mm above its base (VERIFY) | Hokuyo |

## 5. Signature box spec (read carefully)
- Rule text: "At all times, the car MUST occupy a square-shaped space of size at least 12×12 cm at every horizontal plane between 10 and 30 cm above the ground. Usually, this is achieved by placing a 12x12x20cm box on top of the car at its back." The box must be LiDAR-perceivable (cardboard is fine); fins/wings are allowed if the signature stays.
- Design rules we derive: (a) the 12 × 12 cm cross-section must exist at z = 100 mm **and** z = 300 mm and everything in between, even with suspension compressed or at full droop; (b) the box's lower face must sit ≤ 100 mm above ground at maximum droop, so on a Slash (deck ~75-90 mm high) the box bottom must start at or just above deck level; (c) total height (box top) ≤ 400 mm: a 12 × 12 × 22 cm box starting at 90 mm ends at 310 mm, fine; (d) put the box at the rear so it does not block the front camera's 58° vertical depth FOV; (e) make it light (corrugated plastic or 3 mm foam board, ~80 g) and bolt it to the deck with a printed base ring (our earlier parts P09-P11 in `laptop-hub/cloud/chassis/`).
- In a camera-only 3D race opponents will detect cars visually, so the box also helps others' detection; it is still required by the draft rules.

## 6. Open items for Saturday
1. Decide race base: Slash 4x4 / Fiesta 74054 (bought) vs BFMC chassis (fails size band: 443 × 194 mm).
2. Measure list §2.4 on a real Slash (or the BFMC car until then).
3. Confirm D435 M3 spacing and Jetson hole pattern with calipers, then finalise the camera mast and compute plate.
4. Ask organisers: torque interpretation, 3D-track car specs, transponder size.
