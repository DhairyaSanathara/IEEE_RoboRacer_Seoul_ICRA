"""Fasteners, bearings, pins: parametric generators (ISO-ish sizes, Traxxas naming)."""
from dsl import Part, C, hexagon
STEEL = (0.78, 0.79, 0.81); BLK = (0.16, 0.16, 0.18); BRG = (0.62, 0.64, 0.68); BLUE_SEAL = (0.12, 0.3, 0.75); NYL = (0.93, 0.9, 0.8)
HEAD = {  # d: (BCS head d, h, socket af) (CS head d,h,socket) (CCS head d,h,socket)
    2.5: ((5.0, 1.4, 1.5), (4.5, 2.5, 2.0), (5.0, 1.5, 1.5)),
    3.0: ((5.7, 1.65, 2.0), (5.5, 3.0, 2.5), (6.0, 1.7, 2.0)),
    4.0: ((7.6, 2.2, 2.5), (7.0, 4.0, 3.0), (8.0, 2.3, 2.5)),
}
def screw(key, pn, kind, d, L, desc):
    p = Part(key, desc, pn, BLK if kind != 'GS' else STEEL, 'HW')
    r = d / 2.0
    if kind == 'BCS':
        D, h, s = HEAD[d][0]; R = D / 2
        p.rev([(0, -L), (r - 0.15, -L), (r, -L + 0.3), (r, 0), (R, 0), (R, 0.35 * h), (R * 0.82, 0.8 * h), (R * 0.55, h), (0, h)])
        p.ext('XY', h - 1.2, 1.3, [(hexagon(0, 0, s), [])], 'cut')
    elif kind in ('CS',):
        D, h, s = HEAD[d][1]; R = D / 2
        p.rev([(0, -L), (r - 0.15, -L), (r, -L + 0.3), (r, 0), (R, 0), (R, h - 0.3), (R - 0.3, h), (0, h)])
        p.ext('XY', h - 1.6, 1.7, [(hexagon(0, 0, s), [])], 'cut')
    elif kind in ('CCS', 'FCS'):   # countersunk: top of head at z=0, overall length L
        D, h, s = HEAD[d][2]; R = D / 2
        p.rev([(0, -L), (r - 0.15, -L), (r, -L + 0.3), (r, -h), (R, 0), (0, 0)])
        p.ext('XY', -1.2, 1.3, [(hexagon(0, 0, s), [])], 'cut')
    elif kind == 'CSS':            # shoulder screw: shoulder d+1 for 4 mm, then thread
        D, h, s = HEAD[d][1]; R = D / 2
        p.rev([(0, -L), (r - 0.15, -L), (r, -L + 0.3), (r, -L + 5), (r + 0.5, -L + 5), (r + 0.5, 0), (R, 0), (R, h - 0.3), (R - 0.3, h), (0, h)])
        p.ext('XY', h - 1.6, 1.7, [(hexagon(0, 0, s), [])], 'cut')
    elif kind == 'GS':             # grub/set screw, top at z=0
        p.rev([(0, -L), (r - 0.2, -L), (r, -L + 0.3), (r, 0), (0, 0)])
        p.ext('XY', -1.0, 1.1, [(hexagon(0, 0, 1.5 if d == 3 else 2.0), [])], 'cut')
    return p
def nut_nl(key, pn, d, desc, flanged=False):
    af = {2.5: 5.0, 3.0: 5.5, 4.0: 7.0, 5.0: 8.0}[d]; h = {2.5: 3.5, 3.0: 4.0, 4.0: 5.0, 5.0: 5.5}[d]
    p = Part(key, desc, pn, STEEL, 'HW')
    if flanged:
        p.cyl((0, 0, 0), (0, 0, 1.3), af * 0.75).ext('XY', 1.3, h - 1.3, [(hexagon(0, 0, af), [])])
    else:
        p.ext('XY', 0, h * 0.7, [(hexagon(0, 0, af), [])]).cyl((0, 0, h * 0.7), (0, 0, h), af * 0.45)
    p.cyl((0, 0, -1), (0, 0, h + 1), d / 2.0, op='cut')
    return p
def washer(key, pn, d, D, t, desc, col=STEEL):
    return Part(key, desc, pn, col, 'HW').ext('XY', 0, t, [(C(0, 0, D / 2), [C(0, 0, d / 2)])])
def bearing(key, pn, d, D, B, desc, seal=BLUE_SEAL):
    p = Part(key, desc, pn, BRG, 'HW')
    w = (D - d) / 2.0; ri = d / 2 + w * 0.28; ro = D / 2 - w * 0.28; b = B / 2
    p.rev([(d / 2, -b), (ri, -b), (ri, -b + 0.4), (ro, -b + 0.4), (ro, -b), (D / 2, -b), (D / 2, b), (ro, b), (ro, b - 0.4), (ri, b - 0.4), (ri, b), (d / 2, b)])
    return p
def pin(key, pn, d, L, desc, col=STEEL):
    return Part(key, desc, pn, col, 'HW').cyl((0, 0, -L / 2), (0, 0, L / 2), d / 2)

# catalogue -------------------------------------------------------------------------------------------
HW = {}
def _add(p): HW[p.key] = p
for pn, kind, d, L in [('2575', 'BCS', 3, 6), ('2577', 'BCS', 3, 10), ('2578', 'BCS', 3, 12), ('2579', 'BCS', 3, 15), ('2580', 'BCS', 3, 20),
                       ('2593', 'BCS', 3, 14), ('3936', 'BCS', 4, 10), ('3937', 'BCS', 4, 12), ('3938', 'BCS', 4, 10),
                       ('2534', 'CCS', 3, 6), ('2550', 'CCS', 3, 8), ('2551', 'CCS', 3, 10), ('2552', 'CCS', 3, 12), ('2553', 'CCS', 3, 15),
                       ('3642X', 'CCS', 3, 12), ('2535', 'CCS', 4, 10), ('2542', 'CCS', 4, 12), ('3932', 'FCS', 3, 6),
                       ('1552', 'CS', 3, 8), ('2554', 'CS', 3, 6), ('3965', 'CS', 2.5, 8), ('5142', 'CS', 3, 15),
                       ('3967', 'CSS', 3, 10), ('2743', 'GS', 3, 4), ('6888GS', 'GS', 4, 3)]:
    names = dict(BCS='button-head', CCS='countersunk', FCS='flat-head', CS='cap-head', CSS='shoulder', GS='set (grub)')
    _add(screw('S' + pn, pn if pn != '6888GS' else '6888', kind, float(d), L, 'Screw %gx%gmm %s machine (hex drive) %s' % (d, L, names[kind], kind)))
_add(nut_nl('N3647', '3647', 4.0, 'Nut, M4x0.7 flanged nylon locking (wheel nut)', True))
_add(nut_nl('N2745', '2745', 3.0, 'Nut, 3mm nylon locking'))
_add(nut_nl('N5552A', '5552A', 5.0, 'Nut, 5.0mm nylon locking (slipper)'))
_add(washer('W2746', '2746', 3.2, 6, 0.5, 'Washer, 3x6x0.5mm metal'))
_add(washer('W3981', '3981', 6.1, 9.5, 0.5, 'Washer, 6x9.5x0.5mm PTFE-coated (hub)', (0.85, 0.85, 0.8)))
_add(washer('W1985', '1985', 5.1, 8, 0.5, 'Washer, 5x8x0.5mm PTFE-coated', (0.85, 0.85, 0.8)))
for pn, d, D, B in [('5114', 5, 8, 2.5), ('5116', 5, 11, 4), ('5117A', 6, 12, 4), ('5118', 8, 16, 5), ('5119', 10, 15, 4), ('5120A', 12, 18, 4)]:
    _add(bearing('B' + pn, pn, d, D, B, 'Ball bearing %gx%gx%gmm, rubber sealed' % (d, D, B)))
_add(pin('P9042L', '9042', 3, 52, 'Hinge pin 3x52mm, inner (9042 suspension pin set)'))
_add(pin('P9042S', '9042', 3, 32, 'Hinge pin 3x32mm, front outer (9042 set)'))
_add(pin('P9050', '9050', 3, 41, 'Hinge pin 3x41mm, rear outer (with 9050 carriers)'))
_add(pin('P2754', '2754', 2, 9.8, 'Stub axle pin 2x9.8mm (drives the 12 mm hex hub)'))
