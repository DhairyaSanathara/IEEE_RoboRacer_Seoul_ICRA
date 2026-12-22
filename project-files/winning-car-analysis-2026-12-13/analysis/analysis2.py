import math, json, sys
sys.path.insert(0, '/home/user/wc')
from cg_model import base_slash, rollup, WB
out = {}
# bare RTR (no kit, body off, stock ESC+rx, stock tub) for reference
bare = base_slash() + [("tub",280,160,0,88),("ESC",100,200,-40,100),("rx",20,120,0,110)]
m,x,y,z = rollup(bare); out['bare_rtr'] = dict(mass=m, h=z)
# ---- camera geometry (D435i depth FOV 87 x 58 deg) ----
VF = 58.0
cam = []
for h in (130, 155, 170, 200):
    for p in (5, 10, 15, 20):
        near = h/math.tan(math.radians(p+VF/2))
        top = p - VF/2  # upper ray angle below horizon (negative = above)
        # bumper top: 55 mm foam top at z=95, front face 120+50 mm ahead of front axle; camera 20 mm ahead of axle
        dx = 150.0; bz = 95.0
        ang_b = math.degrees(math.atan((h-bz)/dx))
        occl = max(0.0, (p+VF/2) - ang_b)    # deg of lower FOV filled by the bumper
        cam.append(dict(h=h, pitch=p, near_m=near/1000, horizon_above_axis=VF/2 - p, bumper_occl_deg=occl, bumper_occl_pct=100*occl/VF))
out['camera'] = cam
# stopping distance and look-ahead need
look = []
for v in (3, 6, 8, 10):
    for mu in (0.5, 0.8):
        d = v*0.08 + v*v/(2*mu*9.81)
        look.append(dict(v=v, mu=mu, stop_m=d))
out['lookahead'] = look
# D435 depth RMS error ~ z^2 * subpix / (f * B); 848 px, HFOV 87 deg, B 50 mm, subpixel 0.08
f = 424/math.tan(math.radians(87/2))
out['depth_err_mm'] = {zm: (zm*1000)**2*0.08/(f*50) for zm in (1, 2, 3, 4, 6)}
# ---- mast first mode (cantilever, tip mass) ----
def mode(EI_Nmm2, L, m_tip, m_beam):
    k = 3*EI_Nmm2/L**3*1000  # N/m
    return math.sqrt(k/(m_tip+0.24*m_beam))/(2*math.pi), k
mast = {}
mt = 0.082
for name, E, I, mb in [
    ("single CF plate 3x30 mm (thin axis)", 50e3, 30*3**3/12, 0.0045),
    ("single 7075 plate 4x30 mm (thin axis)", 71.7e3, 30*4**3/12, 0.013),
    ("7075 square tube 15x15x1.5", 71.7e3, (15**4-12**4)/12, 0.022),
    ("7075 square tube 20x20x1.5", 71.7e3, (20**4-17**4)/12, 0.030),
    ("CF round tube 16/14 mm", 70e3, math.pi*(16**4-14**4)/64, 0.008),
    ("two CF plates 3x30 as A-frame (60 mm base)", 50e3, 2*(30*3**3/12 + 30*3*30**2), 0.009)]:
    for L in (70, 100, 130):
        fz, k = mode(E*I, L, mt, mb*L/100)
        mast[f"{name} | L={L}"] = dict(f_hz=fz, k_N_per_mm=k/1000, defl_13g_mm=mt*9.81*13/(k/1000))
out['mast'] = mast
# ---- torque rule ----
tq = {}
for kv in (3500, 3200, 1800):
    tq[kv] = dict(I_textbook=0.2607/(9.549/kv), I_8p3=0.2607/(8.3/kv))
out['torque'] = tq
# ---- landing ----
land = {}
for s in (30, 45, 60):
    land[s] = dict(avg_g=300/s)
out['landing'] = land
# top speed at 80% no-load, 3S nominal 11.1 V, tyre d 110 mm
sp = {}
for kv in (3500, 3200):
    for G in (11.82, 15.0, 18.0, 20.0):
        sp[f"{kv}/{G}"] = kv*11.1*0.8/G/60*math.pi*0.110
out['speed'] = sp
json.dump(out, open('/home/user/wc/results2.json','w'), indent=1)
print(json.dumps(out['bare_rtr'])); 
for c in cam: print(c)
for l in look: print(l)
print(out['depth_err_mm'])
for k,v in mast.items(): print(k, {a: round(b,2) for a,b in v.items()})
print(tq); print(sp)
