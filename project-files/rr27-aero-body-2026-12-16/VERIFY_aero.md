# VERIFY: aero body shell (rev B, 16 Dec 2026: one camera forward, one rearward)

Check each item on the real car (or with the organisers) before the shell buck is made. Each one says which body dimension it controls.

## Measure on the car (caliper, ruler, scale)
| # | Check | Assumed | Controls |
|---|---|---|---|
| A1 | Front shock tower top height and width (part 9038 or what is fitted) | top z 152, half-width 82, at x 178-187 | Cowl top z 155 at x 190. If the tower is taller, the camera pod must go up by the same amount |
| A2 | Front shock top eyelet position | (178, +/-66, 145) | Cowl shoulder width |
| A3 | Front tyre at full lock: inner face position, and max lock angle | 25 deg about the kingpin y +/-104 | Cowl half-width 78-80 at z 100-140 |
| A4 | Front bump travel to the bump stop | +35 mm | Cowl lower width, nose chin height |
| A5 | Tyre outside diameter and width (Ultimate stock tyres) | 111 / 43 mm | Clearances; top speed |
| A6 | Height of the front A-arms, steering and camber links at full droop and full bump | all under z 100 | High-nose underside z 100 |
| A7 | Front body post: can it be cut to z 150 or removed? | stock post top z 186 | Cowl top |
| A8 | Jetson Nano + fan top height on the real deck | z 160 | Cover top z 175-178 |
| A9 | Front D435i glass plane x and optical centre z as mounted; pitch angle | x 126, y 0, z 211, 0-2 deg down | Front keep-out and nose height |
| A9b | Rear D435i glass position in the box rear face; pitch angle | x -158.5, y 0, z 230, 0 deg | Rear keep-out (must stay >= z 225 to clear the rear tower) |
| A9c | Rear shock tower top height, rear shock tops, rear bumper height | tower top z 165, shocks z 158 | Rear camera view |
| A10 | D435i USB-C plug length with the chosen right-angle cable | 10 mm past the end face | Pod half-width 58 |
| A11 | Signature box actual outer size and position | 126 x 126, x -158..-32, z 91-311 | Tail station x -37 |
| A12 | Drive pack, compute pack and VESC heights | 37 / 24 / 22.5 mm | Side pod and cover clearance |
| A13 | Overall gear ratio actually fitted (pinion/spur and transmission) | 11.82:1 (Traxxas spec page) | Speed range |
| A14 | Body mass as made: shell, pod, pylon skin, magnets | 152 g est. | 5 kg rule (design-lead allowance 150 g) |

## Ask the organisers / rules
| # | Check | Why |
|---|---|---|
| R1 | Are openings allowed in the signature box rear face (camera window 91 x 26 at z 217-243, URM37, 60 x 8 vent)? Side walls stay solid | Rear camera + VESC outlet |
| R2 | Can the body cover the box below z 176 at the front face only? (the sides and rear stay exposed) | Tail blends into the box |
| R3 | Is a light matte painted polycarbonate finish OK (no mirror, no IR-absorbing paint)? | Detection rule |
| R4 | Do vertical box edges need to be sharp, or is r 3 OK? | Box shape |

## Test on the car (after the first shell is made)
| # | Test | Pass |
|---|---|---|
| T1 | Steer lock to lock with the suspension compressed to the bump stops, body on | No contact; >= 5 mm everywhere |
| T2 | Record depth from both D435i with and without the body, on a flat floor and a ramp | Identical depth images; no body pixels in the frame at the chosen pitch |
| T2b | Rear camera depth with the car on the floor: no chassis pixels at the bottom of the frame; check again with the rear suspension fully drooped | Clean image |
| T2c | Rear camera temperature after 10 hard laps with the VESC working in the same box | Camera case < 45 C; ambient in its compartment < 35 C |
| T3 | Jetson temperature: 15 min of full stack running, parked, body on | GPU < 70 C with the fan only |
| T4 | VESC case temperature after 10 hard laps | < 70 C |
| T5 | Motor can temperature after 10 hard laps | < 80 C |
| T6 | Lift: car on 4 kitchen scales, 2 x 30 cm box fan at the nose (~5-6 m/s), body on vs off | Change < 50 g per axle |
| T7 | Coast-down from ~10 m/s on a long corridor, body on vs off (video + markers) | Gives the measured CdA to compare with 0.037 m2 |
| T8 | Drop the car 30 cm nose-first onto foam | Body clips hold, cameras do not move |
