import json, numpy as np, matplotlib
matplotlib.use('Agg'); import matplotlib.pyplot as plt
from PIL import Image
plt.rcParams['font.family'] = 'Carlito'; plt.rcParams['font.size'] = 11
v = json.load(open('img/views.json')); W, H, S = v['W'], v['H'], v['S']; k = (H/2)/S
NAVY = '#1d3557'; RED = '#c1121f'
def show(ax, name, uc, vc):
    im = np.asarray(Image.open('img/%s.png' % name).convert('RGB'))
    ax.imshow(im, extent=[uc - W/2/k, uc + W/2/k, vc - H/2/k, vc + H/2/k])
    ax.set_axis_off(); ax.set_aspect('equal')
def dim(ax, p1, p2, off, txt, horiz=True, col=NAVY):
    (x1, y1), (x2, y2) = p1, p2
    if horiz:
        y = off
        ax.plot([x1, x1], [y1, y], color=col, lw=0.6, ls=':'); ax.plot([x2, x2], [y2, y], color=col, lw=0.6, ls=':')
        ax.annotate('', (x1, y), (x2, y), arrowprops=dict(arrowstyle='<->', color=col, lw=1))
        ax.text((x1+x2)/2, y + (8 if y > y1 else -8), txt, ha='center', va='bottom' if y > y1 else 'top', color=col, fontsize=11, fontweight='bold')
    else:
        x = off
        ax.plot([x1, x], [y1, y1], color=col, lw=0.6, ls=':'); ax.plot([x2, x], [y2, y2], color=col, lw=0.6, ls=':')
        ax.annotate('', (x, y1), (x, y2), arrowprops=dict(arrowstyle='<->', color=col, lw=1))
        ax.text(x + (8 if x > x1 else -8), (y1+y2)/2, txt, ha='left' if x > x1 else 'right', va='center', color=col, fontsize=11, fontweight='bold', rotation=90)
# SIDE (x right = forward, z up)
fig, ax = plt.subplots(figsize=(7.2, 3.6)); show(ax, 'side', 15, 155)
dim(ax, (-284, 0), (314, 0), -68, 'Overall length 598 mm  (rule 511-625)')
dim(ax, (-162, 0), (162, 0), -18, 'Wheelbase 324 mm (Slash)', col='#555')
dim(ax, (-284, 0), (-284, 310), -320, 'Height 310 mm (rule <= 400)', horiz=False)
ax.axhspan(100, 300, xmin=0, xmax=1, color=RED, alpha=0.06)
ax.plot([-155, -35], [100, 100], color=RED, lw=1); ax.plot([-155, -35], [300, 300], color=RED, lw=1)
ax.text(-340, 340, 'Signature-box band 100-300 mm above ground (rule: 12 x 12 cm at every height); our box spans 91-306 mm', color=RED, fontsize=9, va='bottom')
ax.annotate('soft foam bumper 55 mm\n(rule >= 50 mm)', (290, 45), (195, 135), color=RED, fontsize=9, arrowprops=dict(arrowstyle='->', color=RED, lw=0.8))
ax.annotate('CG est. 82-93 mm\n(target <= 90)', (0, 88), (150, 270), fontsize=9, color=NAVY, arrowprops=dict(arrowstyle='->', color=NAVY, lw=0.8))
ax.plot(0, 88, marker='o', ms=7, mfc='white', mec=NAVY, mew=1.5); ax.plot(0, 88, marker='+', ms=7, color=NAVY)
ax.plot([-330, 360], [0, 0], color='#888', lw=0.8)
ax.text(370, -30, 'FRONT  ->', ha='right', fontsize=9, color='#555')
ax.set_xlim(-345, 375); ax.set_ylim(-100, 365)
fig.savefig('img/fig_side.png', dpi=220, bbox_inches='tight'); plt.close(fig)
# TOP (x right, y up)
fig, ax = plt.subplots(figsize=(7.2, 3.6)); show(ax, 'top', 15, 0)
dim(ax, (-284, -149), (314, -149), -185, 'Overall length 598 mm')
dim(ax, (314, -149), (314, 149), 345, 'Width 298 mm\n(rule 266-326)', horiz=False)
ax.set_xlim(-345, 400); ax.set_ylim(-215, 175)
fig.savefig('img/fig_top.png', dpi=220, bbox_inches='tight'); plt.close(fig)
# FRONT (y right, z up)
fig, ax = plt.subplots(figsize=(3.4, 3.6)); show(ax, 'front', 0, 155)
dim(ax, (-149, 0), (149, 0), -40, 'W 298 mm')
dim(ax, (149, 0), (149, 310), 185, 'H 310 mm', horiz=False)
ax.set_xlim(-175, 215); ax.set_ylim(-70, 330)
fig.savefig('img/fig_front.png', dpi=220, bbox_inches='tight'); plt.close(fig)
print('ok')
