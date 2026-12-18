"""RR27 aluminium vs carbon fibre comparison, part by part, on the load cases of calc.py (16 Dec 2026).
Run: python matcmp.py  (prints the tables; mk_mat.py builds the PDF/xlsx).  Units N, mm, MPa, g."""
import math
import calc as C

G = 9.81
M_CAR = C.V['m_car'] * 1000          # g nominal
CG_Z = C.V['h_cg']
TRACK = C.V['track']

# ------------------------------------------------------------------ materials
# E, G12 GPa; rho g/cc; sy = yield (metal) or ultimate (CF, brittle: no yield) MPa; s45 = strength 45 deg to the weave;
# fat = allowable for repeated load (1e7 cycles); elong %; k W/mK; tmax C; cost_kg Rs/kg (metal) or cost_m2 Rs/m2 per mm (CF)
MATS = {
 'Al6061': dict(name='Aluminium 6061-T6', E=69.0, E45=69.0, G=26.0, rho=2.70, s=276, s45=276, fat=96, elong=12, k=167, tmax=150, tap=True,
                cost='~Rs 400-550/kg sheet + Rs 300-800 laser/waterjet per part (India, EST)', brittle=False,
                src='ASM data: yield 276, UTS 310, fatigue 96 MPa (5e8, R=-1), E 68.9 GPa'),
 'Al7075': dict(name='Aluminium 7075-T6', E=71.7, E45=71.7, G=26.9, rho=2.81, s=503, s45=503, fat=159, elong=11, k=130, tmax=120, tap=True,
                cost='~Rs 900-1,400/kg (fewer stockists) + cutting (EST)', brittle=False,
                src='ASM data: yield 503, UTS 572, fatigue 159 MPa, E 71.7 GPa'),
 'CF090': dict(name='CF plate, 3K twill 0/90 only (typical cheap sheet)', E=50.0, E45=15.0, G=4.5, rho=1.50, s=600, s45=150, fat=300, elong=1.2, k=5, tmax=80, tap=False,
               cost='Rs 10,900 per 300x200x3 sheet imported (cart2india, Dec 2026); IndiaMART local makers cheaper, quote needed', brittle=True,
               src='Typical woven 0/90 epoxy laminate: E 45-55 along fibres, ~12-18 GPa and ~120-180 MPa at 45 deg, G12 ~4-5 GPa. Tg ~80-120 C'),
 'CFQI': dict(name='CF plate, quasi-isotropic (0/90 + +/-45 plies)', E=47.4, E45=27.1, G=17.0, rho=1.47, s=644, s45=443, fat=320, elong=3.9, k=5, tmax=80, tap=False,
              cost='Easy Composites UK high-strength sheet; import, similar or higher price', brittle=True,
              src='Easy Composites "High Strength Carbon Sheet" TDS (3 mm): 644 MPa / 47.4 GPa at 0/90, 443 MPa / 27.1 GPa at 45 deg, 1.47 g/cc, Tg 80 C. G12 estimated for QI'),
}

# ------------------------------------------------------------------ parts (area from the CAD volume / thickness, design-lead massdump)
import json
D = {r['name']: r for r in json.load(open('/mnt/project-files/design-lead-package-2026-12-16/source/massdump.json'))['rows'] if r['grp'] == 'ours'}
def area(name, rho_cad, t_cad):
    return D[name]['m'] / rho_cad * 1000 / t_cad   # mm2

A01 = area('CP01', 1.55, 3.0); A02 = area('CP02', 1.55, 2.5); A08 = area('CP08', 1.55, 3.0)
A11a = area('CP11a', 1.55, 2.0); A11b = area('CP11b', 1.55, 2.0); A06 = area('CP06', 1.55, 2.0); A15 = area('CP15', 1.55, 3.0)

M_SPRUNG = 4200.0  # g, car minus ~0.8 kg unsprung (EST)

def sandwich(E1, t1, E2, t2, w1=80.0, w2=60.0, d=60.0, g=45.0):
    """CP01 + CP02 joined by the posts act as one beam over the wheelbase. Uniform sprung load at g. Returns (stress CP01, stress CP02) MPa."""
    Mb = M_SPRUNG / 1000 * g * G * C.V['wb'] / 8
    A1, A2 = w1 * t1, w2 * t2
    ybar = (E2 * A2 * d) / (E1 * A1 + E2 * A2)         # from CP01 mid-plane
    EI = E1 * (A1 * ybar ** 2 + w1 * t1 ** 3 / 12) + E2 * (A2 * (d - ybar) ** 2 + w2 * t2 ** 3 / 12)
    return Mb * E1 * (ybar + t1 / 2) / EI, Mb * E2 * (d - ybar + t2 / 2) / EI, Mb

def strike_treq(s, F=None, span=124.0, w=80.0):
    F = F or C.A_B * 5.0 * G
    M = F * span / 4
    return math.sqrt(6 * M / (w * s)), M

# option list per part: (key, mat, t mm)
OPTS = {
 'CP01': [('6061 x 4', 'Al6061', 4.0), ('6061 x 3', 'Al6061', 3.0), ('7075 x 3', 'Al7075', 3.0), ('CF 0/90 x 3', 'CF090', 3.0), ('CF QI x 3', 'CFQI', 3.0)],
 'CP02': [('6061 x 2', 'Al6061', 2.0), ('6061 x 2.5', 'Al6061', 2.5), ('CF 0/90 x 2.5', 'CF090', 2.5), ('CF QI x 2.5', 'CFQI', 2.5)],
 'CP08': [('6061 x 2', 'Al6061', 2.0), ('6061 x 3', 'Al6061', 3.0), ('CF 0/90 x 3', 'CF090', 3.0), ('CF QI x 3', 'CFQI', 3.0)],
 'CP11ab': [('6061 x 1.5', 'Al6061', 1.5), ('CF 0/90 x 2', 'CF090', 2.0)],
 'CP06': [('6061 x 1.5', 'Al6061', 1.5), ('CF 0/90 x 2', 'CF090', 2.0)],
}
ZPOS = {'CP01': 28, 'CP02': 87, 'CP08': 101, 'CP11ab': 198, 'CP06': 56}
AREA = {'CP01': A01, 'CP02': A02, 'CP08': A08, 'CP11ab': A11a + A11b, 'CP06': A06}

def plate_rows():
    rows = []
    ref = {'CP01': ('CF090', 3.0), 'CP02': ('CF090', 2.5), 'CP08': ('CF090', 3.0), 'CP11ab': ('CF090', 2.0), 'CP06': ('CF090', 2.0)}
    for part, opts in OPTS.items():
        rm, rt = ref[part]; R = MATS[rm]
        for lab, mk, t in opts:
            m = MATS[mk]
            mass = AREA[part] * t * m['rho'] / 1000
            mref = AREA[part] * rt * R['rho'] / 1000
            bend = (m['E'] * t ** 3) / (R['E'] * rt ** 3)
            twist = (m['G'] * t ** 3) / (R['G'] * rt ** 3)
            row = dict(part=part, opt=lab, mat=mk, t=t, mass=mass, dm=mass - mref, z=ZPOS[part], bend=bend, twist=twist,
                       strength_per_mass=(min(m['s'], m['s45']) * t ** 2) / (mass if mass else 1))
            rows.append(row)
    return rows

def cp01_checks():
    out = []
    for lab, mk, t in OPTS['CP01']:
        m = MATS[mk]
        s1, s2, Mb = sandwich(m['E'], t, MATS['CF090']['E'], 2.5)
        treq, Ms = strike_treq(m['s'])   # 0/90 laid along the car: the strike bends it along the fibres
        s_strike = 6 * Ms / (80 * t ** 2)
        allow = m['s']
        out.append(dict(opt=lab, mat=mk, t=t, s_sand=s1, sf_sand=(m['fat'] / (s1 * 16 / 45)), s_strike=s_strike, sf_strike=allow / s_strike,
                        treq=treq, mode='bends (dent can be straightened)' if not m['brittle'] else 'cracks / delaminates (replace)', Mb=Mb))
    return out

# ------------------------------------------------------------------ CG effect of the recommended set vs alternatives
def car_variant(changes):
    """changes: list of (dz_mass g, z mm). Returns mass, CG z, rollover g."""
    m = M_CAR; mz = M_CAR * CG_Z
    for dm, z in changes:
        m += dm; mz += dm * z
    z = mz / m
    return m, z, TRACK / (2 * z) * 0.9   # 0.9 = same lateral-transfer allowance as the design-lead package

# ------------------------------------------------------------------ camera spine options (cantilever 106 mm, 144 g cameras + clamps)
SPINES = [
 # label, E GPa, I mm4, mass g per 100 mm, note
 ('7075 plate 6 mm T-mast (rev D CP09)', 71.7, None, None, 'existing 190 g part; reported ~390 Hz in the winning-car analysis'),
 ('6061 2020 T-slot extrusion', 69.0, 7000.0, 50.0, 'I ~7,000 mm4 (VERIFY profile), ~0.5 kg/m; T-slot lets camera height/pitch be tuned'),
 ('CF square tube 20x20x2 (roll-wrapped)', 90.0, (20 ** 4 - 16 ** 4) / 12, (400 - 256) * 1.55 / 10, 'axial E 70-110 GPa (VERIFY supplier); needs clamps that do not crush it'),
 ('CF round tube 20/18', 90.0, math.pi / 64 * (20 ** 4 - 18 ** 4), math.pi / 4 * (400 - 324) * 1.55 / 10, 'lightest; round tube lets cameras rotate unless keyed'),
 ('6061 square tube 20x20x1.5', 69.0, (20 ** 4 - 17 ** 4) / 12, (400 - 289) * 2.70 / 10, 'cheap, tappable plugs, keyed'),
]
def spine_rows(L=106.0, m_cam=144.0):
    out = []
    for lab, E, I, gpm, note in SPINES:
        if I is None:
            out.append(dict(opt=lab, f=390.0, mass=190.0, note=note, EI=None)); continue
        mass = gpm * 2.6   # spine 106 + crossbar ~150 mm
        meff = (m_cam + 0.24 * gpm * 1.06 + 30) / 1000
        k = 3 * E * 1000 * I / L ** 3 * 1000
        f = math.sqrt(k / meff) / (2 * math.pi)
        out.append(dict(opt=lab, f=f, mass=mass, note=note, EI=E * I))
    return out

# ------------------------------------------------------------------ verdict per part
VERDICT = [
 # part, use, why (short), runner-up
 ('CP01 bottom plate (the chassis)', 'Aluminium 7075-T6, 3 mm, hard-anodised (fallback 6061-T6, 4 mm)',
  'It is the skid surface on an off-road track. On paper a bottom-out ramp strike needs about 3.2 mm of 7075 and 2.9 mm of CF, so static strength is nearly a tie, but aluminium dents and can be straightened where CF cracks or delaminates and must be replaced. 7075 is about 6x stiffer in twist than 0/90 CF at the same thickness, tappable for the 20 mm grid, and a good heat path. The extra ~140 g sits at z 28 and LOWERS the CG by ~2 mm. Off-road 1/10 race buggies use 7075 chassis for these reasons.',
  'CF QI 3 mm only if the weighed car is over 4.85 kg'),
 ('CP02 top deck / brace', 'Carbon fibre 2.5 mm (0/90 3K twill is enough)',
  'Stress here is low (it is the far flange of the CP01-CP02 sandwich), so this is a stiffness-for-weight part above the CG. CF 2.5 mm is 1.4x stiffer in bending than 6061 2 mm, for 30 g less. It never touches the ground.',
  '6061 2 mm (cheaper, +30 g)'),
 ('CP08 electronics deck', 'Carbon fibre 3 mm',
  'It is high (z 101) and carries the Jetson, the Nucleo and the camera spine foot. CF 3 mm is 2.4x stiffer than 6061 2 mm and 114 g lighter than 6061 3 mm, and it damps vibration about 10x better (camera and IMU noise). It cannot be tapped: use the printed nut rail from RR27-MS1. Put an insulating layer (Kapton tape or nylon washers) under every board, because CF conducts.',
  '6061 3 mm, tapped (+110 g up high)'),
 ('Camera spine (replaces CP09)', 'CF square tube 20x20x2 with 6061 clamp blocks; 2020 Al extrusion if no CF tube is available in time',
  'Both are far above the 150 Hz requirement. The CF tube (about 58 g) is 70 g lighter than the 2020 extrusion and 130 g lighter than the 6 mm plate mast, and it sits at z 160-211, the highest mass on the car. The square section keeps the stereo pair aligned. Clamp it in full-length aluminium or PA blocks, never with a set screw on the tube.',
  '6061 2020 extrusion (heavier, T-slot adjustable, bends instead of shattering)'),
 ('CP03 motor mount', 'Aluminium 6061-T6 (keep)', 'The motor reaches 60-80 C, which is at or above the 80 C Tg of the CF resin. The mount is also the motor heat sink (167 vs ~5 W/mK), and the gear-mesh slots need tapped threads.', '7075 if it cracks'),
 ('CP05 servo blocks, CP10 mast feet, CP12/CP13 IMU base and cradle', 'Aluminium 6061-T6', 'Small machined blocks with tapped threads and precise faces. Mass is trivial, and CF cannot be tapped or made into blocks.', 'PETG printed is fine for CP05 and CP13 (see the load report)'),
 ('CP11a/b signature box floor and top', 'Carbon fibre 2 mm', 'They are the highest plates (z 90 and 307). 2 mm CF is 1.7x stiffer than 1.5 mm Al and 29 g lighter. A flat landing spreads the rollover load; edge hits go into the aluminium posts.', '6061 1.5 mm'),
 ('CP11g box corner posts', 'Aluminium 6061 8x8 solid (keep); upgrade to CF square tube 10x10x1 with bonded Al end plugs if weight is short', 'These take the 703 N rollover load per post (SF 7 in Al). A CF tube saves ~90 g at z 199 but needs bonded plugs for the M3 threads.', ''),
 ('CP06 battery strap', 'Carbon fibre 2 mm (keep)', 'Passes the rollover case (SF 1.9). It needs to flex slightly, and Al would take a permanent bend.', ''),
 ('CP15 bumper carrier', 'Neither: printed ribbed PETG C-beam (from the load report)', 'A flat 3 mm plate fails in BOTH materials: CF 3 mm reaches ~530 MPa (SF ~1.1, needs 1.5), and Al 3 mm yields and stays bent. A ribbed beam is the fix and doubles as a cheap break link.', '6061 40x35x3 angle'),
 ('FSESC tray', 'Aluminium 6061-T6 2 mm (from the load report)', 'It is the VESC heat sink. CF is an insulator for heat (and its Tg is 80 C).', ''),
]

SOFTWARE = [
 # name, cost, what for, which test, link
 ('SOLIDWORKS 2027 + Simulation add-in (you have it)', 'College licence', 'Static (crash, landing, rollover), frequency (camera spine), thermal (VESC tray, motor mount), drop test. Check your licence level: Help > About.', 'All CAD checks in section 6 of the load report', 'https://www.solidworks.com/product/solidworks-simulation'),
 ('Ansys Student (Mechanical + ACP composites)', 'Free for verified students, Windows, 128k nodes', 'Second opinion on the critical parts, and proper carbon-fibre LAYUP analysis (ACP) that SolidWorks Simulation cannot do on solids. Use it for CP01/CP08 if you go CF.', 'CF plates, camera spine', 'https://www.ansys.com/academic/students/ansys-student'),
 ('eLamX2 (TU Dresden)', 'Free, Java', 'Classical laminate theory: type in the ply stack of the CF sheet you can buy, and get its real E, G and strength at 0 and 45 deg to feed SolidWorks as an orthotropic material.', 'CF property input', 'https://tu-dresden.de/ing/maschinenwesen/ilr/lft/elamx2/elamx?set_language=en'),
 ('FreeCAD 1.0 FEM (CalculiX)', 'Free, open source', 'Backup FEA if the SolidWorks Simulation licence is only basic; static and frequency.', 'Optional', 'https://www.freecad.org'),
 ('Python 3 (Anaconda or python.org) + numpy, scipy, matplotlib, openpyxl', 'Free', 'Runs calc.py and matcmp.py (all the hand calculations), and does the FFT of the accelerometer logs (tap test, drop test, crash ladder).', 'T4-T7, re-running every check', 'https://www.python.org/downloads/'),
 ('phyphox (phone app)', 'Free, Android/iOS', 'Phone accelerometer with a built-in spectrum: a quick tap test and vibration check before the ADXL375 arrives (phones sample about 200-500 Hz, enough to see whether a mode is below 150 Hz).', 'T7 quick version', 'https://phyphox.org'),
 ('Audacity', 'Free', 'Tap-tone test: record the "ping" of a plate or spine with a microphone and read the first natural frequency from Analyze > Plot Spectrum. Works up to kHz and is the easiest way to compare Al and CF samples.', 'T7, and the material sample tests M1-M4', 'https://www.audacityteam.org'),
 ('Tracker (Open Source Physics)', 'Free', 'Video analysis of 240 fps phone clips: impact speed and stopping distance in drop, crash and rollover tests, which give the real deceleration.', 'T4, T5, T6', 'https://physlets.org/tracker/'),
 ('STM32CubeIDE (or Arduino IDE with STM32duino)', 'Free', 'Logging the ADXL375 at 1.6-3.2 kHz on the Nucleo during drop and crash tests.', 'T4, T6, T7', 'https://www.st.com/en/development-tools/stm32cubeide.html'),
 ('VESC Tool', 'Free', 'Sets the 90 A current limit and logs motor and VESC temperature and current (thermal test, torque check).', 'T9, T11', 'https://vesc-project.com/vesc_tool'),
 ('OrcaSlicer or Creality Print', 'Free', 'Applies the per-part print settings; its mass estimate gives the printed-part weights for the mass budget.', 'Printing, T12', 'https://github.com/SoftFever/OrcaSlicer'),
 ('LibreOffice or Excel', 'Free / have', 'Opens the workbooks with their live formulas.', 'All', 'https://www.libreoffice.org'),
]

MAT_TESTS = [
 ('M1', 'Three-point bend, Al vs CF coupons', 'Cut 3 strips of 25 x 150 mm from each candidate sheet (6061 3, 7075 3, CF 3, CF 2.5). Span 100 mm on two round bars; hang weight at mid-span; dial gauge or a phone camera with a ruler for deflection.', 'E = F L^3 / (48 d I); bending strength from the load at failure or first yield (Al)', 'E within 15% of the data sheet; use the measured value in matcmp.py'),
 ('M2', 'CF at 45 degrees', 'Same as M1 with the strip cut at 45 deg to the weave.', 'E45, strength at 45', 'Tells you if the sheet is 0/90 only (E45 ~15 GPa) or quasi-isotropic (~27 GPa)'),
 ('M3', 'Twist test', 'Clamp a 60 x 200 strip at one end; 100 mm lever at the other with a known weight; measure the angle.', 'Torsional stiffness G t^3', 'Confirms the 6x twist difference between Al and 0/90 CF'),
 ('M4', 'Impact (drop dart)', 'Drop a 500 g steel weight with a 10 mm ball nose from 0.5 / 1.0 / 1.5 m onto each 100 x 100 sample resting on a 60 mm ring.', 'Dent depth (Al) or crack / white delamination patch (CF, check with a torch from behind)', 'Shows the failure mode difference for the bottom plate'),
 ('M5', 'Bolt bearing and pull-through', 'M3 screw in a 3.2 hole 6 mm from the edge, pulled sideways with the bucket rig; then torque M3 into a tapped Al hole until it strips.', 'Bearing load, strip torque', 'CF edge distance >= 3 x hole diameter; Al tapped M3 in 3 mm sheet holds > 1.0 N.m'),
 ('M6', 'Heat', 'Heat-gun a CF and an Al sample to 70 / 90 C next to the motor test stand; bend-test while warm.', 'Loss of stiffness', 'Confirms no CF within 30 mm of the motor or VESC (Tg 80 C)'),
]

if __name__ == '__main__':
    print('areas mm2', round(A01), round(A02), round(A08), round(A11a + A11b), round(A06))
    for r in plate_rows(): print('%-7s %-14s %6.0f g  dm %+5.0f  bend x%.2f twist x%.2f' % (r['part'], r['opt'], r['mass'], r['dm'], r['bend'], r['twist']))
    for r in cp01_checks(): print(r['opt'], 'sandwich %.1f MPa (Mb %.0f N.mm)' % (r['s_sand'], r['Mb']), 'strike %.0f MPa SF %.2f treq %.2f' % (r['s_strike'], r['sf_strike'], r['treq']), r['mode'])
    for r in spine_rows(): print('%-40s %5.0f Hz %5.0f g' % (r['opt'], r['f'], r['mass']))
