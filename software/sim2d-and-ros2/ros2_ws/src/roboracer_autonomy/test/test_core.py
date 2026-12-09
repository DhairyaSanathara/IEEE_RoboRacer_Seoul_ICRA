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


# ------------------------------------------------------------------ robustness layer
def test_clean_ranges_fills_dropouts():
    from roboracer_autonomy.core.robust import clean_ranges
    r = np.full(100, 2.0)
    r[40:50] = np.inf
    r[10] = np.nan
    out, ok = clean_ranges(r)
    assert np.allclose(out, 2.0) and ok.sum() == 89


def test_pose_refiner_removes_a_localisation_offset():
    from roboracer_autonomy.core.robust import PoseRefiner
    from roboracer_autonomy.core.track import MapDistance
    tr, rl, v = load("rr_hall_a")
    sim = Sim2D(tr)
    car = sim.add_car(5.0, 0.0)
    ref = PoseRefiner(MapDistance(tr), car.p.lidar_x)
    nrm = tr.normal[50]
    for _ in range(12):                      # the localiser reports a pose 12 cm sideways and 1 deg off
        o = sim.obs(car)
        o["x"] += 0.12 * nrm[0]
        o["y"] += 0.12 * nrm[1]
        o["yaw"] += 0.017
        x, y, yaw = ref(o)
    lateral = abs((x - car.x) * nrm[0] + (y - car.y) * nrm[1])
    assert lateral < 0.05 and abs(yaw - car.yaw) < 0.012 and ref.health > 0.8


def stressed_lap(name, stress, seconds=30, laps=1):
    from roboracer_autonomy.core.sim2d import SimParams, Stress, EgoIO
    tr, rl, v = load(name)
    sim = Sim2D(tr, SimParams(mu=stress.mu if stress.mu is not None else SimParams.mu))
    car = sim.add_car(0, stress.start_d, dyaw=-stress.start_yaw)
    io = EgoIO(sim, car, stress)
    ctrl = RaceStack(tr, rl, v)
    timer = LapTimer(tr, rl)
    while sim.t < seconds and len(timer.laps) < laps:
        sim.step([io.control(ctrl.step)])
        timer.update(sim.t, car.x, car.y, car.v, car.crashed)
        assert not car.crashed, f"crashed at t={sim.t:.2f}"
    assert len(timer.laps) >= laps
    return ctrl, timer


def test_race_stack_adapts_to_a_slippery_floor():
    from roboracer_autonomy.core.sim2d import Stress
    ctrl, timer = stressed_lap("rr_hall_a", Stress("ice", mu=0.6), laps=2)
    assert 0.7 < ctrl.grip.scale < 0.9          # sqrt(0.6 / 0.9) = 0.82


def test_race_stack_measures_latency_and_servo_trim():
    from roboracer_autonomy.core.sim2d import Stress
    ctrl, _ = stressed_lap("rr_hall_a", Stress("lag", sense_delay=0.04, act_delay=0.04, steer_bias=0.03), laps=2)
    assert 0.05 < ctrl.lat.latency < 0.11 and 0.02 < ctrl.trim.bias < 0.04


def test_race_stack_survives_everything_at_once():
    from roboracer_autonomy.core.sim2d import Stress
    stressed_lap("rr_technical", Stress("combined", lidar_noise=0.02, beam_dropout=0.05, sector_dropout=0.3,
                                        scan_drop=0.05, sense_delay=0.02, act_delay=0.02, mu=0.80, pose_noise=0.02,
                                        yaw_noise=0.005, pose_drift=0.04, v_noise=0.05, steer_bias=0.015,
                                        start_d=0.3, start_yaw=0.25))
