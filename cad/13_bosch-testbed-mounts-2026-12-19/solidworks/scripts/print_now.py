"""SolidWorks STLs (SolidWorks axes) -> print files: car axes, turned for printing, centred, sitting on z=0.  python print_now.py REPO_CAD13_DIR"""
import sys, os, json, glob, math, struct, numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from stlio import load, comps, vol
C = sys.argv[1]; H = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'); O = H + '/PRINT_NOW'; os.makedirs(O, exist_ok=True)
EXTRA = [{'id': 'RR27-TB-15', 'print_file': 'RR27-TB-15_URM37-holder_PETG_x1.stl'}, {'id': 'RR27-TB-16', 'print_file': 'RR27-TB-16_UPS-frame_PETG_x1.stl'}, {'id': 'RR27-TB-17', 'print_file': 'RR27-TB-17_Jetson-frame-above-the-UPS_PETG_x1.stl'}]   # 20 Dec, not in the cloud kit
ROT = {'17': ('x', 180), '01': ('x', 180), '08': ('x', 180), 'J1': ('x', 180), '09': ('x', 90), '12': ('y', -90), '14': ('y', -90)}
def turn(t, ax, d):
    c, s = math.cos(math.radians(d)), math.sin(math.radians(d)); return t @ np.array([[1, 0, 0], [0, c, -s], [0, s, c]] if ax == 'x' else [[c, 0, s], [0, 1, 0], [-s, 0, c]]).T
def over(t):  # area of steep downward faces above the bed, as a support indicator
    n = np.cross(t[:, 1]-t[:, 0], t[:, 2]-t[:, 0]); a = np.linalg.norm(n, axis=1); k = a > 1e-12; return (a[k]/2)[((n[k, 2]/a[k]) < -.75)&(t[k][:, :, 2].min(1) > .3)].sum()
miss = 0
for m in json.load(open(C + '/parts.json'))['meta'] + EXTRA:
    if not m['print_file']: continue
    pid = m['id']; f = glob.glob(H + f'/reference/stl_sw/{pid}_*.stl') + glob.glob(H + f'/reference/stl_sw/{pid}.stl')
    if not f: print('MISSING', pid); miss += 1; continue
    t = load(f[0])[:, :, [2, 0, 1]].astype(float); key = pid[8:].split('-')[0]
    if key in ROT: t = turn(t, *ROT[key])
    q = t.reshape(-1, 3); lo, hi = q.min(0), q.max(0); t -= [(lo[0]+hi[0])/2, (lo[1]+hi[1])/2, lo[2]]
    n = np.cross(t[:, 1]-t[:, 0], t[:, 2]-t[:, 0]); n /= np.maximum(np.linalg.norm(n, axis=1), 1e-12)[:, None]
    r = np.zeros(len(t), [('n', '<f4', 3), ('v', '<f4', (3, 3)), ('a', '<u2')]); r['n'] = n; r['v'] = t
    open(O + '/' + m['print_file'], 'wb').write(pid.encode().ljust(80)+struct.pack('<I', len(t))+r.tobytes())
    if m in EXTRA: d = hi-lo; print(f"{pid:14s} bed {d[0]:6.1f} x {d[1]:6.1f} x {d[2]:6.1f}  new  shells {comps(t)[0]}  steep down faces {over(t):6.0f} mm2"); continue
    old = load(glob.glob(C + '/PRINT_NOW*/' + m['print_file'])[0]).astype(float); d = hi-lo; od = np.ptp(old.reshape(-1, 3), axis=0)
    print(f"{pid:14s} bed {d[0]:6.1f} x {d[1]:6.1f} x {d[2]:6.1f}  (cloud {od[0]:.1f} x {od[1]:.1f} x {od[2]:.1f})  shells {comps(t)[0]} (cloud {comps(old)[0]})  steep down faces {over(t):6.0f} mm2 (cloud {over(old):.0f})", '' if np.abs(d-od).max() < .5 else ' <-- size')
print('missing', miss)
