"""Mass & CG budget lines for the RR27 race car (Slash Ultimate running gear + rev D plates + 16 Dec electronics).
Positions = centre of mass from the 16 Dec 2026 cadquery assembly (rerun 16 Dec), frame: origin on the ground at
mid-wheelbase, x forward, y left, z up (mm). Masses: CAD volume x density for our plates, datasheet for bought parts,
ESTIMATE where nothing better exists. low/high = plausible range until weighed."""
import json, os
D = json.load(open(os.path.join(os.path.dirname(__file__), 'massdump.json')))

# subsystem, basis, low, high, sprung(1 = moves up if the chassis sits higher than modelled)
def classify(r):
    n = r['name']; g = r['grp']; m = r['m']
    if g == 'slash_lump':
        return ('1 Slash running gear', 'ESTIMATE: Ultimate 2,280 g RTR no battery (Traxxas) minus tub, body, ESC, receiver, hold-down', 1550, 1850, 0.6)
    if g == 'est':
        return ('7 Wiring + small hardware', 'ESTIMATE (assembly allowance)', 200, 350, 1)
    if g == 'ours':
        sub = '2 Our chassis plates' if n[:4] in ('CP01', 'CP02', 'CP03', 'CP05', 'CP06', 'CP07', 'CP12', 'CP13', 'CP14', 'CP15') else \
              '3 Deck + camera mast' if n[:4] in ('CP08', 'CP09', 'CP10') else '4 Signature box'
        return (sub, 'CAD volume x density (rev D)', round(m * 0.9, 1), round(m * 1.1, 1), 1)
    if g == 'kept':
        sub = '5 Compute + sensors' if n == 'NUCLEO' else '2 Our chassis plates' if n == 'FOAM' else '7 Wiring + small hardware'
        return (sub, 'datasheet / ESTIMATE (rev D)', round(m * 0.8, 1), round(m * 1.3, 1), 1)
    # collected parts
    hi = {'RRP-060': 250, 'RRP-047': 400, 'RRP-049': 420, 'RRP-050': 220}.get(r.get('rrp'), m * 1.2)
    lo = {'RRP-060': 140, 'RRP-047': 250, 'RRP-049': 330, 'RRP-050': 170}.get(r.get('rrp'), m * 0.8)
    if any(k in n for k in ('Drive_pack', 'Compute_pack')): sub = '6 Power + batteries'
    elif any(k in n for k in ('FSESC', 'UBEC', 'relay', 'Fuse', 'Voltage', 'Bosch', 'receiver', 'shelf')): sub = '6 Power + batteries'
    else: sub = '5 Compute + sensors'
    basis = 'datasheet / maker page (VERIFY: weigh)' if r.get('rrp') not in ('-',) else 'ESTIMATE (new part)'
    return (sub, basis, round(lo, 1), round(hi, 1), 1)

def merge_rows():
    """Merge tiny parts (standoffs, magnets, isolators, hardware) so the budget reads as one line per real item."""
    out = {}
    for r in D['rows']:
        n = r['name']
        key = n
        for pref, lab in (('RRP-095_standoff_Jetson', 'Jetson standoffs M2.5 x 8 (4)'), ('RRP-066_Magnet_S1', 'Magnets 6x2 for S1 (4)'),
                          ('RRP-066_Magnet_S2', 'Magnets 6x2 for S2 in spur (4)'), ('ISO', 'IMU silicone isolators (4)'), ('HW_', 'Deck / mast / box screws (rev D)'),
                          ('RRP-054_Fuse', 'Blade fuse holders + fuses (2)'), ('CP11g', 'CP11g signature box corner posts, Al 8x8 (4)'),
                          ('CP11c', 'CP11c-f signature box panels, PVC foam 3 mm (4)'), ('CP11d', 'CP11c-f signature box panels, PVC foam 3 mm (4)'),
                          ('CP11e', 'CP11c-f signature box panels, PVC foam 3 mm (4)'), ('CP11f', 'CP11c-f signature box panels, PVC foam 3 mm (4)'),
                          ('CP10', 'CP10a/b mast foot blocks (2)'), ('CP05', 'CP05a/b servo blocks (2)'), ('CP07', 'CP07a/b battery end stops (2)'),
                          ('RRP-062', 'RealSense D435i (2) on mast')):
            if n.startswith(pref): key = lab
        o = out.setdefault(key, dict(name=key, m=0.0, mx=0.0, my=0.0, mz=0.0, src=r, lo=0.0, hi=0.0))
        sub, basis, lo, hi, sp = classify(r)
        o['m'] += r['m']; o['mx'] += r['m'] * r['c'][0]; o['my'] += r['m'] * r['c'][1]; o['mz'] += r['m'] * r['c'][2]
        o['lo'] += lo; o['hi'] += hi; o['sub'] = sub; o['basis'] = basis; o['sprung'] = sp
        o['desc'] = r.get('desc') or r.get('note') or ''
    rows = []
    for k, o in out.items():
        m = o['m']
        rows.append(dict(name=k, desc=o['desc'], sub=o['sub'], basis=o['basis'], m=round(m, 1), x=round(o['mx'] / m, 1), y=round(o['my'] / m, 1),
                         z=round(o['mz'] / m, 1), lo=round(o['lo'], 1), hi=round(o['hi'], 1), sprung=o['sprung']))
    # NOT in the 16 Dec CAD, added here
    rows.append(dict(name='Body shell (aero shell thread) ALLOWANCE', desc='not in the CAD yet: 1 mm PETG / polycarbonate shell over deck', sub='8 Body (not in CAD)',
                     basis='ALLOWANCE (this package): stock Slash body is ~190 g', m=150.0, x=0.0, y=0.0, z=150.0, lo=100.0, hi=250.0, sprung=1))
    rows.sort(key=lambda r: (r['sub'], -r['m']))
    return rows

ROWS = merge_rows()
if __name__ == '__main__':
    M = sum(r['m'] for r in ROWS)
    for r in ROWS: print('%-26s %-50s %7.1f (%6.0f %5.0f %5.0f) %s' % (r['sub'], r['name'][:50], r['m'], r['x'], r['y'], r['z'], r['sprung']))
    print(M, sum(r['lo'] for r in ROWS), sum(r['hi'] for r in ROWS), len(ROWS))
