"""3D race-track terrain: height map + grip map + drivable mask, built from a 2D track
centre line plus terrain features placed in track coordinates (s along, d across).

Feature shapes and sizes follow the organisers' open-source simulator
(autowarefoundation/autoware_off-road_sim, environments iv26 and pumptrack_simple):
top-flat ramps (mini 0.17 m, jumbo 0.43 m), wave ramp 0.20 m, jump ramp 0.30 m with a gap,
curbs 0.04 m, artificial turf, rolling pump-track hills, banked corners.

Pure numpy / scipy. Everything else (physics, sensors, planner) reads the maps through
`Terrain.sample()`, so the simulator and the planner can be given different Terrain
objects (true world vs. the car's own, slightly wrong, map).
"""
from __future__ import annotations

from dataclasses import dataclass, field

import numpy as np
from scipy.ndimage import gaussian_filter, distance_transform_edt
from scipy.spatial import cKDTree

from .track import Track

try:
    from numba import njit
except Exception:                                   # pragma: no cover
    def njit(*a, **k):
        def deco(f):
            return f
        return deco if not (a and callable(a[0])) else a[0]

# surface grip (tyre-road friction coefficient). Organiser sim: asphalt 0.7-0.9, grass 0.4-0.6, carpet 1.0
SURFACES = dict(carpet=0.90, asphalt=0.80, turf=0.60, gravel=0.50, grass=0.42, wet=0.45, dust=0.55)


@dataclass
class Feature:
    kind: str                 # flat_top | wave | jump | curb | kerb | hill | bank | rough | surface
    s0: float                 # start along the track (m)
    length: float             # extent along the track (m)
    height: float = 0.0       # m (bank: radians of tilt; rough: rms m)
    d_lo: float = -99.0       # lateral span (m, left +); default = full width
    d_hi: float = 99.0
    surface: str = ""         # for kind == surface, or the skin of a ramp (e.g. turf on a ramp)
    n: int = 1                # wave: number of humps
    gap: float = 0.30         # jump: gap length (m)


def _smoothstep(u):
    u = np.clip(u, 0.0, 1.0)
    return u * u * (3 - 2 * u)


class Terrain:
    def __init__(self, track: Track, features=(), base_surface: str = "carpet", bounded: bool = True,
                 off_surface: str = "grass", res: float = 0.05, margin: float = 3.0, seed: int = 0,
                 smooth: float = 0.04, name: str | None = None):
        self.track, self.features, self.res, self.bounded = track, list(features), res, bounded
        self.base_surface, self.off_surface = base_surface, off_surface
        self.name = name or track.name
        rng = np.random.default_rng(seed)
        allp = np.vstack([track.left, track.right])
        self.x0, self.y0 = allp.min(axis=0) - margin
        x1, y1 = allp.max(axis=0) + margin
        self.W = int(np.ceil((x1 - self.x0) / res))
        self.H = int(np.ceil((y1 - self.y0) / res))
        xs = self.x0 + (np.arange(self.W) + 0.5) * res
        ys = self.y0 + (np.arange(self.H) + 0.5) * res
        X, Y = np.meshgrid(xs, ys)
        pts = np.column_stack([X.ravel(), Y.ravel()])
        _, idx = cKDTree(track.center).query(pts)
        rel = pts - track.center[idx]
        d = (rel * track.normal[idx]).sum(1)
        s = track.s[idx] + (rel * track.tangent[idx]).sum(1)
        S, D = s.reshape(X.shape) % track.length, d.reshape(X.shape)
        wl, wr = track.w_left[idx].reshape(X.shape), track.w_right[idx].reshape(X.shape)
        self.S, self.D = S.astype(np.float32), D.astype(np.float32)
        on = (D <= wl) & (D >= -wr)
        self.drivable = on
        h = np.zeros_like(X)
        mu = np.full_like(X, SURFACES[base_surface])
        gapmask = np.zeros(X.shape, bool)
        Lt = track.length
        for f in self.features:
            u = ((S - f.s0) % Lt) / max(f.length, 1e-6)             # 0..1 inside the feature
            ins = (u >= 0) & (u <= 1) & (D >= f.d_lo) & (D <= f.d_hi)
            side = _smoothstep((D - f.d_lo) / 0.06) * _smoothstep((f.d_hi - D) / 0.06) if f.d_lo > -50 else 1.0
            if f.kind == "flat_top":            # ramp up 30 %, flat 40 %, ramp down 30 %
                prof = np.where(u < 0.3, _smoothstep(u / 0.3), np.where(u > 0.7, _smoothstep((1 - u) / 0.3), 1.0))
                h += np.where(ins, f.height * prof * side, 0.0)
            elif f.kind == "wave":
                h += np.where(ins, f.height * np.sin(np.pi * u * f.n) ** 2 * side, 0.0)
            elif f.kind == "hill":              # long smooth roller, positive or negative
                h += np.where(ins, f.height * 0.5 * (1 - np.cos(2 * np.pi * u * f.n)) * side, 0.0)
            elif f.kind == "kerb":              # F1-style rumble kerb: ridges every 0.2 m inside a lateral band
                ridge = 0.5 + 0.5 * np.sin(np.pi * ((S - f.s0) % Lt) / 0.2) ** 2
                bevel = _smoothstep((D - f.d_lo) / 0.2) * _smoothstep((f.d_hi - D) / 0.2)   # sloped kerb edges
                env = _smoothstep(u / 0.1) * _smoothstep((1 - u) / 0.1)
                h += np.where(ins, f.height * ridge * bevel * env, 0.0)
            elif f.kind == "curb":
                h += np.where(ins, f.height * np.sin(np.pi * u) * side, 0.0)
            elif f.kind == "jump":              # long take-off ramp, gap, short landing ramp
                Lg = f.gap / f.length
                Lu = 0.62 * (1 - Lg)            # take-off share
                up = f.height * (u / Lu)
                land = 0.85 * f.height * (1 - (u - Lu - Lg) / max(1 - Lu - Lg, 1e-6))
                prof = np.where(u < Lu, up, np.where(u < Lu + Lg, 0.0, land))
                h += np.where(ins, prof * side, 0.0)
                gapmask |= ins & (u >= Lu) & (u < Lu + Lg)
            elif f.kind == "bank":              # corner tilted towards the inside (height = tilt in rad)
                env = _smoothstep(u / 0.2) * _smoothstep((1 - u) / 0.2)
                h += np.where(ins, np.tan(f.height) * D * env, 0.0)
            elif f.kind == "rough":
                nz = gaussian_filter(rng.normal(0, 1, X.shape), 0.12 / res)
                nz *= f.height / max(nz.std(), 1e-9)
                env = _smoothstep(u / 0.1) * _smoothstep((1 - u) / 0.1)
                h += np.where(ins, nz * env, 0.0)
            if f.surface:
                mu = np.where(ins, SURFACES[f.surface], mu)
        if not bounded:                         # open borders: rough grass outside the track
            nz = gaussian_filter(rng.normal(0, 1, X.shape), 0.15 / res)
            nz *= 0.012 / max(nz.std(), 1e-9)
            edge = np.clip((np.maximum(D - wl, -wr - D)) / 0.3, 0, 1)
            h += nz * edge
            mu = np.where(on, mu, SURFACES[off_surface])
        self.gap = gapmask
        self._finish(h, mu, smooth)

    # ------------------------------------------------------------------ maps
    def _finish(self, h, mu, smooth):
        res = self.res
        self.h_raw = h
        hs = gaussian_filter(h, smooth / res) if smooth > 0 else h      # tyre radius + suspension envelope
        gy, gx = np.gradient(hs, res)
        hyy, hxy = np.gradient(gy, res)
        _, hxx = np.gradient(gx, res)
        wall = distance_transform_edt(self.drivable) * res              # distance to the track edge (inside)
        out = distance_transform_edt(~self.drivable) * res              # distance outside the edge
        self.maps = np.ascontiguousarray(np.stack([hs, gx, gy, hxx, hxy, hyy, mu, wall - out]).astype(np.float32))
        self.h = hs

    def sample(self, x, y):
        """Bilinear sample of [h, gx, gy, hxx, hxy, hyy, mu, edge_dist] at world points (vectorised)."""
        x = np.atleast_1d(np.asarray(x, float))
        y = np.atleast_1d(np.asarray(y, float))
        out = np.empty((8, len(x)), np.float32)
        _sample_many(self.maps, self.x0, self.y0, self.res, x, y, out)
        return out

    def height(self, x, y):
        return self.sample(x, y)[0]

    def with_error(self, shift_s: float = 0.0, height_scale: float = 1.0, mu_scale: float = 1.0, seed: int = 1):
        """The car's own (imperfect) map: features moved along the track, heights / grip mis-estimated."""
        feats = [Feature(**{**f.__dict__, "s0": f.s0 + shift_s, "height": f.height * (height_scale if f.kind != "bank" else 1.0)})
                 for f in self.features]
        t = Terrain(self.track, feats, self.base_surface, self.bounded, self.off_surface, self.res, seed=seed, name=self.name)
        t.maps[6] *= mu_scale
        return t


@njit(cache=True)
def sample_one(maps, x0, y0, res, x, y, out):
    H, W = maps.shape[1], maps.shape[2]
    fx = (x - x0) / res - 0.5
    fy = (y - y0) / res - 0.5
    if fx < 0:
        fx = 0.0
    if fy < 0:
        fy = 0.0
    if fx > W - 1.001:
        fx = W - 1.001
    if fy > H - 1.001:
        fy = H - 1.001
    ix = int(fx)
    iy = int(fy)
    ax = fx - ix
    ay = fy - iy
    for k in range(maps.shape[0]):
        out[k] = ((1 - ax) * (1 - ay) * maps[k, iy, ix] + ax * (1 - ay) * maps[k, iy, ix + 1]
                  + (1 - ax) * ay * maps[k, iy + 1, ix] + ax * ay * maps[k, iy + 1, ix + 1])


@njit(cache=True)
def _sample_many(maps, x0, y0, res, xs, ys, out):
    tmp = np.empty(maps.shape[0], np.float32)
    for i in range(xs.shape[0]):
        sample_one(maps, x0, y0, res, xs[i], ys[i], tmp)
        for k in range(maps.shape[0]):
            out[k, i] = tmp[k]
