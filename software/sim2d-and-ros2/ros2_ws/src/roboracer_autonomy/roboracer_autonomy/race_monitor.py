"""Lap timer + precision monitor for Gazebo (or f1tenth_gym_ros / the real car with a localiser).

Subscribes to every car's odom, prints and publishes lap times, and on shutdown writes a CSV
report (one row per lap: time, cross-track error RMS/max vs raceline, min wall clearance,
mean/max speed) to ~/roboracer_results/<track>_<date>.csv. Also detects collisions as
"stopped near a wall / another car".

    pub /race/lap_times  std_msgs/String (JSON per completed lap)
"""
import csv
import json
import math
import os
import time

import numpy as np
import rclpy
from rclpy.node import Node
from nav_msgs.msg import Odometry
from std_msgs.msg import String
from visualization_msgs.msg import Marker, MarkerArray
from geometry_msgs.msg import Point
from rclpy.qos import QoSProfile, DurabilityPolicy

from roboracer_autonomy.core.track import Track
from roboracer_autonomy.core.raceline import load_raceline_csv
from roboracer_autonomy.core.metrics import LapTimer, summarize


class RaceMonitor(Node):
    def __init__(self):
        super().__init__("race_monitor")
        self.declare_parameter("track_dir", "")
        self.declare_parameter("track", "rr_hall_a")
        self.declare_parameter("cars", ["ego"])
        self.declare_parameter("out_dir", os.path.expanduser("~/roboracer_results"))
        tdir = self.get_parameter("track_dir").value
        name = self.get_parameter("track").value
        self.name = name
        self.track = Track.from_csv(os.path.join(tdir, name, f"{name}_centerline.csv"), name=name)
        rl, _ = load_raceline_csv(os.path.join(tdir, name, f"{name}_raceline.csv"))
        self.out_dir = self.get_parameter("out_dir").value
        self.timers = {}
        self.pub = self.create_publisher(String, "/race/lap_times", 10)
        for car in self.get_parameter("cars").value:
            self.timers[car] = LapTimer(self.track, rl)
            self.create_subscription(Odometry, f"/{car}/odom", lambda m, c=car: self.cb(c, m), 20)
        # track walls + raceline as RViz markers (latched)
        qos = QoSProfile(depth=1, durability=DurabilityPolicy.TRANSIENT_LOCAL)
        self.mk_pub = self.create_publisher(MarkerArray, "/race/track", qos)
        arr = MarkerArray()
        for k, (pts, rgb) in enumerate(((self.track.left, (0.2, 0.4, 1.0)), (self.track.right, (0.2, 0.4, 1.0)),
                                        (rl, (1.0, 0.3, 0.1)))):
            mk = Marker()
            mk.header.frame_id = "map"
            mk.ns, mk.id, mk.type, mk.action = "track", k, Marker.LINE_STRIP, Marker.ADD
            mk.scale.x = 0.05 if k < 2 else 0.03
            mk.color.r, mk.color.g, mk.color.b, mk.color.a = (*rgb, 1.0)
            mk.pose.orientation.w = 1.0
            for x, y in np.vstack([pts, pts[:1]]):
                mk.points.append(Point(x=float(x), y=float(y), z=0.0))
            arr.markers.append(mk)
        self.mk_pub.publish(arr)
        self.get_logger().info(f"race monitor on {name} ({self.track.length:.1f} m), cars={list(self.timers)}")

    def cb(self, car, m: Odometry):
        t = m.header.stamp.sec + m.header.stamp.nanosec * 1e-9
        v = math.hypot(m.twist.twist.linear.x, m.twist.twist.linear.y)
        lap = self.timers[car].update(t, m.pose.pose.position.x, m.pose.pose.position.y, v)
        if lap:
            lap["car"] = car
            msg = String()
            msg.data = json.dumps(lap)
            self.pub.publish(msg)
            self.get_logger().info(
                f"[{car}] lap {lap['lap']}: {lap['time']:.3f} s | CTE rms {lap['cte_rms']*100:.1f} cm "
                f"max {lap['cte_max']*100:.1f} cm | min wall {lap['min_wall_clearance']*100:.0f} cm | "
                f"v mean {lap['v_mean']:.2f} max {lap['v_max']:.2f} m/s")

    def write_report(self):
        os.makedirs(self.out_dir, exist_ok=True)
        path = os.path.join(self.out_dir, f"{self.name}_{time.strftime('%Y%m%d_%H%M%S')}.csv")
        with open(path, "w", newline="") as f:
            w = None
            for car, tm in self.timers.items():
                for lap in tm.laps:
                    row = {"car": car, **{k: v for k, v in lap.items() if k != "car"}}
                    if w is None:
                        w = csv.DictWriter(f, fieldnames=list(row))
                        w.writeheader()
                    w.writerow(row)
        for car, tm in self.timers.items():
            self.get_logger().info(f"[{car}] summary: {json.dumps(summarize(tm.laps))}")
        self.get_logger().info(f"report written to {path}")


def main():
    rclpy.init()
    n = RaceMonitor()
    try:
        rclpy.spin(n)
    except KeyboardInterrupt:
        pass
    n.write_report()
    rclpy.try_shutdown()


if __name__ == "__main__":
    main()
