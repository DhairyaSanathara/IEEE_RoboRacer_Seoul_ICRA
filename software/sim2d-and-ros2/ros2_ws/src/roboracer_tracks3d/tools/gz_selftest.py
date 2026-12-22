"""Drive the RoboRacer GP world in Gazebo WITHOUT ROS (gz-transport Python bindings only).

Start a world first (headless is fine), e.g.
    GZ_SIM_RESOURCE_PATH=<pkg>/models gz sim -s -r <pkg>/worlds/rr3d_gp_physics.sdf
then
    python3 tools/gz_selftest.py --sim3d <repo>/software/sim3d --laps 3 --cars ego:1.0
For the 4-car race world (rr3d_gp_race4_physics.sdf):
    python3 tools/gz_selftest.py --sim3d <repo>/software/sim3d --laps 3 --cars ego:1.0,opp1:0.85,opp2:0.75,opp3:0.65

Each car runs its own copy of the 3D race stack (rivals do not overtake). Prints lap / sector /
speed-trap events from the gate timer and a JSON summary (laps, closest approach between cars,
final order). This is how the world was checked in the cloud; on the laptop use the ROS 2 launch file.
"""
import argparse
import json
import math
import os
import sys
import threading
import time

sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))
from roboracer_tracks3d.stack3d_adapter import Stack3DAdapter, quat_to_rpy   # noqa: E402
from roboracer_tracks3d.gates import load_gates, GateTimer                   # noqa: E402

from gz.transport13 import Node              # noqa: E402
from gz.msgs10.odometry_pb2 import Odometry  # noqa: E402
from gz.msgs10.twist_pb2 import Twist        # noqa: E402

ap = argparse.ArgumentParser()
ap.add_argument("--pkg", default=os.path.join(os.path.dirname(__file__), ".."))
ap.add_argument("--sim3d", default="")
ap.add_argument("--cars", default="ego:1.0", help="name:pace,... (first = ego, may overtake)")
ap.add_argument("--laps", type=int, default=3)
ap.add_argument("--timeout", type=float, default=240.0, help="sim seconds")
ap.add_argument("--log", default="")
a = ap.parse_args()

cars = [(c.split(":")[0], float(c.split(":")[1]) if ":" in c else 1.0) for c in a.cars.split(",")]
gates = load_gates(os.path.join(a.pkg, "tracks", "rr3d_gp", "rr3d_gp_gates.yaml"))
drv = {n: Stack3DAdapter("rr3d_gp", a.sim3d, pace=p, overtake=(k == 0)) for k, (n, p) in enumerate(cars)}
timer = {n: GateTimer(gates) for n, _ in cars}
ter = drv[cars[0][0]].ter
L = ter.track.length
node = Node()
pub = {n: node.advertise(f"/{n}/cmd_vel", Twist) for n, _ in cars}
lock = threading.Lock()
latest = {}
for n, _ in cars:
    node.subscribe(Odometry, f"/{n}/odom", lambda m, n=n: latest.__setitem__(n, m))

state, last_t, t_start = {}, None, None
progress = {n: None for n, _ in cars}
min_gap, events, trace = 9.9, [], []
min_edge = {n: 9.0 for n, _ in cars}
wall = time.time()
done = False
while not done:
    time.sleep(0.004)
    if any(n not in latest for n, _ in cars):
        if time.time() - wall > 30:
            sys.exit("no odometry: is gz sim running with the right world loaded?")
        continue
    o0 = latest[cars[0][0]]
    t = o0.header.stamp.sec + o0.header.stamp.nsec * 1e-9
    if last_t is not None and t - last_t < 0.019:             # 50 Hz control
        continue
    last_t = t
    t_start = t if t_start is None else t_start
    for n, _ in cars:
        o = latest[n]
        p, q = o.pose.position, o.pose.orientation
        roll, pitch, yaw = quat_to_rpy(q.x, q.y, q.z, q.w)
        state[n] = (p.x, p.y, p.z, yaw, pitch, roll, o.twist.linear.x, o.twist.linear.y, o.twist.angular.z)
    for n, _ in cars:
        x, y, z, yaw, pitch, roll, vx, vy, wz = state[n]
        others = [(s[0], s[1], s[3], s[6]) for m, s in state.items() if m != n]
        steer, speed = drv[n].step(t, x, y, z, yaw, pitch, roll, vx, vy, wz, others)
        lin, ang = drv[n].to_twist(steer, speed)
        tw = Twist()
        tw.linear.x, tw.angular.z = lin, ang
        pub[n].publish(tw)
        sd = ter.track.project([x, y])[0]
        if progress[n] is None:
            progress[n] = [sd, 0.0]
        dsd = (sd - progress[n][0] + L / 2) % L - L / 2
        progress[n] = [sd, progress[n][1] + dsd]
        min_edge[n] = min(min_edge[n], float(ter.sample([x], [y])[7][0]))
        for ev in timer[n].update(t, x, y, math.hypot(vx, vy)):
            ev["car"] = n
            events.append(ev)
            if ev["event"] == "lap":
                print(json.dumps(ev), flush=True)
    names = [n for n, _ in cars]
    for i in range(len(names)):
        for j in range(i + 1, len(names)):
            a_, b_ = state[names[i]], state[names[j]]
            min_gap = min(min_gap, math.hypot(a_[0] - b_[0], a_[1] - b_[1]))
    trace.append([round(t, 3)] + [round(v, 3) for n, _ in cars for v in state[n][:3] + state[n][6:7]])
    if len(timer[cars[0][0]].laps) >= a.laps or t - t_start > a.timeout:
        done = True
for n, _ in cars:
    pub[n].publish(Twist())
order = sorted(progress, key=lambda n: -progress[n][1])
res = dict(cars={n: dict(pace=p, **timer[n].summary(), min_edge_clearance_m=round(min_edge[n], 3),
                         progress_m=round(progress[n][1], 1)) for n, p in cars},
           closest_centre_distance_m=round(min_gap, 3), final_order=order,
           ego_start_position=len(cars), ego_final_position=order.index(cars[0][0]) + 1,
           plan_lap=round(float(drv[cars[0][0]].plan.lap_time), 2), sim_time=round(last_t - t_start, 2))
print(json.dumps(res, indent=1))
if a.log:
    with open(a.log, "w") as f:
        json.dump(dict(result=res, events=events, trace=trace), f)
