"""ROS 2 driver node: LaserScan + Odometry in, AckermannDriveStamped out.

Same topics as the official f1tenth_gym_ros bridge and the real F1TENTH/RoboRacer stack, so
this node runs unchanged in Gazebo, in f1tenth_gym_ros and on the car:

    sub  <ns>/scan   sensor_msgs/LaserScan
    sub  <ns>/odom   nav_msgs/Odometry      (sim: ground truth; car: particle filter pose)
    pub  <ns>/drive  ackermann_msgs/AckermannDriveStamped
    pub  <ns>/driver_state  std_msgs/String  (race / overtake / follow / gap)
    pub  <ns>/planned_path  nav_msgs/Path    (what it intends to drive, for RViz)

Parameters:
    mode: race_stack | pure_pursuit | gap_follow | ml
    track_dir: folder with <track>_centerline.csv and <track>_raceline.csv
    track: track name, e.g. rr_hall_a
    speed_scale: multiply every planned speed (start at 0.5 on a real car!)
    model_path: .npz for mode=ml
    lidar_x: LiDAR position ahead of the rear axle (m)
"""
import math
import os

import numpy as np
import rclpy
from rclpy.node import Node
from rclpy.qos import qos_profile_sensor_data
from sensor_msgs.msg import LaserScan
from nav_msgs.msg import Odometry, Path
from geometry_msgs.msg import PoseStamped
from std_msgs.msg import String
from ackermann_msgs.msg import AckermannDriveStamped

from roboracer_autonomy.core.track import Track
from roboracer_autonomy.core.raceline import load_raceline_csv
from roboracer_autonomy.core.controllers import (CarParams, PurePursuit, GapFollower, RaceStack,
                                                 RaceStackConfig, AEB)


def yaw_from_quat(q):
    return math.atan2(2 * (q.w * q.z + q.x * q.y), 1 - 2 * (q.y * q.y + q.z * q.z))


class Driver(Node):
    def __init__(self):
        super().__init__("driver")
        p = self.declare_parameter
        p("mode", "race_stack")
        p("track_dir", "")
        p("track", "rr_hall_a")
        p("speed_scale", 1.0)
        p("model_path", "")
        p("lidar_x", 0.302)
        p("wheelbase", 0.324)
        p("max_speed", 8.0)
        p("enable_aeb", True)
        g = lambda n: self.get_parameter(n).value
        self.car = CarParams(wheelbase=g("wheelbase"), lidar_x=g("lidar_x"), max_speed=g("max_speed"))
        mode = g("mode")
        name = g("track")
        tdir = os.path.join(g("track_dir"), name)
        self.ctrl = None
        if mode in ("race_stack", "pure_pursuit"):
            rl, v = load_raceline_csv(os.path.join(tdir, f"{name}_raceline.csv"))
            if mode == "pure_pursuit":
                self.ctrl = PurePursuit(rl, v, self.car, speed_scale=g("speed_scale"))
            else:
                tr = Track.from_csv(os.path.join(tdir, f"{name}_centerline.csv"), name=name)
                self.ctrl = RaceStack(tr, rl, v, self.car, RaceStackConfig(speed_scale=g("speed_scale")))
        elif mode == "gap_follow":
            self.ctrl = GapFollower(self.car)
        elif mode == "ml":
            from roboracer_autonomy.core.ml import MLDriver
            self.ctrl = MLDriver(g("model_path"), g("speed_scale"))
        else:
            raise ValueError(f"unknown mode {mode}")
        self.mode = mode
        self.aeb = g("enable_aeb")
        self.aeb_filter = AEB(car=self.car)
        self.pose = None
        self.v = 0.0
        self.yaw_rate = 0.0
        self.steer = 0.0
        self.create_subscription(Odometry, "odom", self.on_odom, 10)
        self.create_subscription(LaserScan, "scan", self.on_scan, qos_profile_sensor_data)
        self.pub = self.create_publisher(AckermannDriveStamped, "drive", 10)
        self.state_pub = self.create_publisher(String, "driver_state", 10)
        self.path_pub = self.create_publisher(Path, "planned_path", 1)
        self.get_logger().info(f"driver mode={mode} track={name} speed_scale={g('speed_scale')}")

    def on_odom(self, m: Odometry):
        q = m.pose.pose.orientation
        self.pose = (m.pose.pose.position.x, m.pose.pose.position.y, yaw_from_quat(q))
        self.v = m.twist.twist.linear.x                # signed: negative while backing out of a dead end
        self.yaw_rate = m.twist.twist.angular.z       # IMU / EKF yaw rate: used for grip, trim and latency estimation

    def on_scan(self, m: LaserScan):
        if self.pose is None and self.mode not in ("gap_follow", "ml"):
            return
        x, y, yaw = self.pose if self.pose else (0.0, 0.0, 0.0)
        obs = dict(t=m.header.stamp.sec + 1e-9 * m.header.stamp.nanosec,
                   x=x, y=y, yaw=yaw, v=self.v, steer=self.steer, yaw_rate=self.yaw_rate, ranges=np.asarray(m.ranges, float),
                   angle_min=m.angle_min, angle_inc=m.angle_increment)
        steer, speed = self.ctrl.step(obs)
        if self.aeb:
            speed = self.aeb_filter(obs, speed)
        self.steer = steer
        out = AckermannDriveStamped()
        out.header.stamp = m.header.stamp
        out.header.frame_id = "base_link"
        out.drive.steering_angle = float(steer)
        out.drive.speed = float(speed)
        self.pub.publish(out)
        st = String()
        st.data = getattr(self.ctrl, "mode", self.mode)
        self.state_pub.publish(st)
        tgt = getattr(self.ctrl, "last_target", None)
        if tgt is None and hasattr(self.ctrl, "pp"):
            tgt = self.ctrl.pp.last_target
        if tgt is not None:
            path = Path()
            path.header.frame_id = "map"
            path.header.stamp = m.header.stamp
            for px, py in ((x, y), (float(tgt[0]), float(tgt[1]))):
                ps = PoseStamped()
                ps.header = path.header
                ps.pose.position.x, ps.pose.position.y = px, py
                path.poses.append(ps)
            self.path_pub.publish(path)


def main():
    rclpy.init()
    n = Driver()
    try:
        rclpy.spin(n)
    except KeyboardInterrupt:
        pass
    stop = AckermannDriveStamped()
    n.pub.publish(stop)
    n.destroy_node()
    rclpy.try_shutdown()


if __name__ == "__main__":
    main()
