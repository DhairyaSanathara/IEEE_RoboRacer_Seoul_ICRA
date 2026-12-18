# Lab test track for ICRA 2027 RoboRacer

Written 11 Dec 2026. A practical plan to build a test track in the college lab that behaves like the
competition track: walls, width, floor, surface changes and the non-planar (3D) features we expect at ICRA 2027.

## 1. Short answer

- **Track width 1.0 to 1.5 m, walls at least 30 cm high.** Every 2026 RoboRacer race used a minimum width of 1 m
  ("aim for 1.5 m in most sections") and delimiters at least 30 cm high. Copy that.
- **Pick the layout by room size:** Option A (8 x 6 m room, 18 m lap), Option B (12 x 8 m, 29 m lap, recommended),
  Option C (20 x 10 m hall or indoor court, 46 m lap, competition-like with a track split and a bridge).
- **Cheapest walls that still look like the competition:** 300 mm strips of yellow 4 mm PP "sunpack" sheet with black tape
  stripes, standing on small ply L-feet weighted with half bricks. About Rs 15 per metre of wall plus feet. They bend
  round any curve, survive crashes and can be moved in minutes.
- **Add 3D features in modules:** a 0.10 m top-flat ramp (1:8 slopes), a wave panel, a half-width kicker, 40 mm curbs,
  an artificial-turf patch and a carpet patch. All plywood, all bolt-on, so the layout can change every week.
- **Cost:** about **Rs 15,000 (A), Rs 23,000 (B), Rs 39,000 (C)** including ramps and surfaces (prices Dec 2026, +-30%).
  Optional Rs ~8,000 upgrade: real striped PVC pipes on one straight and 6 inch ducts on the two hairpins.
- **Build time:** walls in one day with 4 people; ramps and surfaces over one more weekend.

## 2. What the real tracks look like (facts, with sources)

| Item | ICRA 2026 (Vienna) | IROS 2026 | IV 2026 | ICRA 2027 (Seoul) |
|---|---|---|---|---|
| Floor | painted/sealed concrete, high reflection, metal covers; side pull <= 20 N for a 3.8 kg Fiesta (mu about 0.54) | bare smooth concrete | carpet, low reflectiveness | to be announced |
| Walls | yellow or orange pipes with black stripes, cardboard boxes, wooden boards (never solid black) | yellow/orange striped pipes, black pipes | yellow striped pipes | to be announced |
| Wall height | at least 30 cm | at least 30 cm | at least 30 cm | - |
| Min width | 1 m (aim 1.5 m) | 1 m (aim 1.5 m) | 1 m (aim 1.5 m) | - |
| Area | 20 x 20 m (Master 40 x 20 m) | max 43 x 23 m | 30 x 30 m | - |
| Features | open walls, carpet surface changes (max 7 mm step), track splits (min 1 m), bridge (max 15 %, drawn at 7.2 deg, 0.5 m high, 2.5 m top) | open walls | - | "3D off-road, non-planar track" |

Sources: `knowledge-base/02_github_repos/past_races/*/competition_rules.md`, General Rules v3.2026 draft
(`knowledge-base/01_official_sites/rules/`), ICRA 2026 bridge drawing (`knowledge-base/04_design_reference/icra2026_bridge_side_profile_V3.pdf`).

**ICRA 2027 non-planar features (our best guess, not confirmed).** The official 2027 rules still say "to be announced".
The closest evidence is the organisers' Autoware off-road sim track `iv26` (indoor hall with walls): top-flat "jumbo" ramp
3.0 x 1.4 x 0.43 m, mini ramp 0.17 m, jump 0.30 m, wave 0.20 m, curbs 0.04 m, artificial turf, ramp sets about 1.5 m wide,
some covering only part of the lane. We build lower, gentler versions first (0.08-0.17 m) and raise them once the car copes.
The 0.43 m jumbo ramp needs a long run-up: at 1:8 it would be 3.4 m per side, so leave it until rules confirm it.

## 3. Layout options

![overview](layouts_overview.png)

| | Option A | Option B (recommended) | Option C |
|---|---|---|---|
| Room needed | 8 x 6 m (classroom, small lab) | 12 x 8 m (big lab, workshop, corridor junction) | 20 x 10 m (seminar hall, indoor court, atrium) |
| Track width | 1.0 m (rule minimum) | 1.2 m | 1.5 m (competition typical) |
| Lap (centerline) | 17.6 m | 29.4 m | 46.1 m |
| Tightest centerline radius | 0.81 m | 0.70 m (chicane, the car uses the full 1.2 m) | 0.94 m |
| Wall length | 35 m | 59 m | 104 m |
| Features | ramp 0.10 m, carpet, curb, turf, wave | ramp, half-width kicker, wave, turf, open-wall gap, carpet, curb | bridge on a track split (flat lane beside it), jump, curb x2, wave, turf, 0.17 m half-width ramp, carpet, open-wall gap |

Detailed drawings: `layout_A.png/pdf`, `layout_B.png/pdf`, `layout_C.png/pdf`. A 1/10 car with F1TENTH-type steering
(about 0.42 rad lock, 0.33 m wheelbase) turns on a radius of about 0.75 m, so all three are drivable at full lock.

**Different room shape?** Scale the drawing: keep width >= 1.0 m, centerline radius >= 0.8 m, island between two lanes
>= 0.3 m, and 0.3 m walkway outside the walls. A long corridor works too: a "dog-bone" (two hairpins joined by two
straights) needs only 3.5 m of corridor width for a 1.0 m track.

## 4. Walls

![features](features.png)

| Wall type | Rs per m of wall | Good | Bad | Use for |
|---|---:|---|---|---|
| **Yellow 4 mm sunpack strips 300 mm + black tape stripes** (recommended) | ~40 incl. feet | cheapest, bends to any radius, light, quick to move | thin; needs feet every 0.6 m | whole track |
| 3 x 110 mm PVC pipes stacked (330 mm), yellow tape + black stripes | ~400 | looks exactly like the competition pipes | rigid, straights only, heavy | one straight for camera training images |
| 2 x 6 inch aluminium flexible duct (300 mm) | ~230 | soft for crashes, classic F1TENTH look | shiny (reflections confuse depth cameras), tears | hairpin outer walls |
| Cardboard boxes 40 cm | free to ~130 | organisers use them too | move when hit | quick tests, obstacles |

Tips:
- **Make the walls look like Seoul, not like your lab.** We are camera-first: wall colour and texture train the
  perception. Use yellow and orange walls with black diagonal stripes, plus some plain cardboard; never solid black.
- Join strips with a 10 cm overlap and two binder clips. Feet: 12 mm ply L-brackets (or 3D-printed) every 0.6 m,
  each with a half brick or small sandbag.
- Put EVA foam tiles behind the outer wall of hairpins: that is where crashes happen.
- **Open walls:** leave 0.8 m gaps (always shorter than the track width) and mark the border with floor tape. The car
  must not drive through. This is a listed competition feature.

## 5. Floor and surface changes

- Use the lab floor as is (vitrified tile, Kota stone or epoxy all resemble sealed concrete). Clean it; dust changes grip.
- **Measure grip like the organisers do:** pull the car sideways with a luggage scale (wheels locked straight).
  mu = F / (m x 9.81). ICRA 2026 floor: about 0.54. Write your number down and use it in the sim and the speed planner.
- Surface patches (rule: step at the edge max 7 mm): low-pile carpet or runner (more grip), artificial grass 25-35 mm (the
  organisers' 3D track uses turf), PVC vinyl sheet (less grip). Tape the edges flat with floor tape.
- **Light:** the competition halls are dark with artificial light. Cover windows (sunlight blinds the RealSense
  IR stereo and causes reflections on shiny floors). Test once with lights dimmed.

## 6. 3D features (build drawings in `features.png/pdf`)

| Code | Feature | Size | Build |
|---|---|---|---|
| R1 | Top-flat ramp | 0.10 m high, 1:8 slopes (7.1 deg), 0.6-1.0 m top, 2.2-2.6 m long | 12 mm ply on 2x1 battens, ribs every 0.3 m |
| R2 | Mini ramp (organiser sim height) | 0.17 m, 1:8, 3.3 m long | same, later stage |
| R3 | Bridge (ICRA 2026 angle) | 0.25 m, 7.2 deg, 1.2 m top, 5.2 m long | 3 bolt-together modules, side barriers on top |
| W1 | Wave panel | 3 humps x 40 mm (60 mm option), 0.8 m pitch, 2.4 m | ribs from 18 mm ply, 4-6 mm flexible ply skin |
| K1 | Kicker / jump, half width | 0.08 m (0.10 m in C), 1:5 face | 12 mm ply, back edge chamfered 45 deg |
| C1 | Curb | 40 x 200 mm, red/white | pine half-round or split 110 mm PVC |

**Check your car first.** A car with clearance h and wheelbase L can take an angle change of about 2 atan(2h/L)
before it grounds at a crest; the bumper overhang limits the entry angle (atan(bumper height / overhang)). With 20 mm
clearance and a 0.33 m wheelbase that is about 14 deg at a crest, enough for 1:8 ramps. A low bumper 120 mm ahead of the
front tyre allows only 9.5 deg: add a feathered entry strip or raise the bumper. Measure the BFMC car before building R2/R3.

Put anti-slip rubber strip under every module so it does not slide when the car hits it.

## 7. Bill of materials (Dec 2026 prices, India)

Prices from Indian listings checked 11 Dec 2026 (IndiaMART, Moglix, industrybuying, dealer price guides): sunpack 4 mm
8x4 Rs 105-150 per sheet; 110 mm PVC 6 m Rs 375-1,100; 4-6 inch aluminium flexible duct 7.5 m Rs 500-850; 12 mm ply 8x4
Rs 1,900-2,900; 18 mm ply Rs 2,700-4,100; artificial grass 25-35 mm Rs 38-51 per sq ft; vinyl sheet Rs 24-40 per sq ft;
EVA foam 2x2 ft tiles about Rs 120; yellow/black floor tape Rs 90-130 per roll. Treat totals as +-30 %.

**Where to buy:** sunpack and EVA tiles from local packaging/signage shops or IndiaMART; plywood, battens and screws
from the nearest timber market (ask them to rip the strips and cut ramp parts, usually free or Rs 10-20 per cut); PVC
pipes from a plumbing shop; ducts from an HVAC/chimney shop; turf, carpet and vinyl from a carpet/flooring shop
(off-cuts are cheaper). The college workshop can cut ribs on a jigsaw or CNC.

#### Option A: classroom / small lab: about Rs 15,400

| Item | Qty | Unit | Rs/unit | Rs | Note |
|---|---:|---|---:|---:|---|
| Yellow PP sunpack sheet 4 mm, 8x4 ft (cut 4 strips of 300 mm) | 4 | sheet | 150 | 600 | 38 m of wall incl. 8% overlap |
| Wall feet: 12 mm ply offcut L-brackets or 3D-printed clips, 1 per 0.6 m | 64 | pc | 20 | 1,280 | ballast with half bricks / sandbags (free in most labs) |
| Black PVC tape 48 mm (diagonal stripes, like the competition pipes) | 3 | roll | 120 | 360 | 1 roll per ~15 m of wall |
| Floor marking tape 48 mm (centerline, start line, open-wall gaps) | 2 | roll | 130 | 260 |  |
| Binder clips 51 mm + zip ties (join strips) | 1 | lot | 600 | 600 |  |
| EVA foam tiles 2x2 ft 12 mm (crash pads on hairpin outer walls) | 8 | tile | 120 | 960 |  |
| Plywood 12 mm MR/BWR 8x4 (ramp decks, kicker) | 1 | sheet | 2,300 | 2,300 |  |
| Plywood 18 mm 8x4 (bridge top, wave ribs) | 1 | sheet | 3,000 | 3,000 |  |
| Flexible ply / 3 mm MDF 8x4 (wave skin) | 1 | sheet | 1,500 | 1,500 |  |
| Pine/sal battens 2x1 inch | 22 | m | 45 | 990 |  |
| Artificial grass 25-35 mm pile | 22 | sq ft | 45 | 990 |  |
| Low-pile carpet / runner (surface change) | 20 | sq ft | 35 | 700 |  |
| Curbs: pine half-round 40 mm or split 110 mm PVC + red/white paint | 1 | m | 250 | 250 |  |
| Screws, wood glue, hinges, anti-slip rubber strip under ramps, sandpaper | 1 | lot | 1,500 | 1,500 |  |
| Obstacle boxes (registration video: avoid obstacles), 2 cardboard boxes 40 cm | 2 | pc | 80 | 160 |  |
| **Total** | | | | **15,450** | |

#### Option B: big lab / workshop: about Rs 22,800

| Item | Qty | Unit | Rs/unit | Rs | Note |
|---|---:|---|---:|---:|---|
| Yellow PP sunpack sheet 4 mm, 8x4 ft (cut 4 strips of 300 mm) | 7 | sheet | 150 | 1,050 | 63 m of wall incl. 8% overlap |
| Wall feet: 12 mm ply offcut L-brackets or 3D-printed clips, 1 per 0.6 m | 106 | pc | 20 | 2,120 | ballast with half bricks / sandbags (free in most labs) |
| Black PVC tape 48 mm (diagonal stripes, like the competition pipes) | 5 | roll | 120 | 600 | 1 roll per ~15 m of wall |
| Floor marking tape 48 mm (centerline, start line, open-wall gaps) | 3 | roll | 130 | 390 |  |
| Binder clips 51 mm + zip ties (join strips) | 1 | lot | 600 | 600 |  |
| EVA foam tiles 2x2 ft 12 mm (crash pads on hairpin outer walls) | 12 | tile | 120 | 1,440 |  |
| Plywood 12 mm MR/BWR 8x4 (ramp decks, kicker) | 2 | sheet | 2,300 | 4,600 |  |
| Plywood 18 mm 8x4 (bridge top, wave ribs) | 1 | sheet | 3,000 | 3,000 |  |
| Flexible ply / 3 mm MDF 8x4 (wave skin) | 2 | sheet | 1,500 | 3,000 |  |
| Pine/sal battens 2x1 inch | 33 | m | 45 | 1,485 |  |
| Artificial grass 25-35 mm pile | 32 | sq ft | 45 | 1,440 |  |
| Low-pile carpet / runner (surface change) | 32 | sq ft | 35 | 1,120 |  |
| Curbs: pine half-round 40 mm or split 110 mm PVC + red/white paint | 1 | m | 250 | 250 |  |
| Screws, wood glue, hinges, anti-slip rubber strip under ramps, sandpaper | 1 | lot | 1,500 | 1,500 |  |
| Obstacle boxes (registration video: avoid obstacles), 2 cardboard boxes 40 cm | 2 | pc | 80 | 160 |  |
| **Total** | | | | **22,755** | |

#### Option C: hall / indoor court (competition-like): about Rs 38,800

| Item | Qty | Unit | Rs/unit | Rs | Note |
|---|---:|---|---:|---:|---|
| Yellow PP sunpack sheet 4 mm, 8x4 ft (cut 4 strips of 300 mm) | 12 | sheet | 150 | 1,800 | 113 m of wall incl. 8% overlap |
| Wall feet: 12 mm ply offcut L-brackets or 3D-printed clips, 1 per 0.6 m | 189 | pc | 20 | 3,780 | ballast with half bricks / sandbags (free in most labs) |
| Black PVC tape 48 mm (diagonal stripes, like the competition pipes) | 8 | roll | 120 | 960 | 1 roll per ~15 m of wall |
| Floor marking tape 48 mm (centerline, start line, open-wall gaps) | 4 | roll | 130 | 520 |  |
| Binder clips 51 mm + zip ties (join strips) | 1 | lot | 600 | 600 |  |
| EVA foam tiles 2x2 ft 12 mm (crash pads on hairpin outer walls) | 20 | tile | 120 | 2,400 |  |
| Plywood 12 mm MR/BWR 8x4 (ramp decks, kicker) | 4 | sheet | 2,300 | 9,200 |  |
| Plywood 18 mm 8x4 (bridge top, wave ribs) | 2 | sheet | 3,000 | 6,000 |  |
| Flexible ply / 3 mm MDF 8x4 (wave skin) | 2 | sheet | 1,500 | 3,000 |  |
| Pine/sal battens 2x1 inch | 84 | m | 45 | 3,780 |  |
| Artificial grass 25-35 mm pile | 49 | sq ft | 45 | 2,205 |  |
| Low-pile carpet / runner (surface change) | 41 | sq ft | 35 | 1,435 |  |
| Curbs: pine half-round 40 mm or split 110 mm PVC + red/white paint | 2 | m | 250 | 500 |  |
| Screws, wood glue, hinges, anti-slip rubber strip under ramps, sandpaper | 1 | lot | 2,500 | 2,500 |  |
| Obstacle boxes (registration video: avoid obstacles), 2 cardboard boxes 40 cm | 2 | pc | 80 | 160 |  |
| **Total** | | | | **38,840** | |

Optional upgrade (any option): six 110 mm PVC pipes 6 m (one striped straight, both sides, 3 high) Rs ~4,500 and four
6 inch ducts for the hairpins Rs ~3,400.

## 8. Build steps (two weekends)

1. **Measure the room** (length, width, pillars, doors, sockets). Choose A, B or C, or ask for a custom layout.
2. **Set out the track.** Tape a 1 m grid on the floor, or measure from two room walls. The `layout_X_setout.csv`
   gives a point every 0.5 m along the centerline with the left and right wall points (metres from the bottom-left
   room corner). Mark wall points with small tape crosses, then join them with floor tape.
3. **Cut wall strips:** 4 strips of 300 x 2440 mm per sunpack sheet (a utility knife and a straight edge is enough).
   Add black tape diagonal stripes every 200 mm before standing them up.
4. **Stand the walls:** L-foot every 0.6 m, half brick on each foot, strips overlapped 10 cm and clipped. Outer wall
   first, then inner. Foam tiles behind hairpin outer walls.
5. **Drive it flat first.** Teleop laps, then build the map (SLAM / visual SLAM) and run the stack. Fix walls that move.
6. **Add surfaces:** carpet and turf patches, edges taped.
7. **Build and add the 3D modules** one at a time (ramp, then wave, then kicker). Start each at walking speed.
8. **Photograph the track** from above (phone on a ladder) and keep the layout drawing up to date in the repo.

## 9. Using the track for testing

- **Same map in the sim:** `layout_X_map.png` + `.yaml` (0.05 m/px, f1tenth_gym / slam_toolbox format) and
  `layout_X_centerline.csv` (x, y, w_right, w_left, the F1TENTH racetrack format) load straight into our 2D sim, so
  sim and lab run on the same track. `layout_X.dxf` (mm, layers ROOM, WALL_OUTER, WALL_INNER, CENTERLINE, FEATURES)
  opens in Fusion/AutoCAD/LibreCAD.
- **Registration video:** final registration needs a ~1 minute video of the car driving autonomously and avoiding
  obstacles. Put two 40 cm cardboard boxes on the lab track and record it here.
- **Lap timing:** a phone at the start line (slow-motion video) is enough at first; later an IR break-beam on an ESP32.
- **Weekly change:** move a hairpin, move a ramp, swap a carpet patch. The competition track is new to everyone,
  so the stack must not be tuned to one layout. Keep a log: layout version, best lap, clean laps in a row, crashes.
- **Head-to-head:** with a second car (even a teleop RC car) on the 1.2-1.5 m layouts, practise overtaking and the
  "stop at the side after a crash" behaviour that earns the +1 m rule bonus.

## 10. Files

| File | What |
|---|---|
| `layouts_overview.png` | the three options at the same scale |
| `layout_A/B/C.png, .pdf` | dimensioned layout with feature legend |
| `layout_A/B/C.dxf` | CAD file in mm for setting out or editing |
| `layout_A/B/C_setout.csv` | set-out points every 0.5 m (centerline + both walls) |
| `layout_A/B/C_centerline.csv` | centerline in F1TENTH racetrack format |
| `layout_A/B/C_map.png/.yaml` | occupancy map for the simulators |
| `features.png/.pdf` | ramp, bridge, wave, kicker, curb, wall and clearance drawings |
| `bom.csv` | bill of materials for all options |
| `tools/` | Python that generates everything (edit `options.py` to change a layout, run `render.py`, `features.py`, `bom.py`) |
