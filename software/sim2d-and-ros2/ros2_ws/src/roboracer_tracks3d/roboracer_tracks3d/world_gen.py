"""Gazebo Harmonic (gz-sim 8) world + car generator for the 3D training circuits.

    python3 -m roboracer_tracks3d.world_gen <package_dir> [--track rr3d_gp]

Writes worlds/<track>.sdf (time trial, ego only), worlds/<track>_race4.sdf (ego + 3 rivals,
many-on-many like the ICRA 2027 head-to-head), worlds/<track>_physics.sdf (no cameras, for fast
headless physics tests and training) and one ros_gz_bridge yaml per world.

The car is the RR27 race car as the 3D sim models it (organiser 1/10 off-road geometry:
wheelbase 0.325 m, track 0.255 m, wheel radius 0.055 m) with sprung wheels (the stock Gazebo
car in roboracer_gazebo is rigid, which bounces off ramps), mass 4.7 kg (design-lead package,
16 Dec 2026), one D435i forward + one D435i backward (camera plan of 16 Dec 2026), an IMU and
3D ground-truth odometry. A 2D LiDAR can be switched on (--lidar) for the old 2D stack.
Pure Python, no ROS needed to run it.
"""
from __future__ import annotations

import argparse
import math
import os

import numpy as np

WHEELBASE = 0.325
TRACK_W = 0.255
WHEEL_R = 0.055
WHEEL_W = 0.045
KINGPIN = 0.21
MASS_BODY = 4.30           # sprung mass; + 4 x 0.10 kg unsprung = 4.7 kg
WHEEL_M = 0.10
MAX_STEER = 0.40
SUSP_K = 900.0             # N/m per corner: ~13 mm static sag
SUSP_C = 28.0              # N s/m per corner: ~0.4 of critical
SUSP_TRAVEL = 0.025        # +- m
STEER_P = 12.0             # steering servo: the plugin default 1.0 makes a ~1 s steering lag (real servo ~0.1 s)
RIDE_Z = 0.075             # chassis box centre above the wheel centres' plane origin
CAM_F = (0.36, 0.0, 0.211)  # front D435i: aero body study rev B (glass centre z 211 mm)
CAM_R = (-0.17, 0.0, 0.230)  # rear D435i in the signature box, looking back
IMU = (0.10, 0.0, 0.09)
SIG_BOX = (-0.10, 0.126, 0.30)   # x centre, side, top height (rules: 12 x 12 cm, 10-30 cm)
LIDAR = (0.30, 0.0, 0.14)


def _inertia_box(m, x, y, z):
    return m * (y * y + z * z) / 12, m * (x * x + z * z) / 12, m * (x * x + y * y) / 12


def _inertial(m, ixx, iyy, izz):
    return (f"<inertial><mass>{m}</mass><inertia><ixx>{ixx:.6f}</ixx><iyy>{iyy:.6f}</iyy><izz>{izz:.6f}</izz>"
            f"<ixy>0</ixy><ixz>0</ixz><iyz>0</iyz></inertia></inertial>")


def rgbd(name, car, pose, yaw, w=424, h=240, hz=30):
    x, y, z = pose
    return f"""
        <sensor name="{name}" type="rgbd_camera">
          <pose>{x} {y} {z} 0 0.035 {yaw}</pose>
          <topic>/{car}/{name}</topic>
          <gz_frame_id>{car}/{name}_link</gz_frame_id>
          <update_rate>{hz}</update_rate><always_on>1</always_on>
          <camera>
            <horizontal_fov>1.5184</horizontal_fov>
            <image><width>{w}</width><height>{h}</height><format>R8G8B8</format></image>
            <clip><near>0.10</near><far>10.0</far></clip>
            <depth_camera><clip><near>0.10</near><far>10.0</far></clip></depth_camera>
            <noise><type>gaussian</type><mean>0</mean><stddev>0.005</stddev></noise>
          </camera>
        </sensor>"""


def car_sdf(name, x, y, z, yaw, color=(0.85, 0.1, 0.1), cameras=True, lidar=False, max_speed=8.0):
    r, g, b = color
    ch_l, ch_w, ch_h = 0.46, 0.20, 0.06
    ixx, iyy, izz = _inertia_box(MASS_BODY, ch_l, ch_w, ch_h * 2.5)
    hy = TRACK_W / 2
    links, joints = "", ""
    for corner, wx, wy, steer in (("front_left", WHEELBASE, hy, "left"), ("front_right", WHEELBASE, -hy, "right"),
                                  ("rear_left", 0.0, hy, None), ("rear_right", 0.0, -hy, None)):
        # base_link -> (prismatic, sprung) susp -> [revolute steering] -> wheel
        links += f"""
      <link name="{corner}_susp"><pose relative_to="base_link">{wx} {wy} {WHEEL_R} 0 0 0</pose>{_inertial(0.02, 1e-5, 1e-5, 1e-5)}</link>"""
        joints += f"""
      <joint name="{corner}_susp_joint" type="prismatic">
        <parent>base_link</parent><child>{corner}_susp</child>
        <axis><xyz>0 0 1</xyz><limit><lower>-{SUSP_TRAVEL}</lower><upper>{SUSP_TRAVEL}</upper><effort>1000</effort><velocity>10</velocity></limit>
          <dynamics><damping>{SUSP_C}</damping><spring_reference>0</spring_reference><spring_stiffness>{SUSP_K}</spring_stiffness></dynamics></axis>
      </joint>"""
        wheel_parent = f"{corner}_susp"
        if steer:
            links += f"""
      <link name="{steer}_steering_link"><pose relative_to="base_link">{wx} {wy} {WHEEL_R} 0 0 0</pose>{_inertial(0.02, 1e-5, 1e-5, 1e-5)}</link>"""
            joints += f"""
      <joint name="{steer}_steering_joint" type="revolute">
        <parent>{corner}_susp</parent><child>{steer}_steering_link</child>
        <axis><xyz>0 0 1</xyz><limit><lower>-{MAX_STEER}</lower><upper>{MAX_STEER}</upper><velocity>4.0</velocity><effort>20</effort></limit></axis>
      </joint>"""
            wheel_parent = f"{steer}_steering_link"
        wi = 0.5 * WHEEL_M * WHEEL_R ** 2
        wa = WHEEL_M * (3 * WHEEL_R ** 2 + WHEEL_W ** 2) / 12
        links += f"""
      <link name="{corner}_wheel">
        <pose relative_to="base_link">{wx} {wy} {WHEEL_R} -1.5707963 0 0</pose>
        {_inertial(WHEEL_M, wa, wa, wi)}
        <visual name="v"><geometry><cylinder><radius>{WHEEL_R}</radius><length>{WHEEL_W}</length></cylinder></geometry>
          <material><ambient>0.05 0.05 0.05 1</ambient><diffuse>0.1 0.1 0.1 1</diffuse></material></visual>
        <collision name="c"><geometry><sphere><radius>{WHEEL_R}</radius></sphere></geometry>
          <surface><friction><ode><mu>1.0</mu><mu2>1.0</mu2></ode></friction>
            <contact><ode><kp>2e5</kp><kd>200</kd><min_depth>0.001</min_depth><max_vel>2.0</max_vel></ode></contact></surface></collision>
      </link>"""
        joints += f"""
      <joint name="{corner}_wheel_joint" type="revolute">
        <parent>{wheel_parent}</parent><child>{corner}_wheel</child>
        <axis><xyz>0 0 1</xyz><limit><lower>-1e16</lower><upper>1e16</upper></limit></axis>
      </joint>"""
    sx, sside, stop = SIG_BOX
    sig_bot = 0.10
    sensors = ""
    if cameras:
        sensors += rgbd("front_camera", name, CAM_F, 0.0) + rgbd("rear_camera", name, CAM_R, math.pi)
    if lidar:
        sensors += f"""
        <sensor name="lidar" type="gpu_lidar">
          <pose>{LIDAR[0]} 0 {LIDAR[2]} 0 0 0</pose><topic>/{name}/scan</topic><gz_frame_id>{name}/laser</gz_frame_id>
          <update_rate>40</update_rate><always_on>1</always_on>
          <lidar><scan><horizontal><samples>1080</samples><resolution>1</resolution><min_angle>-2.35619</min_angle><max_angle>2.35619</max_angle></horizontal></scan>
            <range><min>0.06</min><max>10.0</max><resolution>0.01</resolution></range></lidar>
        </sensor>"""
    return f"""
    <model name="{name}">
      <pose>{x:.3f} {y:.3f} {z:.3f} 0 0 {yaw:.4f}</pose>
      <link name="base_link">
        <inertial><pose>{WHEELBASE / 2} 0 {RIDE_Z + 0.02} 0 0 0</pose><mass>{MASS_BODY}</mass>
          <inertia><ixx>{ixx:.5f}</ixx><iyy>{iyy:.5f}</iyy><izz>{izz:.5f}</izz><ixy>0</ixy><ixz>0</ixz><iyz>0</iyz></inertia></inertial>
        <collision name="chassis"><pose>{WHEELBASE / 2} 0 {RIDE_Z + 0.03} 0 0 0</pose><geometry><box><size>{ch_l} {ch_w} {ch_h}</size></box></geometry></collision>
        <visual name="chassis_visual"><pose>{WHEELBASE / 2} 0 {RIDE_Z + 0.03} 0 0 0</pose><geometry><box><size>{ch_l} {ch_w} {ch_h}</size></box></geometry>
          <material><ambient>{r} {g} {b} 1</ambient><diffuse>{r} {g} {b} 1</diffuse></material></visual>
        <visual name="body_visual"><pose>{WHEELBASE / 2 + 0.04} 0 {RIDE_Z + 0.09} 0 0 0</pose><geometry><box><size>0.38 0.18 0.07</size></box></geometry>
          <material><ambient>{r * 0.8} {g * 0.8} {b * 0.8} 1</ambient><diffuse>{r} {g} {b} 1</diffuse></material></visual>
        <collision name="signature_box"><pose>{sx} 0 {(stop + sig_bot) / 2} 0 0 0</pose><geometry><box><size>{sside} {sside} {stop - sig_bot}</size></box></geometry></collision>
        <visual name="signature_box_visual"><pose>{sx} 0 {(stop + sig_bot) / 2} 0 0 0</pose><geometry><box><size>{sside} {sside} {stop - sig_bot}</size></box></geometry>
          <material><ambient>0.92 0.92 0.92 1</ambient><diffuse>0.95 0.95 0.95 1</diffuse></material></visual>
        <visual name="front_camera_visual"><pose>{CAM_F[0] - 0.012} 0 {CAM_F[2]} 0 0 0</pose><geometry><box><size>0.025 0.09 0.025</size></box></geometry>
          <material><ambient>0.2 0.2 0.2 1</ambient><diffuse>0.2 0.2 0.2 1</diffuse></material></visual>
        <visual name="front_bumper_visual"><pose>{WHEELBASE + 0.13} 0 0.06 0 0 0</pose><geometry><box><size>0.05 0.20 0.04</size></box></geometry>
          <material><ambient>0.1 0.1 0.1 1</ambient><diffuse>0.1 0.1 0.1 1</diffuse></material></visual>
        <sensor name="imu" type="imu">
          <pose>{IMU[0]} {IMU[1]} {IMU[2]} 0 0 0</pose><topic>/{name}/imu</topic><gz_frame_id>{name}/imu</gz_frame_id>
          <update_rate>200</update_rate><always_on>1</always_on>
        </sensor>{sensors}
      </link>{links}{joints}
      <plugin filename="gz-sim-ackermann-steering-system" name="gz::sim::systems::AckermannSteering">
        <left_joint>front_left_wheel_joint</left_joint>
        <left_joint>rear_left_wheel_joint</left_joint>
        <right_joint>front_right_wheel_joint</right_joint>
        <right_joint>rear_right_wheel_joint</right_joint>
        <left_steering_joint>left_steering_joint</left_steering_joint>
        <right_steering_joint>right_steering_joint</right_steering_joint>
        <kingpin_width>{KINGPIN}</kingpin_width>
        <steering_limit>{MAX_STEER}</steering_limit>
        <steer_p_gain>{STEER_P}</steer_p_gain>
        <wheel_base>{WHEELBASE}</wheel_base>
        <wheel_separation>{TRACK_W}</wheel_separation>
        <wheel_radius>{WHEEL_R}</wheel_radius>
        <min_velocity>-3</min_velocity><max_velocity>{max_speed}</max_velocity>
        <min_acceleration>-9</min_acceleration><max_acceleration>6</max_acceleration>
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
        <dimensions>3</dimensions>
      </plugin>
      <plugin filename="gz-sim-joint-state-publisher-system" name="gz::sim::systems::JointStatePublisher">
        <topic>/{name}/joint_states</topic>
      </plugin>
    </model>"""


def track_model_sdf(mu_carpet=0.9, mu_turf=0.6):
    """model.sdf of the track: visual OBJ per material, collision STL per friction class."""
    vis = ""
    for n in ("carpet", "turf", "ramp", "kerb_red", "kerb_white", "wall_yellow", "wall_black",
              "paint_white", "paint_black", "gate_red", "gate_blue"):
        vis += f"""
      <visual name="{n}"><geometry><mesh><uri>meshes/{n}.obj</uri></mesh></geometry></visual>"""
    col = ""
    for n, mu in (("carpet", mu_carpet), ("turf", mu_turf), ("walls", 0.4)):
        col += f"""
      <collision name="{n}"><geometry><mesh><uri>meshes/collision_{n}.stl</uri></mesh></geometry>
        <surface><friction><ode><mu>{mu}</mu><mu2>{mu}</mu2></ode></friction>
          <contact><ode><kp>2e5</kp><kd>200</kd><min_depth>0.001</min_depth></ode></contact></surface></collision>"""
    return f"""<?xml version="1.0"?>
<!-- generated by roboracer_tracks3d.world_gen -->
<sdf version="1.9">
  <model name="rr3d_gp_track">
    <static>true</static>
    <link name="track">{vis}{col}
    </link>
  </model>
</sdf>
"""


GUI = """
    <gui fullscreen="0">
      <plugin filename="MinimalScene" name="3D View">
        <gz-gui><title>3D View</title><property type="bool" key="showTitleBar">false</property><property type="string" key="state">docked</property></gz-gui>
        <engine>ogre2</engine><scene>scene</scene><ambient_light>0.55 0.55 0.55</ambient_light><background_color>0.80 0.85 0.90</background_color>
        <camera_pose>{cx} {cy} 22 0 0.95 1.20</camera_pose>
      </plugin>
      <plugin filename="EntityContextMenuPlugin" name="Entity context menu"><gz-gui><property key="state" type="string">floating</property><property key="width" type="double">5</property><property key="height" type="double">5</property><property key="showTitleBar" type="bool">false</property></gz-gui></plugin>
      <plugin filename="GzSceneManager" name="Scene Manager"><gz-gui><property key="resizable" type="bool">false</property><property key="width" type="double">5</property><property key="height" type="double">5</property><property key="state" type="string">floating</property><property key="showTitleBar" type="bool">false</property></gz-gui></plugin>
      <plugin filename="InteractiveViewControl" name="Interactive view control"><gz-gui><property key="resizable" type="bool">false</property><property key="width" type="double">5</property><property key="height" type="double">5</property><property key="state" type="string">floating</property><property key="showTitleBar" type="bool">false</property></gz-gui></plugin>
      <plugin filename="CameraTracking" name="Camera Tracking"><gz-gui><property key="resizable" type="bool">false</property><property key="width" type="double">5</property><property key="height" type="double">5</property><property key="state" type="string">floating</property><property key="showTitleBar" type="bool">false</property></gz-gui></plugin>
      <plugin filename="WorldControl" name="World control"><gz-gui><title>World control</title><property type="bool" key="showTitleBar">false</property><property type="bool" key="resizable">false</property><property type="double" key="height">72</property><property type="double" key="z">1</property><property type="string" key="state">floating</property><anchors target="3D View"><line own="left" target="left"/><line own="bottom" target="bottom"/></anchors></gz-gui>
        <play_pause>true</play_pause><step>true</step><start_paused>false</start_paused></plugin>
      <plugin filename="WorldStats" name="World stats"><gz-gui><title>World stats</title><property type="bool" key="showTitleBar">false</property><property type="bool" key="resizable">false</property><property type="double" key="height">110</property><property type="double" key="width">290</property><property type="double" key="z">1</property><property type="string" key="state">floating</property><anchors target="3D View"><line own="right" target="right"/><line own="bottom" target="bottom"/></anchors></gz-gui>
        <sim_time>true</sim_time><real_time>true</real_time><real_time_factor>true</real_time_factor><iterations>true</iterations></plugin>
      <plugin filename="ImageDisplay" name="Front camera"><gz-gui><property key="state" type="string">docked</property></gz-gui><topic>/ego/front_camera/image</topic></plugin>
      <plugin filename="EntityTree" name="Entity tree"/>
    </gui>"""


def world_sdf(track, cars, cameras=True, gui_center=(18.0, -30.0), step=0.002):
    cx, cy = gui_center
    sensors = """
    <plugin filename="gz-sim-sensors-system" name="gz::sim::systems::Sensors"><render_engine>ogre2</render_engine></plugin>""" if cameras else ""
    car_xml = "".join(cars)
    return f"""<?xml version="1.0"?>
<!-- generated by roboracer_tracks3d.world_gen for {track}; do not edit by hand -->
<sdf version="1.9">
  <world name="roboracer3d">
    <physics name="2ms" type="ignored"><max_step_size>{step}</max_step_size><real_time_factor>1.0</real_time_factor></physics>
    <plugin filename="gz-sim-physics-system" name="gz::sim::systems::Physics"/>
    <plugin filename="gz-sim-user-commands-system" name="gz::sim::systems::UserCommands"/>
    <plugin filename="gz-sim-scene-broadcaster-system" name="gz::sim::systems::SceneBroadcaster"/>{sensors}
    <plugin filename="gz-sim-imu-system" name="gz::sim::systems::Imu"/>
    <plugin filename="gz-sim-contact-system" name="gz::sim::systems::Contact"/>{GUI.format(cx=cx, cy=cy) if cameras else ""}
    <scene><ambient>0.6 0.6 0.6 1</ambient><background>0.80 0.85 0.90 1</background><shadows>true</shadows></scene>
    <light type="directional" name="sun"><cast_shadows>true</cast_shadows><pose>0 0 30 0 0 0</pose>
      <diffuse>0.9 0.9 0.88 1</diffuse><specular>0.2 0.2 0.2 1</specular><direction>-0.3 0.25 -0.92</direction></light>
    <model name="hall_floor"><static>true</static><pose>0 0 -0.45 0 0 0</pose>
      <link name="l"><collision name="c"><geometry><plane><normal>0 0 1</normal><size>300 300</size></plane></geometry></collision>
        <visual name="v"><geometry><plane><normal>0 0 1</normal><size>300 300</size></plane></geometry>
          <material><ambient>0.55 0.55 0.52 1</ambient><diffuse>0.62 0.62 0.6 1</diffuse></material></visual></link></model>
    <include><uri>model://{track}_track</uri><name>{track}_track</name><pose>0 0 0 0 0 0</pose></include>
{car_xml}
  </world>
</sdf>
"""


def bridge_yaml(car_names, cameras=True):
    out = ["# generated by roboracer_tracks3d.world_gen: ros_gz_bridge config",
           "- ros_topic_name: /clock\n  gz_topic_name: /clock\n  ros_type_name: rosgraph_msgs/msg/Clock\n  gz_type_name: gz.msgs.Clock\n  direction: GZ_TO_ROS"]
    for n in car_names:
        topics = [(f"/{n}/odom", f"/{n}/odom", "nav_msgs/msg/Odometry", "gz.msgs.Odometry", "GZ_TO_ROS"),
                  (f"/{n}/imu", f"/{n}/imu", "sensor_msgs/msg/Imu", "gz.msgs.IMU", "GZ_TO_ROS"),
                  (f"/{n}/joint_states", f"/{n}/joint_states", "sensor_msgs/msg/JointState", "gz.msgs.Model", "GZ_TO_ROS"),
                  ("/tf", f"/{n}/tf", "tf2_msgs/msg/TFMessage", "gz.msgs.Pose_V", "GZ_TO_ROS"),
                  (f"/{n}/cmd_vel", f"/{n}/cmd_vel", "geometry_msgs/msg/Twist", "gz.msgs.Twist", "ROS_TO_GZ")]
        if cameras and n == "ego":
            for cam in ("front_camera", "rear_camera"):
                topics += [(f"/{n}/{cam}/image", f"/{n}/{cam}/image", "sensor_msgs/msg/Image", "gz.msgs.Image", "GZ_TO_ROS"),
                           (f"/{n}/{cam}/depth_image", f"/{n}/{cam}/depth_image", "sensor_msgs/msg/Image", "gz.msgs.Image", "GZ_TO_ROS"),
                           (f"/{n}/{cam}/points", f"/{n}/{cam}/points", "sensor_msgs/msg/PointCloud2", "gz.msgs.PointCloudPacked", "GZ_TO_ROS"),
                           (f"/{n}/{cam}/camera_info", f"/{n}/{cam}/camera_info", "sensor_msgs/msg/CameraInfo", "gz.msgs.CameraInfo", "GZ_TO_ROS")]
        for ros_t, gz_t, rtype, gtype, d in topics:
            out.append(f"- ros_topic_name: {ros_t}\n  gz_topic_name: {gz_t}\n  ros_type_name: {rtype}\n"
                       f"  gz_type_name: {gtype}\n  direction: {d}")
    return "\n".join(out) + "\n"


def _pose_at(center, s_arr, L, s, d, terrain):
    s = s % L
    i = int(np.searchsorted(s_arr, s, side="right") - 1)
    j = (i + 1) % len(center)
    t = center[j] - center[i]
    yaw = math.atan2(t[1], t[0])
    nrm = np.array([-math.sin(yaw), math.cos(yaw)])
    frac = (s - s_arr[i]) / max(np.linalg.norm(t), 1e-9)
    p = center[i] + frac * t + d * nrm
    h = terrain(p[0], p[1])
    return float(p[0]), float(p[1]), float(h), yaw


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("pkg")
    ap.add_argument("--track", default="rr3d_gp")
    ap.add_argument("--lidar", action="store_true")
    a = ap.parse_args()
    tdir = os.path.join(a.pkg, "tracks", a.track)
    c3 = np.loadtxt(os.path.join(tdir, f"{a.track}_centerline_3d.csv"), delimiter=",", comments="#")
    s_arr, center = c3[:, 0], c3[:, 1:3]
    L = float(s_arr[-1] + np.linalg.norm(center[0] - center[-1]))
    tz = np.load(os.path.join(tdir, f"{a.track}_terrain.npz"))
    h, (x0, y0), res = tz["h"], tz["origin"], float(tz["res"])

    def terrain(x, y):
        i = int(np.clip((y - y0) / res, 0, h.shape[0] - 1))
        j = int(np.clip((x - x0) / res, 0, h.shape[1] - 1))
        return float(h[i, j])

    # model.sdf + config
    mdir = os.path.join(a.pkg, "models", f"{a.track}_track")
    with open(os.path.join(mdir, "model.sdf"), "w") as f:
        f.write(track_model_sdf())
    with open(os.path.join(mdir, "model.config"), "w") as f:
        f.write(f"""<?xml version="1.0"?>
<model><name>{a.track}_track</name><version>1.0</version><sdf version="1.9">model.sdf</sdf>
  <author><name>IEEE RoboRacer team (AU)</name></author>
  <description>RoboRacer GP: F1-style 3D training circuit for the ICRA 2027 3D race (generated).</description></model>
""")
    wdir = os.path.join(a.pkg, "worlds")
    os.makedirs(wdir, exist_ok=True)
    # grid: ego 1.5 m behind the start/finish line (time trial); race: 2-wide staggered grid, ego last
    cols = [(0.85, 0.10, 0.10), (0.10, 0.35, 0.85), (0.10, 0.65, 0.20), (0.90, 0.55, 0.05)]
    clr = 0.012
    # time trial: start on the racing line 1.5 m behind the start/finish line (the stack expects to start on its line)
    rl = np.loadtxt(os.path.join(tdir, f"{a.track}_raceline_3d.csv"), delimiter=",", comments="#")
    xs, ys, zs, yaws = _pose_at(center, s_arr, L, -1.5, 0.0, terrain)
    k = int(np.argmin(np.hypot(rl[:, 1] - xs, rl[:, 2] - ys)))
    x, y, yaw = float(rl[k, 1]), float(rl[k, 2]), float(rl[k, 4])
    z = terrain(x, y)
    tt_pose = (x, y, z + clr, yaw)
    tt = car_sdf("ego", x, y, z + clr, yaw, cols[0], cameras=True, lidar=a.lidar)
    grid, grid_phys = [], []
    names = ["opp1", "opp2", "opp3", "ego"]
    # single-file grid on the racing line, 2.75 m apart (like the 3D sim's race4 test): opp1 on pole, ego last
    rl_s = np.r_[0.0, np.cumsum(np.hypot(np.diff(rl[:, 1]), np.diff(rl[:, 2])))]
    k_start = int(np.argmin(np.hypot(rl[:, 1] - xs, rl[:, 2] - ys)))
    for k, n in enumerate(names):
        target = rl_s[k_start] - 2.75 * k
        kk = int(np.argmin(np.abs(rl_s - (target % rl_s[-1]))))
        x, y, yaw = float(rl[kk, 1]), float(rl[kk, 2]), float(rl[kk, 4])
        z = terrain(x, y)
        grid.append(car_sdf(n, x, y, z + clr, yaw, cols[(k + 1) % 4] if n != "ego" else cols[0],
                            cameras=(n == "ego"), lidar=a.lidar and n == "ego"))
        grid_phys.append(car_sdf(n, x, y, z + clr, yaw, cols[(k + 1) % 4] if n != "ego" else cols[0], cameras=False))
    phys = car_sdf("ego", *tt_pose, cols[0], cameras=False)
    gc = (float(center[:, 0].mean()), float(center[:, 1].min()) - 14.0)
    for suffix, cars, names_, cams in (("", [tt], ["ego"], True), ("_race4", grid, names, True), ("_physics", [phys], ["ego"], False),
                                      ("_race4_physics", grid_phys, names, False)):
        with open(os.path.join(wdir, f"{a.track}{suffix}.sdf"), "w") as f:
            f.write(world_sdf(a.track, cars, cameras=cams, gui_center=gc))
        with open(os.path.join(wdir, f"{a.track}{suffix}_bridge.yaml"), "w") as f:
            f.write(bridge_yaml(names_, cameras=cams))
    print("worlds written to", wdir)


if __name__ == "__main__":
    main()
