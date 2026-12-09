# Odysiix race car v1 for IEEE RoboRacer (ICRA 2027)

This is the team's BFMC 2026 car turned into a race car for the ICRA 2027 RoboRacer 3D off-road race. The chassis, suspension, steering, motor, battery, electronics and Jetson deck are **kept exactly as they are**. Only the parts that the race needs are changed or added, and every printed mount is **one single solid part** so it can go straight to the printer.

## What changed and why

| Part | Change | Why |
|---|---|---|
| **W** Wheels | 85 x 35 mm knobbly off-road tyres (was 64 x 35 mm road tyres) on new printed rims | The race is on 3D off-road terrain. Bigger wheels give about 10 mm more ground clearance (tub to ground about 35 mm) and roll over bumps and gravel. |
| **W** Rims | Printed rims that fit the **stock Atom hubs**: the same 12 mm hex drive and M3 locknut as the original MV28055 rims | No new axles, hubs or extenders. Track and wheelbase stay the same (WB 231, track 150.5 mm), so steering geometry is unchanged. |
| **M1** ZED X Mini mount + roll guards + side sensor pockets | One printed part on top of the existing camera holder. It carries the ZED X Mini at 8° nose-down, with 2 side guards and a top bar that stand 5 mm higher than the camera. A pocket on the outside of each guard holds one HC-SR04 facing sideways | The organisers' car uses the ZED X Mini (depth + visual SLAM for 3D terrain). The guards protect the camera in a rollover. The side sensors replace LiDAR for side distance |
| **M2** Front foam carrier | Thin printed arc that follows the BFMC sponge holder, with 2 screw tabs | Holds the 50 mm front foam |
| **M3** Rear bumper mount | Printed bracket, 2x M3x10 countersunk into the rear of the tub | Holds the rear foam |
| **M4** Rear roll hoop + e-stop + rear sensor mount | One printed part that slides over the 2 rear body posts. It has the e-stop plate (extended 15 mm back), a roll hoop up to 212 mm, a rear brace, a pad for the wireless e-stop receiver, and 2 pockets under the plate for rear-facing HC-SR04 sensors | Physical e-stop and remote kill switch (rule), rollover protection for the Jetson, and rear distance sensing |
| **M5 / M5b** PDB tray and lid | The team's own power distribution board tray and lid, with a cut-out for the bigger front-right wheel at full steering lock (±30°) | The 85 mm wheel would hit the old tray when steering |
| **M6** Battery limiter | The team's own battery limiter with the same cut-out for the front-left wheel | The 85 mm wheel touched it even when straight |
| **F1** Front foam | 50 mm EVA foam, cut to the carrier shape | Soft front bumper of at least 5 cm |
| **F2** Rear foam | 32 mm EVA foam | Rear bumper |
| **E1–E3** | ZED X Mini, 22 mm mushroom e-stop, wireless e-stop receiver | Bought parts, modelled to real size |
| **E4** | 4x HC-SR04 ultrasonic sensors: left, right, rear-left, rear-right | The team lead ruled out LiDAR. Ultrasonics give side and rear distance with almost no compute, because the STM32 reads them, not the Jetson |

## Ultrasonic sensors instead of LiDAR

- **Layout:** one sensor on each side (in the M1 guards, 172 mm above the old ground line, about 14 mm outside the deck) and two at the rear (under the M4 plate, 28 mm either side of the centre line, facing backwards). The front is covered by the ZED X Mini depth.
- **Mounting:** each pocket is part of its mount, so there is nothing extra to print. The sensor slides in from behind, with its 2 transducers through the 16.4 mm holes. The 4 pins point down through a gap in the bottom wall. A drop of hot glue or a zip tie holds it.
- **Wiring:** 5 V and GND from the PDB. TRIG and ECHO go to the STM32 Nucleo. Use 5 V-tolerant (FT) pins for ECHO, or add a 1k/2k divider. Fire the sensors one after another (about 25 ms each) so they don't hear each other's echo, which gives about 10 readings per second per sensor.
- **Limits:** about 2 cm to 4 m, with a cone of roughly 15°. Soft or angled surfaces and grass can give weak echoes, so filter the readings and treat them as a safety layer, not the main map.

## Files

| Folder or file | What it is |
|---|---|
| `print_stl/` | One STL per printed part, in mm, sitting on the bed at the origin. `x4_` parts are printed 4 times (the rim is the same part on all 4 corners) |
| `step/` | The same parts as STEP solids, for editing in Fusion |
| `all_parts_car_frame/` | Every new part (printed, foam, bought) placed in the car frame, for checking |
| `renders/` | Pictures of the whole race car |
| `parts.json` | Each part with its size and volume |
| `../fusion/rr_race_car_v1.py` | The Fusion script that builds the whole race kit as native bodies inside the team's assembly (see below) |

## Printed-only version

`../printed_only/` has the same car with **only the chassis and the 3D-printed parts**: no electronics, motor, battery, Atom suspension, tyres, foam or screws. It has 25 parts: the 13 BFMC printed parts kept as they are (chassis plate, Jetson deck, holders, supports, covers) and the 12 new or changed printed parts (M1 to M6 and 4 rims). Use it to plan a print run or to check how the printed structure fits together.

## Checked against the real car

Every new part, including the 4 ultrasonic sensors and their pockets, was clash-checked against all 2.4 million triangles of the team's BFMC mesh. The result is **0 clashes**. The only contacts are the faces that are meant to touch: the M3 locknut on each rim, M1 sitting on the Jetson deck and M3 on the tub floor. The team's original PDB tray and lid already overlap the motor by about 3 mm in the CAD, which was there before this change.

## Print settings

| Part | Material | Settings | Orientation |
|---|---|---|---|
| M1, M4 | PETG or PA-CF | 0.2 mm layers, 4 walls, 30% gyroid | M1: base plate down. M4: e-stop plate down, supports under the hoop top bar |
| M2, M3 | PETG | 0.2 mm, 3 walls, 25% | Flat face down |
| M5, M5b, M6 | PETG (or the team's original material) | Same as the original parts | Same as the original parts |
| Rims (x4) | PA-CF or PETG | 0.16 mm, 5 walls, 50% gyroid | Outer face down, supports in the hex pocket only if your printer needs them |
| Tyres | TPU 95A (or buy) | 0.2 mm, 2 walls, 15% gyroid for a soft tyre | Side down |

Printing TPU tyres works for testing. For racing, a bought 1/10 short-course or crawler tyre of about 85 mm on a 2.2 in bead is better (see the VERIFY list).

## Things to buy (BOM)

- ZED X Mini stereo camera + GMSL2 cable and capture card for the Jetson
- 22 mm latching mushroom e-stop (normally closed), rated for the motor current
- Wireless e-stop / remote kill receiver + transmitter
- 4x HC-SR04 ultrasonic sensor + 4-wire jumper leads (about 30 cm)
- 4 off-road tyres about 85 x 35 mm (if not printing them)
- EVA foam sheet: 50 mm and 32 mm thick
- Screws: 4x ISO 7380 M3x8, 2x ISO 7380 M3x12, 2x ISO 10642 M3x10, 1x 1/4-20 x 10 mm camera screw, cable ties

## VERIFY before printing

1. **Hub fit.** The rims copy the stock rim's hub (12 mm hex pocket 6 mm deep, 5.2 mm hole for the axle end, M3 locknut on the outer face). Print one rim first and test it on the car.
2. **Steering lock.** The PDB and battery-limiter cut-outs assume ±30° of steering. Check full lock on the real car with the bigger wheels, and check the tyre against the steering arms too. The battery limiter keeps 60% of its material, so check it still stops the battery.
3. **Gearing.** Bigger wheels mean about 33% more top speed and less torque. Watch motor temperature, and fit a smaller pinion if it runs hot.
4. **Rules.** The ICRA 2027 vehicle rules were not published on 30 Nov 2026. Re-check bumper sizes, e-stop placement and the size class when they come out.

## Fusion

The script `../fusion/rr_race_car_v1.py` builds the whole kit natively inside "RoboRacer ICRA 2027 - Race Car v1" (project "roboraccer"). It hides the stock wheels and the stock PDB parts, then adds the component "RoboRacer race kit v1" with sub-components for the wheels (W), the printed mounts (M), the foam (F), the electronics (E) and the screws (S). Running it again deletes and rebuilds the kit.

To run it: open the design, open **Text Commands** (Py), paste the one-liner from `../fusion/race_oneliner.txt`, press Enter, then save.

## Coordinates

The car frame is in mm: origin on the ground at mid-wheelbase of the original car, X forward, Y left, Z up. With the 85 mm wheels the whole car sits about 10.5 mm higher. The CAD car has a slight roll (left axles at z 32.0, right at 33.9), and the wheels follow the real axles. Fusion frame: X = x − 59.7, Y = z − 17.43, Z = 260.45 − y.
