"""ROS 2 node: the 3D race stack (software/sim3d) driving one car in the Gazebo 3D circuit.

    ros2 run roboracer_tracks3d stack3d_driver --ros-args -r __ns:=/ego -p pace:=1.0 -p others:="['opp1']"

Subscribes  <ns>/odom (nav_msgs/Odometry, 3D ground truth from Gazebo) and /<other>/odom for every other car
Publishes   <ns>/cmd_vel (geometry_msgs/Twist, for the Gazebo AckermannSteering plugin)
            <ns>/drive   (ackermann_msgs/AckermannDriveStamped, same command, for logging / the real car)
Parameters  track (rr3d_gp), sim3d_path (<repo>/software/sim3d, or env RR_SIM3D_PATH), pace (plan speed scale),
            overtake (bool), others (list of car names), rate_hz (50)
The first start builds and caches the racing plan (~30 s, ~/.cache/roboracer_tracks3d); the car waits.
"""
import math

import rclpy
from rclpy.node import Node
from nav_msgs.msg import Odometry
from geometry_msgs.msg import Twist
from ackermann_msgs.msg import AckermannDriveStamped

from roboracer_tracks3d.stack3d_adapter import Stack3DAdapter, quat_to_rpy


class Stack3DDriver(Node):
    def __init__(self):
        super().__init__("stack3d_driver")
        p = self.declare_parameter
        p("track", "rr3d_gp")
        p("sim3d_path", "")
        p("pace", 1.0)
        p("overtake", True)
        p("others", [""])
        p("rate_hz", 50.0)
        g = lambda n: self.get_parameter(n).value
        self.get_logger().info("loading the 3D race stack and plan (first run builds the plan, ~30 s)...")
        self.drv = Stack3DAdapter(g("track"), g("sim3d_path"), pace=float(g("pace")), overtake=bool(g("overtake")))
        self.get_logger().info(f"plan ready: lap {self.drv.plan.lap_time:.2f} s at pace 1.0")
        self.odom = None
        self.others = {}
        self.create_subscription(Odometry, "odom", self.on_odom, 20)
        for o in [x for x in g("others") if x]:
            self.create_subscription(Odometry, f"/{o}/odom", lambda m, o=o: self.others.__setitem__(o, m), 20)
        self.pub = self.create_publisher(Twist, "cmd_vel", 10)
        self.pub_ack = self.create_publisher(AckermannDriveStamped, "drive", 10)
        self.create_timer(1.0 / float(g("rate_hz")), self.tick)

    def on_odom(self, m):
        self.odom = m

    def tick(self):
        m = self.odom
        if m is None:
            return
        t = m.header.stamp.sec + m.header.stamp.nanosec * 1e-9
        p, q = m.pose.pose.position, m.pose.pose.orientation
        roll, pitch, yaw = quat_to_rpy(q.x, q.y, q.z, q.w)
        tw = m.twist.twist
        others = []
        for o in self.others.values():
            oq = o.pose.pose.orientation
            others.append((o.pose.pose.position.x, o.pose.pose.position.y, quat_to_rpy(oq.x, oq.y, oq.z, oq.w)[2],
                           o.twist.twist.linear.x))
        steer, speed = self.drv.step(t, p.x, p.y, p.z, yaw, pitch, roll, tw.linear.x, tw.linear.y, tw.angular.z, others)
        lin, ang = self.drv.to_twist(steer, speed)
        out = Twist()
        out.linear.x, out.angular.z = lin, ang
        self.pub.publish(out)
        a = AckermannDriveStamped()
        a.header = m.header
        a.drive.steering_angle, a.drive.speed = steer, speed
        self.pub_ack.publish(a)


def main():
    rclpy.init()
    n = Stack3DDriver()
    try:
        rclpy.spin(n)
    except KeyboardInterrupt:
        pass
    n.pub.publish(Twist())
    rclpy.try_shutdown()


if __name__ == "__main__":
    main()
