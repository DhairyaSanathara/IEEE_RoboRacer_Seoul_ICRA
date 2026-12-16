"""Gate-based lap timer (pure Python): start/finish line, sector gates, speed trap.

Fixes the known bogus-first-lap problem of race_monitor: that one starts its clock at the first
odometry message and counts progress from wherever the car spawned. Here a lap is only the time
between two crossings of the start/finish segment in the driving direction; the first crossing just
arms the timer. A crossing backwards (or a car reversing over the line) is ignored, and a crossing
less than `min_lap` seconds after the last one is ignored (jitter on the line).
"""
from __future__ import annotations

import math


def load_gates(path: str):
    """Minimal reader for the generated rr3d_gp_gates.yaml (no PyYAML needed)."""
    import json
    gates, cur = [], None
    with open(path) as f:
        for line in f:
            s = line.strip()
            if s.startswith("- name:"):
                cur = {"name": json.loads(s.split(":", 1)[1])}
                gates.append(cur)
            elif cur is not None and ":" in s and not s.startswith("#"):
                k, v = s.split(":", 1)
                try:
                    cur[k.strip()] = json.loads(v)
                except Exception:
                    cur[k.strip()] = v.strip()
    return gates


def _side(p, a, b):
    return (b[0] - a[0]) * (p[1] - a[1]) - (b[1] - a[1]) * (p[0] - a[0])


def crossed(p0, p1, a, b):
    """True if the move p0 -> p1 crosses segment a-b in the driving direction.
    Gate segments run from the left track edge to the right one, so a car driving forward
    goes from the negative to the positive side of the segment."""
    s0, s1 = _side(p0, a, b), _side(p1, a, b)
    if not (s0 < 0 <= s1):
        return False
    t0, t1 = _side(a, p0, p1), _side(b, p0, p1)
    return (t0 > 0) != (t1 > 0)


class GateTimer:
    def __init__(self, gates, min_lap: float = 5.0):
        self.gates = gates
        self.min_lap = min_lap
        self.prev = None
        self.armed_t = None
        self.last_sf = None
        self.sector_t = {}
        self.laps = []
        self.events = []
        self._vmax = 0.0
        self._trap = None

    def update(self, t, x, y, v):
        out = []
        p = (x, y)
        if v < 30.0:                                 # ignore odometry spikes (e.g. the spawn drop)
            self._vmax = max(self._vmax, v)
        if self.prev is not None:
            for g in self.gates:
                if not crossed(self.prev, p, g["left"], g["right"]):
                    continue
                if g["kind"] == "line":
                    if self.armed_t is None:
                        self.armed_t = self.last_sf = t
                        self.sector_t, self._vmax = {}, 0.0
                        out.append(dict(event="armed", t=t))
                    elif t - self.last_sf >= self.min_lap:
                        lap = dict(event="lap", lap=len(self.laps) + 1, time=round(t - self.last_sf, 3), t=t,
                                   sectors=self._sectors(t), v_max=round(self._vmax, 2), speed_trap=self._trap)
                        self.laps.append(lap)
                        out.append(lap)
                        self.last_sf, self.sector_t, self._vmax, self._trap = t, {}, 0.0, None
                elif self.armed_t is not None:
                    if g["kind"] == "sector":
                        self.sector_t[g["name"]] = t
                        out.append(dict(event="sector", gate=g["name"], split=round(t - self.last_sf, 3), t=t))
                    elif g["kind"] == "trap":
                        self._trap = round(v, 2)
                        out.append(dict(event="speed_trap", v=round(v, 2), t=t))
        self.prev = p
        return out

    def _sectors(self, t_end):
        names = [g["name"] for g in self.gates if g["kind"] == "sector"]
        ts = [self.last_sf] + [self.sector_t.get(n) for n in names] + [t_end]
        if any(a is None for a in ts):
            return None
        return [round(b - a, 3) for a, b in zip(ts[:-1], ts[1:])]

    def summary(self):
        if not self.laps:
            return dict(laps=0)
        ts = [l["time"] for l in self.laps]
        best = min(ts)
        return dict(laps=len(ts), best=best, mean=round(sum(ts) / len(ts), 3), consistency_std=round(
            math.sqrt(sum((a - sum(ts) / len(ts)) ** 2 for a in ts) / len(ts)), 3))
