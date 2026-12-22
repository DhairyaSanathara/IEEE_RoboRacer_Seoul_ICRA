#!/usr/bin/env python3
"""Precision / lap-time test in the fast 2D simulator (no ROS needed).

Scenarios (mirroring the RoboRacer race formats):
  time_trial   ego alone, N laps            -> best / mean lap, consistency, cross-track error
  obstacles    static boxes on the racing line -> must dodge them without crashing
  race         head-to-head vs slower opponents that start ahead -> must overtake

Examples:
  python3 tools/evaluate.py --track rr_hall_a --driver race_stack --scenario time_trial --laps 5
  python3 tools/evaluate.py --track rr_technical --driver race_stack --scenario race
  python3 tools/evaluate.py --track rr_hall_a --driver ml --model models/bc_policy.npz
  python3 tools/evaluate.py --all     # full regression suite, writes results/summary.md
"""
from __future__ import annotations

import argparse
import json
import os
import sys
import time

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
sys.path.insert(0, os.path.join(ROOT, "ros2_ws", "src", "roboracer_autonomy"))

from roboracer_autonomy.core.track import Track  # noqa: E402
from roboracer_autonomy.core.raceline import load_raceline_csv  # noqa: E402
from roboracer_autonomy.core.controllers import (PurePursuit, GapFollower, RaceStack,  # noqa: E402
                                                 RaceStackConfig, CarParams, aeb_speed, AEB)
from roboracer_autonomy.core.sim2d import Sim2D  # noqa: E402
from roboracer_autonomy.core.metrics import LapTimer, summarize  # noqa: E402


def load_track(name):
    d = os.path.join(ROOT, "ros2_ws", "src", "roboracer_gazebo", "tracks", name)
    tr = Track.from_csv(os.path.join(d, f"{name}_centerline.csv"), name=name)
    rl, v = load_raceline_csv(os.path.join(d, f"{name}_raceline.csv"))
    return tr, rl, v


def make_driver(kind, tr, rl, v, speed_scale=1.0, model=None):
    if kind == "pure_pursuit":
        return PurePursuit(rl, v, speed_scale=speed_scale)
    if kind == "gap_follow":
        return GapFollower()
    if kind == "race_stack":
        return RaceStack(tr, rl, v, cfg=RaceStackConfig(speed_scale=speed_scale))
    if kind == "ml":
        from roboracer_autonomy.core.ml import MLDriver
        return MLDriver(model, speed_scale)
    raise ValueError(kind)


def run(track, driver="race_stack", scenario="time_trial", laps=3, speed_scale=1.0, model=None,
        opp_scale=0.65, seed=0, timeout=None, record=None, plot=None, verbose=True, expert=None):
    tr, rl, v = load_track(track)
    sim = Sim2D(tr, seed=seed)
    ego = sim.add_car(0.0, 0.0)
    ctrl = make_driver(driver, tr, rl, v, speed_scale, model)
    opps = []
    if scenario in ("race", "race2"):
        # RoboRacer head-to-head is 1 v 1; "race2" is a harder 1 v 2 stress test
        starts = [(3.0, 0.4)] if scenario == "race" else [(3.0, 0.4), (6.0, -0.4)]
        for k, (s, d) in enumerate(starts):
            car = sim.add_car(s, d)
            opps.append((car, PurePursuit(rl, v, speed_scale=opp_scale - 0.05 * k)))
    if scenario == "obstacles":
        L = tr.length
        for s, d in [(L * 0.18, 0.35), (L * 0.42, -0.4), (L * 0.65, 0.3), (L * 0.85, -0.3)]:
            sim.add_obstacle(s, d, 0.17)
    timer = LapTimer(tr, rl)
    timeout = timeout or laps * tr.length / 1.5 + 10
    traj, data_X, data_Y = [], [], []
    aebs = [AEB() for _ in range(1 + len(opps))]
    overtakes, last_order = 0, None
    t_wall = time.time()
    while sim.t < timeout and len(timer.laps) < laps:
        o = sim.obs(ego)
        st, sp = ctrl.step(o)
        if record is not None:
            from roboracer_autonomy.core.ml import featurize
            lab = expert.step(o) if expert is not None else (st, sp)
            data_X.append(featurize(o["ranges"], o["v"]))
            data_Y.append(lab)
        cmds = [(st, aebs[0](o, sp))]
        for k, (car, c) in enumerate(opps):
            oo = sim.obs(car)
            s2, p2 = c.step(oo)
            cmds.append((s2, aeb_speed(oo, p2)))   # opponents: simple static AEB
        sim.step(cmds)
        timer.update(sim.t, ego.x, ego.y, ego.v, ego.crashed)
        traj.append((ego.x, ego.y, ego.v, getattr(ctrl, "mode", "")))
        if opps:
            order = sum(1 for car, _ in opps
                        if ((tr.project([car.x, car.y])[0] - timer.s_last + tr.length / 2) % tr.length - tr.length / 2) > 0)
            if last_order is not None and order < last_order:
                overtakes += last_order - order
            last_order = order
        if ego.crashed:
            break
    res = summarize(timer.laps)
    res.update(track=track, driver=driver, scenario=scenario, crashed=bool(ego.crashed),
               sim_time=round(sim.t, 2), wall_time=round(time.time() - t_wall, 1))
    if opps:
        res["overtakes"] = overtakes
        res["opponent_crashes"] = sum(c.crashed for c, _ in opps)
    if verbose:
        print(json.dumps(res, indent=None, default=float))
    if plot:
        import matplotlib
        matplotlib.use("Agg")
        import matplotlib.pyplot as plt
        T = np.array([(a, b, c) for a, b, c, _ in traj])
        fig, ax = plt.subplots(figsize=(8, 6))
        for b in (tr.left, tr.right):
            ax.plot(*np.vstack([b, b[:1]]).T, "k-", lw=1.2)
        ax.plot(*rl.T, "--", color="#bbb", lw=0.8, label="planned raceline")
        sc = ax.scatter(T[:, 0], T[:, 1], c=T[:, 2], s=2, cmap="turbo", label="driven")
        if len(sim.static_obstacles):
            for o in sim.static_obstacles:
                ax.add_patch(plt.Circle(o[:2], o[2], color="orange"))
        plt.colorbar(sc, label="speed (m/s)")
        ax.set_aspect("equal")
        ttl = f"{track} / {driver} / {scenario}: "
        ttl += f"best lap {res['best']:.2f} s" if res.get("laps") else "no full lap"
        ttl += "  CRASH" if ego.crashed else ""
        ax.set_title(ttl)
        ax.legend(loc="upper right", fontsize=8)
        fig.tight_layout()
        os.makedirs(os.path.dirname(plot) or ".", exist_ok=True)
        fig.savefig(plot, dpi=110)
        plt.close(fig)
    if record is not None:
        return res, np.array(data_X), np.array(data_Y, np.float32)
    return res


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--track", default="rr_hall_a")
    ap.add_argument("--driver", default="race_stack", choices=["race_stack", "pure_pursuit", "gap_follow", "ml"])
    ap.add_argument("--scenario", default="time_trial", choices=["time_trial", "obstacles", "race", "race2"])
    ap.add_argument("--laps", type=int, default=3)
    ap.add_argument("--speed-scale", type=float, default=1.0)
    ap.add_argument("--model", default=os.path.join(ROOT, "models", "bc_policy.npz"))
    ap.add_argument("--plot")
    ap.add_argument("--all", action="store_true", help="run the full regression suite")
    a = ap.parse_args()
    if not a.all:
        run(a.track, a.driver, a.scenario, a.laps, a.speed_scale, a.model, plot=a.plot)
        return
    out = os.path.join(ROOT, "results")
    os.makedirs(out, exist_ok=True)
    rows = []
    for track in ["rr_oval", "rr_hall_a", "rr_technical"]:
        for driver in ["pure_pursuit", "gap_follow", "race_stack"] + (["ml"] if os.path.exists(a.model) else []):
            for scen in ["time_trial", "obstacles", "race", "race2"]:
                if driver == "pure_pursuit" and scen != "time_trial":
                    continue
                r = run(track, driver, scen, laps=3, model=a.model,
                        plot=os.path.join(out, f"{track}_{driver}_{scen}.png"))
                rows.append(r)
    with open(os.path.join(out, "summary.json"), "w") as f:
        json.dump(rows, f, indent=1, default=float)
    with open(os.path.join(out, "summary.md"), "w") as f:
        f.write("| track | driver | scenario | laps | best lap s | mean s | std s | CTE rms m | min wall m | crashed | overtakes |\n")
        f.write("|---|---|---|---|---|---|---|---|---|---|---|\n")
        for r in rows:
            g = lambda k, fmt="{:.2f}": fmt.format(r[k]) if k in r else "-"
            f.write(f"| {r['track']} | {r['driver']} | {r['scenario']} | {r['laps']} | {g('best')} | {g('mean')} | "
                    f"{g('std')} | {g('cte_rms')} | {g('min_wall_clearance')} | {r['crashed']} | {r.get('overtakes', '-')} |\n")
    print(open(os.path.join(out, "summary.md")).read())


if __name__ == "__main__":
    main()
