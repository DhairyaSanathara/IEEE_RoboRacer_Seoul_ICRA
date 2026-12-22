"""
2D general-arrangement drawing (DXF, opens in AutoCAD / Fusion / DraftSight / LibreCAD, Save As DWG)
plus a 3D DXF with one coloured MESH per part.

    python make_drawing.py OUTDIR
"""
import os, sys, math, datetime
import ezdxf
from ezdxf import colors
from ezdxf.enums import TextEntityAlignment
import cadquery as cq
from OCP.HLRBRep import HLRBRep_Algo, HLRBRep_HLRToShape
from OCP.HLRAlgo import HLRAlgo_Projector
from OCP.gp import gp_Ax2, gp_Pnt, gp_Dir

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import build_roboracer as B

OUT = sys.argv[1] if len(sys.argv) > 1 else B.OUT
comp = cq.Compound.makeCompound([B.solid_of(p["shape"]) for p in B.parts])
lo, hi = B.envelope()
L, W, H = hi[0] - lo[0], hi[1] - lo[1], hi[2] - lo[2]


def hlr(shape, view, xdir):
    algo = HLRBRep_Algo()
    algo.Add(shape.wrapped)
    algo.Projector(HLRAlgo_Projector(gp_Ax2(gp_Pnt(0, 0, 0), gp_Dir(*view), gp_Dir(*xdir))))
    algo.Update(); algo.Hide()
    h = HLRBRep_HLRToShape(algo)
    out = {"vis": [], "hid": []}
    for key, getters in (("vis", (h.VCompound, h.OutLineVCompound)), ("hid", (h.HCompound,))):
        for g in getters:
            s = g()
            if s is None or s.IsNull():
                continue
            for e in cq.Shape.cast(s).Edges():
                n = 2 if e.geomType() == "LINE" else max(4, min(48, int(e.Length() / 2)))
                pts = [e.positionAt(i / n) for i in range(n + 1)]
                out[key].append([(p.x, p.y) for p in pts])
    return out


doc = ezdxf.new("R2018", setup=True)
doc.units = ezdxf.units.MM
msp = doc.modelspace()
for name, col, lt in (("VISIBLE", colors.WHITE, "CONTINUOUS"), ("HIDDEN", 8, "HIDDEN"), ("DIM", colors.CYAN, "CONTINUOUS"),
                      ("RULE_ENVELOPE", colors.RED, "DASHED"), ("RULE_ZONE", colors.MAGENTA, "DASHED"), ("TEXT", 7, "CONTINUOUS"),
                      ("FRAME", colors.WHITE, "CONTINUOUS"), ("CENTER", colors.GREEN, "CENTER")):
    doc.layers.add(name, color=col, linetype=lt)
doc.header["$LTSCALE"] = 4

# view placement (third-angle): side view at origin, top view above it, front view to its right
SIDE = (0.0, 0.0)
TOP = (0.0, H + 260.0)
FRONT = (L / 2 + 320.0, 0.0)
views = {
    "SIDE VIEW (from right)": (SIDE, (0, -1, 0), (1, 0, 0), lambda x, y, z: (x, z)),
    "TOP VIEW": (TOP, (0, 0, 1), (1, 0, 0), lambda x, y, z: (x, y)),
    "FRONT VIEW": (FRONT, (1, 0, 0), (0, 1, 0), lambda x, y, z: (y, z)),
}
for title, (org, vdir, xdir, proj) in views.items():
    res = hlr(comp, vdir, xdir)
    for layer, key in (("VISIBLE", "vis"), ("HIDDEN", "hid")):
        for pl in res[key]:
            msp.add_lwpolyline([(org[0] + u, org[1] + v) for u, v in pl], dxfattribs={"layer": layer})
    msp.add_text(title, height=12, dxfattribs={"layer": "TEXT"}).set_placement(
        (org[0], org[1] - 60 if "TOP" not in title else org[1] - 175), align=TextEntityAlignment.BOTTOM_CENTER)

def P(view, x, y, z):
    org, _, _, proj = views[view]
    u, v = proj(x, y, z)
    return (org[0] + u, org[1] + v)

dimstyle = "EZDXF"
doc.dimstyles.get(dimstyle).dxf.dimtxt = 9
doc.dimstyles.get(dimstyle).dxf.dimasz = 7
for k, v in (("dimlfac", 1.0), ("dimdec", 0), ("dimexo", 3), ("dimexe", 3), ("dimgap", 2)):
    doc.dimstyles.get(dimstyle).dxf.set(k, v)
def dim(p1, p2, base, angle=0):
    d = msp.add_linear_dim(base=base, p1=p1, p2=p2, angle=angle, dimstyle=dimstyle, dxfattribs={"layer": "DIM"})
    d.render()

S = "SIDE VIEW (from right)"
# side: overall length, wheelbase, height, ground clearance, deck heights
dim(P(S, lo[0], 0, 0), P(S, hi[0], 0, 0), (0, -35))
dim(P(S, B.XR, 0, B.AXLE_Z), P(S, B.XF, 0, B.AXLE_Z), (0, -18))
dim(P(S, hi[0], 0, 0), P(S, hi[0], 0, hi[2]), (hi[0] + 40, 0), angle=90)
dim(P(S, hi[0], 0, 0), P(S, hi[0], 0, B.DECK2_Z), (hi[0] + 20, 0), angle=90)
dim(P(S, lo[0], 0, 0), P(S, lo[0], 0, B.SIG["z0"]), (lo[0] - 20, 0), angle=90)
dim(P(S, lo[0], 0, B.SIG["z0"]), P(S, lo[0], 0, B.SIG["z1"]), (lo[0] - 20, 0), angle=90)
dim(P(S, 0, 0, 0), P(S, 0, 0, B.PLATE_Z - 4), (20, 0), angle=90)
# side: rule envelopes
for z, lab in ((400, "MAX HEIGHT 400 (VTC 2026)"),):
    msp.add_line(P(S, lo[0] - 30, 0, z), P(S, hi[0] + 30, 0, z), dxfattribs={"layer": "RULE_ENVELOPE"})
    msp.add_text(lab, height=7, dxfattribs={"layer": "RULE_ENVELOPE"}).set_placement(P(S, lo[0] - 30, 0, z + 5))
for z in (100, 300):
    msp.add_line(P(S, lo[0] - 60, 0, z), P(S, lo[0] + 130, 0, z), dxfattribs={"layer": "RULE_ZONE"})
msp.add_text("LiDAR SIGNATURE BAND 100-300 (>=120x120 at every level)", height=6, dxfattribs={"layer": "RULE_ZONE"}).set_placement(
    P(S, lo[0] - 60, 0, 310))
msp.add_line(P(S, lo[0] - 30, 0, 0), P(S, hi[0] + 30, 0, 0), dxfattribs={"layer": "CENTER"})
# top: width, track, transmitter spot, length band
T = "TOP VIEW"
dim(P(T, hi[0], lo[1], 0), P(T, hi[0], hi[1], 0), (hi[0] + 45, 0), angle=90)
dim(P(T, B.XF, -B.YW, 0), P(T, B.XF, B.YW, 0), (B.XF + 20, 0), angle=90)
dim(P(T, 65, -40, 0), P(T, 185, -40, 0), (0, TOP[1] - 60))
for (a, b) in (((65, -40), (185, -40)), ((185, -40), (185, 40)), ((185, 40), (65, 40)), ((65, 40), (65, -40))):
    msp.add_line(P(T, *a, 0), P(T, *b, 0), dxfattribs={"layer": "RULE_ZONE"})
msp.add_text("TRANSMITTER SPOT 80x120, KEEP CLEAR ABOVE", height=6, dxfattribs={"layer": "RULE_ZONE"}).set_placement(P(T, 65, 45, 0))
for x0, x1, y0, y1, lab in ((lo[0], lo[0] + 625, -326 / 2, 326 / 2, "MAX ENVELOPE 625 x 326 (VTC 2026: 568 +/-10%, 296 +/-10%)"),
                            (lo[0], lo[0] + 511, -266 / 2, 266 / 2, "MIN ENVELOPE 511 x 266")):
    pts = [P(T, x0, y0, 0), P(T, x1, y0, 0), P(T, x1, y1, 0), P(T, x0, y1, 0)]
    msp.add_lwpolyline(pts, close=True, dxfattribs={"layer": "RULE_ENVELOPE"})
    msp.add_text(lab, height=6, dxfattribs={"layer": "RULE_ENVELOPE"}).set_placement((pts[3][0], pts[3][1] + 4))
# front: width, track, height
F = "FRONT VIEW"
dim(P(F, 0, lo[1], 0), P(F, 0, hi[1], 0), (0, FRONT[1] - 35))
dim(P(F, 0, -B.YW, B.AXLE_Z), P(F, 0, B.YW, B.AXLE_Z), (0, FRONT[1] - 18))
dim(P(F, 0, hi[1], 0), P(F, 0, hi[1], hi[2]), (FRONT[0] + hi[1] + 30, 0), angle=90)

# notes / change table / rule table / title block (to the right)
NX, NY = FRONT[0] + 260, TOP[1] + 200
lines = [
    "ROBORACER ICRA 2027 (SEOUL) CAR  -  TEAM ODYSIIX",
    "Adapted from the BFMC 2026 car (Final Assembly, team Odysiix)",
    "",
    "KEY CHANGES vs BFMC CAR",
    "1  Chassis 1/10 4WD off-road (WB 325, track 255, tyre 110): BFMC WB 231 / track 150 / tyre 64",
    "   is below every RoboRacer size band (min length 454-511, min width 238-266).",
    "2  Ground clearance 34 mm + 4 mm skid plate, long-travel shocks: non-planar track, ramps, turf.",
    "3  Soft 60 mm foam front bumper + rear bumper (rule: soft, >= 5 cm, must not fall off).",
    "4  3D LiDAR on a 10 mm alu roll hoop + stereo camera pitched 12 deg down (3D visual SLAM).",
    "5  VESC with IMU replaces BFMC motor driver; extra IMU near CoG; 4S hard-case LiPo low in tub.",
    "6  Wireless e-stop receiver + red on-board e-stop; status LED bar.",
    "7  LiDAR signature box 120x120x200 at rear (100-300 above ground) and 80x120 transmitter spot.",
    "8  Vented splash cover over electronics (turf, dust). BFMC compute board kept.",
    "",
    "RULE CHECK  (ICRA 2027 vehicle rules NOT published as of 30 Nov 2026; checked",
    "against ICRA 2025 rules + VTC 2026 draft; re-check when COMP 4 website opens)",
    f"Length {L:.0f}   band 511-625 (VTC) / 454-654 (ICRA25)   OK",
    f"Width  {W:.0f}   band 266-326 (VTC) / 238-341 (ICRA25)   OK",
    f"Height {H:.0f}   max 400 (VTC)                          OK",
    "Mass   est. 3.6-4.2 kg   max 5 kg (VTC)                     CHECK ON SCALE",
    "Front bumper soft 60 mm (>= 50)                             OK",
    "LiDAR signature 120x120, 100-300                            OK (2D-race rule)",
    "Transmitter spot 80x120 front half, clear above             OK (2D-race rule)",
    "Drive battery 4S max                                        OK",
    "LiDAR <= 40 Hz scan, ang. res. rule                          VERIFY for 3D LiDAR",
    "Remote kill switch                                          OK",
    "Platform: ICRA 2027 names 'RoboRacer-Max' (1/5, WB 480)     UNCONFIRMED - may be mandatory",
    "",
    "All dimensions mm. Third-angle projection. Origin: ground, mid-wheelbase.",
    "Layers: VISIBLE, HIDDEN, DIM, RULE_ENVELOPE, RULE_ZONE, TEXT.",
    f"Generated {datetime.date.today().isoformat()} from build_roboracer.py (parametric; edit and re-run).",
]
for i, t in enumerate(lines):
    msp.add_text(t, height=8 if i else 12, dxfattribs={"layer": "TEXT"}).set_placement((NX, NY - i * 14))
# frame + title block
x0, y0 = lo[0] - 140, -170
x1, y1 = NX + 780, TOP[1] + hi[1] + 260
msp.add_lwpolyline([(x0, y0), (x1, y0), (x1, y1), (x0, y1)], close=True, dxfattribs={"layer": "FRAME", "const_width": 2})
tb = [(x1 - 420, y0), (x1, y0), (x1, y0 + 90), (x1 - 420, y0 + 90)]
msp.add_lwpolyline(tb, close=True, dxfattribs={"layer": "FRAME"})
for i, t in enumerate(["ODYSIIX  -  ROBORACER ICRA 2027 CAR", "GENERAL ARRANGEMENT  rev A",
                       "Units mm   Scale 1:1 (model space)   Sheet 1/1", "Source: build_roboracer.py + BFMC 2026 Final Assembly"]):
    msp.add_text(t, height=13 if i == 0 else 9, dxfattribs={"layer": "TEXT"}).set_placement((x1 - 410, y0 + 68 - i * 20))
doc.saveas(os.path.join(OUT, "RoboRacer_ICRA2027_GA_drawing.dxf"))
print("2D drawing written", L, W, H)

# ---------------- 3D DXF: one MESH per part ----------------
d3 = ezdxf.new("R2018"); d3.units = ezdxf.units.MM; m3 = d3.modelspace()
for p in B.parts:
    lay = p["ptype"][:60]
    if lay not in d3.layers:
        d3.layers.add(lay)
    v, t = B.solid_of(p["shape"]).tessellate(0.4, 0.5)
    mesh = m3.add_mesh(dxfattribs={"layer": lay})
    mesh.rgb = tuple(int(c * 255) for c in p["color"])
    with mesh.edit_data() as md:
        md.vertices = [(q.x, q.y, q.z) for q in v]
        md.faces = [tuple(f) for f in t]
d3.saveas(os.path.join(OUT, "RoboRacer_ICRA2027_3D_model.dxf"))
print("3D dxf written")
