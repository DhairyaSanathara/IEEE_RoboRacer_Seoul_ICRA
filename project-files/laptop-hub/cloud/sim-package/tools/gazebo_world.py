"""Generate a Gazebo Harmonic (gz-sim 8) world SDF + ros_gz_bridge config from a Track.

The world contains: ground, lights, track barriers (box segments along both boundaries,
0.30 m tall like the air-duct barriers used at RoboRacer events), a start/finish line,
optional static obstacles, the ego car and N opponent cars. Each car has:
  * Ackermann steering (gz-sim-ackermann-steering-system), cmd on /<name>/cmd_vel
  * 2D LiDAR (Hokuyo UST-10LX: 270 deg, 1080 beams, 40 Hz, 0.06-10 m)
  * RGB camera (RealSense D435i colour: 640x480, 69 deg, 30 Hz)
  * IMU (200 Hz)
  * ground-truth odometry (gz-sim-odometry-publisher-system, world frame)
  * the rear "signature box" (>= 0.30 m tall) other cars' LiDARs can see

Geometry follows /mnt/project-files/roboracer-chassis/mount_positions_car_frame.csv:
frame origin = ground under rear axle centre, +X forward.
"""
from __future__ import annotations

import math
import os
import sys

import numpy as np

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "ros2_ws", "src", "roboracer_autonomy"))
from roboracer_autonomy.core.track import Track  # noqa: E402

# ------------------------------------------------------------------ car geometry
WHEELBASE = 0.324
TRACK_W = 0.27          # wheel centre to wheel centre (left-right)
WHEEL_R = 0.0525
WHEEL_W = 0.045
KINGPIN = 0.22
MASS = 3.9
LIDAR = (0.302, 0.0, 0.133)
CAMERA = (0.319, 0.0, 0.1795)
IMU = (0.058, 0.0, 0.091)
SIG_BOX = (0.058, 0.124, 0.305)   # x centre, side length, top height
MAX_STEER = 0.4189


def _inertia_box(m, x, y, z):
    return m * (y * y + z * z) / 12, m * (x * x + z * z) / 12, m * (x * x + y * y) / 12


def _wheel(name, x, y):
    ixx = MASS * 0 + 0.05 * (3 * WHEEL_R ** 2 + WHEEL_W ** 2) / 12
    izz = 0.05 * WHEEL_R ** 2 / 2
    return f"""
      <link name="{name}">
        <pose relative_to="base_link">{x} {y} {WHEEL_R} -1.5707963 0 0</pose>
        <inertial><mass>0.05</mass><inertia><ixx>{ixx:.6f}</ixx><iyy>{ixx:.6f}</iyy><izz>{izz:.6f}</izz><ixy>0</ixy><ixz>0</ixz><iyz>0</iyz></inertia></inertial>
        <visual name="v"><geometry><cylinder><radius>{WHEEL_R}</radius><length>{WHEEL_W}</length></cylinder></geometry>
          <material><ambient>0.05 0.05 0.05 1</ambient><diffuse>0.1 0.1 0.1 1</diffuse></material></visual>
        <collision name="c"><geometry><cylinder><radius>{WHEEL_R}</radius><length>{WHEEL_W}</length></cylinder></geometry>
          <surface><friction><ode><mu>1.0</mu><mu2>1.0</mu2></ode></friction>
          <contact><ode><kp>1e6</kp><kd>100</kd><min_depth>0.001</min_depth></ode></contact></surface></collision>
      </link>"""


def car_sdf(name: str, x: float, y: float, yaw: float, color=(0.8, 0.1, 0.1), max_speed: float = 10.0) -> str:
    r, g, b = color
    ch_x, ch_z = 0.162, 0.07          # chassis box centre (deck centre)
    ch_l, ch_w, ch_h = 0.50, 0.24, 0.05
    ixx, iyy, izz = _inertia_box(MASS, ch_l, ch_w, ch_h)
    hy = TRACK_W / 2
    steer_links = ""
    for side, sy in (("left", hy), ("right", -hy)):
        steer_links += f"""
      <link name="{side}_steering_link">
        <pose relative_to="base_link">{WHEELBASE} {sy} {WHEEL_R} 0 0 0</pose>
        <inertial><mass>0.02</mass><inertia><ixx>1e-5</ixx><iyy>1e-5</iyy><izz>1e-5</izz><ixy>0</ixy><ixz>0</ixz><iyz>0</iyz></inertia></inertial>
      </link>
      <joint name="{side}_steering_joint" type="revolute">
        <parent>base_link</parent><child>{side}_steering_link</child>
        <axis><xyz>0 0 1</xyz><limit><lower>-{MAX_STEER}</lower><upper>{MAX_STEER}</upper><velocity>3.2</velocity><effort>10</effort></limit></axis>
      </joint>"""
    wheels = (_wheel("front_left_wheel", WHEELBASE, hy) + _wheel("front_right_wheel", WHEELBASE, -hy)
              + _wheel("rear_left_wheel", 0.0, hy) + _wheel("rear_right_wheel", 0.0, -hy))
    joints = ""
    for w, parent in (("front_left_wheel", "left_steering_link"), ("front_right_wheel", "right_steering_link"),
                      ("rear_left_wheel", "base_link"), ("rear_right_wheel", "base_link")):
        joints += f"""
      <joint name="{w}_joint" type="revolute">
        <parent>{parent}</parent><child>{w}</child>
        <axis><xyz>0 0 1</xyz><limit><lower>-1e16</lower><upper>1e16</upper></limit></axis>
      </joint>"""
    sx, sside, stop = SIG_BOX
    sig_h = stop - (ch_z + ch_h / 2)
    return f"""
    <model name="{name}">
      <pose>{x:.3f} {y:.3f} 0.0 0 0 {yaw:.4f}</pose>
      <link name="base_link">
        <inertial><pose>{ch_x} 0 {ch_z} 0 0 0</pose><mass>{MASS}</mass>
          <inertia><ixx>{ixx:.5f}</ixx><iyy>{iyy:.5f}</iyy><izz>{izz:.5f}</izz><ixy>0</ixy><ixz>0</ixz><iyz>0</iyz></inertia></inertial>
        <collision name="chassis"><pose>{ch_x} 0 {ch_z} 0 0 0</pose><geometry><box><size>{ch_l} {ch_w} {ch_h}</size></box></geometry></collision>
        <visual name="chassis"><pose>{ch_x} 0 {ch_z} 0 0 0</pose><geometry><box><size>{ch_l} {ch_w} {ch_h}</size></box></geometry>
          <material><ambient>{r} {g} {b} 1</ambient><diffuse>{r} {g} {b} 1</diffuse></material></visual>
        <collision name="signature_box"><pose>{sx} 0 {stop - sig_h / 2:.4f} 0 0 0</pose><geometry><box><size>{sside} {sside} {sig_h:.4f}</size></box></geometry></collision>
        <visual name="signature_box"><pose>{sx} 0 {stop - sig_h / 2:.4f} 0 0 0</pose><geometry><box><size>{sside} {sside} {sig_h:.4f}</size></box></geometry>
          <material><ambient>0.9 0.9 0.9 1</ambient><diffuse>0.9 0.9 0.9 1</diffuse></material></visual>
        <visual name="lidar"><pose>{LIDAR[0]} 0 {LIDAR[2] - 0.02} 0 0 0</pose><geometry><cylinder><radius>0.025</radius><length>0.05</length></cylinder></geometry>
          <material><ambient>0.1 0.1 0.8 1</ambient><diffuse>0.1 0.1 0.8 1</diffuse></material></visual>

        <sensor name="lidar" type="gpu_lidar">
          <pose>{LIDAR[0]} {LIDAR[1]} {LIDAR[2]} 0 0 0</pose>
          <topic>/{name}/scan</topic>
          <gz_frame_id>{name}/laser</gz_frame_id>
          <update_rate>40</update_rate>
          <always_on>1</always_on><visualize>false</visualize>
          <lidar>
            <scan><horizontal><samples>1080</samples><resolution>1</resolution>
              <min_angle>-2.35619</min_angle><max_angle>2.35619</max_angle></horizontal>
              <vertical><samples>1</samples><resolution>1</resolution><min_angle>0</min_angle><max_angle>0</max_angle></vertical></scan>
            <range><min>0.06</min><max>10.0</max><resolution>0.01</resolution></range>
            <noise><type>gaussian</type><mean>0</mean><stddev>0.01</stddev></noise>
          </lidar>
        </sensor>
        <sensor name="camera" type="camera">
          <pose>{CAMERA[0]} {CAMERA[1]} {CAMERA[2]} 0 0 0</pose>
          <topic>/{name}/camera/image_raw</topic>
          <gz_frame_id>{name}/camera</gz_frame_id>
          <update_rate>30</update_rate><always_on>1</always_on>
          <camera><horizontal_fov>1.2043</horizontal_fov>
            <image><width>640</width><height>480</height><format>R8G8B8</format></image>
            <clip><near>0.1</near><far>30</far></clip></camera>
        </sensor>
        <sensor name="imu" type="imu">
          <pose>{IMU[0]} {IMU[1]} {IMU[2]} 0 0 0</pose>
          <topic>/{name}/imu</topic>
          <gz_frame_id>{name}/imu</gz_frame_id>
          <update_rate>200</update_rate><always_on>1</always_on>
        </sensor>
      </link>
{steer_links}
{wheels}
{joints}
      <plugin filename="gz-sim-ackermann-steering-system" name="gz::sim::systems::AckermannSteering">
        <left_joint>front_left_wheel_joint</left_joint>
        <left_joint>rear_left_wheel_joint</left_joint>
        <right_joint>front_right_wheel_joint</right_joint>
        <right_joint>rear_right_wheel_joint</right_joint>
        <left_steering_joint>left_steering_joint</left_steering_joint>
        <right_steering_joint>right_steering_joint</right_steering_joint>
        <kingpin_width>{KINGPIN}</kingpin_width>
        <steering_limit>{MAX_STEER}</steering_limit>
        <wheel_base>{WHEELBASE}</wheel_base>
        <wheel_separation>{TRACK_W}</wheel_separation>
        <wheel_radius>{WHEEL_R}</wheel_radius>
        <min_velocity>-3</min_velocity><max_velocity>{max_speed}</max_velocity>
        <min_acceleration>-9</min_acceleration><max_acceleration>7</max_acceleration>
        <topic>/{name}/cmd_vel</topic>
        <odom_topic>/{name}/wheel_odom</odom_topic>
        <frame_id>{name}/odom</frame_id><child_frame_id>{name}/base_link</child_frame_id>
      </plugin>
      <plugin filename="gz-sim-odometry-publisher-system" name="gz::sim::systems::OdometryPublisher">
        <odom_frame>map</odom_frame>
        <robot_base_frame>{name}/base_link</robot_base_frame>
        <odom_topic>/{name}/odom</odom_topic>
        <tf_topic>/{name}/tf</tf_topic>
        <odom_publish_frequency>100</odom_publish_frequency>
        <dimensions>2</dimensions>
      </plugin>
      <plugin filename="gz-sim-joint-state-publisher-system" name="gz::sim::systems::JointStatePublisher">
        <topic>/{name}/joint_states</topic>
      </plugin>
    </model>"""


def walls_sdf(track: Track, height: float = 0.30, thickness: float = 0.06, seg: float = 0.5) -> str:
    links = []
    for side, pts in (("left", track.left), ("right", track.right)):
        # decimate the boundary to ~seg metre pieces
        step = max(1, int(round(seg / np.mean(track.seg_len))))
        p = pts[::step]
        n = len(p)
        for i in range(n):
            a, b = p[i], p[(i + 1) % n]
            L = float(np.linalg.norm(b - a))
            if L < 1e-3:
                continue
            mx, my = (a + b) / 2
            yaw = math.atan2(b[1] - a[1], b[0] - a[0])
            # offset outward by half the thickness so the inner face is exactly on the boundary
            nx, ny = -math.sin(yaw), math.cos(yaw)
            sgn = 1 if side == "left" else -1
            mx += sgn * nx * thickness / 2
            my += sgn * ny * thickness / 2
            geo = f"<geometry><box><size>{L + thickness:.3f} {thickness} {height}</size></box></geometry>"
            links.append(f"""
      <link name="{side}_{i}"><pose>{mx:.3f} {my:.3f} {height / 2} 0 0 {yaw:.4f}</pose>
        <collision name="c">{geo}</collision>
        <visual name="v">{geo}<material><ambient>0.15 0.35 0.75 1</ambient><diffuse>0.2 0.45 0.9 1</diffuse></material></visual></link>""")
    return f"""
    <model name="track_walls"><static>true</static>{''.join(links)}
    </model>"""


def obstacles_sdf(track: Track, obstacles) -> str:
    out = []
    for k, (s, d, size) in enumerate(obstacles):
        x, y, yaw = track.pose_at(s, d)
        geo = f"<geometry><box><size>{size} {size} 0.35</size></box></geometry>"
        out.append(f"""
    <model name="obstacle_{k}"><static>true</static><pose>{x:.3f} {y:.3f} 0.175 0 0 {yaw:.3f}</pose>
      <link name="l"><collision name="c">{geo}</collision><visual name="v">{geo}
        <material><ambient>0.9 0.5 0.1 1</ambient><diffuse>0.9 0.5 0.1 1</diffuse></material></visual></link></model>""")
    return "".join(out)


def start_line_sdf(track: Track) -> str:
    x, y, yaw = track.pose_at(0.0)
    w = sum(track.width_at(0.0))
    return f"""
    <model name="start_line"><static>true</static><pose>{x:.3f} {y:.3f} 0.001 0 0 {yaw:.4f}</pose>
      <link name="l"><visual name="v"><geometry><box><size>0.08 {w:.2f} 0.002</size></box></geometry>
        <material><ambient>1 1 1 1</ambient><diffuse>1 1 1 1</diffuse><emissive>0.6 0.6 0.6 1</emissive></material></visual></link></model>"""


def world_sdf(track: Track, cars, obstacles=()) -> str:
    """cars: list of (name, s, d, color)."""
    car_xml = ""
    for name, s, d, color in cars:
        x, y, yaw = track.pose_at(s, d)
        car_xml += car_sdf(name, x, y, yaw, color)
    return f"""<?xml version="1.0"?>
<!-- generated by tools/make_tracks.py from {track.name}; do not edit by hand -->
<sdf version="1.9">
  <world name="roboracer">
    <physics name="1ms" type="ignored"><max_step_size>0.001</max_step_size><real_time_factor>1.0</real_time_factor></physics>
    <plugin filename="gz-sim-physics-system" name="gz::sim::systems::Physics"/>
    <plugin filename="gz-sim-user-commands-system" name="gz::sim::systems::UserCommands"/>
    <plugin filename="gz-sim-scene-broadcaster-system" name="gz::sim::systems::SceneBroadcaster"/>
    <plugin filename="gz-sim-sensors-system" name="gz::sim::systems::Sensors"><render_engine>ogre2</render_engine></plugin>
    <plugin filename="gz-sim-imu-system" name="gz::sim::systems::Imu"/>
    <plugin filename="gz-sim-contact-system" name="gz::sim::systems::Contact"/>
    <gui fullscreen="0">
      <plugin filename="MinimalScene" name="3D View">
        <gz-gui><title>3D View</title><property type="bool" key="showTitleBar">false</property><property type="string" key="state">docked</property></gz-gui>
        <engine>ogre2</engine><scene>scene</scene><ambient_light>0.5 0.5 0.5</ambient_light><background_color>0.8 0.85 0.9</background_color>
        <camera_pose>{track.center[0][0] - 6:.1f} {track.center[0][1] - 6:.1f} 9 0 0.75 0.78</camera_pose>
      </plugin>
      <plugin filename="EntityContextMenuPlugin" name="Entity context menu"><gz-gui><property key="state" type="string">floating</property><property key="width" type="double">5</property><property key="height" type="double">5</property><property key="showTitleBar" type="bool">false</property></gz-gui></plugin>
      <plugin filename="GzSceneManager" name="Scene Manager"><gz-gui><property key="resizable" type="bool">false</property><property key="width" type="double">5</property><property key="height" type="double">5</property><property key="state" type="string">floating</property><property key="showTitleBar" type="bool">false</property></gz-gui></plugin>
      <plugin filename="InteractiveViewControl" name="Interactive view control"><gz-gui><property key="resizable" type="bool">false</property><property key="width" type="double">5</property><property key="height" type="double">5</property><property key="state" type="string">floating</property><property key="showTitleBar" type="bool">false</property></gz-gui></plugin>
      <plugin filename="CameraTracking" name="Camera Tracking"><gz-gui><property key="resizable" type="bool">false</property><property key="width" type="double">5</property><property key="height" type="double">5</property><property key="state" type="string">floating</property><property key="showTitleBar" type="bool">false</property></gz-gui></plugin>
      <plugin filename="WorldControl" name="World control"><gz-gui><title>World control</title><property type="bool" key="showTitleBar">false</property><property type="bool" key="resizable">false</property><property type="double" key="height">72</property><property type="double" key="z">1</property><property type="string" key="state">floating</property><anchors target="3D View"><line own="left" target="left"/><line own="bottom" target="bottom"/></anchors></gz-gui>
        <play_pause>true</play_pause><step>true</step><start_paused>false</start_paused></plugin>
      <plugin filename="WorldStats" name="World stats"><gz-gui><title>World stats</title><property type="bool" key="showTitleBar">false</property><property type="bool" key="resizable">false</property><property type="double" key="height">110</property><property type="double" key="width">290</property><property type="double" key="z">1</property><property type="string" key="state">floating</property><anchors target="3D View"><line own="right" target="right"/><line own="bottom" target="bottom"/></anchors></gz-gui>
        <sim_time>true</sim_time><real_time>true</real_time><real_time_factor>true</real_time_factor><iterations>true</iterations></plugin>
      <plugin filename="EntityTree" name="Entity tree"/>
    </gui>
    <light type="directional" name="sun"><cast_shadows>true</cast_shadows><pose>0 0 20 0 0 0</pose>
      <diffuse>0.9 0.9 0.9 1</diffuse><specular>0.2 0.2 0.2 1</specular><direction>-0.4 0.2 -0.9</direction></light>
    <model name="ground"><static>true</static>
      <link name="l"><collision name="c"><geometry><plane><normal>0 0 1</normal><size>400 400</size></plane></geometry>
        <surface><friction><ode><mu>1.0</mu><mu2>1.0</mu2></ode></friction></surface></collision>
        <visual name="v"><geometry><plane><normal>0 0 1</normal><size>400 400</size></plane></geometry>
          <material><ambient>0.35 0.35 0.35 1</ambient><diffuse>0.45 0.45 0.45 1</diffuse></material></visual></link></model>
{walls_sdf(track)}
{start_line_sdf(track)}
{obstacles_sdf(track, obstacles)}
{car_xml}
  </world>
</sdf>
"""


def bridge_yaml(car_names) -> str:
    out = ["# generated by tools/make_tracks.py: ros_gz_bridge config",
           "- ros_topic_name: /clock\n  gz_topic_name: /clock\n  ros_type_name: rosgraph_msgs/msg/Clock\n  gz_type_name: gz.msgs.Clock\n  direction: GZ_TO_ROS"]
    for n in car_names:
        for ros_t, gz_t, rtype, gtype, d in (
                (f"/{n}/scan", f"/{n}/scan", "sensor_msgs/msg/LaserScan", "gz.msgs.LaserScan", "GZ_TO_ROS"),
                (f"/{n}/odom", f"/{n}/odom", "nav_msgs/msg/Odometry", "gz.msgs.Odometry", "GZ_TO_ROS"),
                (f"/{n}/imu", f"/{n}/imu", "sensor_msgs/msg/Imu", "gz.msgs.IMU", "GZ_TO_ROS"),
                (f"/{n}/camera/image_raw", f"/{n}/camera/image_raw", "sensor_msgs/msg/Image", "gz.msgs.Image", "GZ_TO_ROS"),
                (f"/{n}/joint_states", f"/{n}/joint_states", "sensor_msgs/msg/JointState", "gz.msgs.Model", "GZ_TO_ROS"),
                ("/tf", f"/{n}/tf", "tf2_msgs/msg/TFMessage", "gz.msgs.Pose_V", "GZ_TO_ROS"),
                (f"/{n}/cmd_vel", f"/{n}/cmd_vel", "geometry_msgs/msg/Twist", "gz.msgs.Twist", "ROS_TO_GZ")):
            out.append(f"- ros_topic_name: {ros_t}\n  gz_topic_name: {gz_t}\n  ros_type_name: {rtype}\n"
                       f"  gz_type_name: {gtype}\n  direction: {d}")
    return "\n".join(out) + "\n"
