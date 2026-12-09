"""Converts AckermannDriveStamped (what every F1TENTH/RoboRacer driver publishes) into the
geometry_msgs/Twist the Gazebo AckermannSteering plugin listens to.

Bicycle model: yaw_rate = v * tan(steering_angle) / wheelbase. The plugin inverts exactly
this relation, so the wheels end up at the requested steering angle.
On the real car this node is NOT used: the VESC driver (f1tenth_system) takes Ackermann directly.
"""
import math

import rclpy
from rclpy.node import Node
from ackermann_msgs.msg import AckermannDriveStamped
from geometry_msgs.msg import Twist


class AckToTwist(Node):
    def __init__(self):
        super().__init__("ackermann_to_twist")
        self.declare_parameter("wheelbase", 0.324)
        self.declare_parameter("max_steer", 0.4189)
        self.L = self.get_parameter("wheelbase").value
        self.max_steer = self.get_parameter("max_steer").value
        self.pub = self.create_publisher(Twist, "cmd_vel", 10)
        self.create_subscription(AckermannDriveStamped, "drive", self.cb, 10)

    def cb(self, m: AckermannDriveStamped):
        v = float(m.drive.speed)
        d = max(-self.max_steer, min(self.max_steer, float(m.drive.steering_angle)))
        t = Twist()
        t.linear.x = v
        # keep a tiny speed so the plugin still turns the wheels when stopped
        t.angular.z = (v if abs(v) > 1e-3 else 1e-3) * math.tan(d) / self.L
        self.pub.publish(t)


def main():
    rclpy.init()
    n = AckToTwist()
    try:
        rclpy.spin(n)
    except KeyboardInterrupt:
        pass
    rclpy.try_shutdown()


if __name__ == "__main__":
    main()
