"""Exact geometry of the banked deck surface and its development (flattening).

Module-local frame: corner centre at the origin, z up, phi measured from the module's start boundary,
counter-clockwise. The deck UNDERSIDE is the reference surface:

    z_u(r, phi) = (r - R_I) * tan(theta(phi)),   theta = params.bank_deg(phi0 + phi) (half-cosine ramp) or constant.

The underside touches the floor along the inner edge r = R_I. The deck mid-surface and top are the underside
offset along the unit normal by T/2 and T. Laser-cut edges are perpendicular to the sheet, so after bending a
panel edge is the underside boundary curve swept along the normal: that is why every deck boundary is defined
in underside (r, phi) parameters and developed through the mid-surface.
"""
import math
import numpy as np
from scipy.optimize import least_squares
from scipy.sparse import lil_matrix
from scipy.interpolate import RegularGridInterpolator, LinearNDInterpolator

import params as P

D = P.DEG


class Surface:
    def __init__(self, mtype):
        self.mtype = mtype
        a, b = P.MODULES[mtype]
        self.th0 = a * D
        self.th1 = b * D
        self.span = P.MODULE_DEG * D
        self.phi0 = P.MODULE_PHI0[mtype]

    # bank angle and its phi-derivative
    def theta(self, phi):
        ph = np.clip(np.asarray(phi, float), 0.0, self.span)
        return P.bank_deg(self.phi0 + ph / D) * D

    def dtheta(self, phi):
        ph = np.clip(np.asarray(phi, float), 0.0, self.span)
        return P.bank_rate(self.phi0 + ph / D) + 0.0 * ph

    def zu(self, r, phi):
        return (np.asarray(r, float) - P.R_I) * np.tan(self.theta(phi))

    def grad(self, r, phi):
        """df/dx, df/dy of z_u at polar (r, phi)."""
        r = np.asarray(r, float)
        phi = np.asarray(phi, float)
        th = self.theta(phi)
        fr = np.tan(th)
        fphi = (r - P.R_I) * (1.0 / np.cos(th) ** 2) * self.dtheta(phi)
        c, s = np.cos(phi), np.sin(phi)
        fx = fr * c - fphi * s / r
        fy = fr * s + fphi * c / r
        return fx, fy

    def normal(self, r, phi):
        fx, fy = self.grad(r, phi)
        n = np.stack([-fx, -fy, np.ones_like(fx)], axis=-1)
        return n / np.linalg.norm(n, axis=-1, keepdims=True)

    def pu(self, r, phi):
        r = np.asarray(r, float)
        phi = np.asarray(phi, float)
        return np.stack([r * np.cos(phi), r * np.sin(phi), self.zu(r, phi)], axis=-1)

    def pm(self, r, phi, off=None):
        """point on the underside offset along the normal (default T/2 = mid-surface)."""
        off = P.T / 2 if off is None else off
        return self.pu(r, phi) + off * self.normal(r, phi)

    def zu_xy(self, x, y):
        r = np.hypot(x, y)
        return self.zu(r, np.arctan2(y, x))

    def ztop_xy(self, x, y):
        """height of the deck top surface above plan point (x, y) (local plane approximation)."""
        r = np.hypot(x, y)
        phi = np.arctan2(y, x)
        fx, fy = self.grad(r, phi)
        return self.zu(r, phi) + P.T * np.sqrt(1 + fx ** 2 + fy ** 2)

    def project(self, pts, iters=8):
        """3D points -> (r, phi, s): pts = pu(r,phi) + s * n(r,phi)."""
        pts = np.atleast_2d(np.asarray(pts, float))
        q = pts.copy()
        s = np.zeros(len(pts))
        for _ in range(iters):
            r = np.hypot(q[:, 0], q[:, 1])
            phi = np.arctan2(q[:, 1], q[:, 0])
            n = self.normal(r, phi)
            base = self.pu(r, phi)
            s = np.einsum("ij,ij->i", pts - base, n)
            q = pts - s[:, None] * n
        r = np.hypot(q[:, 0], q[:, 1])
        phi = np.arctan2(q[:, 1], q[:, 0])
        return r, phi, s


class Flattening:
    """Least-squares isometric development of the mid-surface over an (r, phi) patch.

    For the constant-bank cone this reproduces the exact cone development (checked in checks.py);
    for the transitions (twisted, non-developable) it spreads the tiny metric error evenly.
    """

    def __init__(self, surf, r0, r1, phi0, phi1, dr=8.0, dphi_mm=8.0):
        self.surf = surf
        nr = max(8, int(math.ceil((r1 - r0) / dr)) + 1)
        nphi = max(8, int(math.ceil((phi1 - phi0) * r1 / dphi_mm)) + 1)
        self.rg = np.linspace(r0, r1, nr)
        self.pg = np.linspace(phi0, phi1, nphi)
        R, PH = np.meshgrid(self.rg, self.pg, indexing="ij")
        X = surf.pm(R, PH)                       # nr x nphi x 3
        self.X3 = X
        idx = np.arange(nr * nphi).reshape(nr, nphi)
        edges = []
        edges += list(zip(idx[:-1, :].ravel(), idx[1:, :].ravel()))
        edges += list(zip(idx[:, :-1].ravel(), idx[:, 1:].ravel()))
        edges += list(zip(idx[:-1, :-1].ravel(), idx[1:, 1:].ravel()))
        edges += list(zip(idx[1:, :-1].ravel(), idx[:-1, 1:].ravel()))
        edges = np.array(edges)
        Xf = X.reshape(-1, 3)
        L = np.linalg.norm(Xf[edges[:, 0]] - Xf[edges[:, 1]], axis=1)
        # initial guess: cone development at the mean bank angle
        thm = float(np.mean(surf.theta(self.pg)))
        c = math.cos(thm)
        rho = R.ravel() / c
        ang = (PH.ravel() - phi0) * c
        x0 = np.stack([rho * np.cos(ang), rho * np.sin(ang)], axis=1)
        n = len(Xf)
        e0, e1 = edges[:, 0], edges[:, 1]
        w_reg = 1e-6

        def fun(v):
            q = v.reshape(-1, 2)
            d = np.linalg.norm(q[e0] - q[e1], axis=1)
            res = d - L
            reg = w_reg * (v - x0.ravel())
            return np.concatenate([res, reg])

        m = len(edges)
        sp = lil_matrix((m + 2 * n, 2 * n), dtype=int)
        for k, (a, b) in enumerate(edges):
            sp[k, 2 * a] = sp[k, 2 * a + 1] = sp[k, 2 * b] = sp[k, 2 * b + 1] = 1
        for k in range(2 * n):
            sp[m + k, k] = 1

        def jac(v):
            q = v.reshape(-1, 2)
            dv = q[e0] - q[e1]
            d = np.linalg.norm(dv, axis=1)
            u = dv / np.maximum(d, 1e-12)[:, None]
            J = lil_matrix((m + 2 * n, 2 * n))
            rows = np.arange(m)
            J[rows, 2 * e0] = u[:, 0]
            J[rows, 2 * e0 + 1] = u[:, 1]
            J[rows, 2 * e1] = -u[:, 0]
            J[rows, 2 * e1 + 1] = -u[:, 1]
            for k in range(2 * n):
                J[m + k, k] = w_reg
            return J.tocsr()

        sol = least_squares(fun, x0.ravel(), jac=jac, method="trf", x_scale="jac",
                            ftol=1e-12, xtol=1e-12, gtol=1e-12, max_nfev=200)
        q = sol.x.reshape(-1, 2)
        d = np.linalg.norm(q[e0] - q[e1], axis=1)
        self.edge_err_max = float(np.max(np.abs(d - L)))
        self.edge_strain_max = float(np.max(np.abs(d - L) / L))
        # put the result in a tidy frame: centre at origin, phi direction along +x
        q = q - q.mean(axis=0)
        Q = q.reshape(nr, nphi, 2)
        v = Q[nr // 2, -1] - Q[nr // 2, 0]
        a = -math.atan2(v[1], v[0])
        Rm = np.array([[math.cos(a), -math.sin(a)], [math.sin(a), math.cos(a)]])
        q = q @ Rm.T
        self.Q = q.reshape(nr, nphi, 2)
        self._fx = RegularGridInterpolator((self.rg, self.pg), self.Q[:, :, 0], method="cubic")
        self._fy = RegularGridInterpolator((self.rg, self.pg), self.Q[:, :, 1], method="cubic")
        RP = np.stack([R.ravel(), PH.ravel()], axis=1)
        self._inv = LinearNDInterpolator(q, RP)

    def to2d(self, r, phi):
        pts = np.stack([np.ravel(r), np.ravel(phi)], axis=1)
        return np.stack([self._fx(pts), self._fy(pts)], axis=1)

    def to_rphi(self, xy):
        return self._inv(np.atleast_2d(xy))


def plane_clip_points(corners, edges, planes):
    """Vertices of a convex polytope (given by corners + edge list) clipped by half-spaces.

    planes: list of (point, normal) meaning keep (x - point) . normal >= 0.
    Returns the clipped vertex set (good enough for convex hulls of small prisms).
    """
    pts = [c for c in corners]
    segs = [(corners[a], corners[b]) for a, b in edges]
    for (p0, nrm) in planes:
        new_pts = []
        for p in pts:
            if np.dot(p - p0, nrm) >= -1e-9:
                new_pts.append(p)
        new_segs = []
        for (a, b) in segs:
            da, db = np.dot(a - p0, nrm), np.dot(b - p0, nrm)
            if da >= -1e-9 and db >= -1e-9:
                new_segs.append((a, b))
            elif da < 0 and db < 0:
                continue
            else:
                t = da / (da - db)
                x = a + t * (b - a)
                new_pts.append(x)
                new_segs.append((a, x) if da >= 0 else (x, b))
        pts = new_pts
        segs = new_segs
        # also add segment endpoints that survive
        for (a, b) in segs:
            pts.append(a)
            pts.append(b)
    if not pts:
        return np.zeros((0, 3))
    return np.unique(np.round(np.array(pts), 9), axis=0)


BOX_EDGES = [(0, 1), (1, 2), (2, 3), (3, 0), (4, 5), (5, 6), (6, 7), (7, 4), (0, 4), (1, 5), (2, 6), (3, 7)]
