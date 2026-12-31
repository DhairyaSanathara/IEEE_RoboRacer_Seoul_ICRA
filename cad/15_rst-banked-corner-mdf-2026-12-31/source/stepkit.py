"""Step-by-step cut kit: the per-module DXF sheets copied in build order, numbered, plus one PDF guide.

    python stepkit.py OUTDIR        (OUTDIR = the build output, e.g. ../out)

Writes OUTDIR/step_by_step/ (STEPnn_* folders + 00_READ_FIRST_step_by_step.pdf + guide.html)
and OUTDIR/RST_banked_corner_STEP_BY_STEP.zip.  The PDF is printed with Node Playwright.
"""
import json
import math
import os
import shutil
import subprocess
import sys
import zipfile
from html import escape

import ezdxf
from ezdxf import bbox
from PIL import Image

KIND = {"D": "deck panel", "R": "rib", "S": "stringer", "W": "guard wall", "K": "key"}
TEST_NAMES = {"TEST-SLOTS": "slot + dowel-hole plate", "TEST-STRIP": "90 × 20 test strip",
              "TEST-KNOB-M": "knob (male)", "TEST-KNOB-F": "knob (female)", "TEST-KEY": "test key",
              "TEST-POCKET": "key pocket"}

# joint check values for the 90 deg corner (T1 T2 T3 T3' T2' T1'): bank deg, deck top at wall, at lane (mm)
J90 = {0: (0.0, 6, 6), 1: (3.0, 57, 32), 2: (9.0, 161, 84), 3: (12.0, 214, 110),
       4: (9.0, 161, 84), 5: (3.0, 57, 32), 6: (0.0, 6, 6)}

BUILD_FULL = [
    "Join the long ribs flat on the table: R0A + R0B, R1A + R1B, R2A + R2B (jigsaw knob, flush).",
    "Stand stringers S1 to S4 on their long bottom edge, slots up, S1 on the inside. Press the mid rib R1 "
    "down onto them so the half-laps lock (tightest fit in the kit: heel of the hand or light mallet taps).",
    "Push R0 onto the stringer tenons at the start of the module and R2 at the end, until the tenons are flush.",
    "Push the wall W inwards onto the outer end tabs of the three ribs. Its bottom edge stands on the floor.",
    "Deck: D1 on the inner rib tabs, then D2 (its knobs drop into D1), then D3 (knobs into D2, edge against the wall).",
]
JOIN = ("Join it to the module before: tap 2 dowels (8 × 20 mm) into the holes of that module's end rib R2 "
        "until they stand out 14 mm, push the new module on until the ribs touch, then tap 3 keys into the "
        "pockets across the deck joint until flush.")
MIRROR = ("Exit module = the same parts turned over. Build it as the mirror image of the entry one: every engraved "
          "name ends up on the other face and the deck panels go in name side down. Slots only line up one way, "
          "so a part the wrong way round will not go in.")


def steps():
    return [
        dict(n=1, slug="fit-test", group="00_TEST", times=1,
             title="Fit test: cut this first and stop",
             why="Press fits only work if the slots match your MDF and your laser. One small test costs minutes; "
                 "a wrong setting costs every sheet after it.",
             before=["Measure the MDF thickness with a caliper at 4 places and average it (the files assume 6.0 mm).",
                     "Laser: units mm. CUT layer (red) = cut through. ENGRAVE layer (blue) = light fast score, or switch "
                     "it off. SHEET layer = only the 600 × 400 outline, do not cut it. Air assist on, sheet held flat."],
             then=["Every piece must drop out without pushing. If not, slow down or add power and cut it again.",
                   "Measure TEST-STRIP: it should be 90.0 × 20.0 mm.",
                   "Push the strip into each slot (labels −.20 to +.20). Note the one it goes into with firm thumb "
                   "pressure and stays put without a mallet.",
                   "Tap an 8 mm hardwood dowel into the 5 holes (7.7 to 8.1). Note the one that needs a light tap and holds.",
                   "The knob pair should click together by hand. The key should need a light tap into its pocket and then hold."],
             check="The files are right as they are if: MDF 6.0 mm, strip 90.0 mm, best slot −.05, best hole 7.9. "
                   "If any number differs, send the four numbers in the project thread and every file from Step 2 on is regenerated "
                   "(about 4 minutes) before you cut more. Do not sand fits: the full corner has about 500 joints."),
        dict(n=2, slug="keys", group="KEYS", times=1,
             title="Bow-tie keys: 33 keys for every joint",
             why="One sheet gives the keys for all 11 joints of the full 180° (3 per joint). The 90° corner uses 15.",
             then=["Keep the keys in a bag. Also get 22 hardwood dowels, 8 mm × 20 mm (10 for the 90° corner).",
                   "Print the 8 lead-in ramps now so they are ready at Step 8: print/LEAD-IN-RAMP_245mm_print-x8.stl."],
             check="Each key taps into the test pocket from Step 1 and holds."),
        dict(n=3, slug="T1-entry", group="T1", times=1, place=(0, 1),
             title="Module T1, entry: bank 0° to 3°",
             before=["Mark the floor (drawings/A_setout_plan.pdf): a tape cross at the corner centre, arcs at R 1210 "
                     "(inner edge) and R 2190 (outer edge), and joint lines J0 to J6 every 15°, each pointing at the "
                     "centre. Check: 571.7 mm between joints along the outer arc, 315.9 mm along the inner (straight line)."],
             build=["Join R2A + R2B flat on the table (jigsaw knob).",
                    "Stand stringers S3 and S4 on their long bottom edge, slots up, S3 on the inside. Press the small "
                    "mid rib R1 down onto them so the half-laps lock.",
                    "Push R2 onto the stringer tenons at the end. T1 has no start rib: its start edge lies on the floor.",
                    "Push the wall W onto the rib end tabs.",
                    "Deck D1, then D2, then D3 (knobs drop into the panel before). Names read from above; the '>' "
                    "on each deck panel points to the higher-bank end."],
             join="Place it between J0 and J1: start edge on J0, inner edge on the 1210 arc."),
        dict(n=4, slug="T2-entry", group="T2", times=1, place=(1, 2),
             title="Module T2, entry: bank 3° to 9°",
             build=BUILD_FULL, join=JOIN + " T2 sits between J1 and J2."),
        dict(n=5, slug="T3-entry", group="T3", times=1, place=(2, 3),
             title="Module T3, entry: bank 9° to 12°",
             build=BUILD_FULL, join=JOIN + " T3 sits between J2 and J3."),
        dict(n=6, slug="T3-exit", group="T3", times=1, place=(3, 4), same_as=5,
             title="Module T3', exit: bank 12° to 9° (same files as Step 5)",
             build=[MIRROR] + BUILD_FULL, join=JOIN + " T3' sits between J3 and J4."),
        dict(n=7, slug="T2-exit", group="T2", times=1, place=(4, 5), same_as=4,
             title="Module T2', exit: bank 9° to 3° (same files as Step 4)",
             build=[MIRROR] + BUILD_FULL, join=JOIN + " T2' sits between J4 and J5."),
        dict(n=8, slug="T1-exit", group="T1", times=1, place=(5, 6), same_as=3,
             title="Module T1', exit: bank 3° to 0° (same files as Step 3)",
             build=[MIRROR, "Then as Step 3: R2 halves, S3 + S4 with R1, R2, wall, deck."],
             join=JOIN + " T1' sits between J5 and J6; its end edge lies on J6.",
             after=["Push 4 printed lead-in ramps against the free deck edge at J0 and 4 at J6 (the deck edge "
                    "stands 6 mm above the floor there).",
                    "The 90° banked corner is now complete and drivable. Check it with the table below, then drive the "
                    "r0 car through slowly by hand on the lane and 30 cm either side: nothing should scrape "
                    "(closest underside gap 18 mm)."],
             table90=True),
        dict(n=9, slug="C-x6", group="C", times=6,
             title="Six C modules: constant 12° (cut this set 6 times)",
             why="The C modules turn the 90° corner into the full 180° hairpin. They are symmetric, so they face "
                 "either way. Cut, build and stack them one set at a time.",
             build=BUILD_FULL,
             check="Each C module stands without rocking, deck seams flush, every tab home."),
        dict(n=10, slug="lay-180", group=None, times=0,
             title="Lay out the full 180° hairpin (no cutting)",
             build=["Mark joint lines J7 to J12 on the floor as well (same plan, every 15°, round to the exit line).",
                    "Tap the keys out of joints J3 to J6 and move T3', T2', T1' round to J9 to J12 (T3' at J9–J10, "
                    "T2' at J10–J11, T1' at J11–J12), keyed together again as before.",
                    "Fill J3 to J9 with the six C modules, one joint at a time: 2 dowels + 3 keys each.",
                    "Move the 4 exit lead-in ramps to J12."],
             check="J3 to J9: 12.0° and 214 mm deck top at the wall (210 mm in the middle of each C module); "
                   "J10 9.0° / 161 mm; J11 3.0° / 57 mm; J12 0° / 6 mm. Tolerance ±0.3° and ±2 mm. "
                   "11 joints in all: 22 dowels, 33 keys."),
    ]


def describe(pid):
    if pid in TEST_NAMES:
        return TEST_NAMES[pid]
    if pid.startswith("K#"):
        return "key"
    code = pid.split("-", 1)[1]
    return KIND.get(code[0], "part")


def sheet_label(parts):
    if all(p.startswith("K#") for p in parts):
        return f"{len(parts)} bow-tie keys (K)"
    out = []
    for p in parts:
        name = p if p in TEST_NAMES else p.split("-", 1)[1] if "-" in p else p
        out.append(f"{name} {describe(p)}")
    return ", ".join(out)


def extents(dxf):
    d = ezdxf.readfile(dxf)
    cut = [e for e in d.modelspace() if e.dxf.layer == "CUT"]
    b = bbox.extents(cut)
    return b.extmax.x, b.extmax.y


def material(xmax, ymax):
    need = (5 * math.ceil((xmax + 8) / 5), 5 * math.ceil((ymax + 8) / 5))
    if need[1] <= 200 or need[0] <= 430:
        return f"offcut ≥ {need[0]} × {need[1]} mm", True
    return "full sheet 600 × 400", False


def thumb(src, dst, w=900):
    im = Image.open(src).convert("RGB")
    if im.width > w:
        im = im.resize((w, round(im.height * w / im.width)), Image.LANCZOS)
    im.save(dst, quality=82)


def main(out):
    rep = json.load(open(os.path.join(out, "report.json")))
    sheets = rep["sheets"]
    kit = os.path.join(out, "step_by_step")
    if os.path.exists(kit):
        shutil.rmtree(kit)
    os.makedirs(os.path.join(kit, "_img"))
    S = steps()
    rows, total_cuts, total_m = [], 0, 0.0
    for st in S:
        st["files"] = []
        if not st["group"]:
            continue
        folder = f"STEP{st['n']:02d}_{st['slug']}"
        os.makedirs(os.path.join(kit, folder))
        for i, sh in enumerate(sheets[st["group"]]):
            src = os.path.join(out, "dxf_sheets", st["group"], sh["sheet"] + ".dxf")
            nm = f"S{st['n']:02d}-{i + 1}_{st['slug']}_sheet{i + 1}of{len(sheets[st['group']])}"
            shutil.copy(src, os.path.join(kit, folder, nm + ".dxf"))
            shutil.copy(src[:-4] + ".png", os.path.join(kit, folder, nm + "_preview.png"))
            img = os.path.join(kit, "_img", nm + ".jpg")
            thumb(src[:-4] + ".png", img)
            mat, small = material(*extents(src))
            st["files"].append(dict(name=nm + ".dxf", folder=folder, parts=sheet_label(sh["parts"]),
                                    cut_m=sh["cut_m"], mat=mat, small=small, img=img))
        st["cut_m"] = round(sum(f["cut_m"] for f in st["files"]) * st["times"], 1)
        st["n_cuts"] = len(st["files"]) * st["times"]
        total_cuts += st["n_cuts"]
        total_m += st["cut_m"]
    # print files for the ramps go with step 2
    os.makedirs(os.path.join(kit, "STEP02_keys", "print"), exist_ok=True)
    shutil.copy(os.path.join(out, "print_stl", "LEAD-IN-RAMP_245mm_print-x8.stl"),
                os.path.join(kit, "STEP02_keys", "print"))
    os.makedirs(os.path.join(kit, "drawings"))
    for f in ("A_setout_plan.pdf", "B_bank_profile.pdf", "setout_table.csv"):
        shutil.copy(os.path.join(out, "drawings", f), os.path.join(kit, "drawings"))
    for f, w in (("01_hairpin_180.png", 1400), ("11_assembly_steps_A-D.png", 1400), ("10_module_joint_keys.png", 900)):
        thumb(os.path.join(out, "renders", f), os.path.join(kit, "_img", f[:-4] + ".jpg"), w)
    thumb(os.path.join(out, "drawings", "A_setout_plan.png"), os.path.join(kit, "_img", "setout.jpg"), 1400)

    html = render_html(S, total_cuts, total_m, kit)
    hp = os.path.join(kit, "guide.html")
    open(hp, "w").write(html)
    pdf = os.path.join(kit, "00_READ_FIRST_step_by_step.pdf")
    js = f"""
const {{chromium}} = require('playwright');
(async () => {{
  const b = await chromium.launch(); const p = await b.newPage();
  await p.goto('file://{hp}', {{waitUntil: 'networkidle'}});
  await p.pdf({{path: '{pdf}', format: 'A4', printBackground: true,
    margin: {{top: '14mm', bottom: '16mm', left: '13mm', right: '13mm'}},
    displayHeaderFooter: true, headerTemplate: '<span></span>',
    footerTemplate: '<div style="font-size:8px;width:100%;text-align:center;color:#777;font-family:sans-serif">'
      + 'Banked corner kit rev A · step-by-step cut guide · page <span class="pageNumber"></span> of <span class="totalPages"></span></div>'}});
  await b.close();
}})();"""
    jp = os.path.join(kit, "_print.js")
    open(jp, "w").write(js)
    subprocess.run(["node", jp], check=True, cwd="/tmp")
    os.remove(jp)
    zp = os.path.join(out, "RST_banked_corner_STEP_BY_STEP.zip")
    with zipfile.ZipFile(zp, "w", zipfile.ZIP_DEFLATED) as z:
        for root, _, files in os.walk(kit):
            if "_img" in root:
                continue
            for f in sorted(files):
                if f == "guide.html":
                    continue
                full = os.path.join(root, f)
                z.write(full, os.path.join("RST_banked_corner_STEP_BY_STEP", os.path.relpath(full, kit)))
    print("cuts", total_cuts, "cut m", round(total_m, 1), "->", pdf, zp)


CSS = """
body{font-family:'Inter','Helvetica Neue',Arial,sans-serif;font-size:10.2pt;color:#1d1d1f;line-height:1.42}
h1{font-size:21pt;margin:0 0 4px} h2{font-size:14.5pt;margin:0 0 6px;padding:7px 10px;background:#1f3a5f;color:#fff;border-radius:4px}
h3{font-size:10.8pt;margin:12px 0 4px;color:#1f3a5f}
.sub{color:#555;margin:0 0 12px} table{border-collapse:collapse;width:100%;margin:6px 0 8px}
th,td{border:1px solid #c9ced6;padding:4px 6px;text-align:left;vertical-align:top;font-size:9.2pt}
th{background:#eef2f7} .step{page-break-before:always} .num{white-space:nowrap}
.box{border:1px solid #c9ced6;border-left:4px solid #d9822b;background:#fff8ef;padding:6px 9px;margin:8px 0;border-radius:3px}
.ok{border-left-color:#2e7d32;background:#f1f8f1} .grid{display:grid;grid-template-columns:1fr 1fr 1fr;gap:6px;margin:6px 0}
.grid figure{margin:0;border:1px solid #d5d9e0;padding:3px;break-inside:avoid} .grid img{width:100%;display:block}
figcaption{font-size:8.3pt;color:#444;padding:2px 2px 0} ol,ul{margin:4px 0 6px 18px;padding:0} li{margin:2px 0}
.tick{font-size:12pt} code{font-size:9pt;background:#f2f2f2;padding:0 3px;border-radius:2px}
.hero{width:100%;border:1px solid #d5d9e0;margin:6px 0;break-inside:avoid} .hero.m{width:78%}
"""


def ol(items):
    return "<ol>" + "".join(f"<li>{escape(i)}</li>" for i in items) + "</ol>"


def render_html(S, total_cuts, total_m, kit):
    h = [f"<html><head><meta charset='utf-8'><style>{CSS}</style></head><body>"]
    h.append("<h1>Banked corner kit: cut and build, step by step</h1>")
    h.append("<p class='sub'>6 mm MDF, laser cut, press fit. 12° bank, 1 m wide deck, lane radius 1.7 m, sized for the "
             "Traxxas r0 car. Do the steps in order: each one says which DXF files to cut, what comes off each sheet, "
             "and what to build before the next step.</p>")
    h.append("<div class='box'><b>Start with Step 1 only.</b> The fit test decides whether the other files are cut "
             "as they are or regenerated for your MDF and laser. Cut nothing else until it passes.</div>")
    h.append("<table><tr><th>Step</th><th>What</th><th>Folder in the zip</th><th class='num'>Cuts</th><th>Result</th></tr>")
    result = {1: "laser settings confirmed", 2: "33 keys", 3: "T1 placed J0–J1", 4: "T2 joined", 5: "T3 joined, 12° reached",
              6: "T3' joined", 7: "T2' joined", 8: "drivable 90° corner", 9: "6 C modules built", 10: "full 180° hairpin"}
    for st in S:
        folder = f"STEP{st['n']:02d}_{st['slug']}" if st["group"] else "–"
        cuts = (f"{len(st['files'])} × {st['times']} = {st['n_cuts']}" if st["times"] > 1 else str(st.get("n_cuts", 0)))
        h.append(f"<tr><td class='num'><span class='tick'>☐</span> {st['n']}</td><td>{escape(st['title'])}</td>"
                 f"<td><code>{folder}</code></td><td class='num'>{cuts}</td><td>{result[st['n']]}</td></tr>")
    h.append("</table>")
    h.append(f"<p><b>Totals:</b> {total_cuts} cuts of 600 × 400 mm (the 90° corner needs Steps 1–8: 36 cuts, several of them "
             f"offcuts), {total_m:.0f} m of cut line, 22 dowels 8 × 20 mm, 8 printed lead-in ramps. At a cut speed of "
             f"10 mm/s that is about {total_m / 0.6 / 60:.0f} hours of laser time; Step 1 tells you your real speed.</p>")
    h.append("<p><b>Every file:</b> units mm. Layer <b>CUT</b> (red) cut through. Layer <b>ENGRAVE</b> (blue, part names) "
             "light score or off. Layer <b>SHEET</b> = the 600 × 400 outline only, never cut. Each DXF has a "
             "<code>_preview.png</code> next to it. After each sheet, push out any slug stuck in a slot.</p>")
    h.append(f"<img class='hero' style='width:62%' src='file://{kit}/_img/01_hairpin_180.jpg'>")
    h.append("<p class='sub'>The full 180° hairpin after Step 10. Steps 3–8 build the same corner as a 90° turn first "
             "(T1 T2 T3 T3' T2' T1'), so you can drive and check it after 36 cuts before cutting the 48 C sheets.</p>")

    for st in S:
        h.append(f"<div class='step'><h2>Step {st['n']} · {escape(st['title'])}</h2>")
        if st.get("why"):
            h.append(f"<p>{escape(st['why'])}</p>")
        if st.get("same_as"):
            h.append(f"<div class='box'>Same DXF files as Step {st['same_as']}, cut a second time. "
                     f"They are copied into this step's folder so you can work straight down the list.</div>")
        if st.get("before"):
            h.append("<h3>Before cutting</h3>" + ol(st["before"]))
        if st["files"]:
            times = f" <b>Cut each sheet {st['times']} times.</b>" if st["times"] > 1 else ""
            h.append(f"<h3>Cut, in this order (folder <code>STEP{st['n']:02d}_{st['slug']}</code>){times}</h3>")
            h.append("<table><tr><th></th><th>File</th><th>What comes off it</th><th>Material</th><th class='num'>Cut</th></tr>")
            for f in st["files"]:
                h.append(f"<tr><td class='tick'>☐</td><td><code>{escape(f['name'])}</code></td><td>{escape(f['parts'])}</td>"
                         f"<td>{escape(f['mat'])}</td><td class='num'>{f['cut_m']:.1f} m</td></tr>")
            h.append("</table>")
            h.append("<div class='grid'>" + "".join(
                f"<figure><img src='file://{f['img']}'><figcaption>{escape(f['name'])}</figcaption></figure>"
                for f in st["files"]) + "</div>")
        if st.get("then"):
            h.append("<h3>Then</h3>" + ol(st["then"]))
        if st.get("build"):
            h.append("<h3>Build</h3>" + ol(st["build"]))
            if st["n"] in (4,):
                h.append(f"<img class='hero m' src='file://{kit}/_img/11_assembly_steps_A-D.jpg'>")
        if st["n"] == 3:
            h.append(f"<img class='hero m' src='file://{kit}/_img/setout.jpg'>")
        if st.get("join"):
            h.append("<h3>Place and join</h3><p>" + escape(st["join"]) + "</p>")
            if st["n"] == 4:
                h.append(f"<img class='hero' style='width:60%' src='file://{kit}/_img/10_module_joint_keys.jpg'>")
        if st.get("place"):
            a, b = st["place"]
            ba, wa, la = J90[a]
            bb, wb, lb = J90[b]
            h.append(f"<div class='box ok'><b>Check before the next step</b> (angle gauge across the slope, pointing at the "
                     f"centre, zeroed on the floor): J{a} {ba:.1f}° and J{b} {bb:.1f}°; deck top at the wall {wa} → {wb} mm, "
                     f"at the lane {la} → {lb} mm. Tolerance ±0.3°, ±2 mm. The module stands without rocking and every "
                     f"deck seam is flush.</div>")
        if st.get("after"):
            h.append("<h3>Finish the 90° corner</h3>" + ol(st["after"]))
        if st.get("table90"):
            h.append("<table><tr><th>Joint</th>" + "".join(f"<th>J{j}</th>" for j in J90) + "</tr>"
                     "<tr><td>Bank</td>" + "".join(f"<td>{v[0]:.1f}°</td>" for v in J90.values()) + "</tr>"
                     "<tr><td>Deck top at wall</td>" + "".join(f"<td>{v[1]} mm</td>" for v in J90.values()) + "</tr>"
                     "<tr><td>Deck top at lane</td>" + "".join(f"<td>{v[2]} mm</td>" for v in J90.values()) + "</tr></table>")
        if st.get("check"):
            cls = "box" if st["n"] == 1 else "box ok"
            h.append(f"<div class='{cls}'><b>{'Pass rule' if st['n'] == 1 else 'Check'}:</b> {escape(st['check'])}</div>")
        h.append("</div>")
    h.append("</body></html>")
    return "".join(h)


if __name__ == "__main__":
    main(os.path.abspath(sys.argv[1] if len(sys.argv) > 1 else "../out"))
