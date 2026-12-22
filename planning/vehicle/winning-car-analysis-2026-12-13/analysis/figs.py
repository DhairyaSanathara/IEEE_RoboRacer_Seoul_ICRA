import json, math, matplotlib
matplotlib.use('Agg'); import matplotlib.pyplot as plt
r = json.load(open('results.json'))
order = ["A-VXL","A-VX3","A-Ult","A-Fiesta","B-4mm","B-3mm","B-opt"]
lab = {"A-VXL":"A: VXL HD\nstock tub","A-VX3":"A: VX3\nLow-CG tub","A-Ult":"A: Ultimate\nLow-CG","A-Fiesta":"A: Fiesta\nST Rally","B-4mm":"B: 4 mm\nplate (v3)","B-3mm":"B: 3 mm\nplate","B-opt":"B: optimised\n+12 mm hexes"}
col = {"A":"#8a8f98","B":"#1f6f8b"}
plt.rcParams.update({'font.size':10,'axes.spines.top':False,'axes.spines.right':False})
fig, ax = plt.subplots(1,2, figsize=(11,4.2), dpi=150)
h = [r[k]['h_cg'] for k in order]; m = [r[k]['mass_kg'] for k in order]
c = ['#c0392b' if k=="A-Fiesta" else col[k[0]] for k in order]
b = ax[0].bar(range(7), h, color=c); ax[0].axhline(85, ls='--', c='k', lw=1); ax[0].text(6.4, 86, 'Report 3 target 85 mm', ha='right', fontsize=8)
ax[0].set_xticks(range(7)); ax[0].set_xticklabels([lab[k] for k in order], fontsize=7.5); ax[0].set_ylabel('CG height, full kit (mm)'); ax[0].set_ylim(0,120)
for i,v in enumerate(h): ax[0].text(i, v+1.5, f"{v:.0f}", ha='center', fontsize=8)
ax[0].set_title('Estimated CG height with Jetson, D435i, VESC, 3S + 2S, box, bumper', fontsize=9)
ax[1].bar(range(7), m, color=c); ax[1].axhline(4.5, ls='--', c='k', lw=1); ax[1].axhline(5.0, ls='-', c='#c0392b', lw=1)
ax[1].text(6.4, 4.53, 'team ceiling 4.5 kg', ha='right', fontsize=8); ax[1].text(6.4, 5.03, 'rule 5.0 kg', ha='right', fontsize=8, color='#c0392b')
for i,v in enumerate(m): ax[1].text(i, v+0.05, f"{v:.2f}", ha='center', fontsize=8)
ax[1].set_xticks(range(7)); ax[1].set_xticklabels([lab[k] for k in order], fontsize=7.5); ax[1].set_ylabel('Mass, full kit (kg)'); ax[1].set_ylim(0,5.4)
ax[1].set_title('Estimated race mass (VERIFY by weighing)', fontsize=9)
plt.tight_layout(); plt.savefig('fig/fig1_cg_mass.png'); plt.close()
# rollover vs cross slope
fig, ax = plt.subplots(figsize=(7.5,4.3), dpi=150)
for k, ls in [("A-VXL",'-'),("A-VX3",':'),("A-Fiesta",'-.'),("B-3mm",'--'),("B-opt",'-')]:
    t = r[k]['t_contact']; hh = r[k]['h_cg']
    xs = list(range(0, 26)); ys = []
    for s in xs:
        kk = t/(2*hh)*0.9; tn = math.tan(math.radians(s)); ys.append((kk-tn)/(1+kk*tn))
    ax.plot(xs, ys, ls, lw=2 if k.startswith('B') else 1.5, color=('#c0392b' if k=='A-Fiesta' else col[k[0]]), label=lab[k].replace('\n',' '))
ax.axhspan(0.9, 1.2, color='#f0c419', alpha=0.25); ax.text(24.5, 1.05, 'soft tyres on carpet / foam (mu ~0.9-1.2)', ha='right', fontsize=8)
ax.axhspan(0.5, 0.8, color='#8fbc8f', alpha=0.25); ax.text(24.5, 0.65, 'dust, gravel, turf (mu ~0.5-0.8)', ha='right', fontsize=8)
ax.set_xlabel('Cross-slope (deg), car turning downhill'); ax.set_ylabel('Lateral accel at wheel lift (g)')
ax.set_title('Rollover margin: below the yellow band the car tips before it slides', fontsize=9)
ax.legend(fontsize=7.5, frameon=False); ax.set_ylim(0,1.6)
plt.tight_layout(); plt.savefig('fig/fig2_rollover_slope.png'); plt.close()
# camera side view
fig, ax = plt.subplots(figsize=(8,3.4), dpi=150)
ax.plot([-400, 600], [0,0], c='k', lw=1)
ax.add_patch(plt.Rectangle((-170, 40), 50, 40, color='#f0c419', alpha=.7)); ax.text(-145, 25, 'EVA bumper\n50 mm', ha='center', fontsize=7)
for xw in (0, 324): ax.add_patch(plt.Circle((xw, 55), 55, fill=False, lw=1.5))
cx, cz, p = -80, 155, 10
for a, s in [(p-29, ':'), (p+29, '-')]:
    L = 800; ax.plot([cx, cx-L*math.cos(math.radians(a))], [cz, cz-L*math.sin(math.radians(a))], s, c='#1f6f8b', lw=1.2)
ax.plot(cx, cz, 's', c='#1f6f8b', ms=8); ax.text(cx+15, cz+10, 'D435i 155 mm, 10 deg down', fontsize=8, color='#1f6f8b')
near = cz/math.tan(math.radians(p+29)); ax.annotate(f'ground visible from {near/1000:.2f} m ahead of lens', (cx-near, 0), (cx-near-150, 120), fontsize=8, arrowprops=dict(arrowstyle='->'))
ax.set_xlim(-650, 420); ax.text(0,-8,'front axle',ha='center',fontsize=7); ax.text(324,-8,'rear axle',ha='center',fontsize=7); ax.set_ylim(-10, 260); ax.set_aspect('equal'); ax.axis('off')
ax.set_title('Camera placement: lens 60-90 mm behind the bumper face clears the bumper from the depth view', fontsize=9)
plt.tight_layout(); plt.savefig('fig/fig3_camera.png'); plt.close()
