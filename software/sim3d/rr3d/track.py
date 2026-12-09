"""Track geometry: centerline + widths, boundaries, Frenet projection, map rasterisation.

Pure numpy, no ROS. Every other module (raceline, sim2d, Gazebo world generator,
lap timer) uses this so the Gazebo world, the 2D test sim and the planner all agree
on exactly the same track.

Centerline CSV format (same as github.com/f1tenth/f1tenth_racetracks):
    # x_m, y_m, w_tr_right_m, w_tr_left_m
"""
from __future__ import annotations

import numpy as np


def load_centerline_csv(path: str) -> np.ndarray:
    data = np.loadtxt(path, delimiter=",", comments="#")
    if data.shape[1] < 4:
        raise ValueError("centerline CSV needs x, y, w_right, w_left columns")
    # drop a duplicated closing point if present
    if np.linalg.norm(data[0, :2] - data[-1, :2]) < 1e-3:
        data = data[:-1]
    return data[:, :4].astype(float)


def save_centerline_csv(path: str, data: np.ndarray) -> None:
    np.savetxt(path, data, delimiter=", ", fmt="%.5f",
               header="x_m, y_m, w_tr_right_m, w_tr_left_m")


def resample_closed(xy: np.ndarray, ds: float, extra: np.ndarray | None = None):
    """Resample a closed polyline to (almost) uniform spacing ds.

    extra: optional (N, k) per-point attributes interpolated along with xy.
    """
    pts = np.vstack([xy, xy[:1]])
    seg = np.linalg.norm(np.diff(pts, axis=0), axis=1)
    s = np.concatenate([[0.0], np.cumsum(seg)])
    total = s[-1]
    n = max(int(round(total / ds)), 8)
    s_new = np.linspace(0.0, total, n, endpoint=False)
    out = np.column_stack([np.interp(s_new, s, pts[:, i]) for i in range(2)])
    if extra is not None:
        ex = np.vstack([extra, extra[:1]])
        ex_new = np.column_stack([np.interp(s_new, s, ex[:, i]) for i in range(ex.shape[1])])
        return out, ex_new
    return out


def closed_spline(ctrl: np.ndarray, ds: float = 0.1) -> np.ndarray:
    """Smooth periodic curve through control points (periodic cubic spline)."""
    from scipy.interpolate import CubicSpline

    pts = np.vstack([ctrl, ctrl[:1]])
    d = np.linalg.norm(np.diff(pts, axis=0), axis=1)
    t = np.concatenate([[0.0], np.cumsum(d)])
    csx = CubicSpline(t, pts[:, 0], bc_type="periodic")
    csy = CubicSpline(t, pts[:, 1], bc_type="periodic")
    tt = np.linspace(0, t[-1], int(t[-1] / (ds / 4)), endpoint=False)
    dense = np.column_stack([csx(tt), csy(tt)])
    return resample_closed(dense, ds)


class Track:
    """Closed track described by a centerline and left/right half-widths."""

    def __init__(self, center: np.ndarray, w_right: np.ndarray, w_left: np.ndarray, name: str = "track"):
        self.name = name
        self.center = np.asarray(center, float)
        self.w_right = np.asarray(w_right, float)
        self.w_left = np.asarray(w_left, float)
        self._build()

    # ------------------------------------------------------------------ build
    @classmethod
    def from_csv(cls, path: str, ds: float = 0.1, name: str | None = None) -> "Track":
        d = load_centerline_csv(path)
        xy, w = resample_closed(d[:, :2], ds, d[:, 2:4])
        import os
        return cls(xy, w[:, 0], w[:, 1], name or os.path.splitext(os.path.basename(path))[0])

    def _build(self):
        c = self.center
        nxt = np.roll(c, -1, axis=0)
        prv = np.roll(c, 1, axis=0)
        tang = nxt - prv
        tang /= np.linalg.norm(tang, axis=1, keepdims=True)
        self.tangent = tang
        self.normal = np.column_stack([-tang[:, 1], tang[:, 0]])  # points left
        self.heading = np.arctan2(tang[:, 1], tang[:, 0])
        seg = np.linalg.norm(nxt - c, axis=1)
        self.seg_len = seg
        self.s = np.concatenate([[0.0], np.cumsum(seg)[:-1]])
        self.length = float(seg.sum())
        self.left = c + self.normal * self.w_left[:, None]
        self.right = c - self.normal * self.w_right[:, None]

    def to_csv_array(self) -> np.ndarray:
        return np.column_stack([self.center, self.w_right, self.w_left])

    # ------------------------------------------------------------ projection
    def project(self, p, hint: int | None = None, window: int = 60):
        """Return (s, d, idx): arc length, signed lateral offset (left +), nearest index."""
        p = np.asarray(p, float)
        n = len(self.center)
        if hint is None:
            idx = np.arange(n)
        else:
            idx = (hint + np.arange(-window, window + 1)) % n
        a = self.center[idx]
        b = self.center[(idx + 1) % n]
        ab = b - a
        t = np.clip(np.einsum("ij,ij->i", p - a, ab) / np.maximum(np.einsum("ij,ij->i", ab, ab), 1e-12), 0, 1)
        proj = a + ab * t[:, None]
        dist = np.linalg.norm(p - proj, axis=1)
        k = int(np.argmin(dist))
        i = int(idx[k])
        s = (self.s[i] + t[k] * self.seg_len[i]) % self.length
        tang = ab[k] / max(np.linalg.norm(ab[k]), 1e-12)
        cross = tang[0] * (p[1] - proj[k, 1]) - tang[1] * (p[0] - proj[k, 0])
        return float(s), float(np.sign(cross) * dist[k]), i

    def pose_at(self, s: float, d: float = 0.0):
        s = s % self.length
        i = int(np.searchsorted(self.s, s, side="right") - 1)
        frac = (s - self.s[i]) / max(self.seg_len[i], 1e-9)
        j = (i + 1) % len(self.center)
        c = self.center[i] * (1 - frac) + self.center[j] * frac
        nrm = self.normal[i]
        yaw = float(self.heading[i])
        return float(c[0] + d * nrm[0]), float(c[1] + d * nrm[1]), yaw

    def width_at(self, s: float):
        i = int(np.searchsorted(self.s, s % self.length, side="right") - 1)
        return float(self.w_right[i]), float(self.w_left[i])

    # --------------------------------------------------------------- raster
    def occupancy(self, resolution: float = 0.05, margin: float = 2.0):
        """Rasterise the track to an occupancy image (255 free, 0 occupied).

        Returns (img uint8 HxW with row 0 = top, origin [x0, y0]) in ROS map_server
        convention (origin = world coordinate of the bottom-left pixel).
        """
        from PIL import Image, ImageDraw

        allp = np.vstack([self.left, self.right])
        x0, y0 = allp.min(axis=0) - margin
        x1, y1 = allp.max(axis=0) + margin
        W = int(np.ceil((x1 - x0) / resolution))
        H = int(np.ceil((y1 - y0) / resolution))
        img = Image.new("L", (W, H), 0)
        draw = ImageDraw.Draw(img)

        def px(q):
            return [((x - x0) / resolution, H - 1 - (y - y0) / resolution) for x, y in q]

        n = len(self.center)
        for i in range(n):
            j = (i + 1) % n
            quad = px([self.left[i], self.left[j], self.right[j], self.right[i]])
            draw.polygon(quad, fill=255)
        # walls drawn as 1-pixel lines so thin gaps never leak
        draw.line(px(np.vstack([self.left, self.left[:1]])), fill=0, width=2)
        draw.line(px(np.vstack([self.right, self.right[:1]])), fill=0, width=2)
        return np.array(img, dtype=np.uint8), [float(x0), float(y0)]

    def write_map(self, stem: str, resolution: float = 0.05):
        """Write <stem>.png + <stem>.yaml usable by f1tenth_gym / f1tenth_gym_ros / nav2."""
        import os
        from PIL import Image

        img, origin = self.occupancy(resolution)
        Image.fromarray(img).save(stem + ".png")
        with open(stem + ".yaml", "w") as f:
            f.write(f"image: {os.path.basename(stem)}.png\n")
            f.write(f"resolution: {resolution}\n")
            f.write(f"origin: [{origin[0]:.4f}, {origin[1]:.4f}, 0.0]\n")
            f.write("negate: 0\noccupied_thresh: 0.45\nfree_thresh: 0.196\nmode: trinary\n")


class MapDistance:
    """Distance (m) from any world point to the nearest known wall, from the track map.

    Used to tell LiDAR hits on the known walls apart from new things (cars, boxes).
    On the real car build it from the SLAM map of the event track instead.
    """

    def __init__(self, track: "Track" = None, resolution: float = 0.05, img=None, origin=None):
        from scipy.ndimage import distance_transform_edt
        if img is None:
            img, origin = track.occupancy(resolution)
        occ = np.asarray(img)[::-1] < 128
        self.res, self.origin = resolution, np.asarray(origin[:2], float)
        self.H, self.W = occ.shape
        self.dist = distance_transform_edt(~occ) * resolution

    def __call__(self, pts):
        ij = ((np.asarray(pts) - self.origin) / self.res).astype(int)
        ix = np.clip(ij[:, 0], 0, self.W - 1)
        iy = np.clip(ij[:, 1], 0, self.H - 1)
        out = self.dist[iy, ix]
        outside = (ij[:, 0] < 0) | (ij[:, 0] >= self.W) | (ij[:, 1] < 0) | (ij[:, 1] >= self.H)
        out[outside] = 0.0
        return out
