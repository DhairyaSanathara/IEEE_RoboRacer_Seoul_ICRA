#!/usr/bin/env python3
"""Precision / lap-time / robustness test in the fast 2D simulator (no ROS needed).

Scenarios (mirroring the RoboRacer race formats):
  time_trial   ego alone, N laps            -> best / mean lap, consistency, cross-track error
  obstacles    static boxes on the racing line -> must dodge them without crashing
  race         head-to-head vs a slower opponent that starts ahead -> must overtake, no contact
  race2        1 v 2 stress test

Stress conditions (--stress NAME, see STRESSES below): sensor noise, LiDAR dropout, lost scans,
latency, low grip, localisation error, odometry / servo error, bad start pose, and all combined.

Examples:
  python3 tools/evaluate.py --track rr_hall_a --driver race_stack --scenario time_trial --laps 5
  python3 tools/evaluate.py --track rr_technical --scenario race --opp-scale 0.85
  python3 tools/evaluate.py --track rr_hall_a --stress low_grip
  python3 tools/evaluate.py --suite stress --gate     # robustness matrix, exit code 1 if a gate fails
  python3 tools/evaluate.py --suite race --gate       # head-to-head matrix (65 / 75 / 85 % rivals, 1v2)
  python3 tools/evaluate.py --suite all --gate        # everything -> results/robustness.md + summary.md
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
from roboracer_autonomy.core.sim2d import Sim2D, SimParams, Stress, EgoIO  # noqa: E402
from roboracer_autonomy.core.metrics import LapTimer, summarize  # noqa: E402

TRACKS = ["rr_oval", "rr_hall_a", "rr_technical"]

# What goes wrong on a real car at a real event. Levels are deliberately worse than we expect.
STRESSES = {s.name: s for s in [
    Stress("nominal"),
    Stress("lidar_noise", lidar_noise=0.03),                              # 3x the sensor's spec noise
    Stress("lidar_dropout", beam_dropout=0.15, sector_dropout=1.0),       # glass / black walls, sunlight
    Stress("scan_loss", scan_drop=0.2),                                   # USB / ethernet hiccups, CPU overload
    Stress("latency", sense_delay=0.04, act_delay=0.04),                  # 80 ms scan-to-wheel
    Stress("low_grip", mu=0.72),                                          # floor 20 % more slippery than planned
    Stress("very_low_grip", mu=0.60),                                     # dusty floor / worn tyres (-33 %)
    Stress("loc_error", pose_noise=0.03, yaw_noise=0.01, pose_drift=0.08),   # particle filter jitter + drift
    Stress("odom_error", v_noise=0.10, steer_bias=0.03),                  # wrong ERPM gain, servo trim off
    Stress("bad_start", start_d=0.5, start_yaw=0.5),                      # placed crooked on the grid
    Stress("combined", lidar_noise=0.02, beam_dropout=0.05, sector_dropout=0.3, scan_drop=0.05,
           sense_delay=0.02, act_delay=0.02, mu=0.80, pose_noise=0.02, yaw_noise=0.005, pose_drift=0.04,
           v_noise=0.05, steer_bias=0.015, start_d=0.3, start_yaw=0.25),
]}

# Release gates (--gate): fraction of runs that must finish all laps with no wall or car contact.
# (stress is 97 % rather than 100 %: with ~200 randomised runs a single unlucky box layout should
# be looked at, not block a release; car contact is never acceptable.)
GATES = {"stress": 0.97, "race_contact_free": 1.0, "race_pass_65": 1.0}
UNSEEN = ["rr_technical"] + [f"gen_{k}" for k in range(900, 906)]    # tracks the ML driver never trained on


_GEN = {}


def load_track(name):
    if name.startswith("gen_"):                # random track gen_<seed>: built on the fly (cached on disk)
        if name not in _GEN:
            cache = os.path.join(ROOT, ".cache", name + ".npz")
            if os.path.exists(cache):
                z = np.load(cache)
                _GEN[name] = (Track(z["c"], z["wr"], z["wl"], name), z["rl"], z["v"])
            else:
                sys.path.insert(0, HERE)
                import make_tracks as mt
                from roboracer_autonomy.core.raceline import min_curvature_path, speed_profile
                tr = mt.random_track(int(name[4:]))
                rl = min_curvature_path(tr, margin=0.42)
                v = speed_profile(rl, mu=0.9, v_max=8.0)
                os.makedirs(os.path.dirname(cache), exist_ok=True)
                np.savez(cache, c=tr.center, wr=tr.w_right, wl=tr.w_left, rl=rl, v=v)
                _GEN[name] = (tr, rl, v)
        return _GEN[name]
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
        opp_scale=0.65, seed=0, timeout=None, plot=None, verbose=True, stress="nominal", trace=None, tag=""):
    st = STRESSES[stress] if isinstance(stress, str) else stress
    tr, rl, v = load_track(track)
    sim = Sim2D(tr, SimParams(mu=st.mu if st.mu is not None else SimParams.mu), seed=seed)
    rng = np.random.default_rng(seed)
    sgn = 1.0 if seed % 2 == 0 else -1.0
    # crooked start: even seeds point back at the track centre, odd seeds point at the near wall
    ego = sim.add_car(0.0, sgn * st.start_d, dyaw=-st.start_yaw)
    io = EgoIO(sim, ego, st, seed)
    ctrl = make_driver(driver, tr, rl, v, speed_scale, model)
    opps = []
    if scenario in ("race", "race2"):
        # RoboRacer head-to-head is 1 v 1; "race2" is a harder 1 v 2 stress test
        s1 = 3.0 + 2.0 * seed                           # seed 0 = the original grid
        starts = [(s1, 0.4 * sgn)] if scenario == "race" else [(s1, 0.4 * sgn), (s1 + 3.0, -0.4 * sgn)]
        for k, (s, d) in enumerate(starts):
            car = sim.add_car(s, d)
            opps.append((car, PurePursuit(rl, v, speed_scale=opp_scale - 0.05 * k)))
    if scenario == "obstacles":
        L = tr.length
        spots = [(L * 0.18, 0.35), (L * 0.42, -0.4), (L * 0.65, 0.3), (L * 0.85, -0.3)]
        if seed > 0:                                    # other seeds: boxes somewhere else
            spots = [(L * (0.12 + 0.22 * k + rng.uniform(-0.05, 0.05)), rng.uniform(-0.4, 0.4)) for k in range(4)]
        for s, d in spots:
            sim.add_obstacle(s, d, 0.17)
    timer = LapTimer(tr, rl)
    timeout = timeout or laps * tr.length / 1.5 + 10
    traj = []
    aeb = AEB()
    overtakes, last_order = 0, None
    lead0 = [((tr.project([c.x, c.y])[0] + tr.length / 2) % tr.length - tr.length / 2) for c, _ in opps]   # rival head start (m)
    otimers = [LapTimer(tr) for _ in opps]
    passed = [False] * len(opps)
    jit, prev_st = [], None
    t_wall = time.time()
    while sim.t < timeout and len(timer.laps) < laps:
        st_cmd, sp_cmd = io.control(lambda o: (lambda c: (c[0], aeb(o, c[1])))(ctrl.step(o)))
        if prev_st is not None:
            jit.append(st_cmd - prev_st)
        prev_st = st_cmd
        cmds = [(st_cmd, sp_cmd)]
        for k, (car, c) in enumerate(opps):
            oo = sim.obs(car)
            s2, p2 = c.step(oo)
            cmds.append((s2, aeb_speed(oo, p2)))   # opponents: simple static AEB
        sim.step(cmds)
        timer.update(sim.t, ego.x, ego.y, ego.v, ego.crashed)
        traj.append((ego.x, ego.y, ego.v, getattr(ctrl, "mode", "")))
        if trace is not None:
            trace.append(dict(t=sim.t, ego=(ego.x, ego.y, ego.yaw, ego.v), mode=getattr(ctrl, "mode", ""),
                              opps=[(c.x, c.y, c.yaw, c.v) for c, _ in opps]))
        for k, (car, _) in enumerate(opps):          # passed = we are a full car length ahead on total distance driven
            otimers[k].update(sim.t, car.x, car.y, car.v)
            ego_prog = len(timer.laps) * tr.length + timer.progress
            opp_prog = lead0[k] + len(otimers[k].laps) * tr.length + otimers[k].progress
            passed[k] = passed[k] or ego_prog - opp_prog > 0.6
        if opps:
            order = sum(1 for car, _ in opps
                        if ((tr.project([car.x, car.y])[0] - timer.s_last + tr.length / 2) % tr.length - tr.length / 2) > 0)
            if last_order is not None and order < last_order:
                overtakes += last_order - order
            last_order = order
        if ego.crashed:
            break
    res = summarize(timer.laps)
    car_contact = bool(ego.crashed and any(c.crashed for c, _ in opps))
    res.update(track=track, driver=driver, scenario=scenario, stress=st.name, seed=seed, tag=tag,
               crashed=bool(ego.crashed), car_contact=car_contact, wall_contact=bool(ego.crashed and not car_contact),
               finished=bool(len(timer.laps) >= laps and not ego.crashed),
               steer_jitter=float(np.sqrt(np.mean(np.square(jit))) / 0.02) if jit else 0.0,   # rad/s rms
               sim_time=round(sim.t, 2), wall_time=round(time.time() - t_wall, 1))
    if opps:
        res.update(opp_scale=opp_scale, overtakes=overtakes, passed_all=bool(all(passed)),
                   opponent_crashes=sum(c.crashed for c, _ in opps))
    if verbose:
        print(json.dumps(res, indent=None, default=float))
    if plot and traj:
        import matplotlib
        matplotlib.use("Agg")
        import matplotlib.pyplot as plt
        T = np.array([(a, b, c) for a, b, c, _ in traj])
        fig, ax = plt.subplots(figsize=(8, 6))
        for b in (tr.left, tr.right):
            ax.plot(*np.vstack([b, b[:1]]).T, "k-", lw=1.2)
        ax.plot(*rl.T, "--", color="#bbb", lw=0.8, label="planned raceline")
        sc = ax.scatter(T[:, 0], T[:, 1], c=T[:, 2], s=2, cmap="turbo", label="driven")
        for o in sim.static_obstacles:
            ax.add_patch(plt.Circle(o[:2], o[2], color="orange"))
        plt.colorbar(sc, label="speed (m/s)")
        ax.set_aspect("equal")
        ttl = f"{track} / {driver} / {scenario}" + (f" / {st.name}" if st.name != "nominal" else "") + ": "
        ttl += f"best lap {res['best']:.2f} s" if res.get("laps") else "no full lap"
        ttl += "  CRASH" if ego.crashed else ""
        ax.set_title(ttl)
        ax.legend(loc="upper right", fontsize=8)
        fig.tight_layout()
        os.makedirs(os.path.dirname(plot) or ".", exist_ok=True)
        fig.savefig(plot, dpi=110)
        plt.close(fig)
    return res


# ---------------------------------------------------------------------------------- suites
def _job(kw):
    try:
        return run(verbose=False, **kw)
    except Exception as e:                      # a crash of the software is a failed run, not a lost suite
        import traceback
        return dict(kw, error=f"{type(e).__name__}: {e}", tb=traceback.format_exc()[-600:], laps=0,
                    crashed=True, finished=False, car_contact=False, wall_contact=False, stress=kw.get("stress", "nominal"))


def run_jobs(jobs, workers):
    from multiprocessing import Pool
    t0 = time.time()
    with Pool(workers) as p:
        out = []
        for i, r in enumerate(p.imap(_job, jobs)):
            out.append(r)
            if (i + 1) % 20 == 0:
                print(f"  {i + 1}/{len(jobs)} runs  ({time.time() - t0:.0f} s)", flush=True)
    return out


def stress_jobs(drivers, model, seeds=2, laps=2, tracks=TRACKS):
    return [dict(track=t, driver=d, scenario=sc, stress=s, seed=k, laps=laps, model=model)
            for d in drivers for t in tracks for s in STRESSES for sc in ("time_trial", "obstacles") for k in range(seeds)]


def race_jobs(drivers, model, seeds=3, laps=4, tracks=TRACKS):
    jobs = [dict(track=t, driver=d, scenario="race", opp_scale=o, seed=k, laps=laps, model=model)
            for d in drivers for t in tracks for o in (0.65, 0.75, 0.85) for k in range(seeds)]
    jobs += [dict(track=t, driver=d, scenario="race2", opp_scale=0.65, seed=k, laps=laps, model=model)
             for d in drivers for t in tracks for k in range(seeds)]
    jobs += [dict(track=t, driver=d, scenario="race", opp_scale=0.65, seed=k, laps=laps, model=model, stress="combined")
             for d in drivers for t in tracks for k in range(seeds)]
    return jobs


def unseen_jobs(drivers, model, seeds=2, laps=2):
    return [dict(track=t, driver=d, scenario=sc, seed=k, laps=laps, model=model, tag="unseen")
            for d in drivers for t in UNSEEN for sc in ("time_trial", "obstacles") for k in range(seeds)]


def _rate(rows, key):
    return sum(bool(r.get(key)) for r in rows) / max(len(rows), 1)


def report(rows, path):
    """Markdown robustness report; returns the list of failed gates."""
    fails = []
    lines = ["# Robustness report (2D sim)", ""]
    drivers = sorted({r["driver"] for r in rows})
    srows = [r for r in rows if r["scenario"] in ("time_trial", "obstacles") and r.get("tag") != "unseen"]
    if srows:
        lines += ["## Stress tests: share of runs that finish every lap with no contact", "",
                  "Each cell = runs on rr_oval, rr_hall_a, rr_technical x (alone, 4 boxes on the racing line) x seeds. Lap = mean lap time alone, "
                  "relative to the same driver in the clean sim.", "",
                  "| stress | " + " | ".join(f"{d} finish | {d} lap" for d in drivers) + " |",
                  "|---|" + "---|---|" * len(drivers)]
        for s in STRESSES:
            cells = []
            for d in drivers:
                rr = [r for r in srows if r["driver"] == d and r["stress"] == s]
                if not rr:
                    cells += ["-", "-"]
                    continue
                tt = lambda q: [r["mean"] for r in srows if r["driver"] == d and r["stress"] == q
                                and r["scenario"] == "time_trial" and r.get("finished")]
                rel = f"{np.mean(tt(s)) / np.mean(tt('nominal')) * 100 - 100:+.0f} %" if tt(s) and tt("nominal") else "-"
                cells += [f"{sum(r['finished'] for r in rr)}/{len(rr)}", rel]
            lines.append(f"| {s} | " + " | ".join(cells) + " |")
        for d in drivers:
            rr = [r for r in srows if r["driver"] == d]
            lines.append(f"\n**{d}: {sum(r['finished'] for r in rr)}/{len(rr)} stress runs clean "
                         f"({_rate(rr, 'finished') * 100:.0f} %)**, steering jitter {np.mean([r.get('steer_jitter', 0) for r in rr]):.2f} rad/s rms")
            if d == "race_stack" and _rate(rr, "finished") < GATES["stress"]:
                fails.append(f"stress: race_stack {_rate(rr, 'finished') * 100:.0f} % < {GATES['stress'] * 100:.0f} %")
        lines.append("")
    urows = [r for r in rows if r.get("tag") == "unseen"]
    if urows:
        lines += ["## Tracks nobody tuned or trained on (rr_technical + 6 random layouts)", "",
                  "| driver | finish clean | mean lap vs race_stack | steering jitter rad/s |", "|---|---|---|---|"]
        ref = {(r["track"], r["seed"]): r["mean"] for r in urows
               if r["driver"] == "race_stack" and r["scenario"] == "time_trial" and r.get("finished")}
        for d in drivers:
            rr = [r for r in urows if r["driver"] == d]
            rel = [r["mean"] / ref[(r["track"], r["seed"])] for r in rr
                   if r["scenario"] == "time_trial" and r.get("finished") and (r["track"], r["seed"]) in ref]
            lines.append(f"| {d} | {sum(r['finished'] for r in rr)}/{len(rr)} | "
                         + (f"{np.mean(rel) * 100 - 100:+.0f} %" if rel else "-")
                         + f" | {np.mean([r.get('steer_jitter', 0) for r in rr]):.2f} |")
        lines.append("")
    rrows = [r for r in rows if r["scenario"] in ("race", "race2")]
    if rrows:
        lines += ["## Head-to-head: rival starts ahead, we must pass without touching", "",
                  "| driver | race | runs | no contact | passed all rivals | car contact | wall contact |", "|---|---|---|---|---|---|---|"]
        for d in drivers:
            groups = [("1v1 vs 65 %", lambda r: r["scenario"] == "race" and r["opp_scale"] == 0.65 and r["stress"] == "nominal"),
                      ("1v1 vs 75 %", lambda r: r["scenario"] == "race" and r["opp_scale"] == 0.75),
                      ("1v1 vs 85 %", lambda r: r["scenario"] == "race" and r["opp_scale"] == 0.85),
                      ("1v2 vs 65 % + 60 %", lambda r: r["scenario"] == "race2"),
                      ("1v1 vs 65 %, combined stress", lambda r: r["scenario"] == "race" and r["stress"] == "combined")]
            for name, f in groups:
                rr = [r for r in rrows if r["driver"] == d and f(r)]
                if not rr:
                    continue
                lines.append(f"| {d} | {name} | {len(rr)} | {sum(not r['crashed'] for r in rr)}/{len(rr)} | "
                             f"{sum(bool(r.get('passed_all')) and not r['crashed'] for r in rr)}/{len(rr)} | "
                             f"{sum(r['car_contact'] for r in rr)} | {sum(r['wall_contact'] for r in rr)} |")
            rr = [r for r in rrows if r["driver"] == d]
            if d == "race_stack" and rr:
                if 1 - _rate(rr, "crashed") < GATES["race_contact_free"]:
                    fails.append(f"race: race_stack contact in {sum(r['crashed'] for r in rr)}/{len(rr)} runs")
                r65 = [r for r in rr if r["opp_scale"] == 0.65 and r["scenario"] == "race" and r["stress"] == "nominal"]
                if r65 and _rate(r65, "passed_all") < GATES["race_pass_65"]:
                    fails.append(f"race: race_stack passed the 65 % rival in only {sum(bool(r.get('passed_all')) for r in r65)}/{len(r65)} runs")
        lines.append("")
    bad = [r for r in rows if not r.get("finished")]
    if bad:
        lines += ["## Runs that did not finish clean", "", "| driver | track | scenario | stress | rival | seed | what |", "|---|---|---|---|---|---|---|"]
        for r in bad[:40]:
            what = r.get("error") or ("car contact" if r["car_contact"] else "wall / obstacle contact" if r["crashed"] else "too slow (timeout)")
            lines.append(f"| {r['driver']} | {r['track']} | {r['scenario']} | {r['stress']} | {r.get('opp_scale', '-')} | {r['seed']} | {what} |")
        if len(bad) > 40:
            lines.append(f"\n... and {len(bad) - 40} more (all rows are in the .json next to this file)")
        lines.append("")
    lines += ["## Gates", ""] + ([f"- FAIL {f}" for f in fails] or ["- all gates pass"]) + [""]
    with open(path, "w") as f:
        f.write("\n".join(lines))
    return fails


def regression(a, out):
    jobs = []
    for track in TRACKS:
        for driver in ["pure_pursuit", "gap_follow", "race_stack"] + (["ml"] if os.path.exists(a.model) else []):
            for scen in ["time_trial", "obstacles", "race", "race2"]:
                if driver == "pure_pursuit" and scen != "time_trial":
                    continue
                jobs.append(dict(track=track, driver=driver, scenario=scen, laps=3, model=a.model,
                                 plot=os.path.join(out, f"{track}_{driver}_{scen}.png")))
    rows = run_jobs(jobs, a.workers)
    with open(os.path.join(out, "summary.json"), "w") as f:
        json.dump(rows, f, indent=1, default=float)
    with open(os.path.join(out, "summary.md"), "w") as f:
        f.write("| track | driver | scenario | laps | best lap s | mean s | std s | CTE rms m | min wall m | crashed | overtakes |\n")
        f.write("|---|---|---|---|---|---|---|---|---|---|---|\n")
        for r in rows:
            g = lambda k, fmt="{:.2f}": fmt.format(r[k]) if k in r else "-"
            f.write(f"| {r['track']} | {r['driver']} | {r['scenario']} | {r['laps']} | {g('best')} | {g('mean')} | "
                    f"{g('std')} | {g('cte_rms')} | {g('min_wall_clearance')} | {r['crashed']} | {r.get('overtakes', '-')} |\n")
        f.write("\nNote: 3 laps from a standing start; race = 1 opponent at 65% raceline speed, race2 = 2 opponents.\n")
    print(open(os.path.join(out, "summary.md")).read())


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--track", default="rr_hall_a")
    ap.add_argument("--driver", default="race_stack", choices=["race_stack", "pure_pursuit", "gap_follow", "ml"])
    ap.add_argument("--scenario", default="time_trial", choices=["time_trial", "obstacles", "race", "race2"])
    ap.add_argument("--stress", default="nominal", choices=list(STRESSES))
    ap.add_argument("--opp-scale", type=float, default=0.65, help="rival pace as a fraction of the raceline speed")
    ap.add_argument("--seed", type=int, default=0)
    ap.add_argument("--laps", type=int, default=3)
    ap.add_argument("--speed-scale", type=float, default=1.0)
    ap.add_argument("--model", default=os.path.join(ROOT, "models", "bc_policy.npz"))
    ap.add_argument("--plot")
    ap.add_argument("--all", action="store_true", help="classic regression table -> results/summary.md")
    ap.add_argument("--suite", choices=["stress", "race", "unseen", "all"], help="robustness matrix -> results/robustness.md")
    ap.add_argument("--drivers", nargs="*", default=None, help="drivers for --suite (default race_stack + ml)")
    ap.add_argument("--seeds", type=int, default=None)
    ap.add_argument("--gate", action="store_true", help="exit code 1 if a release gate fails")
    ap.add_argument("--workers", type=int, default=os.cpu_count() or 2)
    ap.add_argument("--out", default=os.path.join(ROOT, "results"))
    a = ap.parse_args()
    os.makedirs(a.out, exist_ok=True)
    if a.all:
        regression(a, a.out)
        return
    if not a.suite:
        run(a.track, a.driver, a.scenario, a.laps, a.speed_scale, a.model, a.opp_scale, a.seed, plot=a.plot, stress=a.stress)
        return
    drivers = a.drivers or (["race_stack"] + (["ml"] if os.path.exists(a.model) else []))
    jobs = []
    if a.suite in ("stress", "all"):
        jobs += stress_jobs(drivers, a.model, a.seeds or 3)
    if a.suite in ("race", "all"):
        jobs += race_jobs(drivers, a.model, a.seeds or 3)
    if a.suite in ("unseen", "all"):
        jobs += unseen_jobs(drivers, a.model)
    print(f"{len(jobs)} runs on {a.workers} workers ...", flush=True)
    rows = run_jobs(jobs, a.workers)
    tag = "robustness" if a.suite == "all" else f"robustness_{a.suite}"
    with open(os.path.join(a.out, tag + ".json"), "w") as f:
        json.dump(rows, f, indent=1, default=float)
    fails = report(rows, os.path.join(a.out, tag + ".md"))
    print(open(os.path.join(a.out, tag + ".md")).read())
    if a.gate and fails:
        sys.exit(1)


if __name__ == "__main__":
    main()
