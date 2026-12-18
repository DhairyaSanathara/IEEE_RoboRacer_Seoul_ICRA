"""RR27 design-lead package (16 Dec 2026): every table except the mass rows (massdata.py).
Frame for every coordinate: origin on the ground at mid-wheelbase, x forward, y left, z up, mm (same as rev C/D and the 16 Dec assembly).
Status codes: MEAS measured on the real car | DS datasheet/maker | CAD our design file (rev D / 16 Dec assembly) |
EST estimate | VERIFY must be measured before cutting parts | CHANGE our part must change for the hardware we now own."""

# ------------------------------------------------------------------ 1. master dimensions
# (id, group, parameter, value or formula using {ids}, unit, status, source, used by)
DIMS = [
    # rules
    ('R1', 'Rule limits', 'Width min (296 - 10 %)', 266.4, 'mm', 'RULE', 'General Rules v3.2026-draft, Vehicle specifications > Size', 'compliance'),
    ('R2', 'Rule limits', 'Width max (296 + 10 %)', 325.6, 'mm', 'RULE', 'same', 'compliance'),
    ('R3', 'Rule limits', 'Length min (568 - 10 %)', 511.2, 'mm', 'RULE', 'same', 'compliance'),
    ('R4', 'Rule limits', 'Length max (568 + 10 %)', 624.8, 'mm', 'RULE', 'same', 'compliance'),
    ('R5', 'Rule limits', 'Height max (at all times, incl. springs)', 400, 'mm', 'RULE', 'same', 'compliance'),
    ('R6', 'Rule limits', 'Mass max, fully equipped', 5000, 'g', 'RULE', 'same > Weight', 'mass budget'),
    ('R7', 'Rule limits', 'Front bumper soft, min thickness', 50, 'mm', 'RULE', 'same > Bumpers', 'CP15 + foam'),
    ('R8', 'Rule limits', 'Signature square, min side', 120, 'mm', 'RULE', 'same > Vehicle parameters (12 x 12 cm at every plane 10-30 cm)', 'CP11'),
    ('R9', 'Rule limits', 'Signature band, lower plane', 100, 'mm', 'RULE', 'same', 'CP11'),
    ('R10', 'Rule limits', 'Signature band, upper plane', 300, 'mm', 'RULE', 'same', 'CP11'),
    # running gear
    ('G1', 'Running gear (Slash Ultimate 68277-4)', 'Wheelbase', 324, 'mm', 'DS VERIFY', 'Traxxas 68277-4 spec page', 'all x positions'),
    ('G2', 'Running gear (Slash Ultimate 68277-4)', 'Front / rear axle x (= +/- WB/2)', '={G1}/2', 'mm', 'derived', '', 'CP02 tie holes, mass split'),
    ('G3', 'Running gear (Slash Ultimate 68277-4)', 'Tyre outside diameter (4.3 in SCT)', 111, 'mm', 'EST VERIFY', 'Slash model TYRE_R 55.5; Louise Maglev size not measured', 'axle height, ride height'),
    ('G4', 'Running gear (Slash Ultimate 68277-4)', 'Tyre width (1.7 in)', 45, 'mm', 'EST VERIFY', 'Slash model 104..149', 'track'),
    ('G5', 'Running gear (Slash Ultimate 68277-4)', 'Track, tyre centre to centre', 253, 'mm', 'EST VERIFY', 'Slash model WY 126.5 x 2 (winning-car analysis used 230)', 'rollover, CP08 front width'),
    ('G6', 'Running gear (Slash Ultimate 68277-4)', 'Overall width over tyres', '={G5}+{G4}', 'mm', 'derived', '', 'rule width'),
    ('G7', 'Running gear (Slash Ultimate 68277-4)', 'Axle height (tyre radius)', '={G3}/2', 'mm', 'derived', '', ''),
    ('G8', 'Running gear (Slash Ultimate 68277-4)', 'Published ground clearance (Ultimate, LCG)', 47, 'mm', 'DS', 'traxxas.com 68277-4 (as collected 16 Dec)', 'CONFLICT with G9'),
    ('G9', 'Running gear (Slash Ultimate 68277-4)', 'CP01 underside height in our model (PZ)', 26, 'mm', 'CAD VERIFY', 'rr27_chassis_design.py PZ; sits on skid/bulkhead bosses', 'every z on the car'),
    ('G10', 'Running gear (Slash Ultimate 68277-4)', 'Model vs published clearance difference', '={G8}-{G9}', 'mm', 'derived', 'if real, every sprung part sits this much higher', 'CG height sensitivity'),
    ('G11', 'Running gear (Slash Ultimate 68277-4)', 'Front skid / bumper mount face x', 256, 'mm', 'EST VERIFY', 'rr27_full_car.py BUMP_X', 'CP15, length'),
    ('G12', 'Running gear (Slash Ultimate 68277-4)', 'Rear extreme x (stock rear bumper 6836X)', -284, 'mm', 'EST VERIFY', 'Slash model RB6836 bbox', 'length'),
    ('G13', 'Running gear (Slash Ultimate 68277-4)', 'Centre driveshaft axis height', 48, 'mm', 'EST VERIFY', 'slash_model SHAFT_Z', 'S1 collar, CP14'),
    ('G14', 'Running gear (Slash Ultimate 68277-4)', 'Spur gear x (centre diff, 54T 0.8 module)', -108, 'mm', 'EST VERIFY', 'slash_model SPUR_X (VXL slipper layout, Ultimate has centre diff)', 'hall S2, motor mount'),
    ('G15', 'Running gear (Slash Ultimate 68277-4)', 'Pinion-spur centre distance (0.8 x (54+15)/2)', '=0.8*(54+15)/2', 'mm', 'derived', 'gear geometry', 'CP03 motor slot'),
    # our plates
    ('P1', 'Our plate stack (rev D)', 'CP01 bottom plate thickness (CF)', 3, 'mm', 'CAD', 'rev D', ''),
    ('P2', 'Our plate stack (rev D)', 'CP01 top face z', '={G9}+{P1}', 'mm', 'derived', '', 'standoff lengths, packs'),
    ('P3', 'Our plate stack (rev D)', 'CP02 top deck underside z (diff-housing lid bosses)', 86, 'mm', 'CAD VERIFY', 'rr27_chassis_design.py DZ', 'CP02, box floor'),
    ('P4', 'Our plate stack (rev D)', 'CP01 -> CP02 standoff length (HX-M3-57)', '={P3}-{P2}', 'mm', 'derived', 'not a stock length: 55 + 2 mm washer or turned', 'BOM'),
    ('P5', 'Our plate stack (rev D)', 'CP02 thickness (CF)', 3, 'mm', 'CAD', '', ''),
    ('P6', 'Our plate stack (rev D)', 'CP02 top z', '={P3}+{P5}', 'mm', 'derived', '', 'box floor, CP08 standoffs'),
    ('P7', 'Our plate stack (rev D)', 'CP02 -> CP08 standoff (M3 M-F)', 10, 'mm', 'CAD', '', 'cable space between decks'),
    ('P8', 'Our plate stack (rev D)', 'CP08 thickness (CF)', 3, 'mm', 'CAD', '', ''),
    ('P9', 'Our plate stack (rev D)', 'CP08 top z', '={P6}+{P7}+{P8}', 'mm', 'derived', '', 'Jetson, Nucleo, mast foot'),
    ('P10', 'Our plate stack (rev D)', 'Clear height under CP08 for cables (= standoff)', '={P7}', 'mm', 'derived', 'XT60 is 16 mm tall: power cannot pass here', 'wire routing'),
    ('P11', 'Our plate stack (rev D)', 'Battery post height (CP01 -> CP06 strap)', 26, 'mm', 'CAD CHANGE', 'sized for a 26 mm stock pack', 'drive pack'),
    ('P12', 'Our plate stack (rev D)', 'Drive pack height (Bonka 3S 5200 hard case)', 37, 'mm', 'EST VERIFY', 'typical 3S 5200 hard case', 'CP06 posts'),
    ('P13', 'Our plate stack (rev D)', 'Battery post height needed (pack + 1 mm foam)', '={P12}+1', 'mm', 'derived', '', 'order HX-M3-38'),
    ('P14', 'Our plate stack (rev D)', 'CP08 front half-width (wheel lock clearance)', 70, 'mm', 'CAD VERIFY', 'rev B note: front narrowed to +/- 70', 'steering lock'),
    # compute + camera
    ('C1', 'Deck, mast, cameras', 'Jetson standoff length (M2.5)', 8, 'mm', 'CAD', '16 Dec assembly', ''),
    ('C2', 'Deck, mast, cameras', 'Jetson PCB underside z', '={P9}+{C1}', 'mm', 'derived', '', 'fan, body clearance'),
    ('C3', 'Deck, mast, cameras', 'Jetson + fan top z (carrier 30.2 + fan 20)', '={C2}+30+20', 'mm', 'derived', 'NVIDIA 30.21 mm + 4020 fan', 'body shell inner surface'),
    ('C4', 'Deck, mast, cameras', 'Mast rear face x (CP09)', 94, 'mm', 'CAD', 'rr27_full_car.py MAST_X', ''),
    ('C5', 'Deck, mast, cameras', 'Mast plate thickness (7075)', 6, 'mm', 'CAD', '', ''),
    ('C6', 'Deck, mast, cameras', 'Camera optical centre height', 211, 'mm', 'CAD (decision open)', 'rev C/D; analysis says 150-170 mm, 10 deg down', 'perception, CG'),
    ('C7', 'Deck, mast, cameras', 'Camera centre y (+/-)', 60, 'mm', 'CAD', '120 mm apart', ''),
    ('C8', 'Deck, mast, cameras', 'D435i width', 90, 'mm', 'DS', 'Intel D435i datasheet 90 x 25 x 25', 'mast bar'),
    ('C9', 'Deck, mast, cameras', 'Mast top bar half-width', 82, 'mm', 'CAD CHANGE', 'CP09 bbox y +/-82', ''),
    ('C10', 'Deck, mast, cameras', 'Camera overhang past mast bar, each side', '={C7}+{C8}/2-{C9}', 'mm', 'derived', '> 0 means the camera hangs off the bar', 'CP09 redesign'),
    ('C11', 'Deck, mast, cameras', 'Camera front glass x (mast + 6 + 25 + 0.5 gap)', '={C4}+{C5}+25+0.5', 'mm', 'derived', '', 'bumper occlusion'),
    ('C12', 'Deck, mast, cameras', 'Camera glass to bumper front (horizontal)', '={D3}-{C11}', 'mm', 'derived', '', 'near-field blind zone'),
    # front bumper
    ('D1', 'Front bumper', 'CP15 carrier plate thickness', 3, 'mm', 'CAD', '', ''),
    ('D2', 'Front bumper', 'EVA foam depth (x)', 55, 'mm', 'CAD', 'rule >= 50; 5 mm margin for compression set', 'length'),
    ('D3', 'Front bumper', 'Front extreme x (foam face)', '={G11}+{D1}+{D2}', 'mm', 'derived', '', 'length'),
    ('D4', 'Front bumper', 'Foam width (y)', 200, 'mm', 'CAD', '', 'must cover the bulkhead + skid'),
    ('D5', 'Front bumper', 'Foam z range bottom / top', '20 / 60', 'mm', 'CAD', 'analysis: foam top <= 80 mm to keep camera view', ''),
    # signature box
    ('B1', 'Signature box CP11', 'Box rear outer face x', -155, 'mm', 'CAD', 'rr27_full_car.py BOX', ''),
    ('B2', 'Signature box CP11', 'Box front outer face x', -35, 'mm', 'CAD', '', ''),
    ('B3', 'Signature box CP11', 'Box half width (outer)', 60, 'mm', 'CAD CHANGE', '', ''),
    ('B4', 'Signature box CP11', 'Box outer length x', '={B2}-{B1}', 'mm', 'derived', '', 'rule 120 min'),
    ('B5', 'Signature box CP11', 'Box outer width y', '=2*{B3}', 'mm', 'derived', '', 'rule 120 min'),
    ('B6', 'Signature box CP11', 'Margin over 120 mm (smallest side)', '=MIN({B4},{B5})-{R8}', 'mm', 'derived', 'ZERO margin: a 0.5 mm short panel fails inspection. Recommend 126 mm', ''),
    ('B7', 'Signature box CP11', 'Box floor top z', '={P6}+2', 'mm', 'derived', '2 mm CF floor on CP02', 'rule plane 100'),
    ('B8', 'Signature box CP11', 'Box top plate top z', 308, 'mm', 'CAD', 'top underside 306 + 2', 'rule plane 300'),
    ('B9', 'Signature box CP11', 'Margin below the 100 mm plane', '={R9}-{B7}', 'mm', 'derived', '', ''),
    ('B10', 'Signature box CP11', 'Margin above the 300 mm plane', '={B8}-{R10}', 'mm', 'derived', '', ''),
    ('B11', 'Signature box CP11', 'Status LED height on box top', 3, 'mm', 'DS', 'WS2812B 4x4 module', 'height'),
    # envelope
    ('E1', 'Envelope (race configuration)', 'Overall length', '={D3}-{G12}', 'mm', 'derived', '16 Dec assembly: 598', 'rule'),
    ('E2', 'Envelope (race configuration)', 'Length margin to max', '={R4}-{E1}', 'mm', 'derived', '', ''),
    ('E3', 'Envelope (race configuration)', 'Overall width', '={G6}', 'mm', 'derived', 'nerf bars removed on the plate chassis; check the body shell is inside', 'rule'),
    ('E4', 'Envelope (race configuration)', 'Width margin to max', '={R2}-{E3}', 'mm', 'derived', '', ''),
    ('E5', 'Envelope (race configuration)', 'Width margin over min', '={E3}-{R1}', 'mm', 'derived', '', ''),
    ('E6', 'Envelope (race configuration)', 'Overall height (LED on box top)', '={B8}+{B11}', 'mm', 'derived', 'LiDAR reserved on box top would add ~65 (L2)', 'rule'),
    ('E7', 'Envelope (race configuration)', 'Height margin', '={R5}-{E6}', 'mm', 'derived', 'check at full droop (springs) too', ''),
]

# ------------------------------------------------------------------ 2. interfaces
# (id, between, fastener, positions in car frame, hole / thread, keep-out + notes, status)
IFACES = [
    ('I01', 'CP01 bottom plate -> Slash front + rear skid / bulkheads', '8 x M4 FCS (ISO 10642), up into the Traxxas bosses', '(+/-122, +/-32), (+/-108, +/-40)', '4.3 csk 90 deg', 'Positions copied from the Slash model; caliper on the real tub skids before cutting CF', 'VERIFY'),
    ('I02', 'CP01 -> CP02 (deck posts)', '5 x M3 FCS + HX-M3-57 F-F hex 6 mm', '(100, +/-20), (-124, +/-20), (-20, -20)', '3.2 csk', 'Post length = CP02 underside - CP01 top (master G9/P3): re-cut when G9 is measured', 'CAD'),
    ('I03', 'CP01 -> CP06 battery strap (posts)', '2 x M3 FCS + HX-M3-26 (CHANGE to 38) + M3 BCS', '(-116, 56), (44, 56)', '3.2 csk', 'Post length = master P13 (pack height + 1); quick-release: knurled M3 thumb screws', 'CHANGE'),
    ('I04', 'CP01 -> CP05a/b servo blocks -> 2075R servo', '2 x M3 FCS (plate), 4 x M3 tapped (servo ears)', 'blocks at (45, 35) and (95, 35); ear screws at x 46.5/93.5, y 30/40', '3.2 csk / tap M3 x 8', 'Servo ear spacing assumed standard size (Traxxas 2075R VERIFY)', 'VERIFY'),
    ('I05', 'CP01 -> CP03 motor mount -> Velineon 3500', '2 x M3 FCS foot; 2 x M3 motor screws in 6 mm slots', 'foot (-93, 0), (-85, 8); motor screws y -28.8, z 48 +/- 12.5', '3.2 slot 6 mm (gear mesh)', 'Velineon 540: 2 x M3 on 25 mm pitch (VERIFY); centre distance master G15 = 27.6', 'VERIFY'),
    ('I06', 'CP01 -> CP12 IMU base -> CP13 cradle -> BNO085', '2 x M3 FCS + 2 dowels 3 m6', 'screws (-11, -34), (19, -34); dowels (-11, -45), (19, -23)', '3.2 csk; 3.0 H7 ream', 'CP13 pocket must grow to 25.4 x 22.9 (Adafruit 4754). Team decision 13 Dec: IMU rigid, no isolators', 'CHANGE'),
    ('I07', 'CP01 -> CP14 hall S1 bracket', '2 x M3 FCS into heat-set inserts', '(41, -20), (55, -20)', '3.2 csk', 'SS451A face 2-3 mm from the collar magnets (model 3.4 mm)', 'VERIFY'),
    ('I08', 'CP02 top deck -> front + rear diff housings (replaces 6823 tie bars)', '8 x M3 BCS', '(+/-146, +/-22) M3 x 10, (+/-162, +/-26)', '3.2 thru', 'Copy the tie-bar holes from the real 6823 bars (caliper)', 'VERIFY'),
    ('I09', 'CP02 -> CP08 electronics deck', '4 x M3 M-F hex 10 mm', '(-28, 21) nylock below; (-20, -20), (100, +/-20) thread into the plate posts', '3.2 thru', 'Only 10 mm between decks (master P10): no XT60 or 12 AWG under CP08', 'CAD'),
    ('I10', 'CP02 -> CP11a signature box floor', '4 x M3 BCS + nylock', '(-100, +/-22), (-45, +/-22)', '3.2 thru', 'Floor has 7 mm clearance holes for the CP02 tie screw heads at (-146, +/-22)', 'CAD'),
    ('I11', 'CP08 -> Jetson Nano B01 carrier', '4 x M2.5 x 8 M-F standoffs + M2.5 x 6', '(-21, 17), (-21, 75), (65, 17), (65, 75) = 86 x 58', '2.7 thru', 'CHANGE: rev D CP08 still has the Waveshare Orin 92 x 58 holes (-22.5/69.5, 16.4/74.4). Ports face +y (left side) for short USB runs', 'CHANGE'),
    ('I12', 'CP08 -> Nucleo-64 F401RE', '3 x M3 (or M2.5) x 8 standoffs', '(-9.2, -36.2), (39.1, -37.4), (23.8, -88.24)', '3.2 thru', 'From ST MB1136 drill file; board 70 x 82.5 long side along y', 'DS'),
    ('I13', 'CP08 -> CamArray HAT (obsolete)', '-', '(109.5/158.5, +/-29)', '2.7', 'REMOVE: no OV9281 / quad HAT on this car; free the space for the USB hub or a short cable clamp', 'CHANGE'),
    ('I14', 'CP08 -> CP10a/b mast foot blocks', '4 x M3 FCS up into tapped blocks', '(85, -24), (85, -16), (85, 16), (85, 24)', '3.2 csk / tap M3 x 8', 'Blocks x 76-94, y +/-(12..28)', 'CAD'),
    ('I15', 'CP10 -> CP09 mast', '4 x M3 BCS', 'y -20 and 20, z 111 and 123', '3.2 thru', 'Mast first mode with 2 x D435i must stay > 150 Hz (analysis: tube mast ~390 Hz)', 'CAD'),
    ('I16', 'CP09 mast -> 2 x RealSense D435i', '2 x M3 per camera, max 3 mm thread engagement into the camera (Intel)', 'cameras centred y +/-60, z 211; holes 45 mm apart on the camera back', 'M3 (screw length = mast 6 + 3 max)', 'CHANGE: mast still has OV9281 34 x 34 M2 holes; bar too narrow (master C10 overhang). Alternative: 1/4-20 tripod thread underneath', 'CHANGE'),
    ('I17', 'CP11a floor -> corner posts CP11g -> CP11b top', '8 x M3 x 6 BCS into tapped 8 x 8 Al posts', '(-148, +/-53), (-42, +/-53)', '3.2 / tap M3 x 8 both ends', 'Panels CP11c-f (PVC 3 mm) glued/screwed to posts. Recommend outer 126 x 126 (master B6)', 'CHANGE'),
    ('I18', 'Box floor -> FSESC 6.7 PRO (aluminium case)', '4 mm foam pads + 2 zip ties through floor slots (case tabs VERIFY)', 'case centre (-95, 0), z 95-118', '-', 'Case 100 x 92 x 22.5 (Flipsky, VERIFY) in a 114 x 114 interior: 7 mm per side for leads. Needs vents (see packaging)', 'VERIFY'),
    ('I19', 'Box -> NEW shelf (receiver, UBEC, relay, V-sensor, 2 fuse holders)', '4 printed corner clips onto the posts', 'shelf z 124-126, 6 mm above the VESC case', '-', 'New part to design. Keep the receiver antennas vertical, out through the box top', 'NEW'),
    ('I20', 'Box -> Bosch BFMC power board', '4 x M3 standoffs from the shelf (placeholder)', 'placeholder 80 x 60 x 15 at z 178', 'VERIFY', 'Outline and holes unknown: may be in the team BFMC Inventor export', 'VERIFY'),
    ('I21', 'Box rear panel -> URM37 (RRP-080 bracket) + power button', 'URM37 2 x M3; button 16 mm panel hole', 'URM37 centre (-161, 0, 200) facing -x; button hole panel (0, 150)', '16.0 thru', 'URM37 board 51 x 22', 'NEW'),
    ('I22', 'Front skid -> CP15 -> EVA foam', '2 x M3 into the bumper mount + 2 strap slots', 'CP15 at x 256-259; holes y +/-20, z 40; strap slots y +/-50', '3.2 / 5.0 slots', 'Rule: must not fall off. Foam glued (contact cement) AND strapped', 'VERIFY'),
    ('I23', 'Wheels -> 12 mm hex hubs', 'M4 flanged serrated nyloc, 7 mm driver', 'axles x +/-162, z = master G7', 'M4', 'Same on all 4 corners; tyre sets pre-glued', 'DS'),
    ('I24', 'Centre driveshaft -> S1 magnet collar (RRP-079)', 'printed split collar, 2 x M2 clamp screws', 'x 44-52, axis z 48', 'bore 12.1 PROVISIONAL', 'Bore = measured shaft OD + 0.1; 4 x 6x2 magnets on r 8.4', 'VERIFY'),
    ('I25', 'Spur gear -> S2 magnets + hall on gear cover', '4 magnets glued in the spur face (or Traxxas 6538/6539 telemetry parts)', 'spur x -108 (model)', '-', 'OPEN: no free spot in the provisional transmission; decide on the real centre diff', 'OPEN'),
    ('I26', 'Connectors and cable keep-outs', 'XT60 (drive pack, VESC in, compute pack via XT60/JST lead); 3.5 mm bullets (motor); USB-C (D435i); Mini-B (Nucleo); micro-USB (VESC); 5.5/2.1 barrel (Nano J25)', '-', '-', 'Keep-outs: XT60 mated 16 x 8 x 30 mm; USB-C plug + strain relief ~35 mm straight before bending, bend radius >= 25 mm; Nano needs jumper J48 for barrel power', 'DS'),
    ('I27', 'Cable passes', 'grommets', 'CP02/box floor cable hole x -75..-55, y +/-14; box front panel 12 mm grommet at panel z 108', '-', 'All power crosses between chassis level and the box through these two passes', 'CAD'),
]

# ------------------------------------------------------------------ 3. packaging & service
# (task, how often, what has to come off first, tools, est. time now, rating, fix)
SERVICE = [
    ('Swap the drive pack', 'every run (8-12 min)', 'Unplug XT60; undo 2 x M3 on the CP06 strap; slide the pack out to the left (+y) under CP08 (33 mm gap above the pack)', '2.5 mm hex', '~90 s', 'OK',
     'Replace the strap screws with knurled thumb screws or a Velcro strap through CP01 slots: target 30 s. Posts must be 38 mm first (master P13).'),
    ('Swap the compute pack', 'every ~1 h', 'Cut/undo the strap through the CP01 slots; pack lies under the Nucleo on the right (+y side clear)', 'none (Velcro)', '~60 s', 'OK',
     'Use a Velcro strap, not zip ties. Hot-swap is not possible: the Jetson reboots (needs ~40 s). Put a 2nd XT60 pigtail so a fresh pack can be paralleled in before the old one is pulled (optional).'),
    ('Change a wheel / tyre set', 'per surface, crash', 'Nothing: wheels are clear of the foam (foam y +/-100, tyre inner face y +/-104)', '7 mm nut driver', '~2 min for 4', 'Good',
     'Keep tyre sets pre-mounted on wheels, labelled A-F.'),
    ('Reach the Jetson (microSD, ports, fan)', 'weekly / on fault', 'Body shell off. Jetson on top of CP08, ports facing +y', '-', '~20 s', 'Good',
     'Body shell thread: 4 clips, no screws. Leave 15 mm above the fan (master C3) and an air exit.'),
    ('Reach the VESC (leads, switch, USB)', 'on fault / config', 'Box top (4 screws) -> Bosch board level -> shelf with receiver, UBEC, relay, fuses -> VESC', '2 mm hex', '~10 min', 'POOR',
     'Do config over the Jetson (VESC Tool over USB) so the box stays shut. Better: hinge the box top or make the rear panel removable, and put the shelf on 2 thumb screws. See thermal.'),
    ('Reach the Nucleo / STM32 (flash, reset, wiring)', 'daily during bring-up', 'Nothing (on CP08, right side)', '-', '-', 'Good', 'Flash via the Jetson USB link; keep the ST-LINK USB connector free.'),
    ('Reach the receiver / relay / fuses', 'race day check', 'Box top', '2 mm hex', '~3 min', 'POOR', 'Fuses should be reachable without tools: move the 2 fuse holders to the outside of the box rear panel or under a flap.'),
    ('Replace a front arm / hub / steering block (crash)', 'every few sessions', 'Foam + CP15 (2 screws) if the hinge pins are behind it; nothing else', '2 / 2.5 mm hex', '~10 min', 'OK', 'Pre-assembled corner kits in the race box.'),
    ('Replace a front bulkhead / skid', 'occasional', 'Foam + CP15, CP02 front screws, CP01 front M4 x 4, front diff out', '2/2.5 mm hex', '~40 min', 'OK', 'Same as stock Slash order; keep the deck plates loose-fit holes.'),
    ('Replace the motor / pinion / check mesh', 'motor: rare; mesh: weekly', 'Gear cover; CP03 slots give mesh range', '2.5 mm hex', '~10 min', 'OK', 'Mark the mesh position on CP03 with a paint pen.'),
    ('Replace the centre diff / spur / S2 magnets', 'spur wears', 'Gear cover, motor back, centre shafts; S1 collar slides off', '2/2.5 mm hex', '~25 min', 'OK', 'Spare spur with magnets pre-glued (TRX3956R x 2 bought).'),
    ('Reset the D435i aim after a crash', 'after any mast hit', 'Nothing', '-', '-', 'Good', 'One-piece mast keeps the pair aligned; recheck extrinsics with the calibration board.'),
]

# (source, typical / peak heat, where it sits, cooling path now, risk, action)
THERMAL = [
    ('Velineon 3500 motor', '30-60 W losses at race pace (EST)', 'chassis level, x -112..-48', 'stock finned endbell + air under the deck', 'MED', 'Measure can temp after 5 min (< 80 C). 14T pinion bought for hot tracks. Keep the body shell open at the rear underside.'),
    ('FSESC 6.7 PRO (alu case)', '5-15 W at 20-40 A average, 90 A peaks (EST)', 'INSIDE the closed signature box, on foam pads (no metal contact)', 'none: sealed box of 3 mm PVC foam, foam pads insulate the case', 'HIGH', 'Either (a) cut 2 rows of vent slots in the box side panels (box still reads as a solid 12 x 12 at LiDAR resolution, keep slots < 5 mm) with the case on an Al plate, or (b) move the VESC to CP01 next to the motor (Vehicle Lead Doc layout). Log VESC FET temp; Flipsky throttles at 85 C.'),
    ('Jetson Nano (10 W mode)', '10 W', 'top of CP08, heatsink + 4020 fan', 'fan pushes down through the heatsink', 'MED', 'Body shell needs an inlet above the fan and an exit. Check with tegrastats over a 10 min run: keep < 80 C.'),
    ('Bosch board + UBEC regulators', '1-3 W each', 'inside the box, above the VESC', 'conduction to shelf only', 'MED', 'Shares the box with the VESC: vents help both.'),
    ('2 x D435i', '~3.5 W each', 'mast, open air', 'open air', 'LOW', '-'),
    ('Drive LiPo', 'I2R at 60-90 A', 'CP01 left, under CP08', 'open sides', 'LOW', 'Check pack < 50 C after a run; stop if puffed.'),
]

# ------------------------------------------------------------------ 4. wiring
# positions for length estimates (x, y, z) mm
POS = dict(DRV=(-104, 46, 48), VESC=(-95, 0, 106), HOLE=(-65, 0, 90), MOT=(-44, -28, 48), UBEC=(-68, 28, 132), RX=(-117, 25, 134),
           RELAY=(-115, -25, 136), FUSE1=(-73, -30, 136), FUSE2=(-73, -42, 136), VS=(-70, -5, 133), BOSCH=(-95, 0, 186), CMP=(16, -66, 41),
           JET=(22, 86, 118), JETJACK=(-25, 60, 118), NUC=(15, -55, 112), SERVO=(70, 35, 47), S1=(48, -14, 50), S2=(-114, -20, 60), CAML=(112, 60, 211),
           CAMR=(112, -60, 211), URM=(-161, 0, 200), LED=(-95, 0, 310), PBTN=(-155, 0, 150), FAN=(22, 46, 150), VESCSW=(-140, 0, 110))

def wlen(*pts):
    import math
    L = 0
    for a, b in zip(pts[:-1], pts[1:]):
        L += sum(abs(POS[a][i] - POS[b][i]) for i in range(3))
    L = L * 1.15 + 50                     # routing factor + 50 mm service loop
    return int(math.ceil(L / 10.0) * 10)

# (id, circuit, from, to, via (route points), current cont / peak, gauge, connector A / B, protection, colour, notes)
WIRES = [
    ('W01', 'Drive +', 'Drive pack 3S 5200 (XT60 F)', 'VESC B+ (XT60 M pigtail)', ['DRV', 'HOLE', 'VESC'], '20-40 A / 90 A', '12 AWG silicone', 'XT60 / XT60', 'VESC anti-spark switch; XT60 = manual isolator', 'red', 'Twist W01+W02 together'),
    ('W02', 'Drive -', 'Drive pack', 'VESC B-', ['DRV', 'HOLE', 'VESC'], 'same', '12 AWG silicone', 'XT60 / XT60', '-', 'black', 'Drive ground star point = VESC B- pad'),
    ('W03', 'Motor phases A/B/C', 'VESC', 'Velineon 3500', ['VESC', 'HOLE', 'MOT'], '20-40 A / 90 A (motor current limit 90 A)', '12 AWG (VESC supplied)', 'solder / 3.5 mm bullets', 'VESC current limits', 'blue x3', 'Equal lengths, twisted, away from USB'),
    ('W04', 'Servo supply feed', 'Drive pack + (tap at VESC B+ pad)', 'F2 7.5 A -> UBEC in', ['VESC', 'FUSE2', 'UBEC'], '1 A / 3.7 A', '18 AWG', 'solder / JST-RCY', 'F2 7.5 A ATO (at the tap)', 'red', 'Fuse within 50 mm of the tap'),
    ('W05', 'Servo power', 'UBEC 5 V out (6 V if servo allows, VERIFY)', 'Servo 2075R +/-', ['UBEC', 'HOLE', 'SERVO'], '1 A / 4 A stall', '20 AWG', 'JST / servo plug', 'UBEC current limit', 'red/black', 'Servo signal comes separately from the STM32'),
    ('W06', 'Receiver + relay coil supply', 'UBEC 5 V', 'FS-iA10B (any channel +), relay', ['UBEC', 'RX'], '0.1 A', '22-26 AWG servo lead', 'servo plug', 'UBEC', 'red/brown', 'Powered from the DRIVE side so the kill path does not depend on the Jetson'),
    ('W07', 'Compute feed', 'Compute pack 3S 2500 (JST -> XT60 lead)', 'F1 7.5 A (5 A ok) -> power button -> Bosch board in', ['CMP', 'HOLE', 'FUSE1', 'PBTN', 'BOSCH'], '2 A / 3 A', '17-18 AWG', 'XT60 / screw terminal', 'F1 7.5 A ATO', 'red', 'Power button = compute on/off only'),
    ('W08', 'Compute ground', 'Compute pack -', 'Bosch board GND', ['CMP', 'HOLE', 'BOSCH'], 'same', '17-18 AWG', 'XT60 / screw terminal', '-', 'black', 'Compute star point = Bosch board GND'),
    ('W09', 'Jetson 5 V', 'Bosch board 5 V out (VERIFY >= 4 A)', 'Jetson Nano J25 barrel 5.5/2.1 (J48 jumper ON)', ['BOSCH', 'HOLE', 'JETJACK'], '2.5 A / 4 A', '18 AWG', 'screw / barrel plug', 'Bosch board limit', 'red/black', 'Short as possible: Nano browns out below 4.75 V'),
    ('W10', 'D435i #1 data + 5 V', 'Jetson USB 3 port', 'D435i left (USB-C)', ['JET', 'CAML'], '0.7 A', 'USB 3.1 Gen1 A-C, 0.3-0.5 m', 'USB-A / USB-C', '-', '-', 'Strain-relief clamp on the mast; bend >= 25 mm'),
    ('W11', 'D435i #2 data + 5 V', 'Jetson USB 3 port', 'D435i right (USB-C)', ['JET', 'CAMR'], '0.7 A', 'USB 3.1 Gen1 A-C, 0.3-0.5 m', 'USB-A / USB-C', '-', '-', 'Not fitted until V4 (team decision)'),
    ('W12', 'STM32 link + Nucleo power', 'Jetson USB', 'Nucleo ST-LINK Mini-B', ['JET', 'NUC'], '0.3 A', 'USB 2 A-MiniB with ferrite, 0.3 m', 'USB-A / Mini-B', '-', '-', 'UART over ST-LINK VCP, 921600 baud'),
    ('W13', 'VESC telemetry', 'Jetson USB', 'VESC micro-USB', ['JET', 'HOLE', 'VESC'], 'signal', 'USB 2 A-microB, 0.5 m (via USB isolator, recommended)', 'USB-A / micro-B', '-', '-', 'Uses the 4th and last Nano USB port (see rule: empty USB port)'),
    ('W14', 'Throttle command', 'STM32 TIM PWM out', 'VESC PPM in (signal + GND)', ['NUC', 'HOLE', 'VESC'], 'signal', '26 AWG twisted pair', 'Dupont / JST-PH', '-', 'white/black', 'VESC app: PPM, current no reverse with brake; PPM timeout 100 ms'),
    ('W15', 'Steering command', 'STM32 TIM PWM out', 'Servo signal', ['NUC', 'SERVO'], 'signal', '26 AWG + GND', 'Dupont / servo plug', '-', 'white', 'Servo ground return through the shared GND'),
    ('W16', 'RC in (manual + kill)', 'FS-iA10B iBUS', 'STM32 UART RX', ['RX', 'HOLE', 'NUC'], 'signal', '26 AWG 3-core', 'servo plug / Dupont', '-', '-', 'Receiver failsafe: kill channel to KILL on signal loss'),
    ('W17', 'Kill relay control', 'FS-iA10B kill channel (e.g. CH5)', '10 A RC relay input', ['RX', 'RELAY'], 'signal', 'servo lead', 'servo plug', '-', '-', 'Same transmitter switch as the STM32 kill'),
    ('W18', 'Kill relay contacts', '10 A RC relay COM / NO', 'VESC anti-spark switch loop (in series with the switch)', ['RELAY', 'VESCSW'], 'loop current (mA)', '22 AWG', 'solder + heat-shrink', '-', 'yellow', 'Relay de-energised = loop open = VESC off. Fail-safe only if NO contacts are used'),
    ('W19', 'Hall S1', 'STM32 3.3 V / GND / TIM input', 'SS451A S1 on CP14', ['NUC', 'S1'], 'mA', '26 AWG 3-core, twisted', 'Dupont / solder', '-', 'red/black/white', 'Check pin order against the Honeywell datasheet before soldering'),
    ('W20', 'Hall S2', 'STM32 3.3 V / GND / TIM input', 'SS451A S2 on gear cover', ['NUC', 'HOLE', 'S2'], 'mA', '26 AWG 3-core, twisted', 'Dupont / solder', '-', 'red/black/white', 'Position OPEN (interface I25)'),
    ('W21', 'Drive voltage sense', 'Drive + after F2 (UBEC fuse)', 'V-sensor 25 V -> STM32 ADC', ['UBEC', 'VS', 'HOLE', 'NUC'], 'mA', '24 AWG', 'solder / Dupont', 'tapped after F2', 'orange', 'Low-battery stop at 3.3 V/cell'),
    ('W22', 'URM37', 'STM32 5 V (from Nucleo 5 V) / GND / UART or PWM', 'URM37 on box rear', ['NUC', 'HOLE', 'URM'], '20 mA', '24 AWG 4-core', 'Dupont / JST', '-', '-', ''),
    ('W23', 'Status LED', 'Bosch board 5 V (NOT Nucleo) + STM32 data via 1 k pull-up', 'WS2812B 4x4 on box top', ['NUC', 'HOLE', 'LED'], 'up to 1 A full white; limit to 20 % brightness', '22 AWG', 'JST', '-', '-', 'At full white 16 LEDs draw ~1 A: never from the Nucleo 5 V'),
    ('W24', 'Jetson fan', 'Jetson fan header', '4020 fan', ['JET', 'FAN'], '0.1 A', 'fan lead', '4-pin', '-', '-', ''),
    ('W25', 'IMU (backup)', 'STM32 I2C / 3.3 V', 'BNO085 at (4, -34)', ['NUC', 'HOLE'], 'mA', '26 AWG 4-core (STEMMA QT)', 'JST-SH', '-', '-', 'Backup to the D435i IMU'),
]

FUSES = [
    ('F1', 'Compute feed (compute pack -> Bosch board)', '7.5 A ATO blade (5 A also fine)', '~2 A typical, 3 A peak (20-22 W)', '17-18 AWG ~ 15 A', 'At the compute pack lead, inside the box near the power button'),
    ('F2', 'UBEC feed (drive pack -> UBEC)', '7.5 A ATO blade', '3.7 A peak (5 V x 7 A / 0.85 / 11.1 V)', '18 AWG', 'Within 50 mm of the VESC B+ tap'),
    ('-', 'Drive path (pack -> VESC -> motor)', 'No fuse (standard RC practice)', '90 A peaks', '12 AWG', 'Protection = VESC current limits + anti-spark switch; XT60 is the manual isolator'),
    ('-', 'USB-powered devices (cameras, Nucleo)', 'Jetson port limits', '0.7 A per D435i', '-', 'Measure Jetson 5 V input current with both cameras streaming (VERIFY V-48)'),
]

KILL = [
    ('L1 Radio kill (software, fastest braking)', 'Operator flips the kill switch on the FS-i6X', 'iBUS -> STM32 reads the kill channel every frame', 'STM32 commands full brake (PPM low) then neutral; ignores the Jetson until re-armed', '< 30 ms'),
    ('L2 Watchdog', 'Jetson silent for 100 ms, or STM32 hangs', 'STM32 deadman timer; VESC PPM timeout 100 ms', 'STM32 brakes; if the STM32 itself stops sending PPM the VESC times out to brake/neutral', '100-150 ms'),
    ('L3 Hardware cut (independent of STM32 + Jetson)', 'Same transmitter switch, or radio signal lost', 'Receiver kill channel -> 10 A RC relay -> VESC anti-spark switch loop', 'VESC powers off, motor coasts (no braking)', '< 100 ms'),
    ('Failsafe', 'Transmitter off / out of range', 'FS-iA10B failsafe set: kill channel = KILL, throttle = brake', 'L1 + L3 both trigger', '~1 s (receiver failsafe delay)'),
]

GROUND = [
    'Two star points: drive side at the VESC B- pad, compute side at the Bosch board GND terminal.',
    'The two sides are tied by necessity through the signal grounds (STM32 <-> servo/VESC PPM/receiver) and through the VESC USB cable. Make ONE intended tie: STM32 GND to the drive star by the 26 AWG returns that travel with each signal.',
    'Break the second path: put a USB isolator (ADuM3160 type) on the VESC USB, or drop USB and read VESC telemetry over UART through the STM32. Motor-current noise in a USB ground is the usual cause of VESC/Jetson USB dropouts.',
    'Never return motor current through any signal or USB ground: W01/W02/W03 form a closed loop at the VESC.',
    'Twist every signal with its ground; keep USB and hall leads at least 30 mm from the motor phase wires.',
    'Carbon fibre plates are conductive: no bare pads or screw-terminal undersides touching CF; nylon washers under the board standoffs on CP08 and in the box.',
]

# ------------------------------------------------------------------ 5. rule compliance
# (ref, rule text (short), our design, value, status, evidence / action)
RULES = [
    ('VS-Size-W', 'Width 296 mm +/- 10 % (266.4-325.6), fully equipped', 'Slash running gear, nerf bars off', '298 mm (CAD)', 'PASS (est.)', 'Master E3-E5: 27.6 mm margin. MEASURE with body shell on (V-03).'),
    ('VS-Size-L', 'Length 568 mm +/- 10 % (511.2-624.8)', 'rear bumper 6836X to 55 mm EVA foam face', '598 mm (CAD)', 'PASS (est.)', 'Master E1-E2: 26.8 mm margin. Bumper x and rear bumper x are estimates (V-04).'),
    ('VS-Size-H', 'Height <= 400 mm at all times (incl. springs)', 'Box top 308 + LED 3', '311 mm (CAD)', 'PASS', 'Master E6-E7: 89 mm margin. Reserved LiDAR on top would make ~375 mm, still PASS.'),
    ('VS-Weight', 'Weight <= 5 kg fully equipped', 'Mass budget incl. 150 g body allowance', '4.72 kg nominal, 4.13-5.55 kg range', 'AT RISK', 'Nominal PASS by 278 g, worst case FAIL. Lightening options in sheet 3 give up to ~500 g. Weigh (V-01, V-60).'),
    ('VS-Chassis', 'No limits (Traxxas 1:10 recommended)', 'Slash 4x4 Ultimate running gear on our plates', '-', 'PASS', 'Recommended platform family.'),
    ('VS-Bumper-1', 'Front bumper, soft material, >= 5 cm thick', 'EVA foam 55 mm on CP15', '55 mm', 'PASS', 'Master D2. Check it is still >= 50 after crash compression set.'),
    ('VS-Bumper-2', 'Bumper attached so it does not fall off at any time', 'Glued + 2 straps through CP15 slots', '-', 'UNKNOWN', 'Design OK on paper; test with 10 wall hits at speed (V-61).'),
    ('VS-Tyres', 'No limits', 'Louise / Traxxas SCT sets', '-', 'PASS', ''),
    ('VS-Drivetrain', 'No limits, 2WD or 4WD', '4WD, centre diff', '-', 'PASS', ''),
    ('VS-Motor-1', 'Electric, single motor drives the car', 'One Velineon 3500', '-', 'PASS', 'Servo is steering, not drive.'),
    ('VS-Motor-2', 'Torque <= 0.237 N.m (100 A @ 3500 RPM/V) + 10 %', 'Velineon 3500 (the rule\'s own reference motor), VESC motor current max 90 A', '90 A < 100 A reference', 'PASS (by the rule\'s example)', 'The rule defines 0.237 N.m as 100 A on a 3500 Kv motor, so 90 A on a 3500 Kv motor is under the limit. Ideal-Kt maths gives 87 A for 0.237 (Vehicle Lead Doc): 90 A is inside +10 %. Confirm the measurement method with the organisers.'),
    ('VS-Battery-1', 'Up to 4S LiPo for the motor', '3S 5200 drive pack', '3S', 'PASS', ''),
    ('VS-Battery-2', 'Other batteries not limited', '3S 2500 compute pack', '-', 'PASS', ''),
    ('VS-ESC', 'No limits (VESC recommended)', 'Flipsky FSESC 6.7 PRO', '-', 'PASS', ''),
    ('VS-RC', 'Remote must be able to stop the car immediately and remotely', 'FS-i6X + 3-layer kill chain', '-', 'PASS (design)', 'Test: kill at full speed, measure stop distance (V-62).'),
    ('VS-Compute', 'All race computation onboard', 'Jetson Nano + STM32', '-', 'PASS', 'Laptop only for logging/monitoring, never in the loop.'),
    ('VS-LiDAR', '<= 40 Hz, >= 0.125 deg if fitted', 'No LiDAR (space reserved)', '-', 'N/A', 'If the reserved Unitree L2 is ever fitted, check its rate and resolution.'),
    ('VS-Camera', 'No limits', '2 x D435i (1 until V4)', '-', 'PASS', ''),
    ('VS-ExtLoc', 'No GPS or indoor localisation', 'none', '-', 'PASS', ''),
    ('VS-Cost', 'From 2027 cost cap ~US$5,000 (estimate), retail prices, custom parts at shop price', 'Car as raced', '~US$2,300 (EST, see note)', 'PASS (est.)', 'Slash Ultimate ~$650, 2 x D435i ~$670, Jetson Nano kit ~$150-250, VESC $107, radio ~$70, packs ~$90, STM32+sensors ~$60, CF/Al parts at shop price ~$300, misc ~$100. Re-price from the final purchase list when the cap is confirmed.'),
    ('VS-OtherSensors', 'Other sensors must be on the hardware list', 'BNO085, 2 x SS451A, URM37, voltage sensor', '-', 'ACTION', 'Put every sensor on the registration hardware list with price.'),
    ('VP-Reflect', 'Must not hinder others detecting the car (materials/colours)', 'Black CF plates; white PVC box; body shell TBD', '-', 'UNKNOWN', 'Tell the body shell thread: matte, light colour, no mirror or IR-absorbing finish.'),
    ('VP-Box-1', 'Occupy a 12 x 12 cm square at every horizontal plane 10-30 cm', 'Box 120.0 x 120.0, floor 91, top 308', '0.0 mm margin on size', 'AT RISK', 'Height band PASS (9 mm below, 8 mm above). Size has ZERO margin: make the box 126 x 126 outer (master B3 = 63).'),
    ('VP-Box-2', 'Box made of LiDAR-perceivable material', 'Matte white 3 mm PVC foam panels', '-', 'PASS', 'Vent slots (thermal) must stay narrow (< 5 mm) so the box still reads solid.'),
    ('VP-Tyres', 'Tyre cleaning: no soaps, no residue; no tyre mods / traction compounds', 'Procedure', '-', 'ACTION', 'Race-day checklist: IPA only, dry before the run.'),
    ('VP-Source', 'Components commercial or team-made; team owns custom part source files', 'All plates from our CAD (repo)', '-', 'PASS', 'Source files in repo cad/05 and cad/08.'),
    ('VP-Extras', 'Competition rules may require: sticker space, active-marker space, an EMPTY USB port', 'Nano has 4 USB-A: 2 cameras + Nucleo + VESC', '0 free ports', 'AT RISK', 'Competition rules still "To be announced" (checked 16 Dec). Plan: VESC via UART (frees one port) or a small powered USB hub. Keep a 60 x 60 mm flat area on the box top for a sticker/marker.'),
    ('TR-Operator', 'An Operator must watch the car with the kill switch', 'Team procedure', '-', 'ACTION', 'Name the operator in the race-day plan.'),
    ('CO-Inspection', 'Car must match the submitted hardware list; changes must be reported', 'Registration hardware list (with prices)', '-', 'ACTION', 'Freeze the hardware list from this package before registration (~Feb-Apr 2027).'),
    ('RC-Estop', 'Emergency stop must stop the car completely', 'L1 brake + L3 cut', '-', 'PASS (design)', 'Test V-62.'),
    ('RC-Manual', 'No manual control during the race', 'STM32 ignores throttle/steer sticks in AUTO mode; only kill is live', '-', 'ACTION', 'Firmware requirement for Report 5 / STM32 code.'),
    ('RC-Config', 'Configuration changes only with the car standing still', 'Procedure', '-', 'ACTION', 'Parameter server locked while speed > 0.'),
    ('Comp-Rules', 'Competition rules (venue, track, vehicle extras)', 'Not published', '-', 'UNKNOWN', 'github.com/f1tenth/icra2027_race pages/competition_rules.md: all "To be announced", last commit 8 Dec 2026 (re-checked 16 Dec).'),
]
