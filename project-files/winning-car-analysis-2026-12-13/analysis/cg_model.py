"""RR27 winning-car CG / fit model (13 Dec 2026).
All masses (g) and positions (mm) are ESTIMATES until the real car is weighed
and measured (Report 3 Phase 1 sheet). x: rearward from front axle; y: +left; z: up from ground."""
import math, json
WB = 324.0
def base_slash(zs=0.0, wheel_z=55.0, motor=262, fiesta=False):
    """Slash 4x4-family rolling chassis without tub, ESC, receiver, battery, body."""
    return [
        ("wheels+tyres (4)", 520 if not fiesta else 440, WB/2, 0, wheel_z),
        ("front corner: bulkhead, diff, arms, hubs, shocks, steering", 450, 10, 0, 85+zs),
        ("rear corner: bulkhead, diff, arms, hubs, shocks", 450, 314, 0, 85+zs),
        ("centre shafts, transmission, slipper, spur", 250, 225, 0, 90+zs),
        ("motor", motor, 250, -30, 100+zs),
        ("steering servo", 60, 40, 10, 95+zs),
    ]
def kit(cfg, zs=0.0):
    A = cfg.startswith("A")
    if cfg == "B-opt":
        return [
        ("VESC 6 MkVI", 110, 200, -40, 92), ("3S 5200 hardcase drive pack", 380, 150, 35, 89),
        ("2S compute pack (2200 mAh hardcase)", 150, 150, -35, 89),
        ("Jetson module on low carrier, heatsink up, ducted", 260, 175, 0, 112),
        ("powerboard, STM32, receiver, BNO085, encoder", 160, 120, 0, 102),
        ("CF electronics deck 2.5 mm + standoffs", 120, 160, 0, 95),
        ("D435i + bracket", 82, -20, 0, 155), ("camera mast (7075 tube)", 35, -20, 0, 125),
        ("front bumper: 55 mm EVA + plate", 90, -140, 0, 70), ("signature box (5 mm foam board, open bottom)", 70, 335, 0, 200),
        ("wiring and fasteners", 200, 160, 0, 95)]
    deck = 138 if A else 100          # electronics deck centre height
    L = [
        ("VESC 6 MkVI", 110, 200, -40, (90 if cfg in ("A-VX3","A-Ult") else 100 if A else 92)+zs),
        ("3S 5200 hardcase drive pack", 380, 150, (25 if cfg in ("A-VXL", "A-Fiesta") else 0) if A else 35, {"A-VXL":88,"A-VX3":63,"A-Ult":63,"A-Fiesta":88}.get(cfg, 89)+zs),
        ("2S compute pack", 250, 150, -35, (deck+16 if A else 89)+zs),
        ("Jetson Orin Nano Super + fan + mount", 300, 175, 0, (160 if A else 125)+zs),
        ("powerboard, STM32, receiver, BNO085, encoder", 160, 120, 0, (150 if A else 115)+zs),
        ("electronics deck + standoffs", 150, 160, 0, deck+zs),
        ("D435i + bracket", 82, -20, 0, (200 if A else 170)+zs),
        ("camera mast (7075 tube)", 40, -20, 0, (165 if A else 135)+zs),
        ("front bumper: 55 mm EVA + plate", 90, -140, 0, 70+zs),
        ("signature box (foam board)", 120, 335, 0, 200),
        ("wiring and fasteners", 200, 160, 0, (120 if A else 100)+zs),
    ]
    return L
def structure(cfg, zs=0.0):
    return {
        "A-VXL": [("stock 6822 tub + trays", 280, 160, 0, 88+zs)],
        "A-VX3": [("Low-CG tub + trays (47 mm clearance)", 260, 160, 0, 68+zs)],
        "A-Ult": [("Low-CG tub + trays (47 mm clearance)", 260, 160, 0, 68+zs), ("Ultimate aluminium extras", 80, 160, 0, 80+zs)],
        "A-Fiesta": [("Fiesta tub + trays", 280, 160, 0, 88+zs)],
        "B-4mm": [("6061-T6 4 mm plate 310x180, 35% pocketed", 392, 160, 0, 74), ("Al brackets/standoffs copying tub bosses", 90, 160, 0, 92)],
        "B-opt": [("6061-T6 3 mm plate 310x180, 35% pocketed", 294, 160, 0, 73.5), ("Al brackets/standoffs copying tub bosses", 90, 160, 0, 92)],
        "B-3mm": [("6061-T6 3 mm plate 310x180, 35% pocketed", 294, 160, 0, 73.5), ("Al brackets/standoffs copying tub bosses", 90, 160, 0, 92)],
    }[cfg]
CFG = {
  "A-VXL":   dict(name="Config A: Slash 4x4 VXL HD 68386-4, stock 6822 tub", motor=262, zs=0, wheel_z=55, track_overall=296, tyre_w=66, length=568, gc=72),
  "A-VX3":   dict(name="Config A: Slash 4x4 VX3 68454-4, Low-CG tub", motor=250, zs=0, wheel_z=55, track_overall=296, tyre_w=66, length=568, gc=47),
  "A-Ult":   dict(name="Config A: Slash 4x4 Ultimate (LCG + Al parts)", motor=262, zs=0, wheel_z=55, track_overall=296, tyre_w=66, length=568, gc=47),
  "A-Fiesta":dict(name="Config A: Ford Fiesta ST Rally (same 4x4 platform)", motor=262, zs=-35, wheel_z=45, track_overall=281, tyre_w=45, length=535, gc=21, fiesta=True),
  "B-4mm":   dict(name="Config B: 6061 4 mm drop-in plate (alu tub v3) on Slash running gear", motor=262, zs=0, wheel_z=55, track_overall=296, tyre_w=66, length=568, gc=70),
  "B-opt":   dict(name="Config B optimised: 3 mm plate, low Jetson, 155 mm camera, +12 mm offset hexes", motor=262, zs=0, wheel_z=55, track_overall=320, tyre_w=66, length=568, gc=71),
  "B-3mm":   dict(name="Config B: 6061 3 mm plate (Report 3 spec) on Slash running gear", motor=262, zs=0, wheel_z=55, track_overall=296, tyre_w=66, length=568, gc=71),
}
def rollup(items):
    m = sum(i[1] for i in items)
    x = sum(i[1]*i[2] for i in items)/m; y = sum(i[1]*i[3] for i in items)/m; z = sum(i[1]*i[4] for i in items)/m
    return m, x, y, z
def roll_thr(t, h, slope_deg=0.0, roll_factor=0.90):
    """static lateral accel (g) at wheel lift on a cross-slope, downhill side; roll_factor ~ body-roll loss."""
    k = (t/(2*h))*roll_factor; s = math.tan(math.radians(slope_deg))
    return (k - s)/(1 + k*s)
res = {}
for key, c in CFG.items():
    items = base_slash(c["zs"], c["wheel_z"], c["motor"], c.get("fiesta", False)) + structure(key, c["zs"]) + kit(key, c["zs"])
    m, x, y, z = rollup(items)
    t = c["track_overall"] - c["tyre_w"]
    front = (WB - x)/WB
    r = dict(breakover_deg=math.degrees(2*math.atan(2*c["gc"]/WB)), name=c["name"], mass_kg=m/1000, x_cg=x, y_cg=y, h_cg=z, front_pct=100*front,
             t_contact=t, roll_g_flat=roll_thr(t, z), roll_g_10=roll_thr(t, z, 10), roll_g_15=roll_thr(t, z, 15),
             roll_g_report=c["track_overall"]/(2*z),
             max_slope_side_deg=math.degrees(math.atan(t/(2*z)*0.9)),
             brake_tip_g=x/z, accel_tip_g=(WB-x)/z,
             climb_limit_deg=math.degrees(math.atan((WB-x)/z)),
             descend_limit_deg=math.degrees(math.atan(x/z)),
             items=items)
    res[key] = r
# fit: length with bumper; 55 mm foam ahead of stock bumper vs replacing it
fit = {}
for key, c in CFG.items():
    L_ahead = c["length"] + 50
    L_replace = c["length"] + 50 - 25   # foam over a cut-down stock bumper (25 mm recovered) VERIFY
    fit[key] = dict(width=c["track_overall"], length_foam_ahead=L_ahead, length_foam_replace=L_replace,
                    ok_w=266.4 <= c["track_overall"] <= 325.6, margin_len_ahead=624.8-L_ahead)
if __name__ == "__main__":
    for k, r in res.items():
        print(f"{k:9s} m={r['mass_kg']:.2f} kg h={r['h_cg']:.1f} x={r['x_cg']:.0f} y={r['y_cg']:+.1f} F={r['front_pct']:.0f}% t={r['t_contact']:.0f} "
              f"roll flat {r['roll_g_flat']:.2f}g 10deg {r['roll_g_10']:.2f}g 15deg {r['roll_g_15']:.2f}g (report-style {r['roll_g_report']:.2f}g) side-slope tip {r['max_slope_side_deg']:.0f}deg climb {r['climb_limit_deg']:.0f} desc {r['descend_limit_deg']:.0f}")
    for k, f in fit.items(): print(k, f)
    json.dump({k: {kk: vv for kk, vv in r.items() if kk != 'items'} for k, r in res.items()}, open('/home/user/wc/results.json', 'w'), indent=1)
