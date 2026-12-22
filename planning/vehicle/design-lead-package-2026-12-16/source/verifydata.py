"""Consolidated VERIFY list: the 69 lines of the 16 Dec parts collection + open checks from the final purchase list (15 Dec),
the winning-car analysis (14 Dec), the 16 Dec assembly and this package. Ordered for ONE sitting with calipers, a scale,
a tape and a multimeter: whole car first (before anything is taken apart), then what comes off, then part by part, then the
bench electrics, then the race-configuration checks once the car is rebuilt."""
import json, os
PL = {p['id']: p for p in json.load(open('/mnt/project-files/rr27-new-car-real-parts-2026-12-16/parts_list.json'))}
PLNUM = {}
for i, l in enumerate([l for l in open('/mnt/project-files/rr27-new-car-real-parts-2026-12-16/VERIFY_list.md') if l.startswith('| ') and 'RRP-' in l]):
    PLNUM[l.split('|')[2].strip()] = int(l.split('|')[1])

STATIONS = [
    ('A', 'Whole car as delivered (before taking anything off)', 'scale 0.1 g / 5 kg, 4 bathroom or kitchen scales for corner weights, tape, steel rule, calipers, flat table'),
    ('B', 'Strip the stock parts the race car does not use, weigh each', 'scale, phone camera'),
    ('C', 'Tub, bulkheads, towers, skids, bumpers (hole positions for our plates)', 'calipers, steel rule, phone photo from the top with a ruler in frame'),
    ('D', 'Suspension and steering', 'calipers'),
    ('E', 'Driveline and motor', 'calipers, scale'),
    ('F', 'Bought electronics and hardware on the bench', 'calipers, scale'),
    ('G', 'Electrical bench checks', 'multimeter, bench supply or a 3S pack, USB power meter'),
    ('H', 'Race configuration, after the rebuild', 'scale, tape, calipers, square, 2 blocks for the tilt test'),
]

# station for each parts-list id
ST = {}
for k in ('RRP-011', 'RRP-012', 'RRP-013', 'RRP-014', 'RRP-015', 'RRP-016', 'RRP-048'): ST[k] = 'B'
for n in range(2, 11): ST['RRP-%03d' % n] = 'C'
for n in range(17, 31): ST['RRP-%03d' % n] = 'D'
for n in range(31, 47): ST['RRP-%03d' % n] = 'E'
for n in range(47, 97): ST.setdefault('RRP-%03d' % n, 'F')
ST['RRP-048'] = 'B'; ST['RRP-065'] = 'G'; ST['RRP-079'] = 'H'; ST['RRP-080'] = 'H'; ST['RRP-012'] = 'B'

# expected / design value and what the result feeds, for the important ones (others: "record")
FEEDS = {
    'RRP-002': ('battery bay 165 x 49.5 x 23/25 (Traxxas)', 'interfaces I01, I08; plate CAD'),
    'RRP-005': ('hole spacing', 'CP02 holes (I08)'),
    'RRP-009': ('stock bumper face x ~256', 'master G11, CP15 (I22)'),
    'RRP-010': ('rear extreme x ~-284', 'master G12'),
    'RRP-011': ('-', 'width with nerf bars (not used on plate car)'),
    'RRP-012': ('pack 37 mm vs hold-down', 'master P11-P13'),
    'RRP-016': ('stock body ~190 g (EST)', 'mass budget: rolling chassis derivation; body allowance'),
    'RRP-017': ('-', 'master G5 track'),
    'RRP-025': ('-', 'droop height (rule: height at all times)'),
    'RRP-030': ('standard servo ears', 'I04'),
    'RRP-031': ('shaft 3.175, M3 on 25 mm, 274 g', 'I05, mass budget'),
    'RRP-033': ('54T, 43.2 PCD', 'I25 S2'),
    'RRP-037': ('collar bore 12.1 provisional', 'I24 collar bore'),
    'RRP-044': ('OD 111, width 45', 'master G3, G4'),
    'RRP-047': ('100 x 92 x 22.5, 380 g', 'I18, mass budget'),
    'RRP-049': ('138 x 46 x 37, 370 g', 'master P12, mass budget'),
    'RRP-050': ('105 x 34 x 24, 190 g', 'mass budget'),
    'RRP-051': ('placeholder 80 x 60 x 15', 'I20, wiring W07-W09'),
    'RRP-060': ('86 x 58 M2.5, 140-250 g', 'I11, mass budget'),
    'RRP-062': ('2 x M3 45 mm apart, 72 g', 'I16'),
    'RRP-063': ('25.4 x 22.9', 'I06 pocket'),
    'RRP-065': ('pin1 Vs, pin2 GND, pin3 out (family layout)', 'W19, W20'),
}

def parts_rows():
    rows = []
    for rid, n in sorted(PLNUM.items(), key=lambda kv: kv[1]):
        p = PL[rid]
        exp, feeds = FEEDS.get(rid, ('-', 'part CAD (replace PROV_SLASH_* or datasheet envelope)'))
        rows.append(dict(st=ST.get(rid, 'F'), item='%s %s (%s)' % (rid, p['name'], p['pn']), how=p['verify'], exp=exp, feeds=feeds, src='Parts collection VERIFY #%d' % n))
    return rows

EXTRA = [
    # station A: whole car as delivered
    ('A', 'Whole RTR car mass WITHOUT battery', 'Scale, car as delivered, no pack', '2,280 g (Traxxas)', 'mass budget line 1 (rolling chassis derivation)', 'This package'),
    ('A', 'Wheelbase, axle centre to axle centre, both sides', 'Steel rule between hub centres', '324', 'master G1', 'Parts collection #1 / Slash model'),
    ('A', 'Track: tyre contact centre to centre, front and rear', 'Chalk the tyres, roll 10 cm, measure the prints', '253 (model) vs 230 (winning-car analysis)', 'master G5, rollover', 'Winning-car analysis open item + this package'),
    ('A', 'Ground clearance and chassis underside height at the battery bay, car on its wheels with a 370 g weight in the bay', 'Steel rule from table to tub underside, 4 points', 'Traxxas 47; our model 22-26', 'master G8-G10 (moves every z on the car)', 'This package (conflict)'),
    ('A', 'Corner weights (4 scales, one under each tyre, car level)', 'Read all 4 at once', '-', 'CG x, y check of the stock car', 'Winning-car analysis (CG by measurement)'),
    ('A', 'CG height of the stock car: tilt test', 'Lift the rear axle by H (e.g. 100 mm) on blocks; read the front axle load change dW. h = axle height + (WB x dW x L) / (W x H) with L = horizontal WB after tilt', '~82 mm stock (EST)', 'validates the CG model', 'Winning-car analysis'),
    ('A', 'Overall length / width / height as delivered', 'Tape on a flat table with two squares', '568 / 296 / 193 (Traxxas)', 'check the published numbers', 'Parts collection #8'),
    ('A', 'Ultimate centre diff vs slipper layout, LCG parts vs 6822', 'Look and photograph the transmission and the tub part numbers', 'centre diff (Ultimate)', 'slash model, S2 position', 'Assembly 16 Dec + winning-car analysis'),
    # station B
    ('B', 'Weigh each removed stock part: body + clips, VXL-3s ESC, receiver + box, battery hold-down, nerf bars, tub, tie bars', 'Scale, one by one', 'sum ~630 g (EST)', 'rolling chassis = RTR - removed parts (mass line 1)', 'This package'),
    # station E
    ('E', 'Motor bullet size on the Velineon leads', 'Calipers on the bullet', '3.5 mm (VERIFY 4 mm)', 'buy matching bullets (W03)', 'Final purchase list open checks'),
    ('E', 'Free spot for hall S2 next to the spur / centre diff, 1.5-3 mm from the magnets', 'Look with the gear cover off', 'none found in the model', 'interface I25', 'Assembly 16 Dec'),
    # station F
    ('F', 'Jetson Nano: B01 or A02, Wi-Fi card fitted?', 'Read the carrier label; look for the M.2 card', 'B01', 'I11, cost list', 'Final purchase list open checks'),
    ('F', 'VESC: lead lengths, switch lead length, USB connector type', 'Look and measure', 'micro-USB, 12 AWG', 'W01-W03, W13, W18', 'Final purchase list open checks'),
    ('F', 'Compute pack connector (JST or XT60)', 'Look', 'JST -> XT60 lead bought', 'W07', 'Parts collection #47'),
    # station G
    ('G', 'Bosch BFMC power board: accepts 3S (12.6 V full) on its input?', 'Read the regulator part number; power from a bench supply at 12.6 V, current-limited 0.5 A', '-', 'W07; if NO, add a 5 V 5 A buck', 'Final purchase list open checks'),
    ('G', 'Bosch board 5 V output current (needs >= 4 A for the Nano with 2 cameras)', 'Regulator datasheet; load test with a 1.2 ohm resistor or e-load', '>= 4 A', 'W09', 'Final purchase list + this package'),
    ('G', 'Servo voltage rating of the 2075R vs the UBEC 5 V / 6 V setting', 'Traxxas manual / servo label', '6.0-7.4 V (EST)', 'W05 UBEC jumper', 'Final purchase list open checks'),
    ('G', 'Relay: NO contact closes only with a valid PWM; opens on signal loss', 'Meter in continuity mode, receiver on, switch the TX channel, then switch the TX off', 'open on loss', 'W17-W18, kill L3', 'This package'),
    ('G', 'Jetson 5 V input current with both D435i streaming (depth + colour + IMU)', 'USB/barrel power meter, 2 min run', '< 4 A', 'W09, power budget', 'This package'),
    ('G', 'VXL-3s fallback: torque legality (no current limit)', 'Read the VXL-3s manual; ask the organisers', '-', 'rule VS-Motor-2', 'Final purchase list open checks'),
    # station H
    ('H', 'Race-config mass, everything on, both packs, body shell', 'Scale', '4.72 kg nominal, <= 5.00', 'rule VS-Weight; mass sheet column "Measured"', 'This package'),
    ('H', 'Race-config length / width / height (springs at full droop: lift the car)', 'Tape + squares; lift the car to check height at droop', '598 / 298 / 311', 'rules VS-Size-*', 'Parts collection #8 + this package'),
    ('H', 'Signature box outer size at 3 heights (100, 200, 300 mm) and floor/top heights', 'Calipers across, rule from the ground', '>= 120.0 each way; floor <= 100, top >= 300', 'rule VP-Box-1', 'This package'),
    ('H', 'Bumper foam depth after 10 hard wall hits; still attached', 'Calipers + hits at the lab track', '>= 50', 'rules VS-Bumper-1/2', 'This package'),
    ('H', 'Kill test from full speed: L1, L3, failsafe (TX off); stop distance', 'Lab track, video at 60 fps', 'stops completely', 'rule RC-Estop', 'This package'),
    ('H', 'Race-config CG: corner weights + tilt test', 'As station A', 'x -7, y -1, z 90 (budget)', 'mass sheet, rollover', 'Winning-car analysis + this package'),
    ('H', 'Steering lock clearance to CP08 front (+/-70) and to the foam at full bump', 'Turn lock to lock, compress each corner', 'no contact', 'master P14', 'Rev B note'),
    ('H', 'Temperatures after a 5 min hard run: VESC FET, motor can, Jetson, drive pack', 'VESC Tool log, IR thermometer, tegrastats', 'VESC < 85 C, motor < 80 C, Jetson < 80 C, pack < 50 C', 'thermal table', 'This package'),
    ('H', 'Camera aim after the mast is built: height and pitch', 'Rule + inclinometer app', '211 mm / 0 deg (or the new decision)', 'master C6', 'This package (decision open)'),
]

def all_rows():
    rows = parts_rows()
    for st, item, how, exp, feeds, src in EXTRA:
        rows.append(dict(st=st, item=item, how=how, exp=exp, feeds=feeds, src=src))
    order = {s[0]: i for i, s in enumerate(STATIONS)}
    # whole-car / extra lines first inside a station, then parts in RRP order
    rows = sorted(enumerate(rows), key=lambda t: (order[t[1]['st']], 0 if not t[1]['item'].startswith('RRP') else 1, t[0]))
    out = []
    for i, (_, r) in enumerate(rows): r['n'] = 'V-%02d' % (i + 1); out.append(r)
    return out

CONFLICTS = [
    ('Slash rolling chassis mass', 'Assembly 16 Dec: 1,650 g lump', 'Winning-car model: wheels 520 + corners 900 + driveline 250 + motor 262 + servo 60 = 1,992 g (before tub)', 'Derived from Traxxas 2,280 g RTR minus tub, body, ESC, receiver: ~1,650 g. Budget uses 1,650 with a 1,550-1,850 range', 'V-01, station B weighs it'),
    ('Contact track for rollover', 'Slash model: 253 mm (tyre centres)', 'Winning-car analysis: 230 mm (296 - 66 mm tyre width)', 'SCT tyres are 1.7 in (43-45 mm) wide, so 253 is the better estimate. Rollover recomputed with 253', 'measure (V track)'),
    ('Ground clearance / chassis height', 'Traxxas: 47 mm (Ultimate)', 'Our model: CP01 underside at 26 mm', 'Unresolved. If 47 is right, every sprung part sits ~21 mm higher and the CG rises to ~102 mm. Mass sheet has a "chassis height correction" input', 'measure (station A)'),
    ('Camera height and pitch', 'Rev C/D + assembly: 211 mm, 0 deg', 'Winning-car analysis: 150-160 mm, 10 deg down; Vehicle Lead Doc: ~250 mm', 'Decision for the CAD thread / Sd. Lower = lower CG and lighter mast but more bumper occlusion', 'decide before CP09 redesign'),
    ('Number of D435i on the car', 'Team decision 13 Dec: one front D435i until V4', 'Assembly + purchase list: 2 on the mast', 'Budget carries both (worst case). Fitting one saves ~90 g incl. cable', 'team'),
    ('IMU mounting', 'Team decision 13 Dec: rigid with the camera, D435i IMU for VIO', 'Rev C/D + assembly: BNO085 on 4 silicone isolators in CP13 near the CG', 'Use the D435i IMU as primary; mount the BNO085 rigidly (drop the isolators) as backup', 'team / CAD'),
    ('VESC location', 'Vehicle Lead Doc 15 Dec: on the chassis next to the motor', 'Assembly 16 Dec: inside the closed signature box', 'Box location is worse for heat and service (see sheet 3). Either vent the box or move it to CP01', 'CAD thread'),
    ('Compute pack location', 'Vehicle Lead Doc: rear of the deck', 'Assembly: CP01 right, under the Nucleo', 'Assembly is lower (better CG). Keep CP01 right', '-'),
    ('VESC model and mass', 'Report 3 / team 13 Dec: VESC 6 MkVI (~110 g)', 'Final purchase list 15 Dec: FSESC 6.7 PRO alu case (380 g)', 'The purchase list is current. 380 g is the single biggest uncertain electronics mass: weigh it', 'V (station F)'),
    ('Fuse rating', 'Vehicle Lead Doc + India list: 5 A', 'Final purchase review fix: 7.5 A', 'F2 (UBEC, 3.7 A peak) should be 7.5 A; F1 compute works with either', '-'),
    ('Motor current limit vs torque rule', 'Vehicle Lead Doc: 87 A = 0.237 N.m by ideal Kt', 'Rule text: 0.237 N.m = 100 A on a 3500 Kv motor', '90 A setting complies under both readings', 'organiser e-mail'),
    ('Jetson hole pattern', 'Rev C/D CP08: Waveshare Orin carrier 92 x 58', 'Car now uses a Jetson Nano B01: 86 x 58', 'CP08 must change (I11)', 'CAD thread'),
    ('Battery height', 'Stock bay / CP06 posts: 23-26 mm', 'Bonka hard case: ~37 mm', 'Posts to 38 mm (P13) after measuring the pack', 'V (station F)'),
    ('Car mass', 'Vehicle Lead Doc: ~4.4 kg', 'Assembly: 4.57 kg; this budget 4.72 kg with a body', 'The 4.4 figure had no body and a lighter VESC. Use 4.72 nominal', 'weigh (station H)'),
    ('Ultrasonics', 'Camera strategy (30 Nov): 4 x HC-SR04 blind-spot rule', 'Final list 15 Dec: one URM37 at the rear', 'Purchase list is current: one URM37', '-'),
    ('Mast design', 'Winning-car analysis: 7075 15x15x1.5 tube, ~35-40 g, ~390 Hz', 'Rev C/D: one-piece 6 mm 7075 T-plate, 190 g', 'Tube saves ~150 g at z 187 (CG -3 mm). Needs a clamp that keeps the 120 mm baseline rigid', 'CAD thread'),
    ('Body', 'Parts collection: stock Slash body 6932 (RRP-016)', 'Aero body shell thread (16 Dec)', 'Race car uses the new shell; budget allowance 150 g', 'body thread'),
    ('Signature box size', 'Rev C/D: exactly 120.0 x 120.0 outer', 'Rule: at least 12 x 12 cm', 'Make it 126 x 126 (3 mm margin per side)', 'CAD thread'),
]
