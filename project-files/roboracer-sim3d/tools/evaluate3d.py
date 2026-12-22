#!/usr/bin/env python3
"""Lap-time, race and stress tests for the 3D (terrain) stack. No ROS, no GPU.

  python3 tools/evaluate3d.py --track rr3d_hall --driver stack3d --scenario time_trial
  python3 tools/evaluate3d.py --track rr3d_wild --scenario race4 --car max5
  python3 tools/evaluate3d.py --suite all            # full table -> results/summary3d.md (+ .json)
  python3 tools/evaluate3d.py --suite all --gate     # exit code 1 if a release gate fails

Drivers: stack3d (terrain-aware race stack), flat (the old flat-track plan on the same car), ml (neural driver)
Scenarios: time_trial (alone, 3 laps), race4 (start last behind three cars at 65 / 75 / 85 % pace)
"""
from __future__ import annotations

import argparse
import copy
import json
import os
import pickle
import sys
import time

for _v in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS"):
    os.environ.setdefault(_v, "1")

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
sys.path.insert(0, ROOT)

from rr3d.plan import PlanConfig, build_plan  # noqa: E402
from rr3d.sim import CARS, EgoIO, Sim3D, Stress, STATUS, STATUS_NAMES, OK, VX, X, Y  # noqa: E402
from rr3d.stack import Stack3D, StackConfig  # noqa: E402
from rr3d.tracks import load  # noqa: E402

STRESSES = {
    "nominal": Stress("nominal"),
    "low_grip": Stress("low_grip", mu_scale=0.78),
    "very_low_grip": Stress("very_low_grip", mu_scale=0.62),
    "slam_drift": Stress("slam_drift", pose_drift=0.04, landing_kick=0.06, yaw_noise=0.01),
    "camera_bad": Stress("camera_bad", elev_noise=3.0, frame_drop=0.2, blur_after_landing=0.3, det_noise=0.10),
    "latency_80ms": Stress("latency_80ms", sense_delay=0.06, act_delay=0.02),
    "ramps_moved": Stress("ramps_moved", map_shift=0.25, map_height=0.85),
    "odom_trim": Stress("odom_trim", v_noise=0.06, steer_bias=0.03),
    "everything": Stress("everything", mu_scale=0.85, pose_drift=0.025, landing_kick=0.04, elev_noise=2.0, frame_drop=0.1,
                         blur_after_landing=0.2, sense_delay=0.04, act_delay=0.02, map_shift=0.15, v_noise=0.03, steer_bias=0.015),
}
TRACKS = ["rr3d_hall", "rr3d_pump", "rr3d_wild"]
HELD_OUT = [f"gen3d_{k}" for k in range(900, 906)]
CACHE = os.path.join(ROOT, "results", "cache")


def get_plan(track: str, car: str, aware: bool = True, stress: Stress | None = None):
    """Plan on the car's own map (which may be wrong: stress.map_shift / map_height). Cached on disk."""
    st = stress or Stress()
    key = f"{track}_{car}_{'a' if aware else 'f'}_{st.map_shift:.2f}_{st.map_height:.2f}.pkl"
    path = os.path.join(CACHE, key)
    scale = 1.6 if car == "max5" else 1.0
    ter = load(track, scale)
    tmap = ter if (st.map_shift == 0 and st.map_height == 1.0) else ter.with_error(st.map_shift, st.map_height)
    if os.path.exists(path):
        with open(path, "rb") as f:
            plan = pickle.load(f)
    else:
        plan = build_plan(tmap, CARS[car](), PlanConfig(terrain_aware=aware))
        os.makedirs(CACHE, exist_ok=True)
        with open(path, "wb") as f:
            pickle.dump(plan, f)
    return ter, tmap, plan


def start_s(plan, window=8.0):
    """Arc length where the next `window` metres are the straightest (a sensible place for a start grid)."""
    ds = float(plan.s[1] - plan.s[0])
    w = max(int(window / ds), 1)
    k = np.abs(plan.kappa)
    c = np.convolve(np.r_[k, k[:w]], np.ones(w) / w, mode="valid")[: len(k)]
    return float(plan.s[int(np.argmin(c))])


def scaled(plan, k):
    p = copy.copy(plan)
    p.v = np.where(plan.fixed, plan.v, plan.v * k)
    return p


def make_driver(kind, tmap, car, plan, model=None, speed_scale=1.0):
    if kind in ("stack3d", "flat"):
        return Stack3D(tmap, car, StackConfig(speed_scale=speed_scale), plan=plan)
    if kind == "ml":
        from rr3d.ml import MLDriver3D
        return MLDriver3D(model or os.path.join(ROOT, "models", "bc3d_policy.npz"), car, speed_scale=speed_scale)
    raise ValueError(kind)


def run(track="rr3d_hall", car="offroad10", driver="stack3d", scenario="time_trial", stress="nominal", seed=0,
        laps=3, t_max=120.0, model=None, record=None, speed_scale=1.0):
    st = STRESSES[stress] if isinstance(stress, str) else stress
    cp = CARS[car]()
    ter, tmap, plan = get_plan(track, car, driver != "flat", st)
    _, _, plan_true = get_plan(track, car, True)          # opponents drive a correct plan
    sim = Sim3D(ter, seed=seed)
    L = ter.track.length
    gap = 2.2 * cp.length + 1.6
    s0 = start_s(plan_true) if track.startswith("gen3d") else 0.0     # random tracks: grid on the straightest part
    opp = []
    if scenario == "race4":
        for k, pace in enumerate((0.85, 0.75, 0.65)):       # fastest in front, ego starts last
            i = sim.add_car_on(plan_true.xy, s0 + (3 - k) * gap, 0.0, cp)
            opp.append((i, Stack3D(ter, cp, StackConfig(overtake=False, refine_pose=False, adapt_grip=False, check_patch=False),
                                   plan=scaled(plan_true, pace))))
    ego = sim.add_car_on(plan.xy, s0, 0.0, cp)
    drv = make_driver(driver, tmap, cp, plan, model, speed_scale)
    io = EgoIO(sim, ego, st, seed)
    lap_t, last_lap_t, done_laps = [], 0.0, 0
    min_gap = 9.9
    ahead0 = len(opp)
    steps = int(t_max / 0.02)
    v_max = 0.0
    stall = 0
    for k in range(steps):
        cmds = [None] * len(sim.states)
        for (i, d) in opp:
            cmds[i] = d.step(sim.obs(i, patch=False)) if sim.states[i][STATUS] == OK else (0.0, 0.0)
        cmds[ego] = io.control(drv.step)
        sim.step(cmds)
        se = sim.states[ego]
        v_max = max(v_max, se[VX])
        if record is not None and k % 2 == 0:
            record.append(dict(t=sim.t, cars=[(s[X], s[Y], s[2], s[7], int(s[STATUS]), bool(s[9] > 0.5)) for s in sim.states],
                               v=float(se[VX]), mode=getattr(drv, "mode", "")))
        for (i, _) in opp:
            so = sim.states[i]
            min_gap = min(min_gap, float(np.hypot(so[X] - se[X], so[Y] - se[Y])))
        if sim.progress[ego] >= (done_laps + 1) * L:
            done_laps += 1
            lap_t.append(sim.t - last_lap_t)
            last_lap_t = sim.t
        stall = stall + 1 if abs(se[VX]) < 0.05 else 0
        if se[STATUS] != OK or done_laps >= laps or stall > 400:
            break
    se = sim.states[ego]
    ahead = sum(1 for (i, _) in opp if sim.progress[i] + (3 - opp.index((i, _))) * gap > sim.progress[ego])
    opp_dnf = sum(1 for (i, _) in opp if sim.states[i][STATUS] != OK)
    return dict(track=track, car=car, driver=driver, scenario=scenario, stress=st.name, seed=seed,
                status=STATUS_NAMES[int(se[STATUS])] if stall <= 400 else "stuck", laps=done_laps,
                finished=bool(done_laps >= laps and se[STATUS] == OK),
                best_lap=float(min(lap_t)) if lap_t else None, mean_lap=float(np.mean(lap_t)) if lap_t else None,
                plan_lap=float(plan.lap_time), flights=int(sim.air_events[ego]), max_impact=float(sim.max_impact[ego]),
                off_time=float(sim.off_time[ego]), v_max=float(v_max), passed=int(ahead0 - ahead), opponents=len(opp),
                opp_dnf=opp_dnf, min_gap=float(min_gap), contact=bool(STATUS_NAMES[int(se[STATUS])] == "hit car"),
                progress=float(sim.progress[ego] / L), time=float(sim.t))


def _job(kw):
    try:
        return run(**kw)
    except Exception as e:                       # keep the suite alive, report the failure
        import traceback
        return dict(kw, status="error: " + repr(e), finished=False, laps=0, tb=traceback.format_exc())


def suite(which, cars, drivers, seeds, procs):
    jobs = []
    if which in ("all", "time_trial"):
        for c in cars:
            for tr in TRACKS + HELD_OUT[:3]:
                for d in drivers + ["flat"]:
                    jobs.append(dict(track=tr, car=c, driver=d, scenario="time_trial", seed=0))
    if which in ("all", "stress"):
        for c in cars:
            for tr in TRACKS:
                for s in STRESSES:
                    if s == "nominal":
                        continue
                    for sd in range(seeds):
                        for d in drivers:
                            jobs.append(dict(track=tr, car=c, driver=d, scenario="time_trial", stress=s, seed=sd, laps=2))
    if which in ("all", "race"):
        for c in cars:
            for tr in TRACKS:
                for sd in range(seeds):
                    for d in drivers:
                        if d == "ml":                 # the learned driver has not been trained in traffic yet
                            continue
                        jobs.append(dict(track=tr, car=c, driver=d, scenario="race4", seed=sd, laps=5, t_max=150.0))
                        jobs.append(dict(track=tr, car=c, driver=d, scenario="race4", stress="everything", seed=sd, laps=5, t_max=150.0))
    # build plans first (one process each) so workers only read the cache
    keys = sorted({(j["track"], j["car"], j["driver"] != "flat", j.get("stress", "nominal")) for j in jobs} |
                  {(j["track"], j["car"], True, "nominal") for j in jobs})
    from multiprocessing import Pool
    with Pool(procs) as pool:
        pool.starmap(_plan_job, keys)
        res = pool.map(_job, jobs, chunksize=1)
    return res


def _plan_job(track, car, aware, stress):
    get_plan(track, car, aware, STRESSES[stress])


def table(res, path):
    lines = ["# 3D stack test results", "", f"Generated {time.strftime('%Y-%m-%d %H:%M')} by tools/evaluate3d.py. Fast 3D sim (rr3d), not Isaac Sim.", ""]

    def fmt(x, nd=2):
        return "-" if x is None else f"{x:.{nd}f}"
    tt = [r for r in res if r["scenario"] == "time_trial" and r.get("stress") == "nominal"]
    if tt:
        lines += ["## Time trial, 3 laps alone (clean conditions)", "",
                  "| car | track | driver | result | laps | best lap s | flights | hardest landing m/s | off track s |", "|---|---|---|---|---|---|---|---|---|"]
        for r in sorted(tt, key=lambda r: (r["car"], r["track"], r["driver"])):
            lines.append(f"| {r['car']} | {r['track']} | {r['driver']} | {r['status']} | {r['laps']} | {fmt(r.get('best_lap'))} | {r.get('flights', '-')} | {fmt(r.get('max_impact'))} | {fmt(r.get('off_time'), 1)} |")
        lines.append("")
    stx = [r for r in res if r["scenario"] == "time_trial" and r.get("stress") != "nominal"]
    if stx:
        lines += ["## Stress conditions, 2 laps alone: runs finished without a crash", ""]
        drivers = sorted({r["driver"] for r in stx})
        cars = sorted({r["car"] for r in stx})
        lines += ["| condition | " + " | ".join(f"{c} {d}" for c in cars for d in drivers) + " |", "|---|" + "---|" * (len(cars) * len(drivers))]
        for s in STRESSES:
            if s == "nominal":
                continue
            row = []
            for c in cars:
                for d in drivers:
                    rr = [r for r in stx if r["stress"] == s and r["car"] == c and r["driver"] == d]
                    row.append(f"{sum(r['finished'] for r in rr)}/{len(rr)}")
            lines.append(f"| {s} | " + " | ".join(row) + " |")
        row = []
        for c in cars:
            for d in drivers:
                rr = [r for r in stx if r["car"] == c and r["driver"] == d]
                row.append(f"**{sum(r['finished'] for r in rr)}/{len(rr)}**")
        lines += ["| total | " + " | ".join(row) + " |", ""]
        fails = [r for r in stx if not r["finished"]]
        if fails:
            lines += ["Failures:", ""] + [f"- {r['car']} {r['driver']} {r['track']} {r['stress']} seed {r['seed']}: {r['status']} after {r.get('progress', 0):.2f} laps" for r in fails] + [""]
    rc = [r for r in res if r["scenario"] == "race4"]
    if rc:
        lines += ["## 4-car race: start last behind cars at 85 / 75 / 65 % pace, 5 laps", "",
                  "| car | driver | conditions | races | finished | no contact | cars passed (of 3 per race) | closest approach m |", "|---|---|---|---|---|---|---|---|"]
        for c in sorted({r["car"] for r in rc}):
            for d in sorted({r["driver"] for r in rc}):
                for s in ("nominal", "everything"):
                    rr = [r for r in rc if r["car"] == c and r["driver"] == d and r["stress"] == s]
                    if rr:
                        lines.append(f"| {c} | {d} | {s} | {len(rr)} | {sum(r['finished'] for r in rr)} | {sum(not r.get('contact') and r['status'] != 'hit car' for r in rr)} | "
                                     f"{sum(r.get('passed', 0) for r in rr)}/{3 * len(rr)} | {min(r.get('min_gap', 9) for r in rr):.2f} |")
        lines.append("")
        lines += ["Per race:", ""] + [f"- {r['car']} {r['driver']} {r['track']} {r['stress']} seed {r['seed']}: {r['status']}, {r['laps']} laps, passed {r.get('passed', 0)}/3, opponents out {r.get('opp_dnf', 0)}" for r in rc] + [""]
    with open(path, "w") as f:
        f.write("\n".join(lines))
    return "\n".join(lines)


def gates(res):
    ok = True
    for d in sorted({r["driver"] for r in res if r["driver"] != "flat"}):
        stx = [r for r in res if r["scenario"] == "time_trial" and r["driver"] == d]
        if stx:
            frac = sum(r["finished"] for r in stx) / len(stx)
            print(f"gate [{d}] runs finished clean: {frac:.1%} (need >= 95 %)")
            ok &= frac >= 0.95
        rc = [r for r in res if r["scenario"] == "race4" and r["driver"] == d]
        if rc:
            nc = sum(r["status"] == "hit car" for r in rc)
            print(f"gate [{d}] races with car contact: {nc} (need 0)")
            ok &= nc == 0
    return ok


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--track", default="rr3d_hall")
    ap.add_argument("--car", default="offroad10", choices=list(CARS))
    ap.add_argument("--driver", default="stack3d", choices=["stack3d", "flat", "ml"])
    ap.add_argument("--scenario", default="time_trial", choices=["time_trial", "race4"])
    ap.add_argument("--stress", default="nominal", choices=list(STRESSES))
    ap.add_argument("--seed", type=int, default=0)
    ap.add_argument("--laps", type=int, default=3)
    ap.add_argument("--suite", choices=["all", "time_trial", "stress", "race"])
    ap.add_argument("--cars", default="offroad10,max5")
    ap.add_argument("--drivers", default="stack3d")
    ap.add_argument("--seeds", type=int, default=3)
    ap.add_argument("--procs", type=int, default=os.cpu_count() or 2)
    ap.add_argument("--gate", action="store_true")
    ap.add_argument("--out", default=os.path.join(ROOT, "results", "summary3d"))
    a = ap.parse_args()
    if a.suite:
        t0 = time.time()
        res = suite(a.suite, a.cars.split(","), a.drivers.split(","), a.seeds, a.procs)
        os.makedirs(os.path.dirname(a.out), exist_ok=True)
        with open(a.out + ".json", "w") as f:
            json.dump(res, f, indent=1)
        print(table(res, a.out + ".md"))
        print(f"{len(res)} runs in {time.time() - t0:.0f} s")
        if a.gate and not gates(res):
            sys.exit(1)
    else:
        r = run(a.track, a.car, a.driver, a.scenario, a.stress, a.seed, a.laps)
        print(json.dumps(r, indent=1))
