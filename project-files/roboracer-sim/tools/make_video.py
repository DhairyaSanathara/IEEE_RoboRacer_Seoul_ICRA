#!/usr/bin/env python3
"""Record test videos (MP4) of the car driving in the 2D simulator, with what it is thinking.

Each frame shows:
  * chase view: track walls, planned raceline, our car (red) and other cars (blue), LiDAR hits
    (green), obstacles it detected (orange), the path it plans to drive (magenta), its trail
  * minimap of the whole track
  * what the neural network sees (its 108 LiDAR sectors) and what it predicts
    (steering + speed), next to what the classic RaceStack driver would do in the same moment
  * speed, lap times, driving mode (RACE / OVERTAKE / FOLLOW), crashes

  python3 tools/make_video.py --list
  python3 tools/make_video.py --scenario ml_time_trial
  python3 tools/make_video.py --all --out videos/
Needs ffmpeg on the PATH.
"""
from __future__ import annotations

import argparse
import os
import subprocess
import sys

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
sys.path.insert(0, os.path.join(ROOT, "ros2_ws", "src", "roboracer_autonomy"))
sys.path.insert(0, HERE)

import matplotlib  # noqa: E402
matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402
from matplotlib.patches import Polygon, Wedge  # noqa: E402
from matplotlib.collections import LineCollection  # noqa: E402

from evaluate import load_track, STRESSES  # noqa: E402
from roboracer_autonomy.core.sim2d import Sim2D, SimParams, EgoIO  # noqa: E402
from roboracer_autonomy.core.controllers import (RaceStack, RaceStackConfig, PurePursuit,  # noqa: E402
                                                 GapFollower, aeb_speed, scan_points, AEB)
from roboracer_autonomy.core.ml import MLDriver, featurize, N_SECTORS  # noqa: E402
from roboracer_autonomy.core.metrics import LapTimer  # noqa: E402

MODEL = os.path.join(ROOT, "models", "bc_policy.npz")

SCENARIOS = {
    "ml_time_trial": dict(
        title="1. Neural-network driver: time trial", track="rr_hall_a", driver="ml", seconds=27,
        note="The neural net steers and sets speed from LiDAR only. Grey needle = what the classic driver would do."),
    "ml_obstacles": dict(
        title="2. Neural-network driver: boxes on the racing line", track="rr_oval", driver="ml", seconds=22,
        obstacles=True, note="Four boxes on the racing line. The net learned to dodge them by copying the classic driver."),
    "ml_new_track": dict(
        title="3. Neural-network driver on a track it never saw", track="rr_technical", driver="ml", seconds=44,
        note="rr_technical was held out of training (v1 of the net crashed here). v2 trained on 42 other tracks."),
    "ml_random_track_stress": dict(
        title="4. Neural-network driver: unseen random track, everything wrong at once", track="gen_903", driver="ml",
        seconds=36, stress="combined",
        note="Noisy LiDAR with dropouts, lost scans, 40 ms delay, -11 % grip, servo offset, crooked start."),
    "stack_obstacles": dict(
        title="5. Classic RaceStack driver: obstacle avoidance", track="rr_technical", driver="race_stack",
        seconds=30, obstacles=True,
        note="Orange = obstacles found in the LiDAR (not on the map). Magenta = the passing lane it plans."),
    "stack_race": dict(
        title="6. RaceStack: 1 v 1 overtake (predictive planner)", track="rr_hall_a", driver="race_stack", seconds=24,
        opponents=1, note="Green = candidate paths that are clear in space AND time, red = would hit the other car. "
                          "Magenta = the fastest clear one."),
    "stack_race2": dict(
        title="7. RaceStack: passing two cars on the technical track", track="rr_technical", driver="race_stack",
        seconds=44, opponents=2,
        note="It predicts where each car will be and never starts a pass it cannot finish between the two."),
    "stack_low_grip": dict(
        title="8. RaceStack on a floor with 33 % less grip than planned", track="rr_hall_a", driver="race_stack",
        seconds=32, stress="very_low_grip",
        note="First fast corner: the car understeers, the grip estimate drops, every speed is scaled down. No crash."),
    "stack_combined": dict(
        title="9. RaceStack: boxes + everything wrong at once", track="rr_technical", driver="race_stack",
        seconds=36, obstacles=True, stress="combined",
        note="Noisy LiDAR with dropouts, lost scans, 40 ms delay, -11 % grip, localisation drift, servo offset."),
    "stack_race_stress": dict(
        title="10. RaceStack: 1 v 1 overtake under combined stress", track="rr_oval", driver="race_stack",
        seconds=30, opponents=1, stress="combined",
        note="Same overtake as in a clean sim, with degraded sensors, delay, low grip and localisation drift."),
}


def car_poly(x, y, yaw, length=0.54, width=0.30, rear=0.10):
    pts = np.array([[-rear, -width / 2], [length - rear, -width / 2], [length - rear + 0.05, 0],
                    [length - rear, width / 2], [-rear, width / 2]])
    c, s = np.cos(yaw), np.sin(yaw)
    return pts @ np.array([[c, s], [-s, c]]) + [x, y]


def run(name, out_dir, fps=25, view=7.0):
    cfg = SCENARIOS[name]
    tr, rl, v = load_track(cfg["track"])
    stress = STRESSES[cfg.get("stress", "nominal")]
    sim = Sim2D(tr, SimParams(mu=stress.mu if stress.mu is not None else SimParams.mu), seed=3)
    ego = sim.add_car(0.0, stress.start_d, dyaw=-stress.start_yaw)
    io = EgoIO(sim, ego, stress, seed=3)
    expert = RaceStack(tr, rl, v)
    if cfg["driver"] == "ml":
        drv = MLDriver(MODEL)
        teacher = RaceStack(tr, rl, v)          # runs in parallel, only for comparison
    else:
        drv, teacher = expert, None
    opps = []
    for k in range(cfg.get("opponents", 0)):
        opps.append((sim.add_car(3.0 + 3 * k, 0.4 if k % 2 == 0 else -0.4), PurePursuit(rl, v, speed_scale=0.65 - 0.05 * k)))
    if cfg.get("obstacles"):
        L = tr.length
        for s, d in [(L * 0.18, 0.35), (L * 0.42, -0.4), (L * 0.65, 0.3), (L * 0.85, -0.3)]:
            sim.add_obstacle(s, d, 0.17)
    timer = LapTimer(tr, rl)

    # ------------------------------------------------------------------ figure
    W, H = 1280, 720
    fig = plt.figure(figsize=(W / 100, H / 100), dpi=100, facecolor="#101418")
    txt = dict(color="#e8eef4")
    ax = fig.add_axes([0.01, 0.04, 0.56, 0.84], facecolor="#2a2f36")
    yr = (0.84 * H) / (0.56 * W)                 # keep metres square in the chase view
    axm = fig.add_axes([0.59, 0.56, 0.20, 0.32], facecolor="#2a2f36")
    axp = fig.add_axes([0.815, 0.56, 0.16, 0.30], projection="polar", facecolor="#1a1f25")
    axs = fig.add_axes([0.62, 0.20, 0.36, 0.25], facecolor="#1a1f25")
    for a in (ax, axm):
        a.set_aspect("equal")
        a.set_xticks([])
        a.set_yticks([])
        for sp in a.spines.values():
            sp.set_color("#555")
    fig.text(0.01, 0.955, cfg["title"], fontsize=17, weight="bold", **txt)
    fig.text(0.01, 0.915, cfg["note"], fontsize=10.5, color="#aab4be")
    fig.text(0.99, 0.955, "2D simulator  |  not Gazebo" + (f"  |  stress: {stress.name}" if stress.name != "nominal" else ""),
             fontsize=9, color="#7f8a96", ha="right")

    # static track
    for a, lw in ((ax, 2.5), (axm, 1.2)):
        drive = np.vstack([tr.left, tr.right[::-1]])
        a.fill(*np.vstack([tr.left, tr.left[:1]]).T, color="#4a515a", zorder=0)
        a.fill(*np.vstack([tr.right, tr.right[:1]]).T, color="#2a2f36", zorder=0)
        a.plot(*np.vstack([tr.left, tr.left[:1]]).T, color="#5aa0ff", lw=lw, zorder=1)
        a.plot(*np.vstack([tr.right, tr.right[:1]]).T, color="#5aa0ff", lw=lw, zorder=1)
        a.plot(*np.vstack([rl, rl[:1]]).T, "--", color="#c8c8c8", lw=0.8, alpha=0.6, zorder=1)
    # the polygon fill trick above assumes left is the outer boundary; if not, swap
    from matplotlib.path import Path as MPath
    if not MPath(tr.left).contains_point(tr.right[0]):
        for a in (ax, axm):
            for p in list(a.patches):
                p.remove()
            a.fill(*np.vstack([tr.right, tr.right[:1]]).T, color="#4a515a", zorder=0)
            a.fill(*np.vstack([tr.left, tr.left[:1]]).T, color="#2a2f36", zorder=0)
    x0, y0, yaw0 = tr.pose_at(0)
    w = sum(tr.width_at(0))
    nx, ny = -np.sin(yaw0), np.cos(yaw0)
    ax.plot([x0 - nx * tr.w_right[0], x0 + nx * tr.w_left[0]], [y0 - ny * tr.w_right[0], y0 + ny * tr.w_left[0]],
            color="white", lw=3, zorder=1)
    for o in sim.static_obstacles:
        for a in (ax, axm):
            a.add_patch(Polygon(car_poly(o[0] - 0.15, o[1], 0, 0.3, 0.3, 0.0), color="#ff9f1c", zorder=3))

    trail, = ax.plot([], [], color="#ff5a5a", lw=1.2, alpha=0.7, zorder=2)
    lidar = ax.scatter([], [], s=3, c="#3dff8f", zorder=4, linewidths=0)
    det = ax.scatter([], [], s=28, c="#ffb703", marker="x", zorder=6, linewidths=1.5)
    plan, = ax.plot([], [], color="#ff4fd8", lw=2.5, zorder=5)
    fan = LineCollection([], linewidths=0.8, zorder=4)
    ax.add_collection(fan)
    tgt, = ax.plot([], [], "o", color="#ff4fd8", ms=7, zorder=6)
    ego_p = Polygon(car_poly(ego.x, ego.y, ego.yaw), fc="#e63946", ec="white", lw=1.2, zorder=7)
    ax.add_patch(ego_p)
    opp_p = []
    for car, _ in opps:
        p = Polygon(car_poly(car.x, car.y, car.yaw), fc="#4895ef", ec="white", lw=1.2, zorder=7)
        ax.add_patch(p)
        opp_p.append(p)
    m_ego, = axm.plot([], [], "o", color="#e63946", ms=6, zorder=5)
    m_opp, = axm.plot([], [], "o", color="#4895ef", ms=5, zorder=5)
    pad = 1.0
    allp = np.vstack([tr.left, tr.right])
    axm.set_xlim(allp[:, 0].min() - pad, allp[:, 0].max() + pad)
    axm.set_ylim(allp[:, 1].min() - pad, allp[:, 1].max() + pad)
    axm.set_title("whole track", fontsize=9, **txt)

    # polar: what the network sees
    ang = np.linspace(-np.radians(135), np.radians(135), N_SECTORS)
    axp.set_theta_zero_location("N")
    axp.set_thetamin(-135)
    axp.set_thetamax(135)
    axp.set_ylim(0, 1)
    axp.set_yticks([0.25, 0.5, 1.0])
    axp.set_yticklabels(["2.5m", "5m", "10m"], fontsize=6, color="#7f8a96")
    axp.set_xticks(np.radians([-90, 0, 90]))
    axp.set_xticklabels(["right", "ahead", "left"], fontsize=7, color="#aab4be")
    axp.tick_params(colors="#7f8a96")
    bars = axp.bar(ang, np.zeros(N_SECTORS), width=np.radians(2.5), color="#3dff8f", alpha=0.8)
    axp.set_title("neural-net input: 108 LiDAR sectors" if cfg["driver"] == "ml" else "LiDAR (108 sectors)",
                  fontsize=9, **txt, pad=12)
    steer_ml, = axp.plot([], [], color="#e63946", lw=3)
    steer_ex, = axp.plot([], [], color="#b0b0b0", lw=2, ls="--")

    # time series of the decision
    hist_n = 5 * fps
    axs.set_xlim(-5, 0)
    axs.set_ylim(-26, 26)
    axs.set_ylabel("steering (deg)", fontsize=9, **txt)
    axs.set_xlabel("seconds ago", fontsize=8, color="#aab4be")
    axs.tick_params(colors="#aab4be", labelsize=8)
    axs.axhline(0, color="#555", lw=0.8)
    for sp in axs.spines.values():
        sp.set_color("#555")
    lbl = "neural-net prediction" if cfg["driver"] == "ml" else "RaceStack command"
    ts_ml, = axs.plot([], [], color="#e63946", lw=2, label=lbl)
    ts_ex, = axs.plot([], [], color="#b0b0b0", lw=1.5, ls="--", label="classic driver (teacher)")
    axs2 = axs.twinx()
    axs2.set_ylim(0, 9)
    axs2.set_ylabel("speed (m/s)", fontsize=9, color="#ffd166")
    axs2.tick_params(colors="#ffd166", labelsize=8)
    ts_v, = axs2.plot([], [], color="#ffd166", lw=1.5, label="speed")
    ts_vc, = axs2.plot([], [], color="#ffd166", lw=1, ls=":", label="commanded speed")
    hs = [ts_ml] + ([ts_ex] if teacher else []) + [ts_v]
    axs.legend(handles=hs, loc="upper left", fontsize=7.5, facecolor="#1a1f25", edgecolor="#555", labelcolor="#e8eef4", ncol=3)

    status = fig.text(0.62, 0.136, "", fontsize=11, family="monospace", **txt, va="top")
    laps_t = fig.text(0.885, 0.136, "", fontsize=10, family="monospace", color="#aab4be", va="top")
    mode_t = fig.text(0.62, 0.515, "", fontsize=15, weight="bold", va="center")
    banner = fig.text(0.29, 0.5, "", fontsize=40, weight="bold", color="#ff3b3b", ha="center")
    rob_t = fig.text(0.62, 0.058, "", fontsize=9.5, family="monospace", color="#8fd3ff", va="top")

    # ------------------------------------------------------------------ run + encode
    os.makedirs(out_dir, exist_ok=True)
    out = os.path.join(out_dir, f"{name}.mp4")
    ff = subprocess.Popen(["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "rgba",
                           "-s", f"{W}x{H}", "-r", str(fps), "-i", "-", "-c:v", "libx264", "-preset", "medium",
                           "-crf", "23", "-pix_fmt", "yuv420p", "-movflags", "+faststart", out], stdin=subprocess.PIPE)
    ctrl_dt = 0.02
    per_frame = int(round(1.0 / fps / ctrl_dt))
    H_ml, H_ex, H_v, H_vc, TR = [], [], [], [], []
    hold = 0
    step = 0
    aebs = [AEB() for _ in range(1 + len(opps))]
    crashed_at = None
    while sim.t < cfg["seconds"]:
        o = sim.obs(ego)                         # the true state: for drawing and for the teacher needle
        st, sp = io.control(lambda ob: (lambda c: (c[0], aebs[0](ob, c[1])))(drv.step(ob)))
        if teacher is not None:
            es, ev = teacher.step(o)
        else:
            es, ev = st, sp
        cmds = [(st, sp)]
        for k, (car, c) in enumerate(opps):
            oo = sim.obs(car)
            a, b = c.step(oo)
            cmds.append((a, aeb_speed(oo, b)))
        if not ego.crashed:
            sim.step(cmds)
            timer.update(sim.t, ego.x, ego.y, ego.v, ego.crashed)
        else:
            sim.t += ctrl_dt
        H_ml.append(np.degrees(st))
        H_ex.append(np.degrees(es))
        H_v.append(ego.v)
        H_vc.append(sp)
        TR.append((ego.x, ego.y))
        step += 1
        if ego.crashed and crashed_at is None:
            crashed_at = sim.t
        if crashed_at is not None and sim.t - crashed_at > 2.0:
            break
        if step % per_frame:
            continue
        # ---- update artists
        ego_p.set_xy(car_poly(ego.x, ego.y, ego.yaw))
        for p, (car, _) in zip(opp_p, opps):
            p.set_xy(car_poly(car.x, car.y, car.yaw))
        T = np.array(TR[-400:])
        trail.set_data(T[:, 0], T[:, 1])
        _, pw = scan_points(o, ego.p)
        lidar.set_offsets(pw[::3] if len(pw) else np.zeros((0, 2)))
        # what the classic stack considers an obstacle (for ML runs: the teacher's view)
        rs = teacher if teacher is not None else drv
        objs = [(t["s"], t["d"]) for t in rs.tracker.tracks]
        det.set_offsets(np.array([rs.track.pose_at(s, d)[:2] for s, d in objs]) if objs else np.zeros((0, 2)))
        if cfg["driver"] == "ml":
            plan.set_data([], [])
            # ML has no explicit path: show where its steering would take it in 1.2 s (bicycle model)
            xs, ys, yy = [ego.x], [ego.y], ego.yaw
            vv = max(ego.v, 1.0)
            for _ in range(24):
                yy += vv * np.tan(st) / ego.p.wheelbase * 0.05
                xs.append(xs[-1] + vv * np.cos(yy) * 0.05)
                ys.append(ys[-1] + vv * np.sin(yy) * 0.05)
            plan.set_data(xs, ys)
            tgt.set_data([xs[-1]], [ys[-1]])
        else:
            lp = getattr(drv, "last_path", None)
            if lp is not None:
                plan.set_data(lp[:, 0], lp[:, 1])
            cand = getattr(drv, "candidates", None)
            if cand is not None:
                Xc, bad = cand
                fan.set_segments(list(Xc))
                fan.set_color(["#ff5a5a55" if b else "#3dff8f66" for b in bad])
            else:
                fan.set_segments([])
            t_ = drv.pp.last_target
            if t_ is not None:
                tgt.set_data([t_[0]], [t_[1]])
        ax.set_xlim(ego.x - view, ego.x + view)
        ax.set_ylim(ego.y - view * yr, ego.y + view * yr)
        m_ego.set_data([ego.x], [ego.y])
        if opps:
            m_opp.set_data([c.x for c, _ in opps], [c.y for c, _ in opps])
        f = featurize(o["ranges"], o["v"])
        for b, h in zip(bars, f[:N_SECTORS]):
            b.set_height(h)
        steer_ml.set_data([st, st], [0, 0.9])
        if teacher is not None:
            steer_ex.set_data([es, es], [0, 0.9])
        n = min(len(H_ml), hist_n * per_frame)
        tt = -np.arange(n)[::-1] * ctrl_dt
        ts_ml.set_data(tt, H_ml[-n:])
        if teacher is not None:
            ts_ex.set_data(tt, H_ex[-n:])
        ts_v.set_data(tt, H_v[-n:])
        ts_vc.set_data(tt, H_vc[-n:])
        lap_now = sim.t - timer.lap_start_t if timer.lap_start_t is not None else 0.0
        side = "left" if st > 0.02 else "right" if st < -0.02 else "straight"
        status.set_text(f"time   {sim.t:5.1f} s     speed {ego.v:4.1f} m/s\n"
                        f"steer  {np.degrees(st):+5.1f} deg ({side})\n"
                        f"lap {len(timer.laps) + 1}  {lap_now:5.2f} s")
        laps_t.set_text("finished laps\n" + "\n".join(f"  lap {l['lap']}: {l['time']:.2f} s" for l in timer.laps[-3:])
                        if timer.laps else "finished laps\n  -")
        g = getattr(drv, "grip", None)
        if g is not None:
            extra = f"   map fit {drv.refiner.health * 100:3.0f} %" if hasattr(drv, "refiner") else ""
            rob_t.set_text(f"grip est {g.mu_est:4.2f} -> speeds x{g.scale:4.2f}   delay est {drv.lat.latency * 1000:3.0f} ms\n"
                           f"servo trim {np.degrees(drv.trim.bias):+4.1f} deg" + extra
                           + ("   WALL GUARD" if drv.guard.active else ""))
        if cfg["driver"] == "ml":
            agree = abs(np.degrees(st - es))
            mode_t.set_text(f"net vs teacher: steering differs by {agree:4.1f} deg" if drv.mode == "ml" else
                            "fallback: backing up" if drv.mode == "recover" else "fallback: follow the gap")
            mode_t.set_color(("#3dff8f" if agree < 4 else "#ffd166" if agree < 10 else "#ff5a5a") if drv.mode == "ml" else "#ffd166")
            mode_t.set_fontsize(13)
        else:
            m = drv.mode.upper()
            mode_t.set_text(f"decision: {m}")
            mode_t.set_color({"RACE": "#3dff8f", "OVERTAKE": "#ff4fd8", "FOLLOW": "#ffd166", "RECOVER": "#ff5a5a"}.get(m, "#e8eef4"))
        if ego.crashed:
            banner.set_text("CRASH")
        fig.canvas.draw()
        ff.stdin.write(fig.canvas.buffer_rgba().tobytes())
    ff.stdin.close()
    ff.wait()
    plt.close(fig)
    res = dict(video=out, seconds=round(sim.t, 1), laps=[round(l["time"], 2) for l in timer.laps],
               crashed=bool(ego.crashed))
    print(res, flush=True)
    return res


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--scenario", nargs="*", default=[])
    ap.add_argument("--all", action="store_true")
    ap.add_argument("--list", action="store_true")
    ap.add_argument("--out", default=os.path.join(ROOT, "videos"))
    a = ap.parse_args()
    if a.list:
        for k, v in SCENARIOS.items():
            print(f"{k:16s} {v['title']}")
        return
    for name in (list(SCENARIOS) if a.all else a.scenario):
        run(name, a.out)


if __name__ == "__main__":
    main()
