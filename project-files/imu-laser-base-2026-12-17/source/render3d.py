import sys, os, glob, numpy as np, trimesh, matplotlib; matplotlib.use('Agg')
import matplotlib.pyplot as plt
from mpl_toolkits.mplot3d.art3d import Poly3DCollection
D = sys.argv[1]; out = sys.argv[2]
col = {'bracket': (0.30, 0.42, 0.36, 1), 'P': (0.72, 0.86, 0.95, 0.80), 'IMU': (0.15, 0.25, 0.65, 1), 'M': (0.45, 0.45, 0.45, 1)}
def draw(ax, explode):
    zoff = {'P1': 0, 'P2a': 1, 'P2b': 2, 'P3': 4, 'IMU': 6, 'M2.5': 6, 'M3x10_SHCS': 4, 'M3x10_button': 0.5}
    order=['bracket','M3x10_button','P1','P2a','P2b','P3','M3x10_SHCS','IMU','M2.5']
    fs=sorted(glob.glob(D + '/*.stl'), key=lambda f: next(i for i,o in enumerate(order) if os.path.basename(f).startswith(o)))
    for f in fs:
        n = os.path.basename(f)[:-4]; m = trimesh.load(f)
        k = next((kk for kk in col if n.startswith(kk)), 'M')
        dz = 0
        if explode:
            for key, v in zoff.items():
                if n.startswith(key): dz = v * 7
        v = m.vertices.copy(); v[:, 2] += dz
        tri = v[m.faces]
        nrm = np.cross(tri[:, 1]-tri[:, 0], tri[:, 2]-tri[:, 0]); nrm /= (np.linalg.norm(nrm, axis=1)[:, None] + 1e-9)
        shade = 0.55 + 0.45*np.clip(nrm @ np.array([0.3, -0.5, 0.8]), 0, 1)
        c = np.array(col[k]); fc = np.c_[np.clip(c[:3][None]*shade[:, None], 0, 1), np.full(len(tri), c[3])]
        ax.add_collection3d(Poly3DCollection(tri, facecolors=fc, edgecolors='none'))
    ax.set_xlim(-28, 28); ax.set_ylim(-30, 30); ax.set_zlim(-12, 60 if explode else 20)
    ax.set_box_aspect((56, 60, 72 if explode else 32)); ax.view_init(24, -58); ax.axis('off')
fig = plt.figure(figsize=(12, 6.2))
for i, ex in enumerate([False, True]):
    ax = fig.add_subplot(1, 2, i+1, projection='3d', computed_zorder=False); draw(ax, ex)
    ax.set_title(['Assembled on the bracket', 'Exploded: P1, P2a (nuts), P2b, P3 deck, IMU'][i], fontsize=11)
fig.tight_layout(); fig.savefig(out, dpi=130, facecolor='white')
