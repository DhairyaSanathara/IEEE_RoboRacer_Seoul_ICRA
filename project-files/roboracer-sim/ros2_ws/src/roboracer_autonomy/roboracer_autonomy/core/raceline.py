"""Raceline optimisation + speed profile, from first principles.

1. Minimum-curvature path: p_i = c_i + a_i * n_i, choose lateral offsets a_i inside the
   track (minus a safety margin) that minimise sum ||p_{i-1} - 2 p_i + p_{i+1}||^2.
   p is linear in a, so this is a bounded linear least-squares problem (exact, fast).
   Re-linearised a few times on the resampled result. Same idea as TUM's
   global_racetrajectory_optimization "mincurv" (Heilmeier et al. 2019), simplified.

2. Speed profile from the friction circle:
      v_max(kappa) = sqrt(mu * g / |kappa|)
   forward pass (acceleration limit)  + backward pass (braking limit), both using the
   remaining longitudinal grip  a_x = a_max * sqrt(1 - (a_y / (mu g))^2).
"""
from __future__ import annotations

import numpy as np
from scipy.optimize import lsq_linear
from scipy.sparse import diags, csr_matrix

from .track import Track, resample_closed

G = 9.81


def curvature(xy: np.ndarray) -> np.ndarray:
    """Signed curvature of a closed polyline (Menger curvature, 3-point)."""
    a = np.roll(xy, 1, axis=0)
    b = xy
    c = np.roll(xy, -1, axis=0)
    ab = b - a
    bc = c - b
    ac = c - a
    cross = ab[:, 0] * bc[:, 1] - ab[:, 1] * bc[:, 0]
    den = np.linalg.norm(ab, axis=1) * np.linalg.norm(bc, axis=1) * np.linalg.norm(ac, axis=1)
    return 2.0 * cross / np.maximum(den, 1e-12)


def min_curvature_path(track: Track, margin: float = 0.35, iters: int = 3, ds: float = 0.1,
                       opt_ds: float = 0.3) -> np.ndarray:
    """Return a closed raceline (N,2) sampled every ds. margin = half car width + safety (m).

    The optimisation runs on an opt_ds grid (fast), the result is spline-resampled to ds.
    """
    xy, w = resample_closed(track.center, opt_ds, np.column_stack([track.w_right, track.w_left]))
    coarse = Track(xy, w[:, 0], w[:, 1])
    c, nrm = coarse.center.copy(), coarse.normal.copy()
    wr, wl = coarse.w_right.copy(), coarse.w_left.copy()
    offsets = np.zeros(len(c))
    for _ in range(iters):
        n = len(c)
        # second-difference operator on a closed loop
        D = diags([np.ones(n), -2 * np.ones(n), np.ones(n)], [-1, 0, 1], shape=(n, n), format="lil")
        D[0, n - 1] = 1
        D[n - 1, 0] = 1
        D = csr_matrix(D)
        # residual = D (c + diag(a) n)  ->  A a = -D c, per coordinate
        Ax = D @ diags(nrm[:, 0])
        Ay = D @ diags(nrm[:, 1])
        from scipy.sparse import vstack
        A = vstack([Ax, Ay]).tocsr()
        b = -np.concatenate([D @ c[:, 0], D @ c[:, 1]])
        lo = -(wr - margin)
        hi = (wl - margin)
        lo = np.minimum(lo, -1e-3)
        hi = np.maximum(hi, 1e-3)
        res = lsq_linear(A, b, bounds=(lo, hi), method="trf", lsmr_tol="auto", max_iter=300)
        offsets = res.x
        path = c + nrm * offsets[:, None]
        # re-linearise around the new path: new reference = path, widths shrink accordingly
        new_wr = wr + offsets
        new_wl = wl - offsets
        path, w = resample_closed(path, opt_ds, np.column_stack([new_wr, new_wl]))
        tmp = Track(path, w[:, 0], w[:, 1])
        c, nrm, wr, wl = tmp.center, tmp.normal, tmp.w_right, tmp.w_left
    from .track import closed_spline
    return closed_spline(c, ds)


def speed_profile(xy: np.ndarray, mu: float = 0.9, v_max: float = 8.0, a_accel: float = 4.0,
                  a_brake: float = 6.0, passes: int = 2) -> np.ndarray:
    """Friction-circle limited velocity along a closed path."""
    k = np.abs(curvature(xy))
    # light smoothing of curvature to avoid single-point spikes
    k = np.convolve(np.r_[k[-2:], k, k[:2]], np.ones(5) / 5, mode="valid")
    v = np.minimum(np.sqrt(mu * G / np.maximum(k, 1e-6)), v_max)
    ds = np.linalg.norm(np.roll(xy, -1, axis=0) - xy, axis=1)
    n = len(v)
    for _ in range(passes):  # loop twice so the wrap-around is consistent
        for i in range(n):  # forward: acceleration
            j = (i + 1) % n
            ay = v[i] ** 2 * k[i]
            ax = a_accel * np.sqrt(max(0.0, 1 - (ay / (mu * G)) ** 2))
            v[j] = min(v[j], np.sqrt(v[i] ** 2 + 2 * ax * ds[i]))
        for i in range(n - 1, -1, -1):  # backward: braking
            j = (i - 1) % n
            ay = v[i] ** 2 * k[i]
            ax = a_brake * np.sqrt(max(0.0, 1 - (ay / (mu * G)) ** 2))
            v[j] = min(v[j], np.sqrt(v[i] ** 2 + 2 * ax * ds[j]))
    return v


def lap_time(xy: np.ndarray, v: np.ndarray) -> float:
    ds = np.linalg.norm(np.roll(xy, -1, axis=0) - xy, axis=1)
    vv = 0.5 * (v + np.roll(v, -1))
    return float(np.sum(ds / np.maximum(vv, 0.1)))


def save_raceline_csv(path: str, xy: np.ndarray, v: np.ndarray) -> None:
    s = np.concatenate([[0], np.cumsum(np.linalg.norm(np.diff(xy, axis=0), axis=1))])
    k = curvature(xy)
    psi = np.arctan2(np.roll(xy, -1, axis=0)[:, 1] - xy[:, 1], np.roll(xy, -1, axis=0)[:, 0] - xy[:, 0])
    np.savetxt(path, np.column_stack([s, xy, psi, k, v]), delimiter=", ", fmt="%.5f",
               header="s_m, x_m, y_m, psi_rad, kappa_radpm, vx_mps")


def load_raceline_csv(path: str):
    d = np.loadtxt(path, delimiter=",", comments="#")
    return d[:, 1:3], d[:, 5]
