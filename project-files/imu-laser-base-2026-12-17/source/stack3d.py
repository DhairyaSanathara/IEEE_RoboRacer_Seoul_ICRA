"""3D STEP of the IMU base stack on the bracket (reference), from the same numbers as imu_base.py."""
import sys, os, math, importlib.util
import cadquery as cq
OUT = sys.argv[1]
spec = importlib.util.spec_from_file_location('ib', os.path.join(os.path.dirname(__file__), 'imu_base.py'))
sys.argv = [sys.argv[0], os.path.join(OUT, '_tmp')]; ib = importlib.util.module_from_spec(spec); spec.loader.exec_module(ib)
T = ib.T
def plate(part, z):
    wp = None
    out = part['cut'][0]
    w = cq.Workplane('XY').workplane(offset=z).polyline(out[1]).close().extrude(T)
    for e in part['cut'][1:]:
        if e[0] == 'circle':
            w = w.cut(cq.Workplane('XY').workplane(offset=z).center(e[1], e[2]).circle(e[3]/2).extrude(T))
        else:
            w = w.cut(cq.Workplane('XY').workplane(offset=z).polyline(e[1]).close().extrude(T))
    return w
P = {p['id']: p for p in ib.parts}
asm = cq.Assembly()
BR_T = 2.0
br = cq.Workplane('XY').workplane(offset=-BR_T).center(0, -4).rect(ib.BR_W, 42).extrude(BR_T)
for x, y in ib.BR_HOLES: br = br.cut(cq.Workplane('XY').workplane(offset=-BR_T).center(x, y).circle(1.65).extrude(BR_T))
br = br.cut(cq.Workplane('XY').workplane(offset=-BR_T).center(0.15, 0).rect(5.9, 23).extrude(BR_T))
asm.add(br, name='bracket_REFERENCE', color=cq.Color(0.25, 0.35, 0.3))
cols = [cq.Color(0.75, 0.88, 0.95, 0.6)]*4
for i, pid in enumerate(['P1', 'P2a', 'P2b', 'P3']):
    asm.add(plate(P[pid], i*T), name=pid, color=cols[i])
imu = cq.Workplane('XY').workplane(offset=4*T).rect(ib.IMU_W, ib.IMU_L).extrude(1.57)
for sx in (-1, 1):
    for sy in (-1, 1): imu = imu.cut(cq.Workplane('XY').workplane(offset=4*T).center(sx*ib.IMU_HX, sy*ib.IMU_HY).circle(1.25).extrude(1.6))
imu = imu.union(cq.Workplane('XY').workplane(offset=4*T+1.57).center(0, 0.8).rect(3.8, 5.2).extrude(1.2))
asm.add(imu, name='IMU_BNO085_Adafruit4754', color=cq.Color(0.1, 0.2, 0.6))
# screws (simple): bracket button heads on P1, deck screw heads on P3, IMU screw heads
def screw(x, y, z, d, hd, hh, L):
    return cq.Workplane('XY').workplane(offset=z).center(x, y).circle(hd/2).extrude(hh).union(
        cq.Workplane('XY').workplane(offset=z - L).center(x, y).circle(d/2).extrude(L))
for k, (x, y) in enumerate(ib.BR_HOLES): asm.add(screw(x, y, T, 3, 5.7, 1.65, 10), name='M3x10_button_bracket_%d' % k, color=cq.Color(0.6, 0.6, 0.6))
for k, (x, y) in enumerate(ib.DS): asm.add(screw(x, y, 4*T, 3, 5.5, 3.0, 10), name='M3x10_SHCS_deck_%d' % k, color=cq.Color(0.2, 0.2, 0.2))
for k, (sx, sy) in enumerate([(-1, -1), (-1, 1), (1, -1), (1, 1)]):
    asm.add(screw(sx*ib.IMU_HX, sy*ib.IMU_HY, 4*T+1.57, 2.5, 4.4, 1.4, 6), name='M2.5x6_%d' % k, color=cq.Color(0.6, 0.6, 0.6))
asm.save(os.path.join(OUT, 'RR27_IMU_base_stack_on_bracket.step'))
# STL per element for the preview
import json
os.makedirs(os.path.join(OUT, '_stl'), exist_ok=True)
for ch in asm.children:
    cq.exporters.export(cq.Workplane().add(ch.obj.val() if hasattr(ch.obj, 'val') else ch.obj), os.path.join(OUT, '_stl', ch.name + '.stl'), tolerance=0.05)
print('ok')
