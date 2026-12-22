"""Mass and CoG of b23 + RR-BF kit; static loads and quasi-static limits. python mass_cog.py <kit_out_dir>"""
import json, sys, os, numpy as np
OUT = sys.argv[1]; P = json.load(open(os.path.join(OUT, 'parts.json')))['parts']
# b23 base car (dynamics/results/results.csv + README): 1275 g without battery, incl. body shell, motor, servo; CoG h 32.8, 141.5 mm behind front axle, 4.5 mm left
items = [('b23 car as measured (no battery, incl. body shell)', 1275.0, (-4.5, 32.8, 141.5))]
for k, v in P.items():
    items.append((k, float(v['mass_g']), tuple(v['cog_mm'])))
m = sum(i[1] for i in items); c = sum(i[1] * np.array(i[2]) for i in items) / m
L, t, mu = 260.0, 167.5, 0.80
front = (L - c[2]) / L
res = dict(total_mass_g=round(m, 0), cog_mm=dict(x_right=round(c[0], 1), y_height=round(c[1], 1), z_behind_front_axle=round(c[2], 1)),
           front_pct=round(100 * front, 1), left_pct=round(100 * (0.5 - c[0] / t), 1),
           rollover_threshold_g=round(t / 2 / c[1], 2), rollover_threshold_heavy_side_g=round((t / 2 - abs(c[0])) / c[1], 2),
           grip_limit_g_assumed=mu, slides_before_rolls=bool(t / 2 / c[1] > mu * 1.25),
           base_car=dict(mass_g=1275, cog_h_mm=32.8, rollover_g=2.54),
           note='Friction 0.80 is the b23 assumption (not measured). Power board mass/position assumed.')
json.dump(dict(items=[dict(name=n, mass_g=round(q, 1), cog_mm=list(p)) for n, q, p in items], result=res), open(os.path.join(OUT, 'mass_cog.json'), 'w'), indent=1)
print(json.dumps(res, indent=1))
