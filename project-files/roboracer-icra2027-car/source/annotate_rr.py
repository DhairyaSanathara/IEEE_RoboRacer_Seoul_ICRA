"""Labelled picture of race car v1: what every main part is and why it is there.
python annotate_rr.py RACE_SCENE_PKL COMPS_PKL OUT.png [race|printed]"""
import sys, os, numpy as np, vtk
from PIL import Image, ImageDraw, ImageFont

SRC = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'render_rr.py')).read()
SRC = SRC[:SRC.index('render("rr_iso_front_left.png"')]
MODE = sys.argv[4] if len(sys.argv) > 4 else 'race'
sys.argv = [sys.argv[0], sys.argv[1], sys.argv[2], '/tmp', sys.argv[3]]
OUTPNG = sys.argv[4]
exec(SRC)                      # builds `actors`, `ga`, `scene`
LIFT = scene.get('lift', 0.0)

NEW, OLD = 'new', 'old'
# (view, kind, anchor in car frame mm, title, why)
LABELS = [
    # ---- front-left view ----
    ('fl', NEW, (225, -20, 40), 'F1  Front foam bumper (50 mm EVA)', 'Soft nose: the rules want a 5 cm soft front bumper'),
    ('fl', NEW, (166, 27, 54), 'M2  Front foam carrier (printed)', 'Holds the foam on the BFMC sponge holder, 2x M3'),
    ('fl', OLD, (150, 40, 47), 'BFMC sponge + sponge holder', 'Original front crash sponge, kept behind the foam'),
    ('fl', NEW, (130, 92, 60), 'W  85 x 35 mm off-road tyre', 'More grip and 10 mm more ground clearance on rough ground'),
    ('fl', NEW, (115.7, 88, 32), 'W  Printed rim on the stock hub', '12 mm hex + M3 nut, so no new axles are needed'),
    ('fl', OLD, (128, 32, 72), 'Front suspension + oil shocks (Atom)', 'Kept: absorbs bumps, keeps the tyres on the ground'),
    ('fl', OLD, (20, 52, 38), 'Battery 7.4 V 2S 5200 mAh', 'Main drive battery, low in the tub for a low centre of mass'),
    ('fl', NEW, (72, 58, 50), 'M6  Battery limiter (wheel cut-out)', 'Your part, trimmed so the bigger front wheel can steer'),
    ('fl', OLD, (110, 30, 98), 'STM32 Nucleo-F401RE', 'Low-level control: motor, servo and sensor timing'),
    ('fl', OLD, (66, 35, 125), 'Intel RealSense D435', 'Existing depth camera, kept as a backup or second view'),
    ('fl', NEW, (62, 25, 168), 'E1  ZED X Mini stereo camera', 'Main camera: depth + visual SLAM for 3D terrain'),
    ('fl', NEW, (48, 54, 192), 'M1  ZED mount + roll guards (printed)', 'Holds the ZED, guards protect it, pockets hold the side sensors'),
    ('fl', NEW, (62, 72, 172), 'E4  HC-SR04 ultrasonic, left side', 'Replaces LiDAR: side distance for walls and cars, read by the STM32'),
    ('fl', OLD, (-20, 40, 148), 'NVIDIA Jetson Orin Nano', 'Main computer: perception, planning, learned driver'),
    ('fl', OLD, (-70, 45, 100), 'Final Mount (Jetson deck)', 'Printed deck that carries all the electronics'),
    ('fl', NEW, (-131, 62, 190), 'M4  Rear roll hoop (printed)', 'Rollover protection; holds the e-stop and the 2 rear sensors'),
    ('fl', NEW, (-131, 5, 141), 'E2  22 mm mushroom e-stop', 'Rule: a physical emergency stop that cuts motor power'),
    ('fl', NEW, (-131, -29, 224), 'E3  Wireless e-stop receiver', 'Rule: officials can kill the car remotely'),
    ('fl', NEW, (-115.7, 92, 50), 'W  Rear wheel (same new tyre + rim)', '4WD: all four wheels driven'),
    # ---- rear-right view ----
    ('rr', NEW, (-178, 0, 40), 'F2  Rear foam bumper (32 mm EVA)', 'Rear bumper, at least as high as the front one'),
    ('rr', NEW, (-166, -28, 106), 'E4  2x HC-SR04 ultrasonic, rear', 'Sees cars and walls behind, e.g. when reversing out'),
    ('rr', NEW, (62, -72, 172), 'E4  HC-SR04 ultrasonic, right side', 'Right-side distance, same pocket as the left'),
    ('rr', NEW, (-153, -40, 50), 'M3  Rear bumper mount (printed)', 'Bolts to the tub with 2x M3x10, carries the rear foam'),
    ('rr', OLD, (-130, -50, 110), 'Rear body posts', 'Original posts; M4 slides over them, no drilling'),
    ('rr', OLD, (-40, -50, 55), 'BLDC drive motor', 'Drives all 4 wheels through the centre shaft'),
    ('rr', OLD, (-85, -40, 50), 'Rear gearbox cover', 'Protects the rear differential gears'),
    ('rr', OLD, (-30, -48, 95), 'UPS module + 3x 18650 cells', 'Separate clean power for the Jetson'),
    ('rr', NEW, (40, -95, 45), 'M5  PDB tray (wheel cut-out)', 'Your power board tray, trimmed for the bigger wheel'),
    ('rr', NEW, (40, -95, 63), 'M5b  PDB lid (wheel cut-out)', 'Same trim on the lid'),
    ('rr', OLD, (60, -50, 40), 'Steering servo (under the PDB tray)', 'Turns the front wheels'),
    ('rr', OLD, (0, -60, 26), 'Chassis plate (tub)', 'The BFMC chassis, kept exactly as it is'),
    ('rr', NEW, (-115.7, -92, 55), 'W  Off-road wheel', 'Same wheel on all 4 corners'),
]

PRINTED_LABELS = [
    ('fl', NEW, (166, 27, 54), 'M2  Front foam carrier', 'Holds the front foam bumper, 2x M3'),
    ('fl', OLD, (152, 38, 95), 'Sponge holder + front case holder', 'Front crash structure and front body mount'),
    ('fl', NEW, (115.7, 88, 32), 'W  Printed rim (x4)', 'Fits the stock 12 mm hex hub, PA-CF or PETG'),
    ('fl', OLD, (110, 55, 26), 'Chassis plate', 'Base of the car; everything bolts to it'),
    ('fl', NEW, (72, 42, 36), 'M6  Front battery limiter (cut-out)', 'Stops the battery sliding; trimmed for the big wheel'),
    ('fl', OLD, (94, 28, 70), 'STM32 supports', 'Stand-offs that lift the Nucleo board'),
    ('fl', OLD, (20, 57, 50), 'Battery holder', 'Holds the 2S battery low in the tub'),
    ('fl', NEW, (48, 54, 192), 'M1  ZED mount + roll guards', 'Camera mount, guards, left + right sensor pockets'),
    ('fl', NEW, (62, 69, 172), 'M1  Side ultrasonic pocket', 'HC-SR04 slides in from behind, no screws'),
    ('fl', OLD, (-30, 46, 118), 'Final Mount (Jetson deck)', 'Carries the Jetson, STM32, UPS and RealSense'),
    ('fl', NEW, (-131, 62, 190), 'M4  Rear roll hoop + e-stop plate', 'Slides over the rear posts; e-stop + receiver pad'),
    ('fl', OLD, (-65, 32, 40), 'Rear battery limiter', 'Rear battery stop, unchanged'),
    ('rr', NEW, (-153, -40, 50), 'M3  Rear bumper mount', 'Bolts to the chassis, carries the rear foam'),
    ('rr', NEW, (-160, -28, 106), 'M4  Rear ultrasonic pockets (x2)', 'Hang under the e-stop plate, face backwards'),
    ('rr', OLD, (-130, -48, 100), 'Rear case holders (body posts)', 'M4 slides over these, no drilling'),
    ('rr', OLD, (-122, 0, 72), 'Rear suspension pole connector', 'Ties the rear shock towers together'),
    ('rr', OLD, (-86, -38, 50), 'Rear gear cover + connectors', 'Covers the rear differential'),
    ('rr', NEW, (40, -95, 46), 'M5  PDB tray (cut-out)', 'Power board tray, trimmed for the big wheel'),
    ('rr', NEW, (40, -95, 63), 'M5b  PDB lid (cut-out)', 'Lid of the power board tray'),
    ('rr', OLD, (55, -52, 40), 'Servo fixing', 'Holds the steering servo'),
    ('rr', NEW, (62, -69, 172), 'M1  Right ultrasonic pocket', 'Same pocket, mirrored'),
    ('rr', NEW, (-115.7, -88, 32), 'W  Printed rim', 'Same rim on all 4 corners'),
]
if MODE == 'printed': LABELS = PRINTED_LABELS

def render_view(d, size=(1600, 1300), zoom=1.3):
    r = vtk.vtkRenderer(); r.SetBackground(1, 1, 1); r.SetBackground2(0.88, 0.9, 0.94); r.GradientBackgroundOn()
    for a in actors: r.AddActor(a)
    w = vtk.vtkRenderWindow(); w.SetOffScreenRendering(1); w.AddRenderer(r); w.SetSize(*size); w.SetMultiSamples(4)
    lk = vtk.vtkLightKit(); lk.AddLightsToRenderer(r)
    cam = r.GetActiveCamera(); f = np.array([0, 0, 90.0]); dd = np.array(d, float); dd /= np.linalg.norm(dd)
    cam.SetFocalPoint(*f); cam.SetPosition(*(f + dd * 1600)); cam.SetViewUp(0, 0, 1); cam.SetViewAngle(25)
    r.ResetCamera(); cam.Zoom(zoom); r.AddActor(ga); r.ResetCameraClippingRange(); w.Render()
    g = vtk.vtkWindowToImageFilter(); g.SetInput(w); g.Update()
    wr = vtk.vtkPNGWriter(); tmp = '/tmp/_ann_%d.png' % id(w); wr.SetFileName(tmp); wr.SetInputConnection(g.GetOutputPort()); wr.Write()
    c = vtk.vtkCoordinate(); c.SetCoordinateSystemToWorld(); P = {}
    for _, _, pt, _, _ in LABELS:
        c.SetValue(pt[0], pt[1], pt[2] + LIFT); x, y = c.GetComputedDoubleDisplayValue(r); P[pt] = (x, size[1] - y)
    return Image.open(tmp).convert('RGB'), P.get

FB = ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf', 25)
FR = ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf', 20)
FT = ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf', 44)
FS = ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf', 26)
COL = {NEW: (214, 96, 0), OLD: (90, 94, 104)}
LW, GAP = 680, 30      # label column width, gap

def panel(view, d, title):
    img, proj = render_view(d)
    W, H = img.size
    canvas = Image.new('RGB', (W + 2 * (LW + GAP), H + 70), (255, 255, 255))
    canvas.paste(img, (LW + GAP, 70))
    dr = ImageDraw.Draw(canvas)
    dr.text((LW + GAP + 20, 14), title, font=FS, fill=(40, 40, 50))
    items = []
    for v, kind, p, t, why in LABELS:
        if v != view: continue
        x, y = proj(p); items.append((kind, x + LW + GAP, y + 70, t, why))
    cx = LW + GAP + W / 2
    for side in ('L', 'R'):
        its = sorted([it for it in items if (it[1] < cx) == (side == 'L')], key=lambda it: it[2])
        n = len(its)
        if not n: continue
        step = min(96, (H - 40) / max(n, 1))
        y0 = 70 + (H - step * n) / 2 + step / 2
        for k, (kind, ax, ay, t, why) in enumerate(its):
            ly = y0 + k * step
            col = COL[kind]
            if side == 'L':
                tx = 18; ex = LW + 8
            else:
                tx = LW + GAP + W + GAP + 10; ex = tx - 14
            dr.line([(ex, ly), (ax, ay)], fill=col, width=3)
            dr.ellipse([ax - 7, ay - 7, ax + 7, ay + 7], fill=col, outline=(255, 255, 255), width=2)
            dr.text((tx, ly - 30), t, font=FB, fill=col)
            dr.text((tx, ly + 2), why, font=FR, fill=(55, 55, 62))
    return canvas

a = panel('fl', (0.9, 0.75, 0.6), 'View from the front-left')
b = panel('rr', (-0.85, -0.8, 0.6), 'View from the rear-right')
W = a.size[0]
head = 150
out = Image.new('RGB', (W, head + a.size[1] + b.size[1] + 60), (255, 255, 255))
dr = ImageDraw.Draw(out)
dr.text((30, 24), ('Odysiix race car v1 for IEEE RoboRacer (ICRA 2027): what each part is and why it is there' if MODE == 'race' else 'Race car v1, printed parts only: the chassis and every 3D-printed mount, no bought parts'), font=FT, fill=(25, 25, 35))
dr.rectangle([30, 96, 56, 122], fill=COL[NEW]); dr.text((66, 94), 'New for RoboRacer (printed, foam or bought)' if MODE == 'race' else 'New printed part for RoboRacer', font=FS, fill=COL[NEW])
dr.rectangle([720, 96, 746, 122], fill=COL[OLD]); dr.text((756, 94), 'Kept from the BFMC 2026 car, unchanged' if MODE == 'race' else 'BFMC 2026 printed part, kept as it is', font=FS, fill=COL[OLD])
out.paste(a, (0, head)); out.paste(b, (0, head + a.size[1] + 20))
out.save(OUTPNG, optimize=True)
print('wrote', OUTPNG, out.size)
