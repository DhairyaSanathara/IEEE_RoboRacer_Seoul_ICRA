# Realistic stock Traxxas Slash 4x4 VXL 68386-4 (body on/off) and race car rev F

Built 13 Dec 2026 in Sd's Fusion, project **"RR27 Full Car (Slash 68386-4)"**:

- **RR27 Slash 68386-4 - realistic stock look (body on)**. This is the Slash running gear on aluminium tub v3, with these parts added:
  - realistic tyres: 112 mm, with lugs
  - split-spoke wheels with beadlock rings
  - tube front bumper and skid plate
  - a short-course body shell
  - To see the bare chassis, hide the body: Browser > "Slash 68386-4 realistic..." > Bodies > "Body shell", lightbulb.
- **RR27 full car rev F - race car on realistic Slash 68386-4**. This is rev E (race kit on tub v3) with the same realistic wheels, tyres and bumper, and no body.

## Where the shape comes from
- Traxxas 68386-4 spec photos: side view (wheelbase 324 mm, length 568 mm) and front view (width 296 mm, height 193 mm).
- The body outline was traced from those photos (side profile intersected with front profile, then shelled 1.5 mm). The open bed and the cab windows are cut in.
- Model body is 516 x 276 x 164 mm. Body top is 193 mm above ground.
- This is a look-alike for layout and presentation. It is **not** Traxxas CAD: no official Slash CAD is published.

## Scripts (run in Fusion: Text Commands, Py)
1. `realistic_slash.py` builds both designs.
2. `refine_body.py` cuts the bed and windows.
3. `fix_body_extents.py` sets the body width/length extents and re-renders.
4. `snap_check.py` makes the orthographic renders and dumps bounding boxes.
