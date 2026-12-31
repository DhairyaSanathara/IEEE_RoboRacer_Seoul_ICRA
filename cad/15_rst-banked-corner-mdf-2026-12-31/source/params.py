"""RST banked-corner kit, rev A (31 Dec 2026). Every number used by the generator lives here.

Units: mm and degrees. Change a value here and re-run build.py; nothing else is hand-edited.
Why each number: see ../README.md section 2.
"""
import math

DEG = math.pi / 180.0

# ---------------------------------------------------------------- material and laser
T = 6.0            # MDF sheet thickness (nominal). MEASURE your sheet and set it here.
KERF = 0.15        # laser kerf (mm). Outlines are offset by KERF/2 so parts come out at size.
SHEET = (600.0, 400.0)   # laser bed / sheet size used for nesting
SHEET_MARGIN = 5.0       # keep-out at sheet edges
PART_GAP = 3.0           # gap between nested parts
MAX_PART = (SHEET[0] - 2 * SHEET_MARGIN, SHEET[1] - 2 * SHEET_MARGIN)  # 590 x 390

# fits (added to the nominal slot width = T). negative = interference (press fit)
SLOT_TRIM = 0.0         # added to EVERY slot/mortise width: set from the fit-test coupon (see README)
FIT_HALFLAP = -0.05      # rib <-> stringer egg-crate slots (snug press)
FIT_TENON = +0.05        # stringer tenons through end ribs, rib tabs through the wall
FIT_DECK = +0.10         # deck mortises across the tab (many tabs go in at once)
DECK_MORTISE_LEN_CLR = 0.6   # extra length of each deck mortise along the tab
DOWEL_D = 8.0            # hardwood dowel pin
DOWEL_HOLE = 7.9         # press fit
DOWEL_LEN = 20.0

# ---------------------------------------------------------------- track geometry
THETA_MAX = 12.0         # full bank angle (deg)
R_I = 1210.0             # inner edge of the deck (horizontal radius), deck underside on the floor
R_O = 2190.0             # outer edge radius at module boundaries (wall inner face corner)
MODULE_DEG = 15.0        # one module = 15 deg of arc
RIB_DEG = [0.0, 7.5, 15.0]   # rib planes in a module: 2 end ribs + 1 mid rib
# bank angle profile: half-cosine ramp over the 45 deg transition (zero bank rate at both ends, so the deck has
# no crease where it leaves the floor or where it meets the constant-bank modules; same idea as railway cosine
# superelevation ramps and the official sim's smooth sin() banking)
TRANS_DEG = 45.0
RAMP = "cosine"            # "cosine" or "linear"
MODULE_PHI0 = {"T1": 0.0, "T2": 15.0, "T3": 30.0, "C": TRANS_DEG}   # where each module type starts on the ramp


def bank_deg(phig):
    """bank angle (deg) at ramp position phig (deg from the start of banking)."""
    import numpy as _np
    f = _np.clip(_np.asarray(phig, float) / TRANS_DEG, 0.0, 1.0)
    if RAMP == "linear":
        return THETA_MAX * f
    return THETA_MAX * 0.5 * (1.0 - _np.cos(_np.pi * f))


def bank_rate(phig):
    """d(bank)/d(phi), dimensionless (deg per deg = rad per rad)."""
    import numpy as _np
    phig = _np.asarray(phig, float)
    inside = (phig > 0.0) & (phig < TRANS_DEG)
    if RAMP == "linear":
        return _np.where(inside, THETA_MAX / TRANS_DEG, 0.0)
    return _np.where(inside, THETA_MAX * 0.5 * _np.pi / TRANS_DEG * _np.sin(_np.pi * phig / TRANS_DEG), 0.0)


# bank angle at the start and end of each module type
MODULES = {m: (round(float(bank_deg(p0)), 9), round(float(bank_deg(p0 + MODULE_DEG)), 9)) for m, p0 in MODULE_PHI0.items()}
MODULE_ORDER = ["T1", "T2", "T3", "C"]
# 180 deg hairpin = T1 T2 T3 C C C C C C T3' T2' T1'  (primed = same parts, mirrored)
HAIRPIN = ["T1", "T2", "T3"] + ["C"] * 6 + ["T3'", "T2'", "T1'"]
COUNT_180 = {"T1": 2, "T2": 2, "T3": 2, "C": 6}
COUNT_90 = {"T1": 2, "T2": 2, "T3": 2, "C": 0}

DECK_BANDS = [1540.0, 1870.0]            # deck panel joints (horizontal radius of the arc)
STRINGER_D = [1450.0, 1705.0, 1960.0, 2140.0]   # stringer mid-planes, distance from the corner centre
WALL_UP = 50.0           # guard wall height above the deck surface
DECK_EDGE_GAP = 0.5      # deck outer edge to wall inner face

H_MIN_RIB = 8.0          # a rib starts where the deck underside is this high
H_MIN_STR = 14.0         # a stringer exists only where it is at least this tall
H_TENON_MIN = 24.0       # stringer needs this height at an end rib to get a tenon

# ---------------------------------------------------------------- joints
TAB_LEN = 30.0           # rib tabs that go up through the deck, length along the slope
TAB_H = T - 0.4          # tab height: sits 0.4 mm below the deck surface
TAB_KEEPOUT = 22.0       # min distance from a tab to a band joint / stringer / rib split
TAB_U = [1360.0, 1480.0, 1620.0, 1790.0, 1930.0, 2080.0]   # wanted tab positions along a rib (radius)
KNOB = dict(neck=12.0, neck_len=8.0, head_r=10.0)   # jigsaw knob for deck bands and rib splits
KNOB_PHI = [3.75, 11.25]                          # knob positions along each deck band joint
KEY_R = [1420.0, 1705.0, 2005.0]                  # bow-tie keys across every module joint
KEY = dict(neck=16.0, end=30.0, half_len=28.0)
WALL_TAB_FRAC = [(0.18, 0.40), (0.60, 0.82)]       # rib end tabs into the wall, as fraction of rib height
DOWEL_U = [1580.0, 2060.0]                        # dowel pins through each pair of end ribs

# ---------------------------------------------------------------- cars (for the checks)
CARS = {
    # r0 = stock Traxxas Slash 4X4 VXL Ultimate 68277-4 (published data, team r0 branch 28 Dec 2026)
    "r0": dict(wheelbase=324.0, track=252.8, width=296.0, length=568.0, lowest=24.0,
               floor=47.0, mass=2.65, tyre_d=109.2, r_min=960.0, mu_lat=0.786,
               roll_k_f=11.6, roll_k_r=12.2, cog_h=63.7),
    # b26v1 = team bench car on the Reely FS53113CE chassis
    "b26": dict(wheelbase=260.0, track=167.5, width=194.0, length=375.0, lowest=10.0,
                floor=10.0, mass=2.335, tyre_d=60.0, r_min=454.0, mu_lat=0.79,
                roll_k_f=None, roll_k_r=None, cog_h=49.8),
}
RULE_MAX_MASS = 5.0      # kg, RoboRacer general rules 3.2026-draft
E_MDF = 3500.0           # MPa, typical MDF
MOR_MDF = 30.0           # MPa, typical MDF bending strength
RHO_MDF = 750e-9         # kg/mm^3
