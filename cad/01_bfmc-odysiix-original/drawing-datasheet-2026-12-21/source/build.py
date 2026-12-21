import sys; sys.path.insert(0, '/tmp/dsrc')
import numpy as np, pickle, os, json, datetime
import rlib, trimesh
import matplotlib; matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.backends.backend_pdf import PdfPages
from matplotlib.patches import Rectangle, FancyArrowPatch
from PIL import Image

OUT = '/mnt/project-files/bfmc-car-datasheet-2026-12-21'
IMG = OUT + '/views_png'; os.makedirs(IMG, exist_ok=True)
V = np.load('/tmp/ds/V.npy').astype(np.float64); F = np.load('/tmp/ds/F.npy')
YOFF = 4.17; V[:, 1] -= YOFF          # centre line between the wheels = y 0
G = pickle.load(open('/tmp/ds/groups.pkl', 'rb'))
CAR = rlib.to_poly(V, F)
MM = 1 / 25.4
A3 = (420 * MM, 297 * MM)
TODAY = '21 Dec 2026'
DOC = 'RR27-REF-BFMC-DS-01'

# ---------------------------------------------------------------- parts list
# (id, name, group indices, notes)   qty = total members of the groups
PARTS = [
 ('P01', 'Chassis: bottom plate', [0], 'Team design "Chassis"; 2 mm plate 299.9 x 135, strap slots'),
 ('P02', 'Electronics tower ("Final Mount")', [1], 'Carries the Jetson deck above the chassis'),
 ('P03', 'sponge_holder: front bracket + body posts', [2], 'Team design "sponge_holder"; front posts = case_holder_front'),
 ('P04', 'Sponge: front nose plate', [8], 'Team design "Sponge"'),
 ('P05', 'Outboard side tray', [3], 'Right side, beside the chassis'),
 ('P06', 'Battery hold-down brace', [4], 'Over the battery, left side'),
 ('P07', 'Battery pack (block model)', [11], '133 x 40 x 17 block'),
 ('P08', 'Bent-plate shelf', [10], 'Under the Jetson deck'),
 ('P09', 'BLDC motor', [5], 'Team "BLDC motor" design'),
 ('P10', 'Steering servo', [21], 'Team "Servo Motor" design'),
 ('P11', 'servo_fixing block', [63], 'Team design "servo_fixing", 2 per servo'),
 ('P12', 'transmission: centre drive shaft', [22], 'Team design "transmission", 205 mm'),
 ('P13', 'Spur gear (centre)', [44], 'On the centre shaft, driven by the motor pinion'),
 ('P14', 'Differential ring gear', [42], 'Front and rear diff'),
 ('P15', 'Differential case', [48], 'Front and rear diff'),
 ('P16', 'Diff outdrive cup, front', [74], ''),
 ('P17', 'Diff outdrive cup, rear', [72], ''),
 ('P18', 'Drive shaft (dogbone), front', [49, 50], ''),
 ('P19', 'Drive shaft (dogbone), rear', [57], ''),
 ('P20', 'Front C-hub', [38], ''),
 ('P21', 'Front steering knuckle', [45], ''),
 ('P22', 'Rear hub carrier', [43], ''),
 ('P23', 'Lower suspension arm, front', [24, 27], 'Left + right'),
 ('P24', 'Lower suspension arm, rear', [25, 28], 'Left + right'),
 ('P25', 'Upper link (camber link), front', [66, 69], ''),
 ('P26', 'Upper link (camber link), rear', [70, 73], ''),
 ('P27', 'Steering tie rod', [58, 65], ''),
 ('P28', 'Steering bellcrank / servo saver', [81], ''),
 ('P29', 'Shock body', [46, 51, 53, 55], ''),
 ('P30', 'Shock spring', [33, 34, 35, 36], ''),
 ('P31', 'Shock shaft with rod end', [60, 61, 62, 64], ''),
 ('P32', 'Rear suspension pole connector', [32], 'Team design; rear shock tower'),
 ('P33', 'Gear cover Rear end', [23], 'Team design "Gear cover Rear end"'),
 ('P34', 'Rear bumper mount', [54], ''),
 ('P35', 'case_holder_back: rear body post', [56], 'Team design "case_holder_back_Original"'),
 ('P36', 'Servo Connector 2 (L-bracket)', [19], 'Team design "Servo Connector 2"'),
 ('P37', 'Tyre', [7, 9], '64 mm OD, 35 mm wide'),
 ('P38', 'Rim', [14, 15, 17, 18], '48 mm OD'),
 ('P39', 'Jetson Orin Nano carrier board', [6], '100 x 80 board'),
 ('P40', 'Jetson module', [31], ''),
 ('P41', 'Jetson heatsink + fan', [20], ''),
 ('P42', 'Jetson mounting frame', [13], ''),
 ('P43', 'Bosch power / interface board', [12], ''),
 ('P44', 'UPS board (PCB)', [37], ''),
 ('P45', '18650 cell', [26], 'UPS cells'),
 ('P46', 'Depth camera (Intel RealSense D435 class)', [16], '90 x 25 x 25, looks forward'),
 ('P47', 'IMU tray', [47], ''),
 ('P48', 'IMU board', [86], ''),
]
def comp_mesh(c):
    f = F[c['faces']]; vi, inv = np.unique(f, return_inverse=True)
    return V[vi], inv.reshape(-1, 3)
def part_info(p):
    cs = [c for gi in p[2] for c in G[gi]]
    c0 = cs[0]; v, f = comp_mesh(c0)
    ext = v.max(0) - v.min(0)
    cen = [(c['lo'] + c['hi']) / 2 - np.array([0, YOFF, 0]) for c in cs]
    try: vol = abs(trimesh.Trimesh(v, f, process=False).volume) / 1000
    except Exception: vol = float('nan')
    return dict(qty=len(cs), ext=ext, cen=cen, v=v, f=f, vol=vol)
INFO = {p[0]: part_info(p) for p in PARTS}

# ---------------------------------------------------------------- key numbers
wheels = [c for gi in (7, 9) for c in G[gi]]
wc = np.array([(c['lo'] + c['hi']) / 2 for c in wheels]); wc[:, 1] -= YOFF
WB = wc[wc[:, 0] > 0, 0].mean() - wc[wc[:, 0] < 0, 0].mean()
TRACK_F = np.ptp(wc[wc[:, 0] > 0, 1]); TRACK_R = np.ptp(wc[wc[:, 0] < 0, 1])
TYRE_D = np.mean([c['hi'][2] - c['lo'][2] for c in wheels]); TYRE_W = np.mean([c['hi'][1] - c['lo'][1] for c in wheels])
lo, hi = V.min(0), V.max(0)
L, W, H = hi - lo
XF = wc[wc[:, 0] > 0, 0].mean(); XR = wc[wc[:, 0] < 0, 0].mean()
# ground clearance: lowest point that is not wheel/tyre/rim/hub (outside wheel cylinders)
inwheel = np.zeros(len(V), bool)
for c in wc:
    inwheel |= (np.hypot(V[:, 0] - c[0], V[:, 2] - c[2]) < 34) & (np.abs(V[:, 1] - c[1]) < 40)
GC = V[~inwheel, 2].min()
chassis = INFO['P01']; PLATE_Z = chassis['v'][:, 2].min()
KEY = dict(L=L, W=W, H=H, WB=WB, TF=TRACK_F, TR=TRACK_R, TD=TYRE_D, TW=TYRE_W, GC=GC,
           OHF=hi[0] - XF, OHR=XR - lo[0], PLATE_Z=PLATE_Z,
           JET_Z=INFO['P39']['v'][:, 2].min(), CAM_Z=float(np.mean(INFO['P46']['cen'][0][2])),
           CAM_X=float(INFO['P46']['cen'][0][0]))
json.dump({k: round(float(v), 1) for k, v in KEY.items()}, open(OUT + '/key_dimensions.json', 'w'), indent=1)
print(KEY)

# ---------------------------------------------------------------- page helpers
def page(pdf_title, sheet, scale='NTS'):
    fig = plt.figure(figsize=A3, dpi=100)
    ax = fig.add_axes([0, 0, 1, 1]); ax.set_xlim(0, 420); ax.set_ylim(0, 297); ax.axis('off')
    ax.add_patch(Rectangle((10, 10), 400, 277, fill=False, lw=1.4))
    # title block
    x0, y0 = 250, 10
    ax.add_patch(Rectangle((x0, y0), 160, 26, fill=False, lw=1))
    for yy in (y0 + 13,): ax.plot([x0, 410], [yy, yy], 'k', lw=.6)
    ax.plot([x0 + 110, x0 + 110], [y0, y0 + 26], 'k', lw=.6)
    ax.text(x0 + 2, y0 + 21, 'AU RoboRacer  |  BFMC 2026 car (team Odysiix), as built', fontsize=7.5, weight='bold')
    ax.text(x0 + 2, y0 + 16, pdf_title, fontsize=7)
    ax.text(x0 + 2, y0 + 8, f'Doc {DOC}   Units: mm   Projection: 3rd angle', fontsize=6.3)
    ax.text(x0 + 2, y0 + 3, f'Source: team Fusion CAD "Final Assembly" (v12)   Drawn {TODAY}', fontsize=6.3)
    ax.text(x0 + 112, y0 + 18, f'Sheet {sheet}', fontsize=9, weight='bold')
    ax.text(x0 + 112, y0 + 8, f'Scale {scale}', fontsize=7)
    ax.text(x0 + 112, y0 + 3, 'Size A3', fontsize=7)
    return fig, ax

def place(fig, img, ext, rect_mm=None, origin_mm=None, scale=None, width_mm=None, box_mm=None):
    """put an image whose world extent is ext=(h0,h1,v0,v1) on the page.
    Either at true scale (origin_mm = page pos of world (h0,v0), scale = page mm per world mm)
    or fitted into box_mm=(x,y,w,h). Returns axes in world coords."""
    h0, h1, v0, v1 = ext
    if box_mm is not None:
        bx, by, bw, bh = box_mm
        s = min(bw / (h1 - h0), bh / (v1 - v0)); scale = s
        w, h = (h1 - h0) * s, (v1 - v0) * s
        origin_mm = (bx + (bw - w) / 2, by + (bh - h) / 2)
    w, h = (h1 - h0) * scale, (v1 - v0) * scale
    a = fig.add_axes([origin_mm[0] / 420, origin_mm[1] / 297, w / 420, h / 297])
    a.imshow(img, extent=ext, interpolation='lanczos'); a.set_xlim(h0, h1); a.set_ylim(v0, v1); a.axis('off')
    a.set_clip_on(False)
    return a, scale

def dim(a, p1, p2, off, text=None, horiz=True, fs=6.5, col='#b0151b'):
    """linear dimension in world coords of axes a. off = offset of the dim line (world mm)."""
    (x1, y1), (x2, y2) = p1, p2
    kw = dict(color=col, lw=.6, clip_on=False)
    if horiz:
        y = y1 + off
        a.plot([x1, x1], [y1, y + np.sign(off) * 1.5], **kw); a.plot([x2, x2], [y2, y + np.sign(off) * 1.5], **kw)
        a.annotate('', (x1, y), (x2, y), arrowprops=dict(arrowstyle='<|-|>', color=col, lw=.6, shrinkA=0, shrinkB=0, mutation_scale=6), annotation_clip=False)
        t = text or f'{abs(x2 - x1):.1f}'
        a.text((x1 + x2) / 2, y + np.sign(off) * 1.2, t, ha='center', va='bottom' if off > 0 else 'top', fontsize=fs, color=col, clip_on=False,
               bbox=dict(fc='white', ec='none', pad=.3))
    else:
        x = x1 + off
        a.plot([x1, x + np.sign(off) * 1.5], [y1, y1], **kw); a.plot([x2, x + np.sign(off) * 1.5], [y2, y2], **kw)
        a.annotate('', (x, y1), (x, y2), arrowprops=dict(arrowstyle='<|-|>', color=col, lw=.6, shrinkA=0, shrinkB=0, mutation_scale=6), annotation_clip=False)
        t = text or f'{abs(y2 - y1):.1f}'
        a.text(x + np.sign(off) * 1.2, (y1 + y2) / 2, t, ha='left' if off > 0 else 'right', va='center', rotation=90, fontsize=fs, color=col, clip_on=False,
               bbox=dict(fc='white', ec='none', pad=.3))

def cache_render(name, polys, view, **kw):
    p = f'/tmp/ds/r_{name}.npz'
    if os.path.exists(p):
        z = np.load(p, allow_pickle=True); return z['img'], tuple(z['ext'])
    img, ext, _ = rlib.render(polys, view, **kw)
    np.savez(p, img=img, ext=np.array(ext))
    Image.fromarray(img).save(f'{IMG}/{name}.png')
    return img, ext

pdf = PdfPages(OUT + '/BFMC_car_drawing_datasheet_2026-12-21.pdf')
sheet_no = [0]
def nxt(): sheet_no[0] += 1; return sheet_no[0]

# ================================================================ SHEET 1: cover
fig, ax = page('Cover, key data and contents', nxt())
img, ext = cache_render('car_iso_front', [CAR], 'iso', ppm=7, shaded=True)
place(fig, img, ext, box_mm=(14, 95, 250, 185))
img2, ext2 = cache_render('car_iso_rear', [CAR], 'iso_rear', ppm=4, shaded=True)
place(fig, img2, ext2, box_mm=(268, 175, 138, 100))
ax.text(16, 280, 'BFMC 2026 car  -  drawing datasheet', fontsize=20, weight='bold', va='top')
ax.text(16, 271, 'The team\'s previous car (Bosch Future Mobility Challenge 2026, team Odysiix), drawn from its own Fusion CAD.', fontsize=9, va='top')
rows = [('Overall length', f'{L:.1f} mm'), ('Overall width', f'{W:.1f} mm'), ('Overall height (no mast)', f'{H:.1f} mm'),
        ('Wheelbase', f'{WB:.1f} mm'), ('Track, front / rear (wheel centres)', f'{TRACK_F:.1f} / {TRACK_R:.1f} mm'),
        ('Tyre diameter x width', f'{TYRE_D:.1f} x {TYRE_W:.1f} mm'), ('Ground clearance (lowest non-wheel point)', f'{GC:.1f} mm'),
        ('Chassis plate underside above ground', f'{PLATE_Z:.1f} mm'), ('Front / rear overhang from axle', f'{KEY["OHF"]:.1f} / {KEY["OHR"]:.1f} mm'),
        ('Jetson carrier board underside', f'{KEY["JET_Z"]:.1f} mm above ground'), ('Depth camera centre', f'x {KEY["CAM_X"]:.0f}, z {KEY["CAM_Z"]:.0f} mm'),
        ('Drivetrain', '4WD, centre shaft, front + rear diff'), ('Suspension', 'Double wishbone, coil-over shocks x4'),
        ('Frame of all numbers', 'origin on ground at mid-wheelbase; +x fwd, +y left, +z up')]
y = 168
ax.text(270, y + 4, 'Key data (measured from the CAD)', fontsize=9, weight='bold')
for k, v in rows:
    ax.text(270, y - 2, k, fontsize=6.8); ax.text(406, y - 2, v, fontsize=6.8, ha='right', weight='bold'); ax.plot([270, 406], [y - 3.8, y - 3.8], color='#ccc', lw=.4); y -= 6.1
contents = ['1  Cover, key data', '2  General arrangement, 4 views, dimensioned (1:2)', '3  Iso views and exploded layout',
            '4  Sections: centre line + 3 cross sections', '5  Height stack and part call-outs', '6  Parts list (48 part types)',
            '7-18  Part sheets: 3 views + iso, overall sizes', '19  Team Fusion designs (the source files)', '20  Notes, frame, what is and is not in here']
ax.text(16, 88, 'Contents', fontsize=9, weight='bold')
for i, t in enumerate(contents): ax.text(16, 82 - i * 5.2, t, fontsize=7.2)
ax.text(130, 88, 'How to read it', fontsize=9, weight='bold')
notes = ['All sizes are read from the team\'s CAD mesh (Final+Assembly.stl, 2.4 M triangles),',
         'so they match the CAD to about 0.1 mm. Check the real car before cutting metal.',
         'Part names come from the team\'s Fusion design names where one exists; the rest',
         'are named by what the part is. The Fusion sketches themselves are not readable',
         'outside Fusion: sheet 20 explains this and gives a one-click export script.']
for i, t in enumerate(notes): ax.text(130, 82 - i * 5.2, t, fontsize=7)
fig.savefig(f'/tmp/ds/pages/s{sheet_no[0]:02d}.pdf', dpi=300); pdf.savefig(fig, dpi=300); plt.close(fig)

# ================================================================ SHEET 2: GA 1:2
fig, ax = page('General arrangement, 4 views', nxt(), '1:2')
S = 0.5
side, es = cache_render('car_side', [CAR], 'right', ppm=8, pad=2)
top, et = cache_render('car_top', [CAR], 'top_side', ppm=8, pad=2)
front, ef = cache_render('car_front', [CAR], 'front', ppm=8, pad=2)
rear, er = cache_render('car_rear', [CAR], 'rear', ppm=8, pad=2)
a_side, _ = place(fig, side, es, origin_mm=(40, 170), scale=S)
a_top, _ = place(fig, top, et, origin_mm=(40, 52), scale=S)
a_fr, _ = place(fig, front, ef, origin_mm=(258, 170), scale=S)
a_re, _ = place(fig, rear, er, origin_mm=(258, 62), scale=S)
for a, t in ((a_side, 'RIGHT SIDE VIEW  (front to the right)'), (a_top, 'TOP VIEW'), (a_fr, 'FRONT VIEW'), (a_re, 'REAR VIEW')):
    a.text(np.mean(a.get_xlim()), a.get_ylim()[1] + 4, t, ha='center', fontsize=7.5, weight='bold', clip_on=False)
# side dims
dim(a_side, (lo[0], 0), (hi[0], 0), -14, f'{L:.1f}')
dim(a_side, (XR, 0), (XF, 0), -7, f'WB {WB:.1f}')
dim(a_side, (XF, TYRE_D / 2), (hi[0], TYRE_D / 2), -0.1, f'{KEY["OHF"]:.1f}') if False else None
dim(a_side, (hi[0] + 2, 0), (hi[0] + 2, H), 10, f'{H:.1f}', horiz=False)
dim(a_side, (lo[0] - 2, 0), (lo[0] - 2, TYRE_D), -6, f'tyre {TYRE_D:.1f}', horiz=False)
dim(a_side, (lo[0] - 2, 0), (lo[0] - 2, KEY['JET_Z']), -16, f'Jetson {KEY["JET_Z"]:.1f}', horiz=False)
a_side.axhline(0, color='#555', lw=.5, ls='-.')
a_side.plot([XF, XF], [-3, H + 3], color='#1f4fa0', lw=.5, ls='-.'); a_side.plot([XR, XR], [-3, H + 3], color='#1f4fa0', lw=.5, ls='-.')
a_side.plot([0, 0], [-3, H + 3], color='#888', lw=.4, ls=':')
# top dims
dim(a_top, (lo[0], hi[1]), (hi[0], hi[1]), 0.1, None) if False else None
dim(a_top, (XR, -TRACK_R / 2), (XR, TRACK_R / 2), -0.1, None, horiz=False) if False else None
dim(a_top, (lo[0] - 2, lo[1]), (lo[0] - 2, hi[1]), -8, f'{W:.1f}', horiz=False)
dim(a_top, (XR, -TRACK_R / 2), (XR, TRACK_R / 2), 0, f'track R {TRACK_R:.1f}', horiz=False) if False else None
dim(a_top, (hi[0] + 2, -TRACK_F / 2), (hi[0] + 2, TRACK_F / 2), 8, f'track F {TRACK_F:.1f}', horiz=False)
dim(a_top, (XR, lo[1]), (XF, lo[1]), -8, f'WB {WB:.1f}')
dim(a_top, (XF, lo[1]), (hi[0], lo[1]), -8, f'{KEY["OHF"]:.1f}')
dim(a_top, (lo[0], lo[1]), (XR, lo[1]), -8, f'{KEY["OHR"]:.1f}')
a_top.axhline(0, color='#888', lw=.4, ls='-.')
# front dims (front view: screen right = -y)
fy = lambda y: -y
dim(a_fr, (fy(TRACK_F / 2), 0), (fy(-TRACK_F / 2), 0), -8, f'track {TRACK_F:.1f}')
dim(a_fr, (fy(hi[1]), 0), (fy(lo[1]), 0), -15, f'{W:.1f}')
dim(a_fr, (fy(lo[1]) + 2, 0), (fy(lo[1]) + 2, GC), 6, f'GC {GC:.1f}', horiz=False)
dim(a_fr, (fy(lo[1]) + 2, 0), (fy(lo[1]) + 2, H), 14, f'{H:.1f}', horiz=False)
a_fr.axhline(0, color='#555', lw=.5, ls='-.')
dim(a_re, (-TRACK_R / 2, 0), (TRACK_R / 2, 0), -8, f'track {TRACK_R:.1f}')
dim(a_re, (lo[1], 0), (lo[1], TYRE_D / 2), -6, f'axle {TYRE_D/2:.1f}', horiz=False)
a_re.axhline(0, color='#555', lw=.5, ls='-.')
ax.text(16, 20, 'Blue chain lines = axle centres. Grey chain line = ground. Dimensions in red, mm.\n'
        'True scale 1:2 when this sheet is printed on A3 at 100 %.', fontsize=6.8)
fig.savefig(f'/tmp/ds/pages/s{sheet_no[0]:02d}.pdf', dpi=300); pdf.savefig(fig, dpi=300); plt.close(fig)

# ================================================================ SHEET 3: iso + exploded
fig, ax = page('Iso views and exploded layout', nxt())
place(fig, img, ext, box_mm=(14, 150, 195, 132))
place(fig, img2, ext2, box_mm=(212, 150, 195, 132))
# exploded: lift groups by layer
layers = [('Chassis and running gear', lambda c: c[2] < 60, 0, (0.78, 0.80, 0.84)),
          ('Mid deck: power board, IMU, camera', lambda c: 60 <= c[2] < 105, 45, (0.95, 0.75, 0.45)),
          ('Top deck: Jetson, UPS', lambda c: c[2] >= 105, 90, (0.55, 0.75, 0.55))]
import pickle as _pk
comps = _pk.load(open('/tmp/ds/comps.pkl', 'rb'))
polys = []; cols = []
for name, sel, dz, col in layers:
    fs = [c['faces'] for c in comps if sel((c['lo'] + c['hi']) / 2) and (c['hi'] - c['lo']).max() > 0]
    if not fs: continue
    fi = np.concatenate(fs); f = F[fi]; vi, inv = np.unique(f, return_inverse=True)
    vv = V[vi].copy(); vv[:, 2] += dz
    polys.append(rlib.to_poly(vv, inv.reshape(-1, 3))); cols.append(col)
eimg, eext = cache_render('car_exploded', polys, 'iso', ppm=5, shaded=True, colors=cols)
place(fig, eimg, eext, box_mm=(14, 40, 230, 108))
ax.text(250, 140, 'Exploded by height (layers lifted 45 mm each)', fontsize=9, weight='bold')
for i, (name, _, dz, col) in enumerate(layers):
    ax.add_patch(Rectangle((250, 128 - i * 9), 6, 5, color=col)); ax.text(259, 129.5 - i * 9, f'{name}  (z bands: {["< 60", "60-105", "> 105"][i]} mm)', fontsize=7.5)
fig.savefig(f'/tmp/ds/pages/s{sheet_no[0]:02d}.pdf', dpi=300); pdf.savefig(fig, dpi=300); plt.close(fig)

# ================================================================ SHEET 4: sections
fig, ax = page('Sections: centre line and 3 cross sections', nxt(), '1:2 (A-A), 1:1.5 (B-D)')
tm = trimesh.Trimesh(V, F, process=False)
import ezdxf
doc = ezdxf.new('R2010'); msp = doc.modelspace()
def section(origin, normal, name, axes_fn, box, scale=None, origin_mm=None, dxf_off=(0, 0)):
    segs = trimesh.intersections.mesh_plane(tm, normal, origin)
    s2 = axes_fn(segs.reshape(-1, 3)).reshape(-1, 2, 2)
    a = fig.add_axes([box[0] / 420, box[1] / 297, box[2] / 420, box[3] / 297])
    from matplotlib.collections import LineCollection
    a.add_collection(LineCollection(s2, colors='k', linewidths=.35))
    a.set_aspect('equal'); a.axis('off')
    mn = s2.reshape(-1, 2).min(0); mx = s2.reshape(-1, 2).max(0)
    a.set_xlim(mn[0] - 5, mx[0] + 5); a.set_ylim(min(mn[1], 0) - 8, mx[1] + 16)
    a.axhline(0, color='#555', lw=.5, ls='-.')
    a.text((mn[0] + mx[0]) / 2, mx[1] + 9, name, ha='center', fontsize=7.5, weight='bold')
    for s in s2: msp.add_line((s[0][0] + dxf_off[0], s[0][1] + dxf_off[1]), (s[1][0] + dxf_off[0], s[1][1] + dxf_off[1]), dxfattribs={'layer': name.split()[0] + name.split()[1] if len(name.split()) > 1 else name})
    msp.add_text(name, dxfattribs={'height': 5}).set_placement((mn[0] + dxf_off[0], mx[1] + 8 + dxf_off[1]))
    return a
sx = lambda p: p[:, [0, 2]]          # side: x right, z up
cy = lambda p: np.c_[p[:, 1], p[:, 2]]  # looking at the front of the car: car left on the right
section([0, 0, 0], [0, 1, 0], 'SECTION A-A  centre line y = 0', sx, (20, 160, 380, 115))
section([XF, 0, 0], [1, 0, 0], f'SECTION B-B  front axle x = {XF:.1f}', cy, (20, 45, 125, 105), dxf_off=(0, -250))
section([0, 0, 0], [1, 0, 0], 'SECTION C-C  mid wheelbase x = 0', cy, (140, 45, 125, 105), dxf_off=(250, -250))
section([XR, 0, 0], [1, 0, 0], f'SECTION D-D  rear axle x = {XR:.1f}', cy, (262, 45, 125, 105), dxf_off=(500, -250))
doc.saveas(OUT + '/BFMC_car_sections_A-D.dxf')
ax.text(16, 20, 'Cut lines straight from the CAD mesh (no hidden detail). Ground = chain line. B-D are seen from the front (car left on the right).\n'
        'The same section outlines are in BFMC_car_sections_A-D.dxf at 1:1 (mm) for CAD or laser work.', fontsize=6.8)
fig.savefig(f'/tmp/ds/pages/s{sheet_no[0]:02d}.pdf', dpi=300); pdf.savefig(fig, dpi=300); plt.close(fig)

# ================================================================ SHEET 5: callouts
fig, ax = page('Height stack and part call-outs', nxt(), '1:2')
a_s, _ = place(fig, side, es, origin_mm=(40, 160), scale=0.5)
a_t, _ = place(fig, top, et, origin_mm=(40, 45), scale=0.5)
call = ['P01', 'P02', 'P03', 'P04', 'P05', 'P06', 'P07', 'P09', 'P10', 'P12', 'P29', 'P32', 'P33', 'P34', 'P37', 'P39', 'P41', 'P43', 'P44', 'P46', 'P47', 'P23', 'P24']
import itertools
for a, (hx, vx), sgn in ((a_s, (0, 2), 1), (a_t, (0, 1), 1)):
    xl, yl = a.get_xlim(), a.get_ylim()
    cs = sorted(call, key=lambda q: INFO[q]['cen'][0][hx])
    ups = [q for q in cs if INFO[q]['cen'][0][vx] >= np.mean(yl)]; dns = [q for q in cs if q not in ups]
    slots = {}
    for grp, yy in ((ups, yl[1] + 9), (dns, yl[0] - 9)):
        for j, q in enumerate(grp): slots[q] = (xl[0] + (j + 0.5) * (xl[1] - xl[0]) / max(len(grp), 1), yy)
    for k, pid in enumerate(call):
        c = INFO[pid]['cen'][0]; px, py = c[hx], c[vx]
        bx, by = slots[pid]
        a.plot([px, bx], [py, by], color='#1f4fa0', lw=.35, clip_on=False)
        a.plot(px, py, 'o', ms=1.6, color='#1f4fa0', clip_on=False)
        a.text(bx, by, pid[1:], ha='center', va='center', fontsize=5.5, color='#1f4fa0', clip_on=False,
               bbox=dict(boxstyle='circle,pad=0.25', fc='white', ec='#1f4fa0', lw=.5))
# height stack table
zs = [('Ground', 0), ('Chassis plate underside', PLATE_Z), ('Axle centre', TYRE_D / 2), ('Tyre top', TYRE_D),
      ('Bosch power board underside', INFO['P43']['v'][:, 2].min()), ('UPS board', INFO['P44']['v'][:, 2].min()),
      ('Jetson board underside', KEY['JET_Z']), ('Depth camera centre', KEY['CAM_Z']), ('Top of car (no mast)', H)]
ax.text(262, 150, 'Height stack (z above ground, mm)', fontsize=9, weight='bold')
for i, (k, z) in enumerate(zs):
    ax.text(262, 142 - i * 6, k, fontsize=7.2); ax.text(400, 142 - i * 6, f'{z:.1f}', fontsize=7.2, ha='right', weight='bold')
    ax.plot([262, 400], [140.5 - i * 6, 140.5 - i * 6], color='#ddd', lw=.4)
ax.text(16, 20, 'Balloon numbers = part numbers on sheet 6 (P01, P02 ...). Each balloon points at the part centre.', fontsize=6.8)
fig.savefig(f'/tmp/ds/pages/s{sheet_no[0]:02d}.pdf', dpi=300); pdf.savefig(fig, dpi=300); plt.close(fig)

# ================================================================ SHEET 6: parts list
fig, ax = page('Parts list', nxt())
hdr = ['Part', 'Name', 'Qty', 'Size L x W x H (mm)', 'Volume cm3', 'Centre x, y, z (first)', 'Sheet', 'Notes']
xs = [16, 30, 112, 122, 162, 182, 226, 238]
y = 278
for x, h in zip(xs, hdr): ax.text(x, y, h, fontsize=6.8, weight='bold')
ax.plot([14, 406], [y - 1.5, y - 1.5], 'k', lw=.6)
PER = 4; first_part_sheet = sheet_no[0] + 1
for i, p in enumerate(PARTS):
    I = INFO[p[0]]; y = 272 - i * 4.85
    e = I['ext']; c = I['cen'][0]
    vals = [p[0], p[1], str(I['qty']), f'{e[0]:.1f} x {e[1]:.1f} x {e[2]:.1f}', f'{I["vol"]:.1f}', f'{c[0]:.0f}, {c[1]:.0f}, {c[2]:.0f}',
            str(first_part_sheet + i // PER), p[3][:62]]
    for x, v in zip(xs, vals): ax.text(x, y, v, fontsize=5.9)
    if i % 2 == 0: ax.add_patch(Rectangle((14, y - 1.4), 392, 4.85, color='#f1f3f6', zorder=-1))
ax.text(16, 33, 'Size = bounding box of one piece in the car frame.\nVolume = solid volume from the mesh (mass = volume x density, e.g. PLA 1.24, Al 2.70 g/cm3).\n'
        'Fasteners, pins, clips, connectors and pin headers are in the CAD but left out of this list.', fontsize=6.5, va='top')
fig.savefig(f'/tmp/ds/pages/s{sheet_no[0]:02d}.pdf', dpi=300); pdf.savefig(fig, dpi=300); plt.close(fig)

# ================================================================ PART SHEETS
VIEWSET = [('right', 'Side (from right)', 0, 2), ('front', 'Front', 1, 2), ('top_side', 'Top', 0, 1)]
def part_cell(fig, ax, pid, name, x0, y0, w, h):
    I = INFO[pid]; poly = rlib.to_poly(I['v'], I['f'])
    ax.add_patch(Rectangle((x0, y0), w, h, fill=False, lw=.6, ec='#888'))
    ax.text(x0 + 2, y0 + h - 5, f'{pid}  {name}', fontsize=8.5, weight='bold')
    e = I['ext']
    ax.text(x0 + 2, y0 + h - 10, f'Qty {I["qty"]}   |   overall {e[0]:.1f} x {e[1]:.1f} x {e[2]:.1f} mm (x y z)   |   volume {I["vol"]:.1f} cm3', fontsize=6.4)
    ext_max = max(e); ppm = min(14, 900 / ext_max)
    # 2x2 grid: side | front ; top | iso
    gw, gh = (w - 8) / 2, (h - 16) / 2
    cells = [(x0 + 4, y0 + 2 + gh), (x0 + 4 + gw, y0 + 2 + gh), (x0 + 4, y0 + 2), (x0 + 4 + gw, y0 + 2)]
    # common scale for the 3 orthographic views
    exts = []; imgs = []
    for vw, lab, hi_, vi_ in VIEWSET:
        im, ex, _ = rlib.render([poly], vw, ppm=ppm, pad=max(1.5, ext_max * .03), edge_w=1.0)
        imgs.append(im); exts.append(ex)
    sc = min(min((gw - 14) / (ex[1] - ex[0]), (gh - 14) / (ex[3] - ex[2])) for ex in exts)
    for (vw, lab, hx, vx), im, ex, (cx, cy) in zip(VIEWSET, imgs, exts, cells):
        ww, hh = (ex[1] - ex[0]) * sc, (ex[3] - ex[2]) * sc
        a, _ = place(fig, im, ex, origin_mm=(cx + (gw - ww) / 2 + 3, cy + (gh - hh) / 2 + 2), scale=sc)
        a.text(np.mean(ex[:2]), ex[3] + 1.5 / sc * 1.0, lab, ha='center', fontsize=5.8, color='#333', clip_on=False)
        pad = 1.5 / sc
        h0, h1 = ex[0] + max(1.5, ext_max * .03), ex[1] - max(1.5, ext_max * .03)
        v0, v1 = ex[2] + max(1.5, ext_max * .03), ex[3] - max(1.5, ext_max * .03)
        dim(a, (h0, v0), (h1, v0), -3.2 / sc, f'{h1 - h0:.1f}', fs=5.5)
        dim(a, (h0, v0), (h0, v1), -3.2 / sc, f'{v1 - v0:.1f}', horiz=False, fs=5.5)
    im, ex, _ = rlib.render([poly], 'iso', ppm=ppm, shaded=True, pad=ext_max * .04, edge_w=.8)
    place(fig, im, ex, box_mm=(cells[3][0] + 2, cells[3][1] + 2, gw - 4, gh - 4))
    Image.fromarray(im).save(f'{IMG}/{pid}_iso.png')

for k in range(0, len(PARTS), PER):
    chunk = PARTS[k:k + PER]
    fig, ax = page(f'Part sheets {chunk[0][0]} to {chunk[-1][0]}', nxt())
    pos = [(14, 150, 196, 133), (212, 150, 196, 133), (14, 40, 196, 108), (212, 40, 196, 108)]
    for p, (x0, y0, w, h) in zip(chunk, pos):
        part_cell(fig, ax, p[0], p[1], x0, y0, w, h)
    print('sheet', sheet_no[0], flush=True)
    fig.savefig(f'/tmp/ds/pages/s{sheet_no[0]:02d}.pdf', dpi=300); pdf.savefig(fig, dpi=300); plt.close(fig)

# ================================================================ Fusion designs sheet
fig, ax = page('Team Fusion designs (source of everything here)', nxt())
dd = json.load(open('/tmp/f3z/DesignDescription.json'))
objs = sorted([o for g in dd['designDescription']['designGraphs'] for o in g['designObjects']], key=lambda o: o['friendlyName'].lower())
ax.text(16, 280, 'The 18 designs inside "Final Assembly Chassis and Suspension.f3z" (Fusion archive from the team)', fontsize=9.5, weight='bold', va='top')
for i, o in enumerate(objs):
    col, row = i % 6, i // 6
    x0, y0 = 16 + col * 66, 205 - row * 62
    tp = f'/tmp/f3zx/{o["friendlyName"]}/Previews/small.png'
    ax.add_patch(Rectangle((x0, y0 - 8), 62, 64, fill=False, ec='#bbb', lw=.5))
    if os.path.exists(tp) and os.path.getsize(tp) > 0:
        try:
            ti = np.asarray(Image.open(tp).convert('RGB'))
            a = fig.add_axes([(x0 + 4) / 420, (y0 - 2) / 297, 54 / 420, 54 / 297]); a.imshow(ti); a.axis('off')
        except Exception: ax.text(x0 + 31, y0 + 25, '(no preview)', ha='center', fontsize=6)
    else: ax.text(x0 + 31, y0 + 25, '(no preview in file)', ha='center', fontsize=6)
    ax.text(x0 + 2, y0 - 4, f'{o["friendlyName"][:34]}', fontsize=5.9, weight='bold')
    ax.text(x0 + 2, y0 - 7, f'v{o["version"]}  created {o["createdAt"][:10]}', fontsize=5.2, color='#444')
fig.savefig(f'/tmp/ds/pages/s{sheet_no[0]:02d}.pdf', dpi=300); pdf.savefig(fig, dpi=300); plt.close(fig)

# ================================================================ notes sheet
fig, ax = page('Notes: frame, sources, sketches', nxt())
txt = f"""WHAT THIS IS
A drawing datasheet of the team's previous car, the BFMC 2026 car by team Odysiix. Every view, section and size is generated from the team's own
CAD (Final+Assembly.stl exported from the Fusion "Final Assembly", 2,385,048 triangles). Nothing is estimated from photos.

FRAME USED FOR EVERY NUMBER
Origin on the ground, half way between the axles, on the car centre line. +x forward, +y left, +z up, mm.
Front axle x = {XF:+.1f}, rear axle x = {XR:+.1f}. Same frame as the RR27-TB test-bed mount kit (19 Dec 2026), so numbers carry across.
Note: in the raw Fusion file the car points along Fusion +X with Fusion Y up (an older project note said -X; the wheel, bumper and camera
positions show +X is the front).

ABOUT "ALL THE SKETCHES"
The original 2D sketches (with their dimensions d100, d101 ...) live inside the Fusion design history. The archive stores them in Autodesk's
own binary format, which only Fusion can open; the files list the parameter names (for example the Chassis design has sketch dimensions
d100 to d131) but not readable values. Fusion is not installed on the laptop that was linked today, so the sketches could not be pulled.
To get them, open "Final Assembly" in Fusion and run fusion_sketch_export/export_all_sketches.py (Utilities > Scripts and Add-Ins).
It writes every sketch of every part as a DXF plus a CSV of every sketch dimension and parameter to Downloads\\BFMC_sketches_<date>.
Send that folder back and it can be added to this datasheet as sketch sheets.

WHAT IS IN THE PACKAGE
- BFMC_car_drawing_datasheet_2026-12-21.pdf   this document (A3)
- BFMC_car_sections_A-D.dxf                    the 4 section outlines, 1:1 mm, vector
- views_png/                                   every view at high resolution (car views 8 px/mm, part iso views)
- parts_list.csv, key_dimensions.json          the tables as data
- fusion_sketch_export/export_all_sketches.py  the sketch export script
- source/                                      the scripts that made all of this

LIMITS
- Fasteners, clips, pin headers and connectors are in the drawings but not in the parts list.
- Mirrored left/right parts are counted together; their sheet shows one of them.
- Electronics (Jetson, boards, camera, servo, motor) are the vendor models the team placed, drawn for space only.
- No mast, body shell or cables are in the CAD, so none are drawn.
"""
ax.text(16, 280, txt, fontsize=7.2, va='top', family='DejaVu Sans', linespacing=1.45)
fig.savefig(f'/tmp/ds/pages/s{sheet_no[0]:02d}.pdf', dpi=300); pdf.savefig(fig, dpi=300); plt.close(fig)
d = pdf.infodict(); d['Title'] = 'BFMC 2026 car drawing datasheet'; d['Author'] = 'AU RoboRacer'
pdf.close()

import csv
with open(OUT + '/parts_list.csv', 'w', newline='') as f:
    w = csv.writer(f); w.writerow(['part', 'name', 'qty', 'size_x', 'size_y', 'size_z', 'volume_cm3', 'centre_x', 'centre_y', 'centre_z', 'notes'])
    for p in PARTS:
        I = INFO[p[0]]; e = I['ext']; c = I['cen'][0]
        w.writerow([p[0], p[1], I['qty'], *[round(float(x), 1) for x in e], round(I['vol'], 2), *[round(float(x), 1) for x in c], p[3]])
print('pages', sheet_no[0])
