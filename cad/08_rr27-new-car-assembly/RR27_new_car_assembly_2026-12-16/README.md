# RR27 new car: first full assembly from the collected parts (16 Dec 2026)

**What this is:** the whole car in one STEP assembly, built from the 95 parts collected the same day
(`cad/07_rr27-new-car-real-parts/`). Open `RR27_new_car_assembly_2026-12-16.step` in SolidWorks
(File > Open, type STEP). It opens as an assembly with 4 sub-assemblies:

| Sub-assembly | What | How real |
|---|---|---|
| A_SLASH_running_gear_PROVISIONAL (180 parts, named `PROV_SLASH_*`) | Slash 4x4 arms, hubs, shocks, diffs, driveshafts, motor, servo, wheels | **PROVISIONAL.** Traxxas publishes no CAD. The shapes come from the team's Slash model (exploded views + published 568 x 296 mm, WB 324). Swap each one after calipering (VERIFY list). This model has the VXL slipper clutch; the Ultimate has a centre diff. |
| B_OUR_PLATES_CP01-CP15_revD (26) | our bottom plate, top deck, electronics deck, mast, box, IMU mount, bumper plate | our design (rev D), unchanged |
| C_ELECTRONICS_AND_SENSORS_collected (32, named `RRP-NNN_*`) | Jetson Nano B01, 2x D435i, BNO085, FSESC 6.7 PRO, both packs, receiver, UBEC, relay, fuses, voltage sensor, URM37, LED, fan, hall S1 + magnet collar, S2 magnets | real 3rd-party models (D435i, Jetson, BNO085, TO-92) or datasheet-size envelopes. The Bosch board is a placeholder: its outline is unknown. |
| D_KEPT_FROM_revD (12) | Nucleo F401RE (rebuilt from ST board files), EVA bumper foam, power button, IMU isolators, deck/mast/box screws | as rev D |

Frame: origin on the ground at mid-wheelbase, x forward, y left, z up, mm.

## Where things go
- **Deck CP08:** Jetson Nano on 4 x 8 mm standoffs (left), 40 mm fan on its heatsink, Nucleo (right).
- **Mast CP09:** 2 x D435i side by side, centres y +-60 (120 mm apart), 211 mm above the ground, looking forward.
- **Bottom plate CP01:** drive pack 3S 5200 in the stock battery spot, compute pack 3S 2500 on the right, BNO085 in the CP13 cradle near the CG, magnet collar + hall S1 on the front centre shaft (CP14 bracket, 3.4 mm air gap).
- **Signature box (rear):** FSESC 6.7 PRO on the box floor on 4 mm foam pads; a new printed shelf above it carries receiver, UBEC, relay, voltage sensor and 2 fuse holders; the Bosch board sits higher, clear of the power button. URM37 on the box rear face looking back, status LED on the box top.

## Checks (cadquery, in `checks.json`)
- Envelope **L 598 x W 298 x H 312 mm** (rules: L 511-625, W 266-326, H <= 400). Pass.
- Mass estimate **4.57 kg** (limit 5 kg), CG about x -7, y -1, z 90 mm. The Slash rolling chassis is an estimate (1.65 kg): weigh the real car.
- **0 unexpected clashes.** Two overlaps are known design changes, not errors:
  1. BNO085 vs CP13 cradle: the pocket was cut for the smaller BMI088. Widen it to 25.4 x 22.9.
  2. Drive pack vs CP06 strap: the hard-case 3S 5200 is about 37 mm tall, about 11 mm taller than the stock pack. Lengthen the battery posts after measuring the pack.

## Changes our parts need for this hardware (design work, next step)
- CP08: hole pattern for the Jetson Nano (86 x 58, M2.5) instead of the Orin carrier.
- CP09 mast: D435i holes (2 x M3 on the camera back) instead of the OV9281 34 x 34 pattern. Each D435i is 90 mm wide, so with 120 mm between centres they overhang the mast top bar by about 23 mm each side: widen the bar or bring the cameras closer.
- CP13: bigger pocket (above). CP06 posts: longer (above).
- New parts: the box shelf (provisional plate in the model), magnet collar RRP-079 (provisional, bore 12.1 until the centre-shaft OD is measured), URM37 bracket RRP-080.
- **Hall S2 is not placed:** in the provisional Slash transmission there is no free spot 1.5 mm from the spur magnets on either face. Decide after measuring the real centre diff and gear cover, or use the Traxxas 6538/6539 telemetry parts.

## Waiting on Sd
1. Run `get_blocked_files.ps1` (in the parts collection) once on the laptop for the maker files the cloud could not download.
2. Caliper the 69-item VERIFY list. Then replace the PROV_SLASH parts one by one: in SolidWorks, replace component, keep the mates to our plates.

## Rebuild
`source/rr27_newcar_asm.py OUTDIR` (needs cadquery + shapely, and the parts collection folder). Renders: `source/render.py OUTDIR iso side top deck`.
