"""Dimensioned drawing PDF for the IMU base (A4 landscape): p1 parts + dims, p2 stack + assembly, p3 1:1 template."""
import sys, os, math, importlib.util, matplotlib; matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.backends.backend_pdf import PdfPages
from matplotlib.patches import Polygon, Circle, Rectangle
OUT = sys.argv[1]
spec = importlib.util.spec_from_file_location('ib', os.path.join(os.path.dirname(__file__), 'imu_base.py'))
sys.argv = [sys.argv[0], os.path.join(OUT, '_tmp')]; ib = importlib.util.module_from_spec(spec); spec.loader.exec_module(ib)
P = {p['id']: p for p in ib.parts}
A4 = (11.69, 8.27)

def draw_part(ax, p, dx=0, dy=0, lw=0.9):
    for e in p['cut']:
        if e[0] == 'poly': ax.add_patch(Polygon([(x+dx, y+dy) for x, y in e[1]], closed=True, fill=False, ec='#c00', lw=lw))
        elif e[0] == 'circle': ax.add_patch(Circle((e[1]+dx, e[2]+dy), e[3]/2, fill=False, ec='#c00', lw=lw))
    for e in p['eng']:
        if e[0] == 'poly': ax.add_patch(Polygon([(x+dx, y+dy) for x, y in e[1]], closed=True, fill=False, ec='#15c', lw=0.4))
        elif e[0] == 'line': ax.plot([e[1][0]+dx, e[2][0]+dx], [e[1][1]+dy, e[2][1]+dy], color='#15c', lw=0.4, ls='--')

def dim(ax, x0, y0, x1, y1, txt, off=0, horiz=True, fs=6.5):
    if horiz:
        y = y0 + off
        ax.annotate('', (x0, y), (x1, y), arrowprops=dict(arrowstyle='<->', lw=0.5, shrinkA=0, shrinkB=0))
        ax.plot([x0, x0], [y0, y], lw=0.3, color='k'); ax.plot([x1, x1], [y1, y], lw=0.3, color='k')
        ax.text((x0+x1)/2, y+0.6, txt, ha='center', va='bottom', fontsize=fs)
    else:
        x = x0 + off
        ax.annotate('', (x, y0), (x, y1), arrowprops=dict(arrowstyle='<->', lw=0.5, shrinkA=0, shrinkB=0))
        ax.plot([x0, x], [y0, y0], lw=0.3, color='k'); ax.plot([x1, x], [y1, y1], lw=0.3, color='k')
        ax.text(x-0.6, (y0+y1)/2, txt, ha='right', va='center', fontsize=fs, rotation=90)

def holes_table(p):
    rows = []
    for e in p['cut']:
        if e[0] == 'circle': rows.append('Ø%.1f at X %+.2f  Y %+.2f' % (e[3], e[1], e[2]))
    return rows

with PdfPages(os.path.join(OUT, 'RR27_IMU_base_drawing.pdf')) as pdf:
    # ---------- page 1: the four plates ----------
    fig = plt.figure(figsize=A4)
    fig.text(0.03, 0.95, 'RR27 IMU base: laser-cut acrylic, 4 plates of 3 mm  (17 Dec 2026)', fontsize=14, weight='bold')
    fig.text(0.03, 0.915, 'All sizes in mm. Origin (0,0) = centre of the bracket\'s 4-hole pattern. +Y = along the bracket towards its top holes. Red = CUT, blue = ENGRAVE. '
             'Holes are drawn at finished size (no kerf offset).', fontsize=8)
    for i, pid in enumerate(['P1', 'P2a', 'P2b', 'P3']):
        ax = fig.add_axes([0.03 + i*0.243, 0.30, 0.225, 0.58]); p = P[pid]
        draw_part(ax, p); ax.set_xlim(-26, 22); ax.set_ylim(-33, 35); ax.set_aspect('equal'); ax.axis('off')
        ax.set_title('%s  %s  x%d' % (pid, p['name'], p['qty']), fontsize=9, weight='bold')
        ax.plot([-1.5, 1.5], [0, 0], 'k', lw=0.3); ax.plot([0, 0], [-1.5, 1.5], 'k', lw=0.3)
        dim(ax, -ib.OW/2, ib.OL/2, ib.OW/2, ib.OL/2, '%.0f' % ib.OW, off=3)
        dim(ax, -ib.OW/2, -ib.OL/2, -ib.OW/2, ib.OL/2, '%.0f' % ib.OL, off=-3, horiz=False)
        if pid == 'P1':
            (tl, tr, bl, br) = ib.BR_HOLES
            dim(ax, tl[0], tl[1], tr[0], tr[1], '%.1f' % (tr[0]-tl[0]), off=6.5)
            dim(ax, bl[0], bl[1], br[0], br[1], '%.1f' % (br[0]-bl[0]), off=-6.5)
            dim(ax, br[0], br[1], tr[0], tr[1], '%.1f' % (tr[1]-br[1]), off=ib.OW/2-br[0]+2.5, horiz=False)
            ax.text(0, -31, 'dashed = bracket edges (19 wide)\nbracket holes VERIFY', ha='center', fontsize=6.5, color='#15c')
        if pid == 'P2a':
            dim(ax, -ib.WIN_X, -ib.WIN_Y, ib.WIN_X, -ib.WIN_Y, '%.1f' % (2*ib.WIN_X), off=4)
            dim(ax, ib.WIN_X, -ib.WIN_Y, ib.WIN_X, ib.WIN_Y, '%.1f' % (2*ib.WIN_Y), off=4.5, horiz=False)
            ax.text(0, -31, 'hex pockets 5.7 across flats\n(captive M3 nuts)', ha='center', fontsize=6.5)
        if pid == 'P2b':
            dim(ax, ib.DS[2][0], ib.DS[2][1], ib.DS[3][0], ib.DS[3][1], '%.0f' % (ib.DS[3][0]-ib.DS[2][0]), off=3)
            dim(ax, ib.DS[1][0], ib.DS[1][1], ib.DS[3][0], ib.DS[3][1], '%.0f' % (ib.DS[3][1]-ib.DS[1][1]), off=ib.OW/2-ib.DS[1][0]+2, horiz=False)
            ax.text(0, -31, 'window R3 corners', ha='center', fontsize=6.5)
        if pid == 'P3':
            dim(ax, -ib.IMU_HX, ib.IMU_HY, ib.IMU_HX, ib.IMU_HY, '%.2f' % (2*ib.IMU_HX), off=2.8)
            dim(ax, ib.IMU_HX, -ib.IMU_HY, ib.IMU_HX, ib.IMU_HY, '%.2f' % (2*ib.IMU_HY), off=ib.OW/2-ib.IMU_HX+2, horiz=False)
            ax.text(0, -31, 'IMU holes Ø2.7 (M2.5)\ndeck holes: 2 snug Ø3.1 (locate), 2 Ø3.4', ha='center', fontsize=6.5)
    # hole tables
    y = 0.255
    fig.text(0.03, y, 'Hole coordinates (centre X, Y from the origin):', fontsize=8.5, weight='bold')
    for i, pid in enumerate(['P1', 'P2b', 'P3', 'C1']):
        rows = holes_table(P[pid])
        fig.text(0.03 + i*0.243, y - 0.025, pid + ('  (TEST COUPON, 25 x 32)' if pid == 'C1' else ''), fontsize=7.5, weight='bold')
        for k, r in enumerate(rows): fig.text(0.03 + i*0.243, y - 0.045 - k*0.018, r, fontsize=6.8, family='monospace')
    fig.text(0.03, 0.03, 'P2a hex pockets: same centres as the P2b Ø3.4 holes, flats parallel to X.   Outline of every plate: %.0f x %.0f, corner R%.0f.   Material: cast acrylic 3 mm (all plates one sheet; total cut area 195 x 63).'
             % (ib.OW, ib.OL, ib.OR), fontsize=7.5)
    pdf.savefig(fig); plt.close(fig)

    # ---------- page 2: stack section + assembly ----------
    fig = plt.figure(figsize=A4)
    fig.text(0.03, 0.95, 'How it goes together (section through the bracket screws)', fontsize=14, weight='bold')
    ax = fig.add_axes([0.03, 0.42, 0.50, 0.48]); ax.set_aspect('equal'); ax.axis('off')
    T = ib.T; xl = ib.OL/2
    def band(z, h, x0, x1, fc, ec='k', lab=None, lx=None):
        ax.add_patch(Rectangle((x0, z), x1-x0, h, fc=fc, ec=ec, lw=0.6))
        if lab: ax.text(lx if lx is not None else x1+1.5, z+h/2, lab, va='center', fontsize=7)
    band(-2, 2, -24, 18, '#4c6b5c', lab='car bracket 2 mm (aluminium)', lx=30)
    band(0, T, -xl, xl, '#cfe6f5', lab='P1 base', lx=30)
    for z, lab in [(T, 'P2a nut frame'), (2*T, 'P2b frame')]:
        band(z, T, -xl, -ib.WIN_Y, '#cfe6f5'); band(z, T, ib.WIN_Y, xl, '#cfe6f5'); ax.text(30, z+T/2, lab, va='center', fontsize=7)
    band(3*T, T, -xl, xl, '#cfe6f5', lab='P3 IMU deck (removable)', lx=30)
    band(4*T, 1.6, -ib.IMU_L/2, ib.IMU_L/2, '#2a3f9a', lab='IMU board (BNO085)', lx=30)
    for y in (-11.5, 11.5):   # bracket screws (section along Y, so the hole rows show)
        ax.add_patch(Rectangle((y-1.5, -7), 3, 10, fc='#999', ec='k', lw=0.4)); ax.add_patch(Rectangle((y-2.85, T), 5.7, 1.65, fc='#999', ec='k', lw=0.4))
        ax.add_patch(Rectangle((y-2.75, -6.0), 5.5, 4.0, fc='#bbb', ec='k', lw=0.4))
    for y in (-20.5, 20.5):
        ax.add_patch(Rectangle((y-1.5, 2), 3, 10, fc='#555', ec='k', lw=0.4)); ax.add_patch(Rectangle((y-2.75, 12), 5.5, 3, fc='#555', ec='k', lw=0.4))
        ax.add_patch(Rectangle((y-2.85, 3), 5.7, 2.4, fc='#888', ec='k', lw=0.4))
    for y in (-ib.IMU_HY, ib.IMU_HY):
        ax.add_patch(Rectangle((y-1.25, 13.6-6), 2.5, 6, fc='#aaa', ec='k', lw=0.4)); ax.add_patch(Rectangle((y-2.2, 13.6), 4.4, 1.4, fc='#aaa', ec='k', lw=0.4))
        ax.add_patch(Rectangle((y-2.5, 7), 5.0, 2.0, fc='#ccc', ec='k', lw=0.4))
    ax.set_xlim(-30, 62); ax.set_ylim(-9, 19)
    ax.text(-28, 17.5, 'Total height above the bracket: 12 mm acrylic + 1.6 mm board', fontsize=7.5)
    ax.text(-11.5, -8.6, 'M3x10 button + nylock\n(bracket screws)', ha='center', va='top', fontsize=6.5)
    ax.text(20.5, -2.5, 'M3x10 SHCS into\ncaptive nut (deck)', ha='left', va='top', fontsize=6.5)
    img = plt.imread(os.path.join(OUT, 'RR27_IMU_base_3D_preview.png'))
    ax2 = fig.add_axes([0.52, 0.40, 0.47, 0.52]); ax2.imshow(img); ax2.axis('off')
    steps = [
        'ASSEMBLY',
        '1. Cut the TEST COUPON first (1 min). Put it on the bracket: all 4 M3 screws must drop in straight. If not, measure the bracket (list below) and re-cut.',
        '2. Glue P1 + P2a + P2b with acrylic solvent cement (water-thin, applied along the joint). Before P2b goes on, press 4 M3 nuts into the hex pockets of P2a. Align by the outline.',
        '   Clamp flat on glass/ a flat table for 1 h. This makes one rigid 9 mm block with 4 captive nuts.',
        '3. Bolt the block to the bracket: 4x M3x10 button head from the top (through the window) + 4x M3 nylock under the bracket. If the bracket holes are tapped, use M3x6 and no nut.',
        '4. IMU on the deck on the bench: 4x M2.5x6 from the top + 4x M2.5 nuts under the deck. Board flat on the acrylic (no foam, no standoffs = rigid). Arrow = IMU +X.',
        '5. Deck on the block: 4x M3x10 SHCS into the captive nuts. The two Ø3.1 holes locate the deck, so it goes back in the same place every time.',
        '6. Check level: phone spirit-level app or a bubble level on the deck; if it is off, the bracket is off: shim under P1 with a washer, never between the IMU and the deck.',
        'Do not use threadlocker on screws touching acrylic (it cracks acrylic). Nylock nuts only. Tighten gently (~0.4 N.m): acrylic cracks if over-tightened.',
        '',
        'HARDWARE: 4x M3x10 button head (ISO 7380) + 4x M3 nylock  |  4x M3x10 SHCS + 4x M3 hex nut  |  4x M2.5x6 + 4x M2.5 nut  |  acrylic solvent cement',
        '',
        'VERIFY BEFORE CUTTING THE REAL PLATES (measured from your photos with the steel rule, so about ±0.5 mm):',
        '   bracket width 19.0 | top holes 13.0 apart, bottom holes 14.6 apart, rows 23.0 apart | top-right hole 3.6 from the edge, bottom-right 1.6 | top holes look ~4.3, bottom ~3.3.',
        '   IMU board = Adafruit 4754 (25.4 x 22.9, holes 20.32 x 17.78). A different BNO085 board needs new P3 holes.',
        '   The plates are 31 x 53, so they stick out 6 mm each side of the bracket and ~6.5 mm past each hole row end: check nothing (black printed part, grey box) is in that space.',
    ]
    for k, s in enumerate(steps):
        fig.text(0.03, 0.37 - k*0.0215, s, fontsize=7.6 if k else 9, weight='bold' if s.isupper() or s.startswith(('HARDWARE', 'VERIFY')) else 'normal')
    pdf.savefig(fig); plt.close(fig)

    # ---------- page 3: 1:1 paper template ----------
    fig = plt.figure(figsize=A4); W, H = A4[0]*25.4, A4[1]*25.4
    ax = fig.add_axes([0, 0, 1, 1]); ax.set_xlim(0, W); ax.set_ylim(0, H); ax.axis('off'); ax.set_aspect('equal')
    ax.text(15, H-15, '1:1 TEMPLATE  - print at 100% / "Actual size" (no fit-to-page). Check the 50 mm bar with a ruler first.', fontsize=11, weight='bold')
    ax.plot([15, 65], [H-25, H-25], 'k', lw=1.2); ax.plot([15, 15], [H-27, H-23], 'k'); ax.plot([65, 65], [H-27, H-23], 'k'); ax.text(40, H-23, '50 mm', ha='center', fontsize=8)
    for k, pid in enumerate(['C1', 'P1', 'P2a', 'P2b', 'P3']):
        cx = 40 + k*55; cy = H/2 - 10
        draw_part(ax, P[pid], cx, cy, lw=0.6); ax.text(cx, cy - 33, pid, ha='center', fontsize=9, weight='bold')
    ax.text(15, 20, 'Cut out C1 or P1 with scissors, lay it on the bracket and push a pin through each hole: the 4 holes must line up. Mark any hole that is off and send the photo.', fontsize=8)
    pdf.savefig(fig); plt.close(fig)
print('pdf ok')
