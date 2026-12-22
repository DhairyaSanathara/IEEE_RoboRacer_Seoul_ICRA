"""Grid preview of every team-made (fabricated) part STL.  python parts_sheet.py PKGDIR"""
import glob, os, sys, numpy as np, trimesh, matplotlib
matplotlib.use("Agg"); import matplotlib.pyplot as plt
from mpl_toolkits.mplot3d.art3d import Poly3DCollection
D = sys.argv[1]
files = sorted(glob.glob(f"{D}/stl/*.stl")); cols = 5; rows = int(np.ceil(len(files) / cols))
fig = plt.figure(figsize=(cols * 3.6, rows * 3.3))
for i, f in enumerate(files):
    m = trimesh.load(f); ax = fig.add_subplot(rows, cols, i + 1, projection="3d")
    v = m.vertices[m.faces]; n = m.face_normals; L = np.array([0.4, -0.5, 0.8]); L /= np.linalg.norm(L)
    c = np.array([0.55, 0.42, 0.28])[None, :] * (np.clip(n @ L, 0, 1) * 0.7 + 0.3)[:, None]
    ax.add_collection3d(Poly3DCollection(v, facecolors=c, edgecolors="none"))
    b = m.bounds; cc = b.mean(0); r = (b[1] - b[0]).max() / 2
    ax.set_xlim(cc[0] - r, cc[0] + r); ax.set_ylim(cc[1] - r, cc[1] + r); ax.set_zlim(cc[2] - r, cc[2] + r)
    ax.set_box_aspect((1, 1, 1)); ax.view_init(28, -55); ax.set_axis_off()
    e = m.extents; ax.set_title(f"{os.path.basename(f)[:-4]}\n{e[0]:.0f} x {e[1]:.0f} x {e[2]:.0f} mm", fontsize=8)
plt.tight_layout(); plt.savefig(f"{D}/renders/parts_fabricated.png", dpi=100)
