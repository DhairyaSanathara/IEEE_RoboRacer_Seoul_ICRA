"""Text content of the RR27 structural validation pack: SolidWorks Simulation how-to, mount standard, print settings,
test plan, VERIFY list. Kept as data so the PDF and the workbook say the same thing."""

SUMMARY = [
    ('FAIL', 'Camera pod in PETG', 'A PETG pod gives about 129 Hz with both D435i (needs 150 Hz) and only just survives a hard crash. Use a 20x20 aluminium spine with printed camera clamps (431 Hz), or PA-CF printed lying down (326 Hz). The "printed PETG mast" in the 15 Dec vehicle lead doc should not be built.'),
    ('FAIL', 'FSESC tray in PETG and the zip-tie mount', 'The VESC case runs at 60-85 C inside the closed signature box; PETG softens at 68 C. Two zip ties cannot hold 380 g upside down. Use a 2 mm 6061 plate tray (it doubles as a heat sink) with 4 M3 into the case, plus vents.'),
    ('FAIL', 'Bumper foam carrier as a flat 3 mm plate', 'The foam pushes 2.0 kN spread over 200 mm. Flat wings 80 mm past two screws reach about 16x the PETG allowable. Make it a ribbed C-beam (3 x 35 mm ribs) with 4 screws, or keep the Traxxas bumper behind the foam.'),
    ('FAIL', 'Box shelf on snap clips', 'In a tumble everything in the box is thrown at its roof at about 60 g. Snap clips let go. Use 4 M3 screws into the corner posts.'),
    ('FAIL', 'Battery end stop printed upright', 'A 370 g pack hitting the stop at 100 g bends it across its layers (SF 0.67). Print the same stop on its side (SF 1.8) with a 3 mm TPU face pad.'),
    ('KEEP METAL', 'Motor mount CP03, mast foot blocks CP10, box corner posts CP11g', 'Printed versions fail: the motor runs at 60-80 C, the mast foot has all its screws on one line, and 8 x 8 PETG posts buckle at about 1/6 of the rollover load.'),
    ('RULE', 'Clamping', 'Above 0.4 N.m an M3 under a bare screw head crushes PETG (42 MPa), and the joint then creeps loose. Use 9 mm DIN 9021 washers on plastic, 0.4 N.m maximum, and paint stripes to check.'),
    ('RULE', 'Layer direction', 'Printed PETG is about half as strong across its layers (assumed 20 vs 40 MPa; the coupon test T1 will give the real number). Every drawing carries a build-direction arrow, and bolt tension or bending must never pull layers apart.'),
    ('PASS', 'Jetson, Nucleo, Bosch, IMU, LED, URM37, XT60 trays, hall bracket, collar, drive-pack strap, TPU clips/antenna/body posts', 'These pass every case if they follow the mount standard. Use steel dowel pins, not printed pegs, under the heavier trays. The printed compute-pack strap is marginal (SF 1.29 against 1.2 in a rollover): make it 4 mm or more, or use Velcro plus the CF strap.'),
]

SW_SETUP = [
    ('Licence', 'Tools > Add-ins > SOLIDWORKS Simulation; Help > About shows the level. Linear static is in every level; frequency, buckling, thermal and drop test need Professional; nonlinear (TPU), harmonic and random vibration need Premium. Education and student licences usually include Premium, but check yours (VERIFY).'),
    ('Units', 'Simulation > Options > Default options: SI, mm, MPa. Otherwise you can end up comparing psi with MPa.'),
    ('Materials', 'Make a custom library "RR27 printed" with the values in sheet 4: PETG_XY (E 1,700 MPa, nu 0.38, density 1,270 kg/m3, yield 30 MPa design) and PETG_Z (yield 15 MPa). Do not use the library ABS/PETG: those are moulded values, roughly 1.5 to 2 times stronger than a print. Update the numbers after coupon test T1.'),
    ('Build direction', 'Insert > Reference Geometry > Coordinate System with Z = the print build direction for each part. Use it for orthotropic material (Linear Elastic Orthotropic: Ex = Ey 1,700, Ez 1,500 MPa, VERIFY) and to plot stresses along and across the layers.'),
    ('Simplify', 'Analyse one mount at a time. Replace the device (Jetson, camera, VESC) with a Remote Mass at its real centre of mass, connected to the insert faces. Suppress cosmetic threads, logos and text.'),
    ('Infill', 'The solid model behaves like a 100% infill part. If a part is printed at 40% infill, model the walls as they really are (shell or thin solids), or print load paths with 6 perimeters and 100% infill near inserts. Otherwise the results come out too stiff and too strong.'),
]

SW_STUDIES = [
    ('Crash, landing, rollover (LC1-LC3)', 'Static', 'Gravity load (External Loads > Gravity) set to the case value, e.g. 100 g = 981 m/s2. Direction: the way the inertia throws the part (forward for a frontal wall hit, up for a rollover). Add 1 g real gravity as a second load only for landing.',
     'Bolt connector (Connections > Bolt > Foundation bolt) to a virtual wall at the deck face, preload 667 N (0.4 N.m) with no-penetration and friction 0.3 against the wall. If that is too slow: Fixed only on a 9 mm split-line ring under each washer, never on the whole base face.',
     'Curvature-based, 2nd order (high quality), global 1.2 mm on 2.4 mm walls, mesh control 0.5 mm on insert bosses and root fillets. Run 3 meshes (2.0 / 1.2 / 0.8 mm) and accept when the peak at the point you care about changes < 5%.',
     'Plot normal stress in the build-Z direction (SZ in the print coordinate system) and compare TENSION to the Z allowable (15 MPa; fatigue 6). Plot P1 for in-plane stress vs 30 MPa. List bolt forces: axial force per insert vs 400 N. Check that the reaction force equals mass x a.'),
    ('Vibration (LC7)', 'Frequency', 'No load. Remote masses for the cameras (72 g each), with inertia if known.',
     'Same bolt or washer-ring fixtures as the real joint. Fixed-everything gives a falsely high frequency.',
     'As above; 2nd order elements are essential for bending modes.',
     'First mode must be > 150 Hz for the camera pod and anything carrying the IMU, and > 100 Hz for trays. Check the mode shape animation: if the first mode is the whole deck, model the deck too.'),
    ('Motor and VESC heat', 'Thermal (steady)', 'Heat power on the VESC case 10 W (EST), on the motor can 40 W; convection 10 W/m2K inside the box, 25 W/m2K in the airflow. Ambient 35 C (Korea in May, indoors: VERIFY).',
     'Temperature boundary on the deck 40 C (EST).', 'Default.',
     'Any PETG face above 55 C fails. Then run a static study with the thermal result as the temperature load, using hot properties (PETG at 60 C has about half its strength).'),
    ('TPU parts', 'Nonlinear static (Premium)', 'Prescribed displacement (e.g. bumper foam crushed by 30 mm) rather than a force.',
     'As above.', 'Large displacement ON, hyperelastic Mooney-Rivlin (fit from coupon test) or simply linear E 30 MPa with large displacement as a rough check.',
     'TPU is checked by physical test (T3, T5); treat the simulation as a shape check only.'),
    ('Whole-car drop', 'Drop test (Professional)', 'Height 0.43 m onto a rigid floor, gravity 9.81. Simplify the car to the chassis plates plus remote masses.',
     'None (free body).', 'Coarse; solution time about 3 ms after impact.',
     'Use only to see where the load goes first. Compare peak accelerations with the hand calculation (about 16 g at the chassis). Do not use it to pass or fail a printed part: the contact stiffness and damping are guesses.'),
]

SW_TRAPS = [
    'The default Factor of Safety plot uses von Mises stress against one isotropic yield value. A print breaks along its layers at about half that strength, so the plot looks about twice as safe as the part really is. Always plot stress across the layers (SZ).',
    'The solid model is 100% infill. A 25-40% infill part is far less stiff and strong. Model the walls, or print the load paths solid.',
    'A Fixed restraint on a whole face makes the joint infinitely stiff, so stress comes out low and frequency high. Use bolt connectors or washer-sized split faces.',
    'Global bonded contact glues together parts that would really lift apart (a tray lifting off the deck), which hides pull-off. Use no-penetration between the part and the deck.',
    'A sharp inside corner has no fillet, so its stress grows without limit as the mesh gets finer. Model the real fillet, and judge stress only where the mesh has converged.',
    'A coarse mesh (1 element through a 2.4 mm wall) under-reads bending stress by 30-50%. Use at least 2 second-order elements through the wall.',
    'Gravity left at 1 g, or the device mass forgotten, makes every result look 50-100 times too safe.',
    'Auto-scaled deformation and auto-scaled legends hide the real numbers. Set the deformation scale to 1 and fix the legend maximum at the allowable.',
    'Room-temperature properties next to the motor or VESC. PETG at 60 C has about half its 23 C strength.',
    'Linear static used past yield, or for TPU at large strain. The answer is a number with no meaning.',
    'Check that the reaction forces equal mass x acceleration. If they do not, a load or fixture is wrong.',
]

STANDARD = [
    ('1 Fasteners', 'M3 everywhere on printed mounts (ISO 7380 button head or DIN 912 socket head, A2 stainless or 8.8 black), one 2.5 mm hex driver. M2.5 only where a board needs it (Jetson); M2 only on the magnet collar. No self-tapping screws into plastic for anything removed more than once.'),
    ('2 Deck grid', 'Each CF or Al deck has Ø3.2 holes on a 20 mm square grid with its origin on the car centreline at mid-wheelbase, so any tray fits anywhere and moves in 20 mm steps. Under a CF deck, an epoxied printed nut rail holds M3 nuts (hex pocket 5.6 across flats, 2.6 deep), so every screw goes in from ABOVE. An Al deck is tapped M3. Nothing needs access from under a deck.'),
    ('3 Tray to deck', '2 captive knurled M3 thumb screws on a diagonal (an O-ring keeps them in the tray) plus 2 steel Ø3 x 8 dowel pins (m6) pressed into the tray, dropping into spare grid holes, for repeatable placement. Printed pegs shear across their layers in a crash. Footprint = n x 20 mm minus 0.4.'),
    ('4 Device to tray', 'M3 brass heat-set inserts (Ruthex-type: hole Ø4.0, insert length 5.7, hole depth 7.0, 0.5 mm lead-in chamfer). Boss OD at least 8 (2 mm of plastic round the insert). Where possible the screw load pushes the insert INTO its boss. Design pull-out 400 N per M3 insert, 280 N per M2.5 (TEST T2).'),
    ('5 Clamping', 'Washer under every screw head on plastic: 9 mm DIN 9021 on load paths, 7 mm elsewhere. 0.4 N.m maximum into inserts in PETG and 0.3 N.m into TPU. Where a joint must stay tight (camera pod), add a metal compression sleeve (3.2 ID x 5 OD tube) so the screw clamps metal-to-metal. Paint stripe on every screw after torquing.'),
    ('6 One-touch rule', 'Every module comes off with no more than 2 screws plus its own connectors, without loosening a neighbour. No module sits on another module\'s screws, and no screw is hidden under another module. Connectors sit at the module edge, with a strain-relief clip on the tray so the cable never pulls a solder joint.'),
    ('7 Walls and features', 'Minimum wall 2.0 mm; 2.4 mm (6 perimeters at 0.4) in load paths. Inside fillets at least 1 mm, at least 3 mm at bracket roots. Ribs 0.6-0.8 x wall, height at most 5 x thickness. Fit clearance 0.2 mm per side, 0.3 mm on long slots. Holes print undersize: model Ø3.2 holes as 3.3.'),
    ('8 Build direction', 'Choose the orientation so the main bending or pull runs ALONG the layers. Bolt tension must never pull layers apart. L-brackets and end stops print lying on their side; standoffs and posts print lying down if they take side load. Every drawing has a Z arrow.'),
    ('9 Materials', 'PETG (Creality CR-PETG) is the default up to 55 C. TPU 95A (Numakers) for impact skins, battery-stop pads, cable clips, antenna mounts and body posts. Within 30 mm of the motor, or on the VESC, use aluminium (PA-CF is an option only if a hardened nozzle and filament dryer are bought; it is not on the purchase list). The motor mount CP03, the mast foot CP10 and the box corner posts CP11g stay aluminium.'),
    ('10 Rollover rule', 'Anything above the deck must hold its device upside down at 60 g: screws only. Snap clips, Velcro and zip ties are back-ups, never the restraint.'),
    ('11 Break order', 'Design a sacrificial weak link in front of every expensive item: body posts (TPU) before the shell, antenna mount before the receiver, camera clamp dowels before the D435i, foam before the bulkhead. Print 3 spares of every break-link part and keep them in the race box.'),
    ('12 Identity', 'Engrave ID, revision, material and the Z arrow (0.4 mm deep) on a non-load face, e.g. "M-05 r2 PETG". The SLDPRT file name matches: RR27-M-NN_module_rX.'),
]

PRINT = [  # part type, material, orientation, perimeters, top/bottom, infill, layer, notes
    ('Trays (Jetson, Nucleo, Bosch, shelf)', 'PETG', 'floor on the bed', '4 (6 round inserts)', '5 / 5', '40% gyroid', '0.20', 'Solid (100%) 5 mm round each insert: slicer modifier'),
    ('Camera clamps on the Al spine', 'PETG', 'clamp jaw lying flat', '6', '6 / 6', '100%', '0.15', 'Ream the dowel holes to Ø3.0 H7 after printing'),
    ('Camera pod, if printed whole', 'PA-CF', 'spine lying on its back (layers along the spine)', '6', '6 / 6', '60% gyroid', '0.20', 'Hardened nozzle, enclosure, filament dried 8 h at 80 C'),
    ('Brackets (URM37, hall S1, LED)', 'PETG', 'on the side so the arm bends along the layers', '6', '5 / 5', '100%', '0.15', 'Small parts: 100% is no heavier than 40% infill'),
    ('Magnet collar S1', 'PETG', 'axis vertical (halves flat on the bed)', '6', '5 / 5', '100%', '0.15', 'Pause at the magnet layer, press the magnets in, then resume printing'),
    ('Battery end stops', 'PETG + TPU pad', 'ON ITS SIDE (not standing up)', '6', '5 / 5', '100%', '0.20', 'TPU pad 3 mm, glued or dovetailed'),
    ('Bumper foam carrier (C-beam)', 'PETG', 'C-section lying open side up', '6', '5 / 5', '60% gyroid', '0.20', 'Ribs along the layers'),
    ('Pack straps (printed version)', 'PETG', 'flat', '4', '4 / 4', '100%', '0.20', 'Velcro or the CF strap is preferred'),
    ('XT60 holder, cable clips', 'PETG / TPU', 'flat', '4', '4 / 4', '100%', '0.20', ''),
    ('TPU parts (antenna, body posts, pads)', 'TPU 95A', 'flat or along the bend', '3-4', '4 / 4', '30-100%', '0.20', '225-235 C, 20-30 mm/s, retraction 0-1 mm, dry 4 h at 50 C'),
]
PRINT_GLOBAL = [
    ('PETG (CR-PETG)', 'Nozzle 240-250 C (top of the maker range; hotter means better layer bonding), bed 75-80 C, part fan 30-40% (less fan = stronger layers), line width 0.45-0.50 with a 0.4 nozzle, outer wall 40 mm/s, inner 60 mm/s, dried 4 h at 65 C. No annealing.'),
    ('TPU 95A', '225-235 C, bed 40-50 C, 20-30 mm/s, direct drive preferred, retraction minimal, fan 50%.'),
    ('Heat-set inserts', 'Iron with an M3 insert tip at about 230 C for PETG. Press straight until flush, hold flat for 5 s, let cool. Test 5 in a coupon first (T2). Do not push it in so deep that plastic wells up over the face.'),
    ('Quality gate per print', 'Weigh every part and compare with the CAD mass (within 5%: a lighter part is under-extruded). Check the hole size with a drill shank, look for gaps between layers on the load faces, and write the print date and settings in the register.'),
]

TESTS = [
    # id, test, how, measure, acceptance, when, cost
    ('T1', 'Coupon tensile test (XY and Z)', 'Print 5 dog-bones flat (XY) and 5 standing up (Z) in CR-PETG with the race settings (ISO 527-2 1A shape or a 4 x 10 mm gauge section). Pull them on the college UTM, or hang a bucket and add water while reading a luggage scale.', 'Failure load, giving sigma = F/A in XY and Z', 'Z design value at least 15 MPa (mean - 2 SD) x 0.75. If lower, update the Materials sheet and re-run the checks', 'Before printing race parts', '~Rs 0 (filament)'),
    ('T2', 'Heat-set insert pull-out and torque-out', '5 inserts in a 20 x 20 x 10 PETG block, set the same way as on the car. Pull with an M3 eye bolt and the bucket rig; torque-out with a torque screwdriver.', 'Pull-out N, torque-out N.m', 'Lowest of 5 at least 400 N and at least 1.0 N.m. Otherwise the boss needs to be bigger or the insert longer', 'Before printing race parts', 'Rs 0'),
    ('T3', 'Bumper foam crush', 'Put the foam block (55 x 200 x 40) on the bench; add weights in steps on a plywood plate covering it.', 'Load vs crush curve, plateau stress, crush at bottoming, recovery after 1 min', 'Plateau 0.15-0.35 MPa; set after recovery < 5 mm (the rule needs >= 50 mm of foam on race day)', 'When the foam arrives', 'Rs 0'),
    ('T4', 'Drop test ladder', 'Car at 5.0 kg race mass (ballast). Drop flat from 0.10 / 0.17 / 0.30 / 0.43 m onto 12 mm ply with turf; then nose-first at 20 degrees from 0.30 m. Log an ADXL375 (+/-200 g) on the deck at 1.6-3.2 kHz through the STM32; film at 240 fps.', 'Peak g at the deck and camera pod, crush of the suspension, any crack, screw stripes moved', 'Peak deck g at 0.43 m within +/-30% of 16 g (LC2a); no cracks; stripes unmoved', 'Bring-up week', 'ADXL375 board ~Rs 1,500'),
    ('T5', 'Rollover', 'Roll the car off a 30 degree wedge at walking speed onto turf, 3 times each side; then a deliberate tumble at about 3 m/s on grass. Film it.', 'Box top contact speed from video, anything loose', 'Nothing comes loose; box posts straight; shelf and VESC stay put', 'After T4 passes', 'Rs 0'),
    ('T6', 'Wall crash ladder', 'Drive in manual RC into the foam test wall at 2, 3, 4, 5 and 6 m/s (speed from hall S1 log), 3 times each. ADXL375 logging. Stop at the first crack.', 'Peak g vs speed, foam crush, inspection', 'Up to 5.5 m/s peak at most 50 g and no damage (LC1a). Above that, record the speed where the first part fails and compare with the predicted order', 'After T4, T5', 'Rs 0'),
    ('T7', 'Tap test and run-up vibration', 'Tap the camera pod with a screwdriver handle; record with the ADXL375 at 3.2 kHz (the D435i IMU at 250 Hz is too slow to see 150 Hz). FFT. Then wheels off the ground, sweep the throttle and watch D435i image blur and IMU noise vs rpm.', 'First natural frequency; any rpm where the images blur', 'Camera pod first mode > 150 Hz; no visible blur up to race rpm', 'After the pod is built', 'Rs 0'),
    ('T8', 'Tyre friction', 'Tilt a board covered with the track surface until the car slides; mu = tan(angle). Also pull sideways with a luggage scale.', 'mu on carpet, turf, ply', 'Update mu in the Inputs sheet (it sets the cornering and braking cases)', 'When the lab track is built', 'Rs 0'),
    ('T9', 'Thermal run', 'A 10 minute hard run; within 60 s of stopping, IR thermometer on the motor can, VESC case, VESC tray, Jetson tray and the box air. Log the VESC FET temperature.', 'Temperatures', 'Every PETG part at or below 55 C; motor < 80 C; VESC < 80 C', 'Bring-up week, then on the hottest day', 'IR thermometer ~Rs 1,000'),
    ('T10', 'Torque and creep check', 'Torque screwdriver (0.2-1.2 N.m). Set all M3 into inserts at 0.4 N.m and paint-stripe them. Re-check after the first run and after 24 h; record how far each screw turns.', 'Angle lost per joint', 'Less than 1/8 turn after 24 h. More than that: bigger washers or a compression sleeve', 'Every build, then weekly', 'Torque driver ~Rs 2,500'),
    ('T11', 'Locked-rotor torque (already planned)', 'Lever arm on the wheel against a scale at the VESC current limit (Vehicle Lead Doc Q&A).', 'Wheel force, giving motor torque', 'Within 0.237 N.m +10% (rule) and matching LC6', 'Before registration', 'Rs 0'),
    ('T12', 'Weigh everything', 'Kitchen scale (1 g) for each printed part and module; the car on a 5 kg scale.', 'Masses', 'Car at most 5,000 g; update the masses in the Parts sheet', 'Every build', 'Rs 0'),
]

INSPECT = [
    'Paint stripes on every screw unmoved (re-torque and note any that moved).',
    'Look with a torch at insert bosses, bracket roots and the camera clamps for white stress marks or gaps between layers.',
    'Hall S1 gap 2-3 mm with a feeler gauge; collar not walked along the shaft.',
    'Bumper foam at least 50 mm deep (rule) and glued plus strapped.',
    'Camera pod tight and dowels seated; check stereo calibration after any mast hit.',
    'Pack straps and end stops tight; pack not puffed; XT60s seated in their holders.',
    'Box top, posts and shelf screws tight; nothing rattles when the car is shaken.',
]

VERIFY = [
    # id, item, current value, how to confirm, affects
    ('V01', 'Car mass at race trim', '4,722 g nominal (range 4,126-5,548)', 'Weigh (T12)', 'Every case (design uses 5,000 g)'),
    ('V02', 'CG height', '92 mm (110 if the 47 mm clearance is real)', 'Tilt test or 2-scale method', 'Rollover limit, cornering'),
    ('V03', 'Track (tyre centres)', '253 mm', 'Measure', 'Cornering limit'),
    ('V04', 'Spur / pinion / diff ratio', '54 / 15 / 2.72', 'Count teeth; Traxxas manual', 'Top speed, motor torque at the wheel, vibration lines'),
    ('V05', 'Real race speed on the 3D track', 'design 8 m/s', 'Hall S1 log', 'Hard crash energy (LC1b)'),
    ('V06', 'Bumper foam plateau stress and usable crush', '0.25 MPa, 70%', 'T3', 'Wall crash g (LC1a)'),
    ('V07', 'Ramp heights in the 2027 rules', '0.43 m jumbo (organiser sim)', 'Official rules when published', 'Landing g (LC2a)'),
    ('V08', 'Usable suspension travel', '50 mm + 8 mm tyre', 'Measure bump-to-droop at the wheel', 'Landing g'),
    ('V09', 'Chassis slap speed and stroke', '1.5 m/s over 5 mm', 'T4 video', 'Bottom-out g (LC2b)'),
    ('V10', 'Tumble contact speed', '3 m/s', 'T5 video', 'Rollover g (LC3)'),
    ('V11', 'Tyre friction mu', '1.2', 'T8', 'LC4, LC5'),
    ('V12', 'PETG XY strength of OUR prints', '40 MPa nominal, 30 design', 'T1', 'All PETG checks'),
    ('V13', 'PETG Z (layer bond) strength of OUR prints', '20 MPa nominal, 15 design (assumed 50% of XY)', 'T1', 'All brackets printed upright'),
    ('V14', 'PETG modulus', '1.7 GPa', 'T1 (extensometer or deflection test)', 'Camera pod frequency'),
    ('V15', 'TPU 95A working stress', '8 MPa', 'Coupon + crush test', 'TPU parts'),
    ('V16', 'M3 insert pull-out in PETG', '800 N nominal, 400 design', 'T2', 'Every insert check'),
    ('V17', 'Insert hole size for the bought inserts', 'Ø4.0 x 7 deep', 'Maker sheet + test block', 'Insert strength'),
    ('V18', 'VESC case temperature in the box', '60-85 C', 'T9', 'FSESC tray material'),
    ('V19', 'Motor can temperature', '60-80 C', 'T9', 'Anything near the motor'),
    ('V20', 'Jetson tray temperature under the fan', '45-55 C', 'T9', 'Jetson tray'),
    ('V21', 'D435i mass and mounting holes', '72 g, 2 x M3 45 mm apart', 'Weigh, caliper', 'Camera pod'),
    ('V22', 'FSESC mass and case tabs', '380 g (model), case 100 x 92 x 22.5', 'Weigh, caliper', 'FSESC tray'),
    ('V23', 'Drive pack mass and height', '370 g, 37 mm', 'Weigh, caliper', 'End stops, strap'),
    ('V24', 'Velineon 3500 mass and screw pitch', '181 g, 2 x M3 at 25 mm', 'Weigh, caliper', 'CP03'),
    ('V25', 'Servo 2075R stall torque', '0.88 N.m at 6 V', 'Datasheet at OUR servo voltage', 'Servo blocks'),
    ('V26', 'Centre shaft OD (collar bore)', '12.0 (bore 12.1 provisional)', 'Caliper', 'S1 collar clamp'),
    ('V27', 'Every RR27-M part geometry used here (wall, footprint, lever, insert count)', 'Planned values in the Parts sheet', 'Read from each SLDPRT when MOUNTS.md lands; re-run calc.py', 'All part verdicts'),
    ('V28', 'Simulation licence level', 'unknown', 'Help > About in SolidWorks 2027', 'Which studies Sd can run'),
    ('V29', 'Ambient temperature in the ICRA 2027 race hall (Korea, late May)', 'assumed 35 C worst', 'Event info', 'Thermal margins'),
    ('V30', 'Body shell mass and attachment', '155 g, 4 posts', 'Aero body thread', 'Body posts'),
]
