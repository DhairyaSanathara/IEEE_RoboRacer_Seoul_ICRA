"""Renders: 3D shaded views of body over the cad/08 chassis, and 2D engineering views (side/plan/front) with
camera keep-out, tyre envelopes and the signature-box rule band."""
import sys, os, math, pickle, json
import numpy as np
import matplotlib; matplotlib.use('Agg')
import matplotlib.pyplot as plt
from mpl_toolkits.mplot3d.art3d import Poly3DCollection
sys.path.insert(0, os.path.dirname(__file__))
import aero_body as A

od = sys.argv[1]; asm = pickle.load(open(sys.argv[2], 'rb')); rd = os.path.join(od, 'renders'); os.makedirs(rd, exist_ok=True)
S = A.build()
COL = {'01': (0.80, 0.82, 0.85), '02': (0.30, 0.32, 0.36), '03': (0.30, 0.32, 0.36), '04': (0.97, 0.60, 0.12)}
def tess(s, tol=0.8):
    v, f = s.tessellate(tol, 0.3)
    return np.array([[p.x, p.y, p.z] for p in v]), np.array(f)
body = [(tess(s), COL[k.split('_')[2]]) for k, s in S.items()]

# chassis parts that stay visible with the body on: outside body skin or below it (wheels, arms, bumpers)
def visible(bb):
    if bb[2] > 232: return False                          # old mast / LiDAR etc above the pod
    if 95 < bb[0] < 135 and bb[2] > 190: return True       # cameras (in pod windows)
    return abs(bb[1]) > 96 or abs(bb[4]) > 96 or bb[2] < 50 or bb[0] > 256 or bb[3] < -236
def shade(tris, col, light=np.array([0.4, -0.5, 0.8])):
    n = np.cross(tris[:, 1] - tris[:, 0], tris[:, 2] - tris[:, 0])
    n /= np.linalg.norm(n, axis=1, keepdims=True) + 1e-9
    k = 0.45 + 0.55 * np.abs(n @ (light / np.linalg.norm(light)))
    return np.clip(np.outer(k, col), 0, 1)

def view3d(name, elev, azim, body_on=True, chassis=True):
    fig = plt.figure(figsize=(12, 7.5), dpi=150); ax = fig.add_subplot(111, projection='3d')
    polys, cols = [], []
    if chassis:
        for V, F, bb in asm:
            if body_on and not visible(bb): continue
            if not body_on and bb[2] > 232: continue
            t = V[F]; polys.append(t); cols.append(shade(t, (0.42, 0.43, 0.46) if not (95 < bb[0] < 135 and bb[2] > 190) else (0.1, 0.1, 0.1)))
    if body_on:
        for (V, F), c in body:
            t = V[F]; polys.append(t); cols.append(shade(t, c))
    P = np.concatenate(polys); C = np.concatenate(cols)
    pc = Poly3DCollection(P, facecolors=C, edgecolors='none', linewidths=0); ax.add_collection3d(pc)
    ax.set_xlim(-300, 320); ax.set_ylim(-310, 310); ax.set_zlim(-50, 400); ax.set_box_aspect((620, 620, 450), zoom=1.7)
    ax.view_init(elev, azim); ax.set_axis_off()
    # ground
    gx, gy = np.meshgrid([-320, 340], [-200, 200]); ax.plot_surface(gx, gy, np.zeros_like(gx), color=(0.9, 0.9, 0.9), alpha=0.3, zorder=-1)
    plt.tight_layout(); fig.savefig(os.path.join(rd, name + '.png'), dpi=150, bbox_inches='tight', pad_inches=0.05); plt.close(fig)

for nm, e, a in (('iso_rear_3q_b', 22, 210), ('iso_front_3q', 20, 35), ('iso_rear_3q', 20, 145), ('front', 0, 180), ('side', 0, 270), ('rear', 0, 0), ('top', 89.9, 270)):
    view3d(nm, e, a); print(nm, flush=True)
view3d('iso_rear_3q_body_off', 20, 145, body_on=False)

# ------------------------------------------------------------------ 2D engineering views
from matplotlib.collections import PolyCollection
def proj(axes):
    out = {}
    for k, s_ in S.items():
        V, F = tess(s_, 1.0); out[k] = V[F][:, :, axes]
    return out
def draw(ax, geoms, fc_map):
    for k, g in geoms.items():
        ax.add_collection(PolyCollection(g, facecolors=fc_map[k.split('_')[2]], edgecolors=fc_map[k.split('_')[2]], linewidths=0.2, alpha=0.9))

FC = {'01': '#c9ced6', '02': '#4a4f57', '03': '#6a6f77', '04': '#f59a1f'}
fig, axs = plt.subplots(3, 1, figsize=(11.7, 16.5), dpi=130, gridspec_kw=dict(height_ratios=[1.0, 1.05, 0.9]))
# side
ax = axs[0]; side = proj([0, 2]); draw(ax, side, FC)
for xc in (162, -162):
    ax.add_patch(plt.Circle((xc, 55), 55.5, fc='none', ec='0.3', lw=1.2)); ax.add_patch(plt.Circle((xc, 55 + 35), 55.5, fc='none', ec='0.3', lw=0.8, ls='--'))
tl = math.tan(math.radians(A.FOV_DOWN_DEG)); tu = math.tan(math.radians(32))
ax.plot([A.LENS_X, 330], [A.LENS_Z - 12.5, A.LENS_Z - 12.5 - tl * (330 - A.LENS_X)], 'b-', lw=1.2)
ax.plot([A.LENS_X, 330], [A.LENS_Z + 12.5, A.LENS_Z + 12.5 + tu * (330 - A.LENS_X)], 'b-', lw=1.2)
zr = A.REAR_CAM['z']; xr = A.REAR_CAM['x_glass']
ax.plot([xr, -310], [zr - 12.5, zr - 12.5 - tl * (xr + 310)], 'm-', lw=1.2); ax.plot([xr, -310], [zr + 12.5, zr + 12.5 + tu * (xr + 310)], 'm-', lw=1.2)
ax.text(-305, 335, 'rear D435i keep-out\n(glass in box rear face, z 230)', color='m', fontsize=7)
ax.text(250, 205, 'camera keep-out\n(depth VFOV 58 deg + 2 deg pitch\n+ 3 deg margin, lower ray 34 deg)', color='b', fontsize=7)
ax.axhspan(100, 300, xmin=0, xmax=1, color='g', alpha=0.05); ax.text(-300, 303, 'signature box band z 100-300 (rule); box 126 x 126 fully exposed; rear camera window z 230', color='g', fontsize=7)
ax.axhline(0, color='k', lw=1); ax.axhline(400, color='r', lw=0.6, ls=':'); ax.text(-300, 392, 'height limit 400', color='r', fontsize=7)
ax.plot([-284, 314], [-12, -12], 'k|-', lw=0.6); ax.text(0, -25, 'overall 598 (rule 511-625)', ha='center', fontsize=7)
for st in A.MAIN: ax.plot([st[0], st[0]], [st[3], st[4]], color='w', lw=0.4)
ax.set_aspect('equal'); ax.set_xlim(-310, 340); ax.set_ylim(-35, 410); ax.set_title('SIDE (x forward to the right) - white ticks = loft stations', fontsize=9); ax.grid(alpha=0.2)
# plan
ax = axs[1]; plan = proj([0, 1]); draw(ax, plan, FC)
for xc in (162, -162):
    for sy in (1, -1):
        ax.add_patch(plt.Rectangle((xc - 55.5, sy * 126.5 - 21.5), 111, 43, fc='none', ec='0.3', lw=1.2))
for sy in (1, -1):
    for ang in (25, -25):
        c, s = math.cos(math.radians(ang)), math.sin(math.radians(ang))
        pts = [(-55.5, -21.5), (55.5, -21.5), (55.5, 21.5), (-55.5, 21.5), (-55.5, -21.5)]
        kp = (162, sy * 104); cen = (0, sy * 22.5)
        P = [(kp[0] + (u) * c - (v + cen[1]) * s, kp[1] + (u) * s + (v + cen[1]) * c) for u, v in pts]
        ax.plot(*zip(*P), color='0.5', lw=0.7, ls='--')
th = math.tan(math.radians(A.FOV_HALF_H_DEG))
for yc in A.CAM_WIN_Y:
    ax.plot([A.LENS_X, 330], [yc + 45, yc + 45 + th * (330 - A.LENS_X)], 'b-', lw=0.6); ax.plot([A.LENS_X, 330], [yc - 45, yc - 45 - th * (330 - A.LENS_X)], 'b-', lw=0.6)
ax.plot([xr, -310], [45, 45 + th * (xr + 310)], 'm-', lw=0.6); ax.plot([xr, -310], [-45, -45 - th * (xr + 310)], 'm-', lw=0.6)
ax.axhline(163, color='r', lw=0.6, ls=':'); ax.axhline(-163, color='r', lw=0.6, ls=':'); ax.text(-300, 166, 'width limit 326', color='r', fontsize=7)
ax.set_aspect('equal'); ax.set_xlim(-310, 340); ax.set_ylim(-200, 200); ax.set_title('PLAN (dashed = front tyres at 25 deg lock)', fontsize=9); ax.grid(alpha=0.2)
# front
ax = axs[2]; fr = proj([1, 2]); draw(ax, {k: v for k, v in fr.items() if '04' not in k}, FC); draw(ax, {k: v for k, v in fr.items() if '04' in k}, FC)
for sy in (1, -1):
    ax.add_patch(plt.Rectangle((sy * 126.5 - 21.5, 0), 43, 111, fc='none', ec='0.3', lw=1.2)); ax.add_patch(plt.Rectangle((sy * 126.5 - 21.5, 35), 43, 111, fc='none', ec='0.3', lw=0.7, ls='--'))
ax.axhline(0, color='k'); ax.set_aspect('equal'); ax.set_xlim(-200, 200); ax.set_ylim(-10, 330); ax.set_title('FRONT (looking rearward; dashed = tyres at full bump)', fontsize=9); ax.grid(alpha=0.2)
plt.tight_layout(); fig.savefig(os.path.join(rd, 'views_2D_side_plan_front.png'), dpi=130); plt.close(fig)
print('done')
