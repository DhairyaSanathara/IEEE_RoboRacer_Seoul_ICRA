"""Build the RR27 vehicle knowledge base tree (vehicle-kb/) from kbdata.py.

python3 build_kb.py <out_dir> <w14_worktree>
Re-run any time: it rewrites generated files (PART.md, READMEs, register) and re-copies CAD.
"""
import sys, os, re, csv, shutil, glob, json, datetime
sys.path.insert(0, os.path.dirname(__file__))
from kbdata import *

OUT, W14 = sys.argv[1], sys.argv[2]
TODAY = "2026-12-18"
GBP, USD = 120.73, 92.1
GH = "https://github.com/DhairyaSanathara/IEEE_RoboRacer_Seoul_ICRA"
PRINT_NOW = "/mnt/project-files/PRINT_NOW_17_Dec_2026"
RP = "/mnt/project-files/rr27-new-car-real-parts-2026-12-16/parts"
IMU = "/mnt/project-files/imu-laser-base-2026-12-17"
AER = "/mnt/project-files/rr27-aero-body-2026-12-16"
SKIP_BIG = 5_000_000

def slug(s):
    return re.sub(r"-+", "-", re.sub(r"[^A-Za-z0-9]+", "-", s)).strip("-")[:48]

def drive_folder(fid):
    return f"https://drive.google.com/drive/folders/{fid}"

items = {}

def add(it):
    it.setdefault("files", {"cad": [], "datasheet": [], "drawing": [], "images": []})
    it.setdefault("links", [])
    it.setdefault("buy", [])
    it.setdefault("holds", "")
    it.setdefault("fasteners", [])
    it.setdefault("verify", "")
    it.setdefault("notes", "")
    it.setdefault("mass", "")
    it.setdefault("material", "")
    it.setdefault("spec", "")
    it.setdefault("pn", "")
    it.setdefault("maker", "")
    it.setdefault("cadq", "-")
    it.setdefault("src", "")
    it.setdefault("used_by", [])
    items[it["id"]] = it

# ---------------------------------------------------------------- 1. parts_list.json (RRP-002..096)
SUBMAP = {"1": "01", "2": "02", "3": "03", "4": "05", "5": "07", "6": "09", "7": "11"}
OVR = {"RRP-014": "10", "RRP-015": "10", "RRP-016": "10", "RRP-043": "04", "RRP-044": "04", "RRP-045": "04",
       "RRP-046": "04", "RRP-055": "06", "RRP-056": "06", "RRP-058": "06", "RRP-071": "06",
       "RRP-076": "08", "RRP-077": "08", "RRP-079": "08", "RRP-080": "08", "RRP-078": "10"}
STMAP = {"KIT": "IN-KIT", "UK": "ON-LIST", "IN": "ON-LIST", "VESC": "ON-LIST", "OWN": "OWNED", "MAKE": "MAKE"}
TYPEMAP = {"KIT": "KIT", "UK": "BUY", "IN": "BUY", "VESC": "BUY", "OWN": "OWNED", "MAKE": "MAKE"}

pl = load_pl()
for p in pl:
    sysid = OVR.get(p["id"], SUBMAP[p["sub"][0]])
    it = dict(id=p["id"], sys=sysid, name=p["name"], type=TYPEMAP[p["st"]], status=STMAP[p["st"]],
              qty=p["qty"], maker=p["maker"], pn=p["pn"], spec=p["dims"], mass=p["mass"],
              cadq=p["q"], verify=p["verify"], notes=p["notes"], rp_folder=p["folder"],
              src="cad07")
    add(it)
    if p["q"] == "S":
        it["type"] = "STD"
    if p["src"]:
        it["links"].append(("Product / source page", p["src"]))
    if p["ds"] and p["ds"].startswith("http"):
        it["links"].append(("Datasheet (official)", p["ds"]))
    elif p["ds"]:
        it["links"].append(("Datasheet", p["ds"]))
    if p["id"] in CURRENT:
        cur, st, note = CURRENT[p["id"]]
        it["status"] = st
        it["current"] = cur
        it["notes"] = (note + " " + it["notes"]).strip()

# fixes from 15-16 Dec decisions
items["RRP-061"]["status"] = "OPTION"; items["RRP-061"]["notes"] += " Sd removed the Jetson fan from the purchase list on 16 Dec; M-34 guard is ready if a fan is fitted."
items["RRP-071"]["status"] = "NOT-ON-LIST"; items["RRP-071"]["notes"] += " Sd removed the USB Mini-B cable 16 Dec. Short D435i USB-C cables are in the spare-budget plan."
items["RRP-076"]["holds"] = "RRP-063"
items["RRP-045"]["type"] = "KIT"; items["RRP-046"]["type"] = "KIT"; items["RRP-043"]["type"] = "KIT"
for f in ["RRP-081", "RRP-082", "RRP-083", "RRP-090"]:
    items[f]["status"] = "ON-LIST"; items[f]["verify"] = "Check the assorted kit (RRP-091 line) really has this size; else buy."

# RRP-001 the car
add(dict(id="RRP-001", sys="01", name="Traxxas Slash 4x4 VXL Ultimate RTR (base car)", type="BUY", status="ON-LIST",
         qty=1, maker="Traxxas", pn="68277-4", spec="1/10 SCT 4WD, L 568 W 296 H 193, WB 324, clearance 47 (Traxxas); centre diff, no slipper",
         mass="2,280 g RTR without battery (Traxxas)", cadq="D", src="cad07",
         notes="Base of the RR27 car. Traxxas publishes NO CAD. Official parts list PDF is in this folder. Drive Parts Library RRP-001 has the official exploded views.",
         verify="Real weight, length (~618 vs 625 mm rule), battery bay, all tub hole positions",
         rp_folder=None))
items["RRP-001"]["links"].append(("Drive RRP-001 folder", drive_folder("10zkgs8zK1nf6AUqgKxmtXAvwypITb7sK")))

# ---------------------------------------------------------------- 2. new items
for (i, s, n, t, st, q, mk, pn, spec, notes, dsu, cq) in NEW:
    add(dict(id=i, sys=s, name=n, type=t, status=st, qty=q, maker=mk, pn=pn, spec=spec, notes=notes, cadq=cq))

# ---------------------------------------------------------------- 3. mounts
srcdir = {"cad12": PRINT_NOW, "cad09p2": f"{W14}/cad/09_rr27-solidworks-native/print/2_measure_first",
          "cad09p3": f"{W14}/cad/09_rr27-solidworks-native/print/3_wait", "cad09": None, "": None}
for (i, n, mat, st, q, size, mass, tm, holds, screws, ins, fd, notes) in M:
    sysid = "09" if st == "MAKE" else "08"
    it = dict(id=i, sys=sysid, name=n, type="MAKE", status=st, qty=q, maker="AU team (RR27)", pn=i,
              spec=(f"{size} mm" if size else ""), mass=(f"{mass} g" if mass else ""), material=mat,
              cadq="A" if st != "WITHDRAWN" else "-", holds=holds, fasteners=screws,
              notes=(notes + (f" Inserts: {ins}." if ins else "") + (f" Print time ~{tm} each." if tm else "")).strip(),
              src="cad12" if fd == "cad12" else "cad09", mdir=fd)
    if ins and st != "WITHDRAWN":
        n_ins = 0
        for n_, sz in re.findall(r"(\d+)x M(2\.5|3)", ins):
            n_ins += int(n_)
        if "16 max" in ins:
            n_ins += 16
        if n_ins:
            it["fasteners"] = list(screws) + [("RRP-096", n_ins)]
    add(it)

for (i, n, mat, q) in IMUB:
    add(dict(id=i, sys="09", name=n, type="MAKE", status="MAKE", qty=q, maker="AU team", pn=i, material=mat,
             cadq="A", holds="RRP-063", src="cad13",
             notes="Option to M-36: acrylic stack on the existing green 19 mm alu bracket. Laser cut 3 mm; cut C1 coupon first to check the bracket hole pattern (from photos, +/-0.5 mm).",
             fasteners=([("RRP-091", 4), ("RRP-092", 4)] if i.endswith("P1") else ([("RRP-081", 4), ("RRP-093", 4)] if i.endswith("P3") else ([("RRP-134", 4)] if i.endswith("P2a") else [])))))

for (i, n, f) in AERO:
    add(dict(id=i, sys="10", name=n, type="MAKE", status="STUDY", qty=1 if "90" not in i else 0, maker="AU team", pn=i,
             material="0.5 mm PC (vacuum formed)" if i in ("RR27-AERO-01", "RR27-AERO-02") else "",
             cadq="A", src="cad10", aerofile=f,
             notes="Rev B (1 front + 1 rear D435i). Body choice still open: full-width shell vs open-wheel aero. CdA 0.035 faired vs 0.054 (EST), ~136 g shell."))

# ---------------------------------------------------------------- 4. purchase lines
for (pid, where, line, q, each, cur, link, note) in BUY:
    inr = each * (GBP / 1.2 if cur == "GBP" else USD if cur == "USD" else 1)
    items[pid]["buy"].append(dict(where=where, line=line, qty=q, each=each, cur=cur, inr=round(inr * q), link=link, note=note))

# used_by (which mounts hold / use the part)
for it in items.values():
    for h in [x.strip() for x in it.get("holds", "").split(",") if x.strip()]:
        if h in items:
            items[h]["used_by"].append(it["id"])
    for fid, n in it["fasteners"]:
        if fid in items:
            items[fid]["used_by"].append(f"{it['id']} x{n}")

# ---------------------------------------------------------------- copy files + write PART.md
os.makedirs(OUT, exist_ok=True)

def folder_of(it):
    s = SYS[it["sys"]]
    return os.path.join(OUT, f"{s[0]}_{s[1]}", f"{it['id']}_{slug(it['name'])}")

def cp(src, dst_dir):
    os.makedirs(dst_dir, exist_ok=True)
    d = os.path.join(dst_dir, os.path.basename(src))
    shutil.copy2(src, d)
    return d

def render_stl(stl, png):
    import trimesh, numpy as np
    import matplotlib; matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    from mpl_toolkits.mplot3d.art3d import Poly3DCollection
    m = trimesh.load(stl, force="mesh")
    if len(m.faces) > 40000:
        m = m.simplify_quadric_decimation(face_count=40000) if hasattr(m, "simplify_quadric_decimation") else m
    fig = plt.figure(figsize=(4, 4), dpi=110)
    ax = fig.add_subplot(111, projection="3d")
    tri = m.vertices[m.faces]
    n = m.face_normals
    light = np.clip(n @ np.array([0.4, -0.5, 0.75]) / 1.0, 0.15, 1)
    cols = np.c_[0.20 + 0.0 * light, 0.42 * light + 0.2, 0.75 * light + 0.15, np.ones_like(light)]
    pc = Poly3DCollection(tri, facecolors=np.clip(cols, 0, 1), edgecolor="none")
    ax.add_collection3d(pc)
    mn, mx = m.bounds
    c = (mn + mx) / 2; r = (mx - mn).max() / 2
    ax.set_xlim(c[0] - r, c[0] + r); ax.set_ylim(c[1] - r, c[1] + r); ax.set_zlim(c[2] - r, c[2] + r)
    ax.view_init(28, -55); ax.set_axis_off()
    ext = mx - mn
    ax.set_title(f"{os.path.basename(stl)[:40]}\n{ext[0]:.0f} x {ext[1]:.0f} x {ext[2]:.0f} mm (print pose)", fontsize=7)
    fig.savefig(png, bbox_inches="tight"); plt.close(fig)

stl_for = {}
for it in items.values():
    d = folder_of(it)
    os.makedirs(d, exist_ok=True)
    F = it["files"]
    # parts_list CAD
    if it.get("rp_folder"):
        for f in sorted(glob.glob(f"{RP}/{it['rp_folder']}/1_CAD/*")):
            if os.path.getsize(f) > SKIP_BIG:
                it["links"].append((f"Large CAD not copied: {os.path.basename(f)}", f"{GH}/tree/claude/project-thread-2bb07e/cad/07_rr27-new-car-real-parts/RR27_new_car_real_parts_2026-12-16/parts/{it['rp_folder']}/1_CAD"))
                continue
            F["cad"].append(cp(f, d + "/cad"))
    if it["id"] == "RRP-001":
        F["datasheet"].append(cp("/mnt/project-files/rr27-new-car-real-parts-2026-12-16/68277-4_parts_list.pdf", d + "/datasheet"))
    for kind, path in DSLOCAL.get(it["id"], []):
        if kind == "copy":
            if path.endswith("68277-4_parts_list.pdf"):
                continue
            F["datasheet"].append(cp(path, d + "/datasheet"))
        else:
            it["links"].append((f"Datasheet (repo): {os.path.basename(path)}", "REPO:" + path))
    if it["id"] in DSURL:
        it["links"].append(("Official documentation", DSURL[it["id"]]))
    # mounts
    md = it.get("mdir")
    if md is not None:
        base = it["id"].replace("RR27-", "RR27-")
        if srcdir.get(md):
            for f in sorted(glob.glob(f"{srcdir[md]}/{it['id']}_*")):
                F["cad"].append(cp(f, d + "/cad"))
        # SolidWorks native part
        key = it["id"]
        sw = sorted(glob.glob(f"{W14}/cad/09_rr27-solidworks-native/parts/{key}_*.SLDPRT"))
        if key == "RR27-M-26e":
            sw = sorted(glob.glob(f"{W14}/cad/09_rr27-solidworks-native/parts/RR27-M-26d_*.SLDPRT"))
        if not sw and key.endswith("b") and key[:-1] + "_" not in key:
            sw = sorted(glob.glob(f"{W14}/cad/09_rr27-solidworks-native/parts/{key[:-1]}_*.SLDPRT"))
        for f in sw:
            if os.path.getsize(f) > 2000:  # real file, not LFS pointer
                F["cad"].append(cp(f, d + "/cad"))
            else:
                it["links"].append((f"SolidWorks part {os.path.basename(f)}", f"{GH}/blob/claude/project-thread-2bb07e/cad/09_rr27-solidworks-native/parts/{os.path.basename(f)}"))
    if it["id"] == "RRP-075":
        for f in ["BX_signature_box.SLDPRT", "BX_lid.SLDPRT", "BX_shelf.SLDPRT"]:
            F["cad"].append(cp(f"{W14}/cad/09_rr27-solidworks-native/parts/{f}", d + "/cad"))
    if it["id"] == "RRP-073":
        it["links"].append(("Bar-to-mast block (aluminium) SolidWorks part", f"{GH}/blob/claude/project-thread-2bb07e/cad/09_rr27-solidworks-native/parts/RR27-M-26e_mast_clamp_block.SLDPRT"))
    # IMU base
    if it["id"].startswith("RR27-IMUB"):
        suf = it["id"].split("-")[-1]
        for f in glob.glob(f"{IMU}/per-part/*_{suf}.dxf"):
            F["drawing"].append(cp(f, d + "/drawing"))
        if suf == "P1":
            for f in ["RR27_IMU_base_drawing.pdf", "RR27_IMU_base_ALL_3mm_acrylic_CUT_ONLY.dxf", "RR27_IMU_base_ALL_3mm_acrylic.dxf"]:
                F["drawing"].append(cp(f"{IMU}/{f}", d + "/drawing"))
            F["cad"].append(cp(f"{IMU}/RR27_IMU_base_stack_on_bracket.step", d + "/cad"))
            F["images"].append(cp(f"{IMU}/RR27_IMU_base_3D_preview.png", d + "/images"))
    # aero
    if it.get("aerofile"):
        F["cad"].append(cp(f"{AER}/{it['aerofile']}", d + "/cad"))
        if it["id"] == "RR27-AERO-01":
            F["drawing"].append(cp(f"{AER}/RR27_aero_spec_sheet.pdf", d + "/drawing"))
            F["drawing"].append(cp(f"{AER}/RR27_aero_sections_2D_sheet.dxf", d + "/drawing"))
    # thumbnails for STL
    for f in list(F["cad"]):
        if f.lower().endswith(".stl"):
            png = os.path.join(d, "images", os.path.basename(f)[:-4] + ".png")
            os.makedirs(os.path.dirname(png), exist_ok=True)
            try:
                render_stl(f, png); F["images"].append(png)
            except Exception as e:
                print("render fail", f, e)

# ---------------------------------------------------------------- helpers for markdown
def rel(path, frm):
    return os.path.relpath(path, frm).replace(os.sep, "/")

def link_md(label, url, frm):
    if url.startswith("REPO:"):
        return f"[{label}]({rel(os.path.join(REPO_ROOT, url[5:]), frm)})"
    if url.startswith("http"):
        u = url.split(" ")[0]
        rest = url[len(u):]
        return f"[{label}]({u}){rest}"
    return f"{label}: {url}"

REPO_ROOT = os.path.dirname(OUT.rstrip("/"))

def src_line(it):
    k = it.get("src")
    if not k or k not in SRC:
        return ""
    path, pr, did = SRC[k]
    return f"Source package: repo `{path}` (PR #{pr}) · [Drive folder]({drive_folder(did)})"

def buy_total(it):
    return sum(b["inr"] for b in it["buy"])

def fmt_inr(v):
    s = f"{v:,.0f}"
    return "Rs " + s

# ---------------------------------------------------------------- fastener roll-up
roll = {}
for it in items.values():
    if it["status"] in ("WITHDRAWN", "BENCH-ONLY") or it["id"].startswith("RR27-IMUB"):
        continue
    for fid, n in it["fasteners"]:
        roll.setdefault(fid, []).append((it["id"], n))
thumb = sum(n for it in items.values() if it["status"] not in ("WITHDRAWN", "BENCH-ONLY") for fid, n in it["fasteners"]
            if fid == "RRP-086" and it["id"] != "RR27-M-24")

for fid, lst in roll.items():
    tot = sum(n for _, n in lst)
    if not items[fid]["qty"]:
        items[fid]["qty"] = tot
        items[fid]["notes"] = (items[fid]["notes"] + f" Qty = total used by our mounts (fastener roll-up); buy 20-50 % spare.").strip()

# ---------------------------------------------------------------- PART.md
for it in items.values():
    d = folder_of(it)
    st = it["status"]
    L = [f"# {it['id']} — {it['name']}", "",
         f"**System:** {SYS[it['sys']][2]} · **Type:** {it['type']} · **Status:** `{st}` ({STATUS[st]}) · **Qty on car:** {it['qty']}", ""]
    if it.get("current"):
        L += [f"> **Current design:** {it['current']}", ""]
    L += ["| Field | Value |", "|---|---|"]
    for k, lab in [("maker", "Maker"), ("pn", "Part no."), ("spec", "Key spec / size (mm)"), ("material", "Material"), ("mass", "Mass")]:
        if it.get(k):
            L.append(f"| {lab} | {str(it[k]).replace('|', '/')} |")
    L.append(f"| CAD quality | {it['cadq']}: {CADQ.get(it['cadq'], '')} |")
    if it.get("holds"):
        L.append(f"| Holds / used with | {it['holds']} |")
    if it["used_by"]:
        L.append(f"| Used by | {', '.join(sorted(set(it['used_by'])))} |")
    L.append("")
    # files
    L += ["## Files in this folder", ""]
    any_f = False
    for k, lab in [("cad", "CAD (STEP / STL / 3MF / SLDPRT)"), ("drawing", "Drawings (PDF / DXF)"), ("datasheet", "Datasheets"), ("images", "Images")]:
        fl = it["files"][k]
        if fl:
            any_f = True
            L.append(f"**{lab}:** " + ", ".join(f"[{os.path.basename(f)}]({rel(f, d)})" for f in fl))
            L.append("")
    if not any_f:
        L += ["_None yet._", ""]
    if it["links"]:
        L += ["## Links", ""] + [f"- {link_md(a, b, d)}" for a, b in it["links"]] + [""]
    s = src_line(it)
    if s:
        L += [s, ""]
    if it["fasteners"]:
        L += ["## Fasteners and inserts for this part", "", "| Item | Qty (all pieces) |", "|---|---|"]
        for fid, n in it["fasteners"]:
            nm = items[fid]["name"] if fid in items else fid
            L.append(f"| {fid} {nm} | {n} |")
        L.append("")
    if it["buy"]:
        L += ["## Buying (16 Dec FINAL purchase list)", "", "| Seller | Line | Qty | Each | Rs (ex VAT) | Note |", "|---|---|---|---|---|---|"]
        for b in it["buy"]:
            lk = f"[{b['where']}]({b['link']})" if b["link"] else b["where"]
            L.append(f"| {lk} | {b['line']} | {b['qty']} | {b['each']} {b['cur']} | {b['inr']:,} | {b['note']} |")
        L.append("")
    if it["verify"]:
        L += ["## VERIFY before relying on it", "", it["verify"], ""]
    if it["notes"]:
        L += ["## Notes", "", it["notes"], ""]
    L += [f"_Generated {TODAY} by `vehicle-kb/tools/build_kb.py`. Edit `kbdata.py`, not this file._", ""]
    open(os.path.join(d, "PART.md"), "w").write("\n".join(L))

# ---------------------------------------------------------------- gaps
def gaps_for(it):
    g = []
    if it["status"] in ("WITHDRAWN",):
        return g
    if it["cadq"] == "D":
        g.append("No CAD: measure")
    if it["cadq"] == "C":
        g.append("CAD is an envelope only")
    if it["type"] in ("BUY", "KIT", "OWNED") and not it["files"]["datasheet"] and not any("atasheet" in a or "documentation" in a for a, _ in it["links"]) and it["sys"] not in ("11", "12"):
        g.append("No datasheet")
    if it["status"] == "NOT-ON-LIST":
        g.append("Not on purchase list")
    if it["type"] == "MAKE" and it["status"] == "MAKE" and not it["files"]["drawing"]:
        g.append("No 2D drawing for the shop")
    if it["type"] == "MAKE" and it["status"] in ("PRINT-NOW", "MEASURE-FIRST", "WAIT") and not any(f.endswith(".step") for f in it["files"]["cad"]):
        g.append("No STEP (STL/SLDPRT only)")
    if it["verify"]:
        g.append("VERIFY open")
    return g

# ---------------------------------------------------------------- register rows
COLS = ["ID", "Name", "System", "Type", "Status", "Qty on car", "Maker", "Part no.", "Key spec / size", "Material", "Mass",
        "CAD quality", "Files: CAD", "Files: drawings", "Files: datasheets", "Files: images", "Holds / used with",
        "Used by", "Fasteners (id x qty)", "Bought from", "Buy link", "Planned spend Rs", "Datasheet / doc link",
        "Current design", "VERIFY", "Gaps", "Repo folder", "Notes"]
rows = []
for it in sorted(items.values(), key=lambda x: (x["sys"], x["id"])):
    d = folder_of(it)
    ds = next((b.split(" ")[0] for a, b in it["links"] if ("atasheet" in a or "documentation" in a) and b.startswith("http")), "")
    rows.append([it["id"], it["name"], f"{it['sys']} {SYS[it['sys']][2]}", it["type"], it["status"], it["qty"], it["maker"], it["pn"],
                 it["spec"], it["material"], it["mass"], it["cadq"],
                 len(it["files"]["cad"]), len(it["files"]["drawing"]), len(it["files"]["datasheet"]), len(it["files"]["images"]),
                 it["holds"], ", ".join(sorted(set(it["used_by"]))), ", ".join(f"{a} x{b}" for a, b in it["fasteners"]),
                 "; ".join(sorted(set(b["where"] for b in it["buy"]))), (it["buy"][0]["link"] if it["buy"] else ""),
                 buy_total(it) or "", ds, it.get("current", ""), it["verify"], "; ".join(gaps_for(it)),
                 rel(d, REPO_ROOT), it["notes"]])

os.makedirs(f"{OUT}/00_REGISTER", exist_ok=True)
with open(f"{OUT}/00_REGISTER/RR27_master_parts_register.csv", "w", newline="") as f:
    w = csv.writer(f); w.writerow(COLS); w.writerows(rows)
with open(f"{OUT}/00_REGISTER/RR27_fastener_rollup.csv", "w", newline="") as f:
    w = csv.writer(f); w.writerow(["Fastener ID", "Name", "Total on car", "Where (mount x qty)", "On purchase list?"])
    for fid in sorted(roll):
        it = items[fid]
        w.writerow([fid, it["name"], sum(n for _, n in roll[fid]), ", ".join(f"{a} x{b}" for a, b in roll[fid]),
                    "yes" if it["buy"] or it["status"] == "ON-LIST" else "NO"])
json.dump({k: {kk: vv for kk, vv in v.items() if kk != "files"} | {"files": {kk: [rel(x, REPO_ROOT) for x in vv] for kk, vv in v["files"].items()}}
           for k, v in items.items()}, open(f"{OUT}/00_REGISTER/register.json", "w"), indent=1, default=str)

# ---------------------------------------------------------------- xlsx
from openpyxl import Workbook
from openpyxl.styles import Font, PatternFill, Alignment
from openpyxl.utils import get_column_letter
wb = Workbook()
ws = wb.active; ws.title = "README"
readme_rows = [
    ["RR27 Vehicle Master Parts Register (ICRA 2027 RoboRacer, Ahmedabad University)"],
    [f"Generated {TODAY} from vehicle-kb/tools/kbdata.py. One row per item on or for the car, screws to sockets."],
    ["IDs: RRP-NNN = bought / kit / owned / standard part (Parts Library numbering). RR27-M-NN = our mount (printed or machined). RR27-IMUB = acrylic IMU base. RR27-AERO = aero body study."],
    ["Each ID has a folder in the repo vehicle-kb/<system>/<ID>_<name>/ with PART.md, cad/, drawing/, datasheet/, images/. Drive mirrors the same tree (zip per system)."],
    ["Status codes: see sheet 'Status codes'. Gaps column = what is still missing for that part."],
    ["Prices: 16 Dec FINAL purchase list, ex UK VAT, GBP 120.73, USD 92.1. The purchase list itself stays the authority for ordering."],
    ["Dimensions authority: design-lead package sheet '1 Master dims'. Physical truth: calipers on the real car (VERIFY column)."],
]
for r in readme_rows:
    ws.append(r)
ws["A1"].font = Font(bold=True, size=14)
ws.column_dimensions["A"].width = 160

def sheet(name, header, data, widths=None):
    s = wb.create_sheet(name)
    s.append(header)
    for r in data:
        s.append(r)
    for c in s[1]:
        c.font = Font(bold=True, color="FFFFFF"); c.fill = PatternFill("solid", fgColor="1F3864")
        c.alignment = Alignment(wrap_text=True, vertical="top")
    s.freeze_panes = "C2"
    s.auto_filter.ref = s.dimensions
    for i, h in enumerate(header, 1):
        s.column_dimensions[get_column_letter(i)].width = (widths or {}).get(h, 14)
    return s

W = {"Name": 42, "Key spec / size": 30, "Notes": 60, "VERIFY": 40, "Gaps": 30, "Repo folder": 40, "Buy link": 30,
     "Datasheet / doc link": 30, "Fasteners (id x qty)": 30, "Used by": 25, "Current design": 30, "System": 24, "Maker": 18}
reg = sheet("Master register", COLS, rows, W)
fill = {"ON-LIST": "FFF2CC", "NOT-ON-LIST": "F8CBAD", "OWNED": "E2EFDA", "IN-KIT": "DDEBF7", "PRINT-NOW": "C6EFCE",
        "MEASURE-FIRST": "FFEB9C", "WAIT": "FFEB9C", "WITHDRAWN": "D9D9D9", "MAKE": "E4DFEC", "STUDY": "EDEDED", "OPTION": "EDEDED", "BENCH-ONLY": "D9D9D9"}
for row in reg.iter_rows(min_row=2):
    c = row[4]
    if c.value in fill:
        c.fill = PatternFill("solid", fgColor=fill[c.value])
    for x in row:
        x.alignment = Alignment(wrap_text=False, vertical="top")

fr = [[fid, items[fid]["name"], sum(n for _, n in roll[fid]), ", ".join(f"{a} x{b}" for a, b in roll[fid]),
       "yes" if items[fid]["buy"] or items[fid]["status"] == "ON-LIST" else "NO"] for fid in sorted(roll)]
sheet("Fastener roll-up", ["Fastener ID", "Name", "Total on car", "Where (mount x qty)", "On purchase list?"], fr,
      {"Name": 50, "Where (mount x qty)": 90})
pr = []
for it in items.values():
    for b in it["buy"]:
        pr.append([it["id"], it["name"], b["where"], b["line"], b["qty"], b["each"], b["cur"], b["inr"], b["note"], b["link"]])
sheet("Purchase lines", ["ID", "Part", "Seller", "Line", "Qty", "Each", "Cur", "Rs ex VAT", "Note", "Link"], pr,
      {"Part": 40, "Line": 45, "Note": 30, "Link": 50})
prt = []
for it in sorted(items.values(), key=lambda x: x["id"]):
    if it["id"].startswith("RR27-"):
        prt.append([it["id"], it["name"], it["material"], it["status"], it["qty"], it["spec"], it["mass"], it["holds"],
                    ", ".join(f"{a} x{b}" for a, b in it["fasteners"]), ", ".join(os.path.basename(x) for x in it["files"]["cad"]), it["notes"]])
sheet("Our parts (M, IMUB, AERO)", ["ID", "Name", "Material", "Status", "Qty", "Size mm", "Mass", "Holds", "Fasteners", "Files", "Notes"], prt,
      {"Name": 40, "Fasteners": 40, "Files": 60, "Notes": 70})
gp = [[r[0], r[1], r[4], r[25]] for r in rows if r[25]]
sheet("Gaps", ["ID", "Name", "Status", "Gaps"], gp, {"Name": 50, "Gaps": 70})
sheet("Status codes", ["Code", "Meaning"], [[k, v] for k, v in STATUS.items()] + [["", ""]] + [[f"CAD {k}", v] for k, v in CADQ.items()],
      {"Meaning": 80})
wb.save(f"{OUT}/00_REGISTER/RR27_Vehicle_Master_Parts_Register_{TODAY}.xlsx")

# ---------------------------------------------------------------- system READMEs
counts = {}
for s in SYSTEMS:
    sd = f"{OUT}/{s[0]}_{s[1]}"
    its = sorted([it for it in items.values() if it["sys"] == s[0]], key=lambda x: x["id"])
    counts[s[0]] = len(its)
    L = [f"# {s[0]} {s[2]}", "", f"{len(its)} items. Click an ID for its page (spec, files, links, buying, VERIFY).", "",
         "| ID | Name | Status | Qty | CAD | Files | Gaps |", "|---|---|---|---|---|---|---|"]
    for it in its:
        nf = sum(len(v) for v in it["files"].values())
        L.append(f"| [{it['id']}]({rel(folder_of(it), sd)}/PART.md) | {it['name'].replace('|', '/')} | `{it['status']}` | {it['qty']} | {it['cadq']} | {nf} | {'; '.join(gaps_for(it))} |")
    L.append("")
    open(f"{sd}/README.md", "w").write("\n".join(L))

# ---------------------------------------------------------------- stats for index
stats = dict(total=len(items), by_status={}, files=sum(sum(len(v) for v in it["files"].values()) for it in items.values()),
             thumb=thumb, gaps=len(gp), counts=counts)
for it in items.values():
    stats["by_status"][it["status"]] = stats["by_status"].get(it["status"], 0) + 1
json.dump(stats, open(f"{OUT}/00_REGISTER/stats.json", "w"), indent=1)
print(json.dumps(stats, indent=1))
