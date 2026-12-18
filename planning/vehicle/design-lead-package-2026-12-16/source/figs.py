"""Figures for the dossier (static PNGs). python figs.py OUTDIR"""
import sys, json, os, math
import matplotlib; matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import Rectangle, FancyBboxPatch, Ellipse
import massdata as MD, pkgdata as P

OUT = sys.argv[1]; os.makedirs(OUT, exist_ok=True)
D = MD.D
plt.rcParams.update({'font.family': 'DejaVu Sans', 'font.size': 9, 'axes.edgecolor': '#999999', 'axes.labelcolor': '#333333', 'xtick.color': '#555555', 'ytick.color': '#555555'})
INK = '#191919'; INK2 = '#666666'
S = ['#257de0', '#f47230', '#00b894', '#f2a600', '#ee7fac', '#008a17', '#6a4ce2']   # validated default slots, fixed order
GREY = '#c9ccd1'

M = sum(r['m'] for r in MD.ROWS)
CG = [sum(r['m'] * r[k] for r in MD.ROWS) / M for k in ('x', 'y', 'z')]

def group(r):
    g = r['grp']; n = r['name']
    if g == 'ours' and n.startswith('CP11'): return 3
    if g == 'ours' and n[:4] in ('CP08', 'CP09', 'CP10'): return 1
    if g == 'ours' or n == 'FOAM': return 0
    if any(k in n for k in ('Drive_pack', 'Compute_pack', 'FSESC', 'UBEC', 'relay', 'Fuse', 'Voltage', 'Bosch', 'receiver', 'shelf')): return 4
    return 2
LAB = ['Our plates + bumper', 'Deck + mast', 'Compute + sensors', 'Signature box', 'Power + batteries']

def layout():
    fig, axs = plt.subplots(2, 1, figsize=(10, 8.2), gridspec_kw=dict(height_ratios=[1, 1.05]))
    for ax, (i, j, title) in zip(axs, ((0, 1, 'Top view (x forward, y left)'), (0, 2, 'Side view from the right (x forward, z up)'))):
        for s in D['slash']:
            b = s['bb']; ax.add_patch(Rectangle((b[i], b[j]), b[i + 3] - b[i], b[j + 3] - b[j], fc=GREY, ec='none', alpha=0.35, zorder=1))
        for r in D['rows']:
            if not r['bb'] or r['grp'] == 'slash_lump': continue
            b = r['bb']; g = group(r)
            ax.add_patch(Rectangle((b[i], b[j]), b[i + 3] - b[i], b[j + 3] - b[j], fc=S[g], ec='white', lw=0.6, alpha=0.85, zorder=2 + (b[2] / 400 if j == 1 else 0)))
        # rule envelope
        if j == 1:
            ax.add_patch(Rectangle((-312.4 + (314 - 312.4) - 1.6 - 0, -162.8), 624.8, 325.6, fill=False, ec=INK2, ls='--', lw=1, zorder=5))
            ax.text(-300, 168, 'rule max 624.8 x 325.6 (drawn from the bumper face)', color=INK2, fontsize=8)
        else:
            ax.axhline(400, color=INK2, ls='--', lw=1); ax.text(-300, 404, 'height limit 400', color=INK2, fontsize=8)
            ax.axhspan(100, 300, xmin=0, xmax=1, color='#eeeeee', zorder=0); ax.text(-300, 288, 'signature band 100-300', color=INK2, fontsize=8)
            ax.axhline(0, color=INK, lw=1)
        cx, cy = CG[0], (CG[1] if j == 1 else CG[2])
        ax.plot([cx], [cy], marker='o', ms=11, mfc='white', mec=INK, mew=1.6, zorder=10); ax.plot([cx], [cy], marker='+', ms=11, mec=INK, mew=1.6, zorder=11)
        ax.annotate('CG (%.0f, %.0f)' % (cx, cy), (cx, cy), (cx + 40, cy + (40 if j == 2 else 60)), fontsize=9, color=INK, arrowprops=dict(arrowstyle='-', color=INK, lw=0.8), zorder=12)
        ax.set_xlim(-330, 340); ax.set_ylim((-175, 185) if j == 1 else (-10, 420)); ax.set_aspect('equal')
        ax.set_title(title, loc='left', fontsize=10, color=INK); ax.grid(color='#eeeeee', lw=0.6); ax.set_axisbelow(True)
        for sp in ('top', 'right'): ax.spines[sp].set_visible(False)
    handles = [Rectangle((0, 0), 1, 1, fc=S[k]) for k in range(5)] + [Rectangle((0, 0), 1, 1, fc=GREY, alpha=0.5)]
    fig.legend(handles, LAB + ['Slash running gear (provisional CAD)'], loc='lower center', ncol=6, frameon=False, fontsize=8)
    fig.tight_layout(rect=(0, 0.04, 1, 1)); fig.savefig(OUT + '/layout.png', dpi=170); plt.close(fig)

def mass_bars():
    subs = sorted(set(r['sub'] for r in MD.ROWS))
    vals = [sum(r['m'] for r in MD.ROWS if r['sub'] == s) for s in subs]
    lo = [sum(r['lo'] for r in MD.ROWS if r['sub'] == s) for s in subs]; hi = [sum(r['hi'] for r in MD.ROWS if r['sub'] == s) for s in subs]
    fig, ax = plt.subplots(figsize=(9, 3.6))
    y = list(range(len(subs)))[::-1]
    ax.barh(y, vals, height=0.55, color=S[0], zorder=2)
    for yy, v, l, h in zip(y, vals, lo, hi):
        ax.plot([l, h], [yy, yy], color=INK, lw=1, zorder=3); ax.plot([l, l], [yy - .12, yy + .12], color=INK, lw=1); ax.plot([h, h], [yy - .12, yy + .12], color=INK, lw=1)
        ax.text(h + 25, yy, '%d g  (%d-%d)' % (v, l, h), va='center', fontsize=8.5, color=INK)
    ax.set_yticks(y); ax.set_yticklabels([s[2:] for s in subs], fontsize=9)
    ax.set_xlim(0, 2400); ax.set_xlabel('mass (g); line = low-high range until weighed')
    ax.grid(axis='x', color='#eeeeee'); ax.set_axisbelow(True)
    for sp in ('top', 'right'): ax.spines[sp].set_visible(False)
    ax.set_title('Mass by subsystem: %d g nominal, %d-%d g range, limit 5,000 g' % (M, sum(lo), sum(hi)), loc='left', fontsize=10, color=INK)
    fig.tight_layout(); fig.savefig(OUT + '/mass.png', dpi=170); plt.close(fig)

def sensitivity():
    t = 253.0
    dzs = list(range(0, 26))
    hs = [sum(r['m'] * (r['z'] + r['sprung'] * dz) for r in MD.ROWS) / M for dz in dzs]
    ro = [t / (2 * h) * 0.9 for h in hs]
    fig, axs = plt.subplots(1, 2, figsize=(9, 3.1))
    axs[0].plot(dzs, hs, color=S[0], lw=2); axs[0].set_ylabel('CG height (mm)'); axs[0].set_title('CG height vs chassis height correction', loc='left', fontsize=9.5, color=INK)
    axs[1].plot(dzs, ro, color=S[0], lw=2); axs[1].set_ylabel('rollover threshold (g, x0.9)'); axs[1].set_title('Rollover threshold (track 253 mm)', loc='left', fontsize=9.5, color=INK)
    axs[1].axhline(1.0, color=INK2, ls='--', lw=1); axs[1].text(0.5, 1.005, 'mu = 1.0 (EST)', fontsize=8, color=INK2)
    for ax, ys, fmt in ((axs[0], hs, '%.0f mm'), (axs[1], ro, '%.2f g')):
        ax.set_xlabel('dz (mm): 0 = our model, 21 = Traxxas 47 mm clearance')
        for k in (0, 21): ax.plot([k], [ys[k]], 'o', color=S[0], ms=5); ax.annotate(fmt % ys[k], (k, ys[k]), (k + 0.8, ys[k]), fontsize=8.5, color=INK, va='center')
        ax.grid(color='#eeeeee'); ax.set_axisbelow(True)
        for sp in ('top', 'right'): ax.spines[sp].set_visible(False)
    fig.tight_layout(); fig.savefig(OUT + '/sensitivity.png', dpi=170); plt.close(fig)
    return hs[21], ro[21]

def block():
    fig, ax = plt.subplots(figsize=(10, 6.2)); ax.set_xlim(0, 100); ax.set_ylim(0, 66); ax.axis('off')
    BB = dict(boxstyle='round,pad=0.15', fc='white', ec='none')
    def box(x, y, w, h, t, c, sub=''):
        ax.add_patch(FancyBboxPatch((x, y), w, h, boxstyle='round,pad=0.3,rounding_size=0.8', fc=c, ec=INK, lw=0.8, zorder=3))
        ax.text(x + w / 2, y + h / 2 + (1.1 if sub else 0), t, ha='center', va='center', fontsize=8.5, color=INK, weight='bold', zorder=4)
        if sub: ax.text(x + w / 2, y + h / 2 - 1.5, sub, ha='center', va='center', fontsize=7, color=INK, zorder=4)
    def arr(p1, p2, c=INK, lw=1.2, t='', tp=None, rad=0.0, ls='-'):
        ax.annotate('', p2, p1, arrowprops=dict(arrowstyle='-|>', color=c, lw=lw, ls=ls, shrinkA=0, shrinkB=0, connectionstyle='arc3,rad=%s' % rad), zorder=2)
        if t:
            tp = tp or ((p1[0] + p2[0]) / 2, (p1[1] + p2[1]) / 2)
            ax.text(tp[0], tp[1], t, fontsize=7, color=c, ha='center', va='center', bbox=BB, zorder=5)
    DR = '#fde3d3'; CP = '#d6e8fb'; KL = '#fff1c7'; ST = '#e8e8e8'; RED = '#c0392b'
    ax.text(2, 64, 'DRIVE SIDE: drive-pack ground, star at VESC B-', fontsize=9, color=S[1], weight='bold')
    ax.text(58, 64, 'COMPUTE SIDE: compute-pack ground, star at Bosch GND', fontsize=9, color=S[0], weight='bold')
    ax.plot([55, 55], [16, 62], color=INK2, ls=':', lw=1)
    # drive power
    box(2, 50, 13, 7, 'Drive pack', DR, '3S 5200, XT60'); box(21, 50, 14, 7, 'FSESC 6.7 PRO', DR, 'anti-spark switch'); box(41, 50, 11, 7, 'Velineon 3500', DR, '90 A max')
    arr((15, 53.5), (21, 53.5), S[1], 2.4, 'W01/02\n12 AWG', (18, 57.8)); arr((35, 53.5), (41, 53.5), S[1], 2.4, 'W03', (38, 56.3))
    box(2, 36, 13, 7, 'F2 7.5 A', DR, 'tap at VESC B+'); box(21, 36, 14, 7, 'UBEC 5 V 7 A', DR); box(41, 36, 11, 7, 'Servo 2075R', DR)
    arr((8.5, 50), (8.5, 43), S[1], 1.4); arr((15, 39.5), (21, 39.5), S[1], 1.4, 'W04', (18, 41.5)); arr((35, 39.5), (41, 39.5), S[1], 1.4, 'W05', (38, 41.5))
    box(2, 22, 13, 7, 'V-sensor', DR, 'drive voltage'); box(21, 22, 14, 7, 'FS-iA10B rx', KL, 'power from UBEC'); box(41, 22, 11, 7, '10 A relay', KL, 'NO contacts')
    arr((8.5, 36), (8.5, 29), S[1], 1.0); arr((28, 36), (28, 29), S[1], 1.0, 'W06', (30.2, 32.5)); arr((35, 25.5), (41, 25.5), INK, 1.0, 'W17', (38, 27.5))
    arr((46.5, 29), (33, 50), RED, 1.8, 'W18: L3 cut', (47.3, 33.0), rad=0.0)
    # compute power
    box(58, 50, 14, 7, 'Compute pack', CP, '3S 2500'); box(76, 50, 9, 7, 'F1 7.5 A', CP); box(89, 50, 9, 7, 'Power btn', CP)
    arr((72, 53.5), (76, 53.5), S[0], 1.6); arr((85, 53.5), (89, 53.5), S[0], 1.6)
    box(78, 36, 20, 7, 'Bosch BFMC board', CP, 'VERIFY: 3S in, 5 V >= 4 A'); arr((93.5, 50), (93.5, 43), S[0], 1.6, 'W07', (95.8, 46.5))
    box(58, 36, 15, 7, 'Jetson Nano B01', CP, '10 W, barrel J25'); arr((78, 39.5), (73, 39.5), S[0], 1.6, 'W09', (75.5, 41.5))
    box(58, 22, 10, 7, 'D435i x 2', CP, 'USB 3'); box(86, 22, 12, 7, 'LED, fan', CP, '5 V rail')
    arr((63, 36), (63, 29), S[0], 1.0, 'W10/11', (66, 32.5)); arr((92, 36), (92, 29), S[0], 1.0)
    # STM32 straddles the boundary
    box(28, 3, 52, 9, 'Nucleo F401RE (STM32): the one intended ground tie', ST, 'reads iBUS, halls, V-sense, URM37 | drives servo PWM + VESC PPM | 100 ms watchdog')
    arr((28, 22), (40, 12), INK, 1.0, 'W16 iBUS', (31, 16)); arr((8.5, 22), (34, 8), INK, 1.0, 'W21', (16, 15))
    def poly(pts, c, t, tp):
        ax.plot([p[0] for p in pts[:-1]], [p[1] for p in pts[:-1]], color=c, lw=1.0, zorder=2)
        arr(pts[-2], pts[-1], c, 1.0)
        ax.text(tp[0], tp[1], t, fontsize=7, color=c, ha='center', va='center', bbox=BB, zorder=5)
    poly([(50, 12), (50, 14.5), (53.2, 14.5), (53.2, 39.5), (52, 39.5)], INK, 'W15 steer', (49.5, 17.5))
    poly([(52.5, 12), (52.5, 13.5), (54.4, 13.5), (54.4, 46.5), (25, 46.5), (25, 50)], INK, 'W14 PPM throttle', (45, 46.5))
    arr((70, 36), (66, 12), S[0], 1.0, 'W12 USB VCP', (72.5, 20))
    poly([(28, 57), (28, 60.5), (74.3, 60.5), (74.3, 45.5), (66, 45.5), (66, 43)], S[6], 'W13 VESC USB telemetry (through a USB isolator)', (48, 60.5))
    fig.tight_layout(); fig.savefig(OUT + '/power_block.png', dpi=170); plt.close(fig)

if __name__ == '__main__':
    layout(); mass_bars(); h21, r21 = sensitivity(); block()
    json.dump(dict(M=M, CG=CG, h21=h21, ro21=r21), open(OUT + '/figstats.json', 'w'))
    print(M, CG, h21, r21)
