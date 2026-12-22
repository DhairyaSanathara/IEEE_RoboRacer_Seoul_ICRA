"""RR27 aero numbers: speed range, frontal areas (computed from geometry), drag build-up, lift, cooling, straight-line effect.
Everything marked EST is a reference-based estimate; COMP is computed from geometry or physics directly."""
import sys, os, json, math, pickle
import numpy as np
import cadquery as cq
sys.path.insert(0, os.path.dirname(__file__))
import aero_body as A

od = sys.argv[1]; asm = pickle.load(open(sys.argv[2], 'rb'))
RHO = 1.18          # kg/m3, ~22 C near sea level (Seoul in May; venue indoor) EST
NU = 1.53e-5        # m2/s
G = 9.81
R = {}

# ---------------------------------------------------------------- 1 speed range (COMP from published specs)
KV, V3S = 3500.0, 11.1
RATIO = 11.82                 # Traxxas spec page "Gear Ratio (Internal) 11.82:1" for 68277-4 (VERIFY: overall with stock pinion)
TYRE_D = 0.111                # m, tyre OD (cad/08 radius 55.5) VERIFY
n_motor = KV * V3S
v_nl = n_motor / RATIO * math.pi * TYRE_D / 60
R['speed'] = dict(motor_noload_rpm=round(n_motor), wheel_noload_rpm=round(n_motor / RATIO), v_noload_3S_stock_mps=round(v_nl, 1),
                  v_noload_4p2V_cell_full_mps=round(v_nl * 12.6 / 11.1, 1),
                  note='Real top speed ~90-95 % of no-load (IR drop at ~10-20 A cruise). Track straights decide what is reached: see straight-line sim.')

# ---------------------------------------------------------------- 2 frontal areas from geometry (COMP)
def raster(tris_list, res=1.0, axis=(1, 2), rng=((-200, 200), (-10, 420))):
    (a0, a1), (b0, b1) = rng
    W, H = int((a1 - a0) / res), int((b1 - b0) / res)
    img = np.zeros((H, W), np.uint8)
    from matplotlib.path import Path
    yy, zz = np.meshgrid(np.arange(W) * res + a0 + res / 2, np.arange(H) * res + b0 + res / 2)
    for V, F in tris_list:
        P = V[:, list(axis)]
        for f in F:
            t = P[f]
            lo = np.floor((t.min(0) - [a0, b0]) / res).astype(int); hi = np.ceil((t.max(0) - [a0, b0]) / res).astype(int)
            lo = np.maximum(lo, 0); hi = np.minimum(hi, [W, H])
            if hi[0] <= lo[0] or hi[1] <= lo[1]: continue
            sub_y = yy[lo[1]:hi[1], lo[0]:hi[0]]; sub_z = zz[lo[1]:hi[1], lo[0]:hi[0]]
            pts = np.c_[sub_y.ravel(), sub_z.ravel()]
            m = Path(t).contains_points(pts).reshape(sub_y.shape)
            img[lo[1]:hi[1], lo[0]:hi[0]] |= m.astype(np.uint8)
    return img

def tess(s, tol=1.0):
    v, f = s.tessellate(tol, 0.5)
    return np.array([[p.x, p.y, p.z] for p in v], np.float32), np.array(f, np.int32)

S = A.build()
body_t = [tess(s) for k, s in S.items()]
# baseline car (cad/08 assembly as built today: bare deck, T-mast, plain box, no body)
base_t = [(V, F) for V, F, bb in asm]
img_base = raster(base_t)
# faired car = assembly parts that stay outside the body (wheels, suspension, bumper, rear bumper) + body.
def outside_body(bb):
    # keep wheels/tyres/arms/links outside |y|>98 or lower than z 46, plus anything aft of the body tail
    return abs(bb[1]) > 98 or abs(bb[4]) > 98 or bb[2] < 46 or bb[0] < -238
keep = [(V, F) for V, F, bb in asm if outside_body(bb) and bb[5] < 190]
img_fair = raster(keep + body_t)
img_body = raster(body_t)
img_wheels = raster(keep)
R['frontal_area_m2'] = dict(baseline_assembly_COMP=round(img_base.sum() * 1e-6, 4), faired_car_COMP=round(img_fair.sum() * 1e-6, 4),
                            body_only_COMP=round(img_body.sum() * 1e-6, 4), running_gear_outside_body_COMP=round(img_wheels.sum() * 1e-6, 4))
np.save(os.path.join(od, '..', 'tmp', 'img_base.npy'), img_base); np.save(os.path.join(od, '..', 'tmp', 'img_fair.npy'), img_fair)

# plan area of the body (for lift)
img_plan = raster(body_t, res=2.0, axis=(0, 1), rng=((-300, 320), (-160, 160)))
A_plan = img_plan.sum() * 4e-6
R['body_plan_area_m2_COMP'] = round(A_plan, 4)

# ---------------------------------------------------------------- 3 drag build-up (EST coefficients, COMP areas)
A_tyre = 0.111 * 0.043
pod_A = 0.116 * 0.0393
box_exp_A = 0.126 * (0.311 - 0.178)
body_A = R['frontal_area_m2']['body_only_COMP'] - pod_A - box_exp_A - 0.0175 * 0.021
items_fair = [
    ('4 tyres (front exposed, rears ~50 % shielded)', 3.0 * A_tyre, 0.55, 'Wickern/Wäschle rotating exposed wheel Cd 0.4-0.7'),
    ('Suspension arms, links, shocks outside body', 0.0040, 0.9, 'bluff cylinders/plates, Hoerner Cd 0.8-1.2, area est'),
    ('Main body + side pods (rounded nose, tail butts into box)', body_A, 0.30, 'road-vehicle-like body near ground, Hucho Cd 0.25-0.40'),
    ('Front camera pod, one D435i (blunt face r6, l/d 2.8, tapered tail)', pod_A, 0.42, 'Hoerner rounded-front short body Cd 0.35-0.55'),
    ('Pylon NACA 0025 exposed 21 mm', 0.0175 * 0.021, 0.12, 'thick aerofoil at low Re'),
    ('Signature box above cover (exposed, r3 edges)', box_exp_A, 0.70, 'sharp square prism with free end Cd ~0.85, partly shielded by the camera-pod wake (EST)'),
]
items_base = [
    ('4 tyres', 3.0 * A_tyre, 0.55, ''),
    ('Suspension, towers, shocks fully exposed', 0.0060, 0.9, ''),
    ('Bare deck: Jetson, batteries, cables, plates', max(R['frontal_area_m2']['baseline_assembly_COMP'] - 3 * A_tyre - 0.006 - 0.024 - 0.006, 0.01), 0.95, 'bluff electronics stack'),
    ('T-mast + 2 cameras', 0.006, 1.05, 'flat plate + boxes'),
    ('Signature box, sharp edges, z 90-311 exposed', 0.120 * 0.20, 0.85, 'sharp square prism with free end'),
]
def build_up(items, interf):
    tot = sum(a * c for _, a, c, _ in items) * (1 + interf)
    return tot, [dict(item=n, area_m2=round(a, 4), Cd=c, CdA_m2=round(a * c, 4), source=s) for n, a, c, s in items]
cda_f, tab_f = build_up(items_fair, 0.10)
cda_b, tab_b = build_up(items_base, 0.10)
R['drag_buildup_faired'] = tab_f; R['CdA_faired_m2_EST'] = round(cda_f, 4)
R['drag_buildup_baseline'] = tab_b; R['CdA_baseline_m2_EST'] = round(cda_b, 4)
R['CdA_uncertainty'] = '+/-30 % on each; the ratio faired/baseline is more reliable than the absolute values'
spd = [3, 5, 8, 10, 12, 15, 18, 20]
R['drag_N'] = [dict(v=v, q_Pa=round(0.5 * RHO * v * v, 1), base=round(0.5 * RHO * v * v * cda_b, 2), faired=round(0.5 * RHO * v * v * cda_f, 2),
                    power_base_W=round(0.5 * RHO * v ** 3 * cda_b, 1), power_faired_W=round(0.5 * RHO * v ** 3 * cda_f, 1)) for v in spd]
R['Re_car_10mps'] = round(10 * 0.6 / NU); R['Re_pod_10mps'] = round(10 * 0.11 / NU)

# ---------------------------------------------------------------- 4 lift (EST)
CL_body = 0.20          # rounded top, flat open floor at 46 mm, no diffuser: road-car-like +0.1..+0.35 on plan area (EST)
nose_A = 0.12 * 0.115   # plan projection of the 37 deg nose ramp
CL_nose = -0.45         # ramp Cp ~ +0.3..+0.5 pushes the nose down (EST)
cla = CL_body * A_plan + CL_nose * nose_A
mass = 4.72
R['lift'] = dict(ClA_m2_EST=round(cla, 4), note='positive = lift', table=[dict(v=v, lift_N=round(0.5 * RHO * v * v * cla, 2), pct_weight=round(100 * 0.5 * RHO * v * v * cla / (mass * G), 1)) for v in spd])
# downforce alternatives
wing = dict(span=0.24, chord=0.06, CL=1.2, CD=0.12)
R['rear_wing_alternative'] = [dict(v=v, downforce_N=round(0.5 * RHO * v * v * wing['span'] * wing['chord'] * wing['CL'], 2), drag_N=round(0.5 * RHO * v * v * wing['span'] * wing['chord'] * (wing['CD'] + wing['CL'] ** 2 / (math.pi * 4)), 2)) for v in (5, 8, 12, 15)]
R['ground_effect_floor_alternative'] = [dict(v=v, downforce_N=round(0.5 * RHO * v * v * 0.11 * 0.35, 2)) for v in (5, 8, 12, 15)]
R['corner_speed_note'] = 'Corners on a 1-1.5 m wide indoor track: radius 0.8-3 m, mu ~0.6 -> v = sqrt(mu g r) = %.1f-%.1f m/s, where q < %.0f Pa' % (math.sqrt(0.6 * G * 0.8), math.sqrt(0.6 * G * 3), 0.5 * RHO * 0.6 * G * 3)

# ---------------------------------------------------------------- 5 cooling (COMP heat balance, EST losses)
cp_air = 1005
def flow(P, dT): return P / (RHO * cp_air * dT) * 1000  # L/s
cool = []
cool.append(dict(item='Jetson Nano (10 W mode)', heat_W=10.0, dT_K=10, need_Ls=round(flow(10, 10), 2), fan='40x20 mm fan ~1.5 L/s at its operating point (EST)',
                 ram=[dict(v=v, Ls=round(6.2e-4 * v * 0.5 * 1000, 2)) for v in (3, 5, 10)], design='Scoop 44 x 14 mm (6.2 cm2) ahead of the fan; exhaust gills 2 x 4 slots 4 x 40 mm (12.8 cm2) on the cover shoulders x -30..10'))
cool.append(dict(item='FSESC 6.7 PRO in signature box', heat_W='5 avg / 20 peak (97 % eff., 150-600 W through it)', dT_K=15, need_Ls=round(flow(20, 15), 2),
                 ram=[dict(v=v, Ls=round(4.0e-4 * v * 0.4 * 1000, 2)) for v in (3, 5, 10)], design='Left side-pod inlet 4 cm2 ducted to the box base; outlet slot 60 x 8 mm in the box rear face below z 110 (VERIFY rule)'))
cool.append(dict(item='Velineon 3500 motor', heat_W='25 avg / 100 peak (85-90 % eff.)', dT_K=20, need_Ls=round(flow(60, 20), 2),
                 ram=[dict(v=v, Ls=round(6.0e-4 * v * 0.4 * 1000, 2)) for v in (3, 5, 10)], design='Right side-pod inlet 6 cm2 (30 x 20) aimed at the motor can; exit through the open body underside behind the rear axle'))
Qtot = (6.2e-4 * 0.5 + 4e-4 * 0.4 + 6e-4 * 0.4)  # m3/s per m/s
R['cooling'] = cool
R['cooling_drag'] = [dict(v=v, Ls=round(Qtot * v * 1000, 2), momentum_drag_N=round(RHO * Qtot * v * v, 3)) for v in (5, 10, 15)]

# ---------------------------------------------------------------- 6 straight-line effect (COMP, simple model)
def straight(cda, L=15.0, v0=4.0, m=4.85, P=400.0, mu=0.6, vmax=0.95 * v_nl, crr=0.03, dt=1e-3):
    x = 0; v = v0; t = 0
    while x < L:
        F = min(mu * m * G, P / max(v, 0.5)) if v < vmax else 0.5 * RHO * v * v * cda + crr * m * G
        a = (F - 0.5 * RHO * v * v * cda - crr * m * G) / m
        v += a * dt; x += v * dt; t += dt
    return t, v
st = []
for L in (8, 15, 25):
    tb, vb = straight(cda_b, L); tf, vf = straight(cda_f, L)
    st.append(dict(straight_m=L, t_base_s=round(tb, 3), t_faired_s=round(tf, 3), saved_s=round(tb - tf, 3), v_end_base=round(vb, 1), v_end_faired=round(vf, 1)))
R['straight_line'] = st
mt = []
for L in (8, 15, 25):
    t0, _ = straight(cda_b, L, m=4.55); t1, _ = straight(cda_f, L, m=4.55 + 0.35); t2, _ = straight(cda_f, L, m=4.55 + 0.20)
    mt.append(dict(straight_m=L, no_body_4p55kg=round(t0, 3), body_350g=round(t1, 3), body_200g=round(t2, 3)))
R['straight_line_mass_tradeoff'] = mt
R['straight_model'] = 'from 4 m/s, 400 W at the wheels (Velineon 3500 on 3S, EST), traction 0.6 g, Crr 0.03, 4.85 kg, v capped at 95 % of no-load'

# ---------------------------------------------------------------- 7 mass of the body (COMP areas, EST thickness)
info = json.load(open(os.path.join(od, 'body_info.json')))
main_area = info['RR27_AERO_01_main_body_OML']['area_cm2'] - img_plan.sum() * 4e-2 * 0.80   # remove the open floor (~80 % of plan is open)
m_main = main_area * 0.043 * 1.20       # PC 0.5 mm sheet, ~0.43 mm mean after vacuum forming
m_pod = info['RR27_AERO_02_camera_pod_OML']['area_cm2'] * 0.043 * 1.20   # pod skin vacuum-formed 0.5 mm PC (the camera bracket inside is structure, not body)
R['mass_g_EST'] = dict(main_shell_PC_0p5=round(m_main), camera_pod_skin_PC_0p5=round(m_pod), pylon_skin_printed=12, body_clips_magnets_inserts=12,
                       total=round(m_main + m_pod + 24), budget_from_design_lead=150)
json.dump(R, open(os.path.join(od, 'aero_numbers.json'), 'w'), indent=1, ensure_ascii=False)
print(json.dumps(R, indent=1, ensure_ascii=False))
