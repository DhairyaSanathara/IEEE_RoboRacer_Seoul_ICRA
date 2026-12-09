"""Lap timing + precision metrics, shared by the ROS race_monitor node and the 2D evaluator."""
from __future__ import annotations

import numpy as np
from scipy.spatial import cKDTree

from .track import Track


class LapTimer:
    """Counts laps by progress along the centreline (robust to start-line jitter)."""

    def __init__(self, track: Track, raceline_xy: np.ndarray | None = None):
        self.track = track
        self.ref = cKDTree(raceline_xy) if raceline_xy is not None else None
        self.ref_xy = raceline_xy
        self.hint = None
        self.s_last = None
        self.progress = 0.0
        self.lap_start_t = None
        self.laps: list[dict] = []
        self._cte, self._wall, self._v = [], [], []
        self.collisions = 0

    def update(self, t: float, x: float, y: float, v: float, crashed: bool = False):
        s, d, self.hint = self.track.project([x, y], self.hint)
        if self.s_last is None:
            self.s_last, self.lap_start_t = s, t
            return None
        ds = (s - self.s_last + self.track.length / 2) % self.track.length - self.track.length / 2
        self.s_last = s
        self.progress += ds
        wr, wl = self.track.width_at(s)
        self._wall.append(min(wl - d, d + wr))
        self._v.append(v)
        if self.ref is not None:
            self._cte.append(self.ref.query([x, y])[0])
        if crashed:
            self.collisions += 1
        if self.progress >= self.track.length:
            self.progress -= self.track.length
            lap = dict(lap=len(self.laps) + 1, time=t - self.lap_start_t,
                       cte_rms=float(np.sqrt(np.mean(np.square(self._cte)))) if self._cte else float("nan"),
                       cte_max=float(np.max(self._cte)) if self._cte else float("nan"),
                       min_wall_clearance=float(np.min(self._wall)),
                       v_mean=float(np.mean(self._v)), v_max=float(np.max(self._v)))
            self.laps.append(lap)
            self.lap_start_t = t
            self._cte, self._wall, self._v = [], [], []
            return lap
        return None


def summarize(laps: list[dict]) -> dict:
    if not laps:
        return dict(laps=0)
    t = np.array([l["time"] for l in laps])
    return dict(laps=len(laps), best=float(t.min()), mean=float(t.mean()), std=float(t.std()),
                cte_rms=float(np.mean([l["cte_rms"] for l in laps])),
                cte_max=float(np.max([l["cte_max"] for l in laps])),
                min_wall_clearance=float(np.min([l["min_wall_clearance"] for l in laps])))
