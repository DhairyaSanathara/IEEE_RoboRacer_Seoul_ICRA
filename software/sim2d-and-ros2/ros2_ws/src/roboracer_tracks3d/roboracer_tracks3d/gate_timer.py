"""ROS 2 lap timer for the 3D circuits: start/finish line, sector gates and speed trap from the
track's gates.yaml. Works for any number of cars, in Gazebo or on the real car (with a localiser).

    ros2 run roboracer_tracks3d gate_timer --ros-args -p track_dir:=<share>/tracks -p cars:="['ego']"

Fixes race_monitor's bogus first lap: the clock starts only when a car first crosses the start/finish
line forwards; spawn position, waiting time and reversing over the line do not count.

Publishes /race/lap_times (std_msgs/String, one JSON per lap / sector / speed-trap event) and
/race/track3d (visualization_msgs/MarkerArray, latched: 3D boundaries, racing line, gates) for RViz.
On shutdown writes ~/roboracer_results/<track>_gates_<date>.csv (one row per lap with sector splits).
"""
import csv
import json
import math
import os
import time

import numpy as np
import rclpy
from rclpy.node import Node
from rclpy.qos import QoSProfile, DurabilityPolicy
from nav_msgs.msg import Odometry
from std_msgs.msg import String
from geometry_msgs.msg import Point
from visualization_msgs.msg import Marker, MarkerArray

from roboracer_tracks3d.gates import load_gates, GateTimer


class GateTimerNode(Node):
    def __init__(self):
        super().__init__("gate_timer")
        self.declare_parameter("track_dir", "")
        self.declare_parameter("track", "rr3d_gp")
        self.declare_parameter("cars", ["ego"])
        self.declare_parameter("out_dir", os.path.expanduser("~/roboracer_results"))
        g = lambda n: self.get_parameter(n).value
        self.track, tdir = g("track"), os.path.join(g("track_dir"), g("track"))
        self.gates = load_gates(os.path.join(tdir, f"{self.track}_gates.yaml"))
        self.car_timers = {}
        self.pub = self.create_publisher(String, "/race/lap_times", 20)
        for car in g("cars"):
            self.car_timers[car] = GateTimer(self.gates)
            self.create_subscription(Odometry, f"/{car}/odom", lambda m, c=car: self.cb(c, m), 50)
        qos = QoSProfile(depth=1, durability=DurabilityPolicy.TRANSIENT_LOCAL)
        self.mk = self.create_publisher(MarkerArray, "/race/track3d", qos)
        self.mk.publish(self.markers(tdir))
        self.get_logger().info(f"gate timer on {self.track}: {[x['name'] for x in self.gates]}, cars {list(self.car_timers)}")

    def markers(self, tdir):
        arr = MarkerArray()
        def line(k, pts, rgb, w):
            m = Marker()
            m.header.frame_id = "map"
            m.ns, m.id, m.type, m.action = "track3d", k, Marker.LINE_STRIP, Marker.ADD
            m.scale.x = w
            m.color.r, m.color.g, m.color.b, m.color.a = (*rgb, 1.0)
            m.pose.orientation.w = 1.0
            for x, y, z in np.vstack([pts, pts[:1]]):
                m.points.append(Point(x=float(x), y=float(y), z=float(z)))
            arr.markers.append(m)
        ld = lambda f: np.loadtxt(os.path.join(tdir, f), delimiter=",", comments="#")
        line(0, ld(f"{self.track}_bound_left.csv")[:, :3], (0.95, 0.78, 0.1), 0.05)
        line(1, ld(f"{self.track}_bound_right.csv")[:, :3], (0.95, 0.78, 0.1), 0.05)
        rl = ld(f"{self.track}_raceline_3d.csv")
        line(2, rl[:, 1:4] + [0, 0, 0.02], (1.0, 0.3, 0.1), 0.03)
        for k, gt in enumerate(self.gates):
            z = gt.get("z", 0.0) + 0.05
            line(10 + k, np.array([[*gt["left"], z], [*gt["right"], z]]), (1, 1, 1) if gt["kind"] == "line" else (0.2, 0.5, 1.0), 0.06)
        return arr

    def cb(self, car, m):
        t = m.header.stamp.sec + m.header.stamp.nanosec * 1e-9
        v = math.hypot(m.twist.twist.linear.x, m.twist.twist.linear.y)
        for ev in self.car_timers[car].update(t, m.pose.pose.position.x, m.pose.pose.position.y, v):
            ev["car"] = car
            self.pub.publish(String(data=json.dumps(ev)))
            if ev["event"] == "lap":
                self.get_logger().info(f"[{car}] lap {ev['lap']}: {ev['time']:.3f} s  sectors {ev['sectors']}  "
                                       f"trap {ev['speed_trap']} m/s  vmax {ev['v_max']} m/s")
            elif ev["event"] == "armed":
                self.get_logger().info(f"[{car}] crossed the start/finish line: timing")

    def write_report(self):
        out = self.get_parameter("out_dir").value
        os.makedirs(out, exist_ok=True)
        path = os.path.join(out, f"{self.track}_gates_{time.strftime('%Y%m%d_%H%M%S')}.csv")
        with open(path, "w", newline="") as f:
            w = csv.writer(f)
            w.writerow(["car", "lap", "time_s", "sector1_s", "sector2_s", "sector3_s", "speed_trap_mps", "v_max_mps"])
            for car, tm in self.car_timers.items():
                for l in tm.laps:
                    sec = l["sectors"] or [None, None, None]
                    w.writerow([car, l["lap"], l["time"], *sec, l["speed_trap"], l["v_max"]])
        for car, tm in self.car_timers.items():
            self.get_logger().info(f"[{car}] {json.dumps(tm.summary())}")
        self.get_logger().info(f"report written to {path}")


def main():
    rclpy.init()
    n = GateTimerNode()
    try:
        rclpy.spin(n)
    except KeyboardInterrupt:
        pass
    n.write_report()
    rclpy.try_shutdown()


if __name__ == "__main__":
    main()
