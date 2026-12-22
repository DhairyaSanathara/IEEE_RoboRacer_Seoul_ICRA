"""Fast regression tests for the driving core (no ROS needed):  python3 -m pytest ros2_ws/src/roboracer_autonomy/test"""
import os
import sys

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.dirname(HERE))
TRACKS = os.path.join(HERE, "..", "..", "roboracer_gazebo", "tracks")

from roboracer_autonomy.core.track import Track  # noqa: E402
from roboracer_autonomy.core.raceline import load_raceline_csv, lap_time, curvature  # noqa: E402
from roboracer_autonomy.core.controllers import RaceStack, PurePursuit  # noqa: E402
from roboracer_autonomy.core.sim2d import Sim2D  # noqa: E402
from roboracer_autonomy.core.metrics import LapTimer  # noqa: E402


def load(name):
    d = os.path.join(TRACKS, name)
    tr = Track.from_csv(os.path.join(d, f"{name}_centerline.csv"), name=name)
    rl, v = load_raceline_csv(os.path.join(d, f"{name}_raceline.csv"))
    return tr, rl, v


def test_raceline_inside_track_and_faster_than_centreline():
    tr, rl, v = load("rr_hall_a")
    for p in rl[::10]:
        s, d, _ = tr.project(p)
        wr, wl = tr.width_at(s)
        assert -wr + 0.2 < d < wl - 0.2
    assert np.abs(curvature(rl)).max() < 2.0
    assert lap_time(rl, v) < 9.0


def drive(name, ctrl_factory, seconds, obstacles=()):
    tr, rl, v = load(name)
    sim = Sim2D(tr)
    car = sim.add_car(0, 0)
    for s, d in obstacles:
        sim.add_obstacle(s, d, 0.17)
    ctrl = ctrl_factory(tr, rl, v)
    timer = LapTimer(tr, rl)
    for _ in range(int(seconds / 0.02)):
        o = sim.obs(car)
        sim.step([ctrl.step(o)])
        timer.update(sim.t, car.x, car.y, car.v, car.crashed)
        assert not car.crashed, f"crashed at t={sim.t:.2f}"
    return timer


def test_pure_pursuit_matches_planned_lap():
    t = drive("rr_hall_a", lambda tr, rl, v: PurePursuit(rl, v), 19)
    assert len(t.laps) >= 2 and t.laps[1]["time"] < 8.2


def test_race_stack_dodges_obstacles():
    tr, _, _ = load("rr_technical")
    L = tr.length
    t = drive("rr_technical", lambda tr, rl, v: RaceStack(tr, rl, v), 20,
              obstacles=[(L * 0.18, 0.35), (L * 0.42, -0.4), (L * 0.65, 0.3), (L * 0.85, -0.3)])
    assert len(t.laps) >= 1
