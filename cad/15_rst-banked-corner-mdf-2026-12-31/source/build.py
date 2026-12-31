"""Generate the whole RST banked-corner kit: laser DXFs, nested sheets, 3D model, checks.

    python build.py OUTDIR
"""
import json
import math
import os
import sys
import time

import numpy as np
import trimesh
from shapely.geometry import Polygon, Point, box
from shapely.ops import unary_union

import params as P
import parts as PT
import output as O
import model3d as M3


def ring_len(poly):
    L = poly.exterior.length + sum(r.length for r in poly.interiors)
    return L


def coupon_parts():
    """fit-test coupon: slots at nominal +- offsets, dowel holes, a strip, knob pair, key + pocket."""
    out = []
    offs = [-0.20, -0.15, -0.10, -0.05, 0.0, 0.05, 0.10, 0.15, 0.20]
    W = 30 + 20 * len(offs)
    plate = box(0, 0, W, 78)
    cuts = []
    labels = []
    for i, o in enumerate(offs):
        x = 25 + 20 * i
        w = P.T + o
        cuts.append(box(x - w / 2, 48, x + w / 2, 79))
        labels.append((f"{o:+.2f}".replace("+0.", "+.").replace("-0.", "-."), x, 40))
    for i, dh in enumerate([7.7, 7.8, 7.9, 8.0, 8.1]):
        x = 25 + 34 * i
        cuts.append(Point(x, 18).buffer(dh / 2, quad_segs=32))
        labels.append((f"{dh:.1f}", x + 12, 18))
    plate = plate.difference(unary_union(cuts))
    p = PT.Part("TEST-SLOTS", "test", "test", plate)
    eng = []
    for (txt, x, y) in labels:
        lines, w = O.text_lines(txt, 3.6)
        for l in lines:
            eng.append([(x - w / 2 + a, y - 1.8 + b) for a, b in l])
    p.engrave = eng
    out.append(p)
    strip = PT.Part("TEST-STRIP", "test", "test", box(0, 0, 90, 20))
    out.append(strip)
    # knob pair
    k = PT.knob_shape()
    male = unary_union([box(-25, -30, 25, 0), k])
    female = box(-25, 0, 25, 40).difference(k)
    out.append(PT.Part("TEST-KNOB-M", "test", "test", male))
    out.append(PT.Part("TEST-KNOB-F", "test", "test", female))
    kp = PT.key_part()
    kp.id = "TEST-KEY"
    kp.kind = "test"
    kp.module = "test"     # so it is nested on the fit-test sheet with its pocket
    out.append(kp)
    kk = P.KEY
    pocket = Polygon([(-kk["end"] / 2, -kk["half_len"]), (kk["end"] / 2, -kk["half_len"]), (kk["neck"] / 2, 0.0),
                      (kk["end"] / 2, kk["half_len"]), (-kk["end"] / 2, kk["half_len"]), (-kk["neck"] / 2, 0.0)])
    pp = box(-35, -45, 35, 45).difference(pocket)
    out.append(PT.Part("TEST-POCKET", "test", "test", pp))
    return out


def main(outdir):
    t0 = time.time()
    os.makedirs(outdir, exist_ok=True)
    report = dict(generated=time.strftime("%Y-%m-%d %H:%M"), params={k: getattr(P, k) for k in dir(P)
                  if k.isupper() and not k.startswith("_") and isinstance(getattr(P, k), (int, float, str, list, tuple, dict))})
    all_parts = {}
    module_info = {}
    meshes = {}
    for mtype in P.MODULE_ORDER:
        print("module", mtype, flush=True)
        parts, info = PT.build_module(mtype)
        module_info[mtype] = info
        for p in parts:
            txt = p.id
            if p.kind == "deck" and mtype.startswith("T"):
                txt = p.id + " >"      # arrow points to the higher-bank end
            O.label_part(p, txt, hmax=9.0 if p.kind in ("deck", "wall") else 7.0)
            # make sure the arrow (if any) points the right way: the label is laid along the part's long axis
            all_parts[p.id] = p
        meshes[mtype] = {p.id: M3.part_mesh(p) for p in parts}
    key = PT.key_part()
    O.label_part(key, "K", hmax=6)
    all_parts["K"] = key
    for c in coupon_parts():
        all_parts[c.id] = c

    # fix arrow direction on transition deck panels: the '>' must point to increasing phi
    for pid, p in all_parts.items():
        if p.kind == "deck" and p.module.startswith("T") and p.engrave:
            F = p.flat
            band_r = [P.R_I, P.DECK_BANDS[0], P.DECK_BANDS[1], P.R_O - 40][p.band:p.band + 2]
            rm = sum(band_r) / 2
            a = F.to2d([rm], [0.0])[0]
            b = F.to2d([rm], [P.MODULE_DEG * P.DEG])[0]
            want = (b - a) / np.linalg.norm(b - a)
            pts = np.array([q for l in p.engrave for q in l])
            first = np.array(p.engrave[0][0])
            lastl = np.array(p.engrave[-1])
            text_dir = lastl.mean(axis=0) - first
            if np.dot(text_dir, want) < 0:
                # rotate the label 180 deg about its centre
                c = pts.mean(axis=0)
                p.engrave = [[tuple(2 * c - np.array(q)) for q in l] for l in p.engrave]
                # re-order so that reading direction flips but glyphs stay upright is not needed for ids

    # ---------------------------------------------------------------- DXF per part
    pdir = os.path.join(outdir, "dxf_parts")
    for pid, p in all_parts.items():
        sub = os.path.join(pdir, p.module)
        os.makedirs(sub, exist_ok=True)
        O.write_part_dxf(os.path.join(sub, f"{pid}.dxf"), p)

    # ---------------------------------------------------------------- nesting per module type
    sdir = os.path.join(outdir, "dxf_sheets")
    os.makedirs(sdir, exist_ok=True)
    sheets_summary = {}
    groups = {m: [pid for pid, p in all_parts.items() if p.module == m] for m in P.MODULE_ORDER}
    groups["KEYS"] = None
    groups["00_TEST"] = [pid for pid, p in all_parts.items() if p.module == "test"]
    groups["HAIRPIN_180_ALL"] = None
    n_keys = 3 * (len(P.HAIRPIN) - 1)
    shape_of = lambda k: k.split("#")[0]
    for g, pids in groups.items():
        if g == "KEYS":
            items = [(f"K#{i + 1}", O.kerf_comp(key.poly)) for i in range(n_keys)]
            lookup = {f"K#{i + 1}": key for i in range(n_keys)}
        elif g == "HAIRPIN_180_ALL":
            # every part of a full 180 deg hairpin (all copies + keys) nested together: fewest sheets
            items, lookup = [], {}
            for m, cnt in P.COUNT_180.items():
                for c in range(cnt):
                    for pid, p in all_parts.items():
                        if p.module == m:
                            k = f"{pid}#{c + 1}"
                            items.append((k, O.kerf_comp(p.poly)))
                            lookup[k] = p
            for i in range(n_keys):
                items.append((f"K#{i + 1}", O.kerf_comp(key.poly)))
                lookup[f"K#{i + 1}"] = key
        else:
            items = [(pid, O.kerf_comp(all_parts[pid].poly)) for pid in pids]
            lookup = {pid: all_parts[pid] for pid in pids}
        print("nest", g, len(items), flush=True)
        sheets = O.nest(items, shape_of=shape_of)
        sub = os.path.join(sdir, g)
        os.makedirs(sub, exist_ok=True)
        info = []
        for i, placed in enumerate(sheets):
            name = f"{g}_sheet{i + 1:02d}of{len(sheets):02d}"
            O.write_sheet_dxf(os.path.join(sub, name + ".dxf"), placed, lookup, name)
            O.sheet_png(os.path.join(sub, name + ".png"), placed, lookup,
                        f"{name}  ({P.SHEET[0]:.0f} x {P.SHEET[1]:.0f} mm, {P.T:g} mm MDF, kerf comp {P.KERF} mm)")
            cut = sum(ring_len(O.kerf_comp(lookup[k].poly)) for k, *_ in placed)
            eng = sum(sum(np.linalg.norm(np.diff(np.array(l), axis=0), axis=1).sum() for l in lookup[k].engrave)
                      for k, *_ in placed)
            used = sum(lookup[k].poly.area for k, *_ in placed)
            info.append(dict(sheet=name, parts=[k for k, *_ in placed], cut_m=round(cut / 1000, 2),
                             engrave_m=round(eng / 1000, 2), fill=round(used / (P.SHEET[0] * P.SHEET[1]), 3)))
        sheets_summary[g] = info
    report["sheets"] = sheets_summary

    # ---------------------------------------------------------------- parts table
    rows = []
    for pid, p in all_parts.items():
        g = p.poly
        mrr = g.minimum_rotated_rectangle
        c = list(mrr.exterior.coords)
        a = math.dist(c[0], c[1])
        b = math.dist(c[1], c[2])
        rows.append(dict(id=pid, module=p.module, kind=p.kind, note=p.note, size_mm=[round(max(a, b), 1), round(min(a, b), 1)],
                         area_cm2=round(g.area / 100, 1), mass_g=round(g.area * P.T * P.RHO_MDF * 1000, 0),
                         cut_m=round(ring_len(g) / 1000, 3), fits_bed=(max(a, b) <= P.MAX_PART[0] and min(a, b) <= P.MAX_PART[1])))
    report["parts"] = rows

    # ---------------------------------------------------------------- 3D models
    mdir = os.path.join(outdir, "model")
    os.makedirs(mdir, exist_ok=True)
    colors = {"rib": [192, 57, 43, 255], "stringer": [36, 113, 163, 255], "wall": [125, 60, 152, 255],
              "deck": [214, 170, 110, 255]}
    for mtype in P.MODULE_ORDER:
        sc = trimesh.Scene()
        for pid, m in meshes[mtype].items():
            mm = m.copy()
            mm.visual.face_colors = colors[all_parts[pid].kind]
            sc.add_geometry(mm, node_name=pid)
        sc.export(os.path.join(mdir, f"module_{mtype}.glb"))
        trimesh.util.concatenate(list(meshes[mtype].values())).export(os.path.join(mdir, f"module_{mtype}.stl"))
    # full 180 deg hairpin
    sc = trimesh.Scene()
    corner_meshes = []
    for i, name in enumerate(P.HAIRPIN):
        mt = name.rstrip("'")
        Mx = M3.module_transform(i, name.endswith("'"))
        for pid, m in meshes[mt].items():
            mm = M3.place(m, Mx)
            mm.visual.face_colors = colors[all_parts[pid].kind]
            sc.add_geometry(mm, node_name=f"{i:02d}_{name}_{pid}")
            corner_meshes.append((i, name, pid, mm))
    # lead-in ramps at both free ends
    for i, mirrored in ((0, False), (len(P.HAIRPIN) - 1, True)):
        Mx = M3.module_transform(i, mirrored)
        for sgm in range(4):
            rmm = M3.ramp_mesh()
            # local ramp: X = run (high side at X = 70), Y = height, Z = length.
            # module frame: free bank-0 edge lies on the +x axis, the module is at y > 0.
            T = np.eye(4)
            T[:3, 0] = [0, 1, 0]
            T[:3, 1] = [0, 0, 1]
            T[:3, 2] = [1, 0, 0]
            T[:3, 3] = [P.R_I + 245 * sgm, -70.0, 0]
            rmm.apply_transform(T)
            rmm = M3.place(rmm, Mx)
            rmm.visual.face_colors = [90, 90, 90, 255]
            sc.add_geometry(rmm, node_name=f"ramp_{i}_{sgm}")
    sc.export(os.path.join(mdir, "corner_180deg_hairpin.glb"))
    # printable ramp
    sdir3 = os.path.join(outdir, "print_stl")
    os.makedirs(sdir3, exist_ok=True)
    M3.ramp_mesh().export(os.path.join(sdir3, "LEAD-IN-RAMP_245mm_print-x8.stl"))

    # ---------------------------------------------------------------- checks
    import checks
    report["checks"] = checks.run_all(all_parts, meshes, module_info, corner_meshes, outdir)
    report["build_s"] = round(time.time() - t0, 1)
    with open(os.path.join(outdir, "report.json"), "w") as f:
        json.dump(report, f, indent=1, default=lambda o: float(o) if isinstance(o, (np.floating,)) else str(o))
    # keep objects for renders
    return all_parts, meshes, module_info, corner_meshes, report


if __name__ == "__main__":
    main(sys.argv[1] if len(sys.argv) > 1 else "../out")
