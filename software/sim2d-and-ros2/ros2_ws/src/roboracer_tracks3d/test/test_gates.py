"""Gate timer checks (pure Python, no ROS): python3 -m pytest test/test_gates.py"""
import math
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))
from roboracer_tracks3d.gates import GateTimer, crossed, load_gates  # noqa: E402

PKG = os.path.join(os.path.dirname(__file__), "..")


def test_forward_only():
    a, b = (0.0, 1.0), (0.0, -1.0)            # line across a track heading +x (left edge first)
    assert crossed((-0.1, 0.0), (0.1, 0.0), a, b)
    assert not crossed((0.1, 0.0), (-0.1, 0.0), a, b)       # reversing over the line
    assert not crossed((-0.1, 2.0), (0.1, 2.0), a, b)       # beside the gate


def test_first_crossing_only_arms():
    g = [dict(name="start_finish", kind="line", left=[0, 1], right=[0, -1])]
    tm = GateTimer(g, min_lap=1.0)
    t = 0.0
    for x in (-3.0, -0.05, 0.05):            # spawned behind the line, waits, then crosses
        t += 5.0
        tm.update(t, x, 0.0, 1.0)
    assert tm.armed_t == 15.0 and not tm.laps
    # loop around a 10 m circle-ish path and cross again
    tm.update(25.0, -0.05, 0.0, 1.0)
    out = tm.update(25.1, 0.05, 0.0, 1.0)
    assert tm.laps and abs(tm.laps[0]["time"] - 10.1) < 1e-6 and out[0]["event"] == "lap"


def test_generated_gates_load():
    g = load_gates(os.path.join(PKG, "tracks", "rr3d_gp", "rr3d_gp_gates.yaml"))
    names = [x["name"] for x in g]
    assert names[0] == "start_finish" and "sector_1" in names and "speed_trap" in names
    sf = g[0]
    assert math.hypot(sf["left"][0] - sf["right"][0], sf["left"][1] - sf["right"][1]) > 2.0
