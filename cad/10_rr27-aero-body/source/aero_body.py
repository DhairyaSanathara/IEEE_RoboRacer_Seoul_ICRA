"""RR27 aero body shell - outer mould lines (OML) for the ICRA 2027 RoboRacer car.

Car frame (same as cad/08 assembly): origin on the ground at mid-wheelbase, x forward, y left, z up, mm.
Every surface is defined by cross-sections in the YZ plane at stations x, lofted (smooth, not ruled).
Edit the station tables below and re-run:  python3 aero_body.py <outdir>

Section shape: superellipse with separate top / bottom half-widths (tumblehome) and separate top / bottom
exponents (flat floor = high bottom exponent). Station tuple:
    (x, wb, wt, zb, zt, nt, nb[, p])   wb/wt = half-width at bottom/top shoulder, zb/zt = bottom/top, nt/nb exponents,
                                       p = width-blend power (default 1 = linear tumblehome)
"""
import math, sys, os, json
import cadquery as cq

# ------------------------------------------------------------------ controlling constants (see spec sheet)
LENS_X, LENS_Z = 126.0, 211.0          # D435i front glass plane x and optical-centre height (cad/08 placement)
FOV_DOWN_DEG = 34.0                    # keep-out lower ray: 29 deg (half of 58 deg depth VFOV) + 2 deg pitch-down allowance + 3 deg margin
                                       # (more pitch-down sees the stock front shock tower top at x 187 z 152 - a chassis limit, not a body one)
FOV_HALF_H_DEG = 46.5                  # 43.5 deg (half of 87 deg depth HFOV) + 3 deg margin
SHELL_T = 0.5                          # vacuum-formed polycarbonate, mm (0.5 mm sheet; mass budget 150 g for the whole body)
POD_T = 1.6                            # printed camera pod wall, mm

# ------------------------------------------------------------------ main body: nose cone + cowl + cover + rear deck
# Nose top stays >= 5 mm under the camera keep-out lower ray (z = 198.5 - tan(34)*(x-126.5)); between the front wheels the
# lower body is held to |y| <= 70 (steered tyre at 25 deg lock + 35 mm bump reaches |y| ~ 82, 10+ mm clearance).
MAIN = [
    #   x     wb    wt    zb    zt   nt   nb
    (258.0, 54.0, 44.0, 40.0, 94.0, 2.6, 6.0),    # nose face (foam bumper bonds ahead of this)
    (245.0, 60.0, 50.0, 40.0, 104.0, 2.8, 6.0),
    (228.0, 66.0, 58.0, 54.0, 118.0, 3.0, 6.0),   # chin rises: front arms / links / tower run UNDER the high nose
    (210.0, 76.0, 70.0, 92.0, 134.0, 3.0, 4.0),
    (190.0, 78.0, 94.0, 100.0, 155.0, 5.0, 8.0, 3.0),  # high nose underside z 100; narrow at tyre height, wide only at the tower top (152 + 3)
    (170.0, 80.0, 94.0, 100.0, 163.0, 4.6, 8.0, 2.5),  # front shock tower (top z 152, |y| 82) inside the cowl
    (140.0, 80.0, 92.0, 100.0, 167.0, 3.6, 8.0),
    (112.0, 75.0, 92.0, 100.0, 170.0, 3.6, 4.0),
    (100.0, 88.0, 94.0, 72.0, 173.0, 3.8, 5.0),   # body drops to the floor line behind the front tyres
    (80.0, 92.0, 95.0, 46.0, 175.0, 3.8, 6.0),    # Jetson zone (Jetson |y| up to 86, fan top z 160 + 15 mm air)
    (25.0, 96.0, 96.0, 46.0, 178.0, 4.0, 6.0),
    (-10.0, 94.0, 94.0, 46.0, 178.0, 4.0, 6.0),
    (-37.0, 92.0, 90.0, 46.0, 176.0, 3.8, 6.0),   # Kamm base; tail butts 5 mm into the signature box front face (box stays exposed)
]

# ------------------------------------------------------------------ side pods (left; right is mirrored). y measured from car centre.
# Lofted separately and unioned with the main body. Inlet at the front face (duct: left -> VESC box, right -> motor).
POD_YC = 108.0
PODS = [
    #   x     wb    wt    zb    zt   nt   nb   (wb/wt are half-widths about POD_YC)
    (78.0, 14.0, 10.0, 52.0, 86.0, 2.4, 4.0),
    (66.0, 24.0, 18.0, 47.0, 100.0, 2.8, 6.0),
    (30.0, 27.0, 22.0, 46.0, 106.0, 3.0, 6.0),
    (-40.0, 27.0, 22.0, 46.0, 106.0, 3.0, 6.0),
    (-80.0, 22.0, 17.0, 48.0, 98.0, 2.8, 6.0),
    (-93.0, 14.0, 10.0, 52.0, 88.0, 2.4, 4.0),
]

# ------------------------------------------------------------------ camera pod (both D435i side by side, glass flush at x 126)
CAMPOD = [
    #   x     wb    wt    zb    zt   nt   nb      (rev B: ONE forward D435i on the centreline; rim flush with its glass at x 126)
    (126.0, 52.0, 52.0, 196.5, 226.5, 6.0, 6.0),
    (123.0, 56.0, 56.0, 193.5, 229.5, 6.0, 6.0),
    (116.0, 58.0, 58.0, 192.0, 231.0, 6.0, 6.0),   # max section 116 x 39 (camera 90 + right-angle USB-C plug + walls)
    (95.0, 58.0, 58.0, 192.0, 231.0, 6.0, 6.0),
    (55.0, 52.0, 52.0, 194.5, 228.5, 5.0, 5.0),
    (18.0, 42.0, 42.0, 201.0, 222.0, 4.0, 4.0),     # tail: 11.7 deg plan taper, 4 deg top/bottom taper; base 84 x 21
]
# cameras: (name, glass-plane x, centre y, centre z, look direction +1 forward / -1 rearward)
CAMS = [('front', 126.0, 0.0, 211.0, +1), ('rear', -158.5, 0.0, 230.0, -1)]
CAM_WIN_Y = (0.0,)                                      # front pod window centre(s)
REAR_CAM = dict(x_glass=-158.5, y=0.0, z=230.0)         # rear D435i looks back through a window in the signature box rear face
URM37_Z = (110.0, 162.0)                                # URM37 moved below the rear camera window

# ------------------------------------------------------------------ pylon: NACA 0025, chord 70, carries both USB-C cables
PYLON = dict(x_le=115.0, chord=70.0, tc=0.25, z0=160.0, z1=196.0)   # carries the front camera USB-C lead

# ------------------------------------------------------------------ Jetson ram scoop (feeds the 40 mm fan from above)
SCOOP = [
    #   x     half-w  z_top over cover
    (84.0, 22.0, 189.0),   # inlet lip, 44 x ~14 mm open area ~ 6 cm^2 (pod bottom is at z 192)
    (60.0, 23.0, 189.0),
    (20.0, 20.0, 182.0),
    (-8.0, 12.0, 178.0),
]
SCOOP_YC = 46.0            # fan centre y (cad/08: fan y 26..66)

# ------------------------------------------------------------------ signature box (rule: 120 x 120 outside, walls cover z 100-300)
BOX = dict(x0=-158.0, x1=-32.0, hw=63.0, z0=91.0, z1=311.0, r_edge=3.0)    # 126 x 126 per design-lead package (2 x 3 mm margin on 120)


def sec_pts(st, yc=0.0, npts=72):
    x, wb, wt, zb, zt, nt, nb = st[:7]
    p = st[7] if len(st) > 7 else 1.0      # width-blend power: >1 keeps the section narrow low and wide only near the top
    zm, h = (zb + zt) / 2.0, (zt - zb) / 2.0
    pts = []
    for i in range(npts):
        th = 2 * math.pi * i / npts
        c, s = math.cos(th), math.sin(th)
        n = nt if s >= 0 else nb
        u = math.copysign(abs(c) ** (2.0 / n), c)
        v = math.copysign(abs(s) ** (2.0 / n), s)
        w = wb + (wt - wb) * ((v + 1) / 2.0) ** p
        pts.append((x, yc + w * u, zm + h * v))
    return pts


def wire(pts):
    return cq.Wire.assembleEdges([cq.Edge.makeSpline([cq.Vector(*p) for p in pts], periodic=True)])


def loft(stations, yc=0.0):
    return cq.Solid.makeLoft([wire(sec_pts(s, yc)) for s in stations], False)


def naca_pts(x_le, chord, tc, n=40):
    pts = []
    for i in range(n + 1):
        b = math.pi * i / n
        xc = (1 - math.cos(b)) / 2
        yt = 5 * tc * (0.2969 * math.sqrt(xc) - 0.1260 * xc - 0.3516 * xc ** 2 + 0.2843 * xc ** 3 - 0.1036 * xc ** 4)
        pts.append((x_le - xc * chord, yt * chord))
    up = pts
    lo = [(x, -y) for x, y in reversed(pts[1:-1])]
    return up + lo


def build():
    S = {}
    main = loft(MAIN)
    podL = loft(PODS, POD_YC)
    podR = podL.mirror('XZ')
    body = main.fuse(podL).fuse(podR).clean()
    # Jetson scoop
    sc = []
    for x, hw, zt in SCOOP:
        sc.append((x, hw, hw, 160.0, zt, 6.0, 6.0))
    scoop = loft(sc, SCOOP_YC)
    body = body.fuse(scoop).clean()
    # inlet opening of the scoop: a 40 x 13 pocket 30 mm deep from the lip (flow path continues to the fan plenum in SW)
    inlet = cq.Solid.makeBox(30.0, 40.0, 12.0, cq.Vector(84.0 - 30.0 + 0.5, SCOOP_YC - 20.0, 176.0))
    body = body.cut(inlet).clean()
    S['RR27_AERO_01_main_body_OML'] = body

    # camera pod with two windows (the camera glass sits flush in the window, the window rim stays behind the glass plane)
    cp = loft(CAMPOD)
    for yc in CAM_WIN_Y:
        win = (cq.Workplane('YZ', origin=(LENS_X - 30.0, 0, 0)).center(yc, LENS_Z)
               .slot2D(90.6, 25.6, 0).extrude(40.0)).val()
        cp = cp.cut(win)
    S['RR27_AERO_02_camera_pod_OML'] = cp.clean()

    # pylon
    p = PYLON
    pyl = (cq.Workplane('XY', origin=(0, 0, p['z0'])).polyline(naca_pts(p['x_le'], p['chord'], p['tc'])).close()
           .extrude(p['z1'] - p['z0'])).val()
    S['RR27_AERO_03_pylon_NACA0025'] = pyl

    # signature box reference outline (vertical edges r10) + forebody nose cap
    b = BOX
    box = (cq.Workplane('XY', origin=(0, 0, b['z0'])).center((b['x0'] + b['x1']) / 2, 0)
           .rect(b['x1'] - b['x0'], 2 * b['hw']).extrude(b['z1'] - b['z0']).edges('|Z').fillet(b['r_edge'])).val()
    rw = (cq.Workplane('YZ', origin=(b['x0'] - 1.0, 0, 0)).center(REAR_CAM['y'], REAR_CAM['z'])
          .slot2D(90.6, 25.6, 0).extrude(30.0)).val()
    S['RR27_AERO_04_signature_box_OML_reference'] = box.cut(rw)
    return S


def cone_solid(length=260.0):
    """Camera keep-outs: depth frustum of each D435i (lower ray FOV_DOWN_DEG, upper 32 deg, sides FOV_HALF_H_DEG), from its glass edges."""
    out = None
    tl = math.tan(math.radians(FOV_DOWN_DEG)); tu = math.tan(math.radians(32.0)); th = math.tan(math.radians(FOV_HALF_H_DEG))
    for name, x0, yc, zc, sx in CAMS:
        d = length; x0 = x0 + 0.5 * sx
        p0 = [(x0, yc - 45, zc - 12.5), (x0, yc + 45, zc - 12.5), (x0, yc + 45, zc + 12.5), (x0, yc - 45, zc + 12.5)]
        p1 = [(x0 + sx * d, yc - 45 - th * d, zc - 12.5 - tl * d), (x0 + sx * d, yc + 45 + th * d, zc - 12.5 - tl * d),
              (x0 + sx * d, yc + 45 + th * d, zc + 12.5 + tu * d), (x0 + sx * d, yc - 45 - th * d, zc + 12.5 + tu * d)]
        w0 = cq.Wire.makePolygon([cq.Vector(*p) for p in p0], close=True)
        w1 = cq.Wire.makePolygon([cq.Vector(*p) for p in p1], close=True)
        f = cq.Solid.makeLoft([w0, w1], True)
        out = f if out is None else out.fuse(f)
    return out


if __name__ == '__main__':
    od = sys.argv[1] if len(sys.argv) > 1 else 'out'
    os.makedirs(od, exist_ok=True)
    S = build()
    asm = cq.Assembly(name='RR27_aero_body')
    col = {'01': (0.86, 0.87, 0.88), '02': (0.20, 0.22, 0.25), '03': (0.20, 0.22, 0.25), '04': (0.96, 0.62, 0.10)}
    info = {}
    for k, s in S.items():
        cq.exporters.export(cq.Workplane().add(s), os.path.join(od, k + '.step'))
        asm.add(s, name=k, color=cq.Color(*col[k.split('_')[2]]))
        bb = s.BoundingBox()
        info[k] = dict(volume_cm3=round(s.Volume() / 1e3, 1), area_cm2=round(s.Area() / 1e2, 1),
                       bbox=[round(v, 1) for v in (bb.xmin, bb.ymin, bb.zmin, bb.xmax, bb.ymax, bb.zmax)])
    asm.save(os.path.join(od, 'RR27_aero_body_ALL.step'))
    cq.exporters.export(cq.Workplane().add(cone_solid()), os.path.join(od, 'RR27_AERO_90_camera_keepout_REFERENCE.step'))
    json.dump(info, open(os.path.join(od, 'body_info.json'), 'w'), indent=1)
    print(json.dumps(info, indent=1))
