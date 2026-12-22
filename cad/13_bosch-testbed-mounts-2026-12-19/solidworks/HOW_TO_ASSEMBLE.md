# How to put the mounts on the Bosch car

The same steps with part numbers are in `drawings/RR27-TB_ASSEMBLY_GUIDE.pdf`. All pictures show the parts pulled apart, in the order you fit them.

![All parts pulled apart](renders/exploded_01_iso.png)

**See it move in SolidWorks:** open `BFMC2026_FULL_CAR_ONE_ASSEMBLY.SLDASM`, go to the ConfigurationManager tab, open Default, right-click the exploded view and choose Animate collapse. The parts come together in the order of this guide.

## Before you start

1. Print only TB-15, TB-16 and TB-17. Keep all parts you have printed, TB-08 is the only one you do not need.
2. Take these off the Bosch car: the printed tower with the old camera arm (take the Jetson and its UPS off it first, both go back on), the 2 front and 2 rear body posts, the old IMU tray, the power board mount on the side, and the Nucleo plate.
3. Keep the 2 standoffs, 20 mm, on the front arrow plate. Keep all screws.
4. Take the battery out.
5. Press in the 36 heat-set inserts with a soldering iron at 230 to 240 C, straight, and let them cool:
   - 16x M3: 2 in each leg, 4 in each carriage TB-11, 4 in TB-16
   - 17x M2.5: 4 in TB-03, 4 in TB-17, 4 in TB-06, 3 in TB-05, 2 in TB-07
   - 3x M2: TB-04

## Step 1: Legs on the bottom plate

![Step 1](renders/step_1.png)

| | |
|---|---|
| Parts | TB-02a right leg rear, TB-02b right leg front |
| Screws and nuts | 2x M3x8 countersunk screw |
| Inserts, already pressed in | 4x M3 heat-set insert |

1. Drill the 2 new holes first, with the jig TB-J1. Countersink them from below.
2. Put each leg on its hole, wide foot down. TB-02a goes at the rear, TB-02b at the front.
3. Screw an M3x8 countersunk up through the plate into each leg.

## Step 2: IMU on the spine

![Step 2](renders/step_2.png)

| | |
|---|---|
| Parts | BNO085 IMU board, TB-06 imu mount |
| Screws and nuts | 4x M2.5x6 socket screw, 2x M3x8 countersunk screw, 2x M3 nut |
| Inserts, already pressed in | 4x M2.5 heat-set insert |

1. Do this before the battery goes in: the left nut has only 0.2 mm of room beside the battery.
2. Bolt TB-06 to the spine: 2 M3x8 countersunk from above, M3 nuts under the spine. No longer screws, they hit the motor.
3. Put the IMU board on top with 4 M2.5x6. The arrow points to the front.

## Step 3: Deck

![Step 3](renders/step_3.png)

| | |
|---|---|
| Parts | TB-01 main deck |
| Screws and nuts | 2x M3x25 socket screw, 2x M3x30 socket screw, 2x M3x8 socket screw, 10x M3 nut, 2x M3 nyloc nut |
| Inserts, already pressed in | none |

1. Turn the deck over. Press 10 M3 nuts into the hexagon pockets underneath: 8 for the trays, 2 for the small plate. Do it now, you cannot reach them later. A small drop of glue on the edge keeps them in.
2. Set TB-01 on the legs and on the spine. FRONT points forward.
3. Rear: 2 M3x30 into the threaded holes of the motor bulkhead. Front: 2 M3x25 with nyloc nuts under the spine.
4. Right side: 1 M3x8 into each leg. Put in all 6 screws loosely first, then tighten them.

## Step 4: Nucleo over the steering

![Step 4](renders/step_4.png)

| | |
|---|---|
| Parts | Nucleo, TB-05 nucleo tray, TB-05s nucleo spacer |
| Screws and nuts | 3x M2.5x6 socket screw, 1x M3x30 socket screw, 2x M3x8 socket screw, 1x M3 nyloc nut |
| Inserts, already pressed in | 3x M2.5 heat-set insert |

1. Keep the 2 Bosch 20 mm standoffs on the arrow plate. Put the spacer TB-05s on the free third hole.
2. Fix TB-05 with 2 M3x8 into the standoffs, and 1 M3x30 through the spacer with a nyloc nut below.
3. Put the Nucleo on top with 3 M2.5x6. Do not use M3 here, the head hits the pin header.

## Step 5: Jetson, UPS, power board and small plate

![Step 5](renders/step_5.png)

| | |
|---|---|
| Parts | Bosch power board, Jetson Orin Nano kit (base), Jetson board, Jetson heatsink and fan, Jetson ports, TB-03 jetson tray, TB-04 power board tray, TB-13 module plate, TB-16 ups frame, TB-17 jetson frame, Jetson UPS Power Module C, UPS battery cells (3), UPS electronics, UPS cell holder |
| Screws and nuts | 4x M2.5x12 socket screw, 4x M2.5x6 socket screw, 3x M2x6 socket screw, 14x M3x12 socket screw |
| Inserts, already pressed in | 3x M2 heat-set insert, 8x M2.5 heat-set insert, 4x M3 heat-set insert |

1. On the table: screw the UPS frame TB-16 on the Jetson tray TB-03 with 4 M2.5x6. Posts up, the post that stands a little inside goes to the rear right.
2. Switch the UPS OFF. Set it on the 4 posts, cells down, switch and sockets to the right. Use its 4 outer holes, the ones that held it under the old tower.
3. Set the Jetson frame TB-17 on top, 4 M3x12 down through the UPS board into TB-16. The long slot in the frame goes over the spring contacts of the UPS.
4. Jetson on top, ports to the right. Its black plastic base has 4 screw posts: open them to 2.7 mm, then 4 M2.5x12 go down through board and base into TB-17.
5. Plug the power cable from the UPS to the Jetson in the same way as on the car today.
6. Power board on TB-04 with 3 M2x6.
7. Put the trays on the deck: 4 M3x12 each, into the nuts in the deck.
8. Small plate TB-13 on the left beside the Jetson: 2 M3x12. Receiver and relay go here with zip ties.

## Step 6: Nose and ultrasonic sensor

![Step 6](renders/step_6.png)

| | |
|---|---|
| Parts | URM37, TB-07 nose module, TB-15 urm37 holder |
| Screws and nuts | 2x M2.5x8 socket screw, 2x M3x12 socket screw, 2x M3x30 countersunk screw, 2x M3 nyloc nut, 2x M3 washer |
| Inserts, already pressed in | 2x M2.5 heat-set insert |

1. Take the 2 front body posts and the 2 bumper screws out first.
2. Set TB-07 on the bumper holder. 2 M3x30 countersunk go down through everything, with a washer and nyloc nut under the plate.
3. 2 M3x12 go into the small holes of the bumper holder.
4. Leave the cap TB-08 off. Screw the holder TB-15 on the same 2 inserts with 2 M2.5x8.
5. Push the URM37 on the 4 pegs from the front, its 9 pins at the top and pointing back. 2 thin cable ties around the board and the bar. Plug in the wires from behind.

## Step 7: Rear saddle

![Step 7](renders/step_7.png)

| | |
|---|---|
| Parts | TB-09 rear saddle |
| Screws and nuts | 2x M3x20 socket screw, 2x M3 nyloc nut |
| Inserts, already pressed in | none |

1. Take the 2 rear body posts off first.
2. Push TB-09 down onto the rear shock tower.
3. 2 M3x20 from behind, nyloc nuts in front.

## Step 8: Camera posts

![Step 8](renders/step_8.png)

| | |
|---|---|
| Parts | TB-10a post 140, TB-10b post 100 |
| Screws and nuts | 8x M3x6 socket screw, 8x M3 nut |
| Inserts, already pressed in | none |

1. First drop 4 M3 nuts into the pockets inside each socket. They cannot go in later.
2. Long post TB-10a goes in front, short post TB-10b at the rear.
3. Clamp each post with 4 M3x6 from the sides. Tighten only until the post does not move.

## Step 9: Cameras

![Step 9](renders/step_9.png)

| | |
|---|---|
| Parts | 2x D435i camera, 2x TB-11 camera carriage, 2x TB-12 d435i cradle, 2x TB-14 pitch wedge |
| Screws and nuts | 4x M3x10 socket screw, 2x M3x12 socket screw, 2x M3x16 socket screw, 4x M3x6 socket screw, 4x M3x8 socket screw, 4x M3 nut, 2x 1/4-20 x 1/4 in screw, 4x sleeve 3.2 x 5 x 4 |
| Inserts, already pressed in | 8x M3 heat-set insert |

1. Drop 2 M3 nuts into the pockets inside each carriage TB-11, then slide it onto the post. Middle of the carriage at 150 mm above the ground.
2. Bolt wedge and cradle to the carriage BEFORE the camera. Front: 10 deg wedge, lower 2 M3x10, upper 2 M3x16. Rear: 5 deg wedge, lower 2 M3x10, upper 2 M3x12.
3. Set the camera in the cradle: 1/4-20 screw from below, and 2 M3x8 with sleeves from behind.
4. Set the height, then tighten the 2 M3x6 on the carriage.

## At the end

1. Put the battery in from the left and check that no wire is under the deck screws.
2. Plug in the cameras with short USB 3 cables. Leave a loop at the carriage so the height can change.
3. Turn the wheels by hand and steer fully left and right. Nothing may touch.
4. Weigh the car and write it down.

To change the camera angle later, take the camera off first: it covers the 2 lower wedge screws. Screw lengths for each wedge are in `CHECKS.md`.
