"""Renders for the build manual: hairpin hero shot, exploded module, assembly steps, joint close-up.

Run:  xvfb-run -a python render.py ../out/renders
Uses VTK offscreen. Meshes come straight from parts.py / model3d.py (same geometry as the DXFs).
"""
import math
import os
import sys

import numpy as np
import vtk
from vtk.util.numpy_support import numpy_to_vtk, numpy_to_vtkIdTypeArray
from PIL import Image

import params as P
import parts as PT
import model3d as M3

D = P.DEG
COL = {"rib": (0.80, 0.30, 0.25), "stringer": (0.22, 0.47, 0.70), "wall": (0.55, 0.36, 0.66),
       "deck": (0.86, 0.72, 0.52), "key": (0.20, 0.55, 0.30), "car": (0.15, 0.15, 0.17), "ramp": (0.4, 0.4, 0.4),
       "floor": (0.93, 0.93, 0.93)}


def poly_of(mesh):
    pts = vtk.vtkPoints()
    pts.SetData(numpy_to_vtk(np.ascontiguousarray(mesh.vertices, dtype=np.float64), deep=True))
    f = np.asarray(mesh.faces, dtype=np.int64)
    cells = np.hstack([np.full((len(f), 1), 3, dtype=np.int64), f]).ravel()
    ca = vtk.vtkCellArray()
    ca.SetCells(len(f), numpy_to_vtkIdTypeArray(cells, deep=True))
    pd = vtk.vtkPolyData()
    pd.SetPoints(pts)
    pd.SetPolys(ca)
    return pd


def actor_of(mesh, color, opacity=1.0, edges=False):
    m = vtk.vtkPolyDataMapper()
    m.SetInputData(poly_of(mesh))
    a = vtk.vtkActor()
    a.SetMapper(m)
    pr = a.GetProperty()
    pr.SetColor(*color)
    pr.SetOpacity(opacity)
    pr.SetInterpolationToFlat()
    pr.SetAmbient(0.25)
    pr.SetDiffuse(0.75)
    pr.SetSpecular(0.05)
    if edges:
        pr.EdgeVisibilityOn()
        pr.SetEdgeColor(0.25, 0.25, 0.25)
        pr.SetLineWidth(0.5)
    return a


def label_actor(text, pos, size=44, color=(0.1, 0.1, 0.1)):
    t = vtk.vtkBillboardTextActor3D()
    t.SetInput(text)
    t.SetPosition(*pos)
    tp = t.GetTextProperty()
    tp.SetFontSize(size)
    tp.SetColor(*color)
    tp.SetBold(True)
    tp.SetJustificationToCentered()
    tp.SetBackgroundColor(1, 1, 1)
    tp.SetBackgroundOpacity(0.75)
    return t


def render(actors, cam, path, size=(1600, 1000), ssaa=2, labels=(), title=None):
    ren = vtk.vtkRenderer()
    ren.SetBackground(1, 1, 1)
    ren.SetBackground2(0.88, 0.91, 0.95)
    ren.GradientBackgroundOn()
    for a in actors:
        ren.AddActor(a)
    for l in labels:
        ren.AddActor(l)
    lk = vtk.vtkLightKit()
    lk.SetKeyLightIntensity(0.85)
    lk.AddLightsToRenderer(ren)
    rw = vtk.vtkRenderWindow()
    rw.SetOffScreenRendering(1)
    rw.AddRenderer(ren)
    rw.SetSize(size[0] * ssaa, size[1] * ssaa)
    c = ren.GetActiveCamera()
    c.SetPosition(*cam["pos"])
    c.SetFocalPoint(*cam["focal"])
    c.SetViewUp(*cam.get("up", (0, 0, 1)))
    c.SetViewAngle(cam.get("angle", 30))
    ren.ResetCameraClippingRange()
    if cam.get("fit"):
        ren.ResetCamera()
        c.Zoom(cam.get("zoom", 1.0))
    rw.Render()
    w2i = vtk.vtkWindowToImageFilter()
    w2i.SetInput(rw)
    w2i.ReadFrontBufferOff()
    w2i.Update()
    img = w2i.GetOutput()
    dims = img.GetDimensions()
    from vtk.util.numpy_support import vtk_to_numpy
    arr = vtk_to_numpy(img.GetPointData().GetScalars()).reshape(dims[1], dims[0], -1)[::-1]
    im = Image.fromarray(arr[:, :, :3].astype(np.uint8))
    im = im.resize(size, Image.LANCZOS)
    if title:
        from PIL import ImageDraw, ImageFont
        dr = ImageDraw.Draw(im)
        try:
            font = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf", int(size[1] * 0.045))
        except OSError:
            font = ImageFont.load_default()
        dr.text((int(size[0] * 0.03), int(size[1] * 0.035)), title, fill=(30, 30, 30), font=font)
    im.save(path)
    print("wrote", path)


def car_meshes(R, phi_deg, surf_theta_deg):
    """simple r0 proxy: chassis box + 4 wheels, standing on the deck top at radius R, angle phi (CCW heading)."""
    import trimesh
    car = P.CARS["r0"]
    th = surf_theta_deg * D
    ph = phi_deg * D
    rhat = np.array([math.cos(ph), math.sin(ph), 0.0])
    fwd = np.array([-math.sin(ph), math.cos(ph), 0.0])
    up = -math.sin(th) * rhat + math.cos(th) * np.array([0, 0, 1.0])
    left = np.cross(up, fwd)
    left /= np.linalg.norm(left)
    ztop = (R - P.R_I) * math.tan(th) + P.T / math.cos(th)
    base = R * rhat + ztop * np.array([0, 0, 1.0])
    M = np.eye(4)
    M[:3, 0] = fwd
    M[:3, 1] = left
    M[:3, 2] = up
    M[:3, 3] = base
    out = []
    body = trimesh.creation.box(extents=(car["length"] - 40, car["width"] - 40, 95))
    body.apply_translation((0, 0, car["floor"] + 47))
    shell = trimesh.creation.box(extents=(car["length"] * 0.62, car["width"] - 70, 60))
    shell.apply_translation((-20, 0, car["floor"] + 125))
    out += [body, shell]
    for sx in (+1, -1):
        for sy in (+1, -1):
            w = trimesh.creation.cylinder(radius=car["tyre_d"] / 2, height=43.2, sections=40)
            w.apply_transform(trimesh.transformations.rotation_matrix(math.pi / 2, (1, 0, 0)))
            w.apply_translation((sx * car["wheelbase"] / 2, sy * car["track"] / 2, car["tyre_d"] / 2))
            out.append(w)
    for m in out:
        m.apply_transform(M)
    return out[:2], out[2:]


def main(outdir):
    os.makedirs(outdir, exist_ok=True)
    mods = {}
    for m in P.MODULE_ORDER:
        parts, info = PT.build_module(m)
        mods[m] = [(p, M3.part_mesh(p)) for p in parts]
        print("module", m, len(parts), flush=True)

    # ------------------------------------------------------------ 1. hairpin hero
    acts = []
    for i, name in enumerate(P.HAIRPIN):
        mt = name.rstrip("'")
        T = M3.module_transform(i, name.endswith("'"))
        for p, mesh in mods[mt]:
            mm = mesh.copy()
            mm.apply_transform(T)
            if np.linalg.det(T[:3, :3]) < 0:
                mm.invert()
            acts.append(actor_of(mm, COL[p.kind]))
    import trimesh
    floor = trimesh.creation.box(extents=(6000, 3600, 2))
    floor.apply_translation((0, 1000, -1.01))
    acts.append(actor_of(floor, COL["floor"]))
    body, wheels = car_meshes(1700.0, 100.0, 12.0)
    for b in body:
        acts.append(actor_of(b, (0.85, 0.35, 0.10)))
    for w in wheels:
        acts.append(actor_of(w, COL["car"]))
    render(acts, dict(pos=(4300, -3600, 1900), focal=(-150, 1000, 60), angle=30, fit=True, zoom=1.45),
           os.path.join(outdir, "01_hairpin_180.png"), title="180 deg banked hairpin, 12 modules, r0 car to scale")
    render(acts, dict(pos=(0, 1000, 9000), focal=(0, 1000, 0), up=(0, 1, 0), angle=33),
           os.path.join(outdir, "02_hairpin_top.png"), title="Top view")
    # low view along the entry to show the bank ramp
    render(acts, dict(pos=(3300, -1500, 330), focal=(1500, 1100, 110), angle=38),
           os.path.join(outdir, "03_entry_ramp_view.png"), title="Entry: the deck rises from flat to 12 deg over 45 deg of arc")

    # ------------------------------------------------------------ 2. exploded C module with labels
    def exploded(mt, gap, path, with_labels=True, cam=None):
        acts, labs = [], []
        for p, mesh in mods[mt]:
            mm = mesh.copy()
            c = mm.centroid
            if p.kind == "deck":
                off = np.array([0, 0, gap * 2.2 + 60 * (p.band if hasattr(p, "band") else 0)])
            elif p.kind == "wall":
                off = np.array([gap * 1.4 * math.cos(7.5 * D), gap * 1.4 * math.sin(7.5 * D), 0])
            elif p.kind == "rib":
                k = int(p.id.split("-R")[1][0])
                off = np.array([-math.sin(7.5 * D), math.cos(7.5 * D), 0]) * (k - 1) * gap * 1.6
                off += np.array([0, 0, gap * 0.6])
            else:
                off = np.zeros(3)
            mm.apply_translation(off)
            acts.append(actor_of(mm, COL[p.kind], edges=False))
            if with_labels:
                cc = mm.bounds.mean(axis=0) + np.array([0, 0, mm.extents[2] / 2 + 25])
                labs.append(label_actor(p.id.split("-", 1)[1], cc, size=40))
        render(acts, cam or dict(pos=(3900, -1500, 1900), focal=(1650, 260, 190), angle=30, fit=True, zoom=1.25), path,
               labels=labs, title=f"Module {mt}, exploded")

    exploded("C", 170, os.path.join(outdir, "04_module_C_exploded.png"))
    exploded("T2", 170, os.path.join(outdir, "05_module_T2_exploded.png"))

    # ------------------------------------------------------------ 3. assembly steps (C module)
    steps = [("06_step_a_midrib_stringers.png", {"R1A", "R1B", "S1", "S2", "S3", "S4"}, "A. Mid rib + stringers (half-laps)"),
             ("07_step_b_end_ribs.png", {"R1A", "R1B", "S1", "S2", "S3", "S4", "R0A", "R0B", "R2A", "R2B"},
              "B. End ribs onto the stringer tenons"),
             ("08_step_c_wall.png", {"R1A", "R1B", "S1", "S2", "S3", "S4", "R0A", "R0B", "R2A", "R2B", "W"},
              "C. Outer wall onto the rib end tabs"),
             ("09_step_d_deck.png", None, "D. Deck panels D1, D2, D3 down onto the tabs")]
    prev = set()
    for fname, keep, ttl in steps:
        acts = []
        for p, mesh in mods["C"]:
            key = p.id.split("-", 1)[1]
            if keep is not None and key not in keep:
                continue
            new = key not in prev
            col = COL[p.kind]
            acts.append(actor_of(mesh, col, opacity=1.0 if new or keep is None else 0.55))
        labs = []
        if keep is not None:
            for p, mesh in mods["C"]:
                key = p.id.split("-", 1)[1]
                if key in keep and key not in prev:
                    labs.append(label_actor(key, mesh.bounds.mean(axis=0) + np.array([0, 0, mesh.extents[2] / 2 + 30])))
        prev = keep or set()
        render(acts, dict(pos=(3600, -1250, 1500), focal=(1650, 260, 100), angle=28, fit=True, zoom=1.35),
               os.path.join(outdir, fname), size=(1200, 800), labels=labs, title=ttl)

    # ------------------------------------------------------------ 4. joint close-up: two C modules, keys
    acts = []
    for i in (0, 1):
        T = M3.module_transform(i, False)
        for p, mesh in mods["C"]:
            mm = mesh.copy()
            mm.apply_transform(T)
            acts.append(actor_of(mm, COL[p.kind], opacity=1.0))
    kp = PT.key_part()
    for rk in P.KEY_R:
        # key sits in the deck pockets on the joint line (phi = 15 deg), flush with the deck top
        F = None
        ph = P.MODULE_DEG * D
        surf = mods["C"][0][0].surf
        n = surf.normal(np.array([rk]), np.array([ph]))[0]
        pu = surf.pu(np.array([rk]), np.array([ph]))[0]
        tdir = np.array([-math.sin(ph), math.cos(ph), 0.0])
        rdir = np.array([math.cos(ph), math.sin(ph), 0.0])
        rdir = rdir - n * (rdir @ n)
        rdir /= np.linalg.norm(rdir)
        tdir = np.cross(n, rdir)
        km = trimesh.creation.extrude_polygon(kp.poly, P.T)
        M = np.eye(4)
        M[:3, 0] = rdir
        M[:3, 1] = tdir
        M[:3, 2] = n
        M[:3, 3] = pu + n * 0.5 + n * 0.0
        km.apply_transform(M)
        km.apply_translation(n * 18)     # lifted a little so it reads as "drop in here"
        acts.append(actor_of(km, COL["key"]))
    render(acts, dict(pos=(2500, -150, 900), focal=(1700, 450, 120), angle=32),
           os.path.join(outdir, "10_module_joint_keys.png"), size=(1200, 800),
           title="Joining modules: 3 bow-tie keys per joint (green)")


if __name__ == "__main__":
    main(sys.argv[1] if len(sys.argv) > 1 else "../out/renders")
