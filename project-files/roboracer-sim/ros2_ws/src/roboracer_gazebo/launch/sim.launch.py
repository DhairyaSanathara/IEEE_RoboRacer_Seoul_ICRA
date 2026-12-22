"""One command to race in Gazebo.

    ros2 launch roboracer_gazebo sim.launch.py                                  # time trial, rr_hall_a
    ros2 launch roboracer_gazebo sim.launch.py track:=rr_technical scenario:=race  # 1v1 vs a slower car
    ros2 launch roboracer_gazebo sim.launch.py scenario:=obstacles mode:=race_stack
    ros2 launch roboracer_gazebo sim.launch.py mode:=gap_follow                   # map-free reactive driver
    ros2 launch roboracer_gazebo sim.launch.py mode:=ml model_path:=/abs/path/bc_policy.npz
    ros2 launch roboracer_gazebo sim.launch.py autodrive:=false                   # drive yourself (teleop)

scenario: time_trial | race (1v1) | race2 (1v2) | obstacles
"""
import os

from ament_index_python.packages import get_package_share_directory
from launch import LaunchDescription
from launch.actions import DeclareLaunchArgument, IncludeLaunchDescription, OpaqueFunction, TimerAction
from launch.conditions import IfCondition
from launch.launch_description_sources import PythonLaunchDescriptionSource
from launch.substitutions import LaunchConfiguration
from launch_ros.actions import Node

SUFFIX = {"time_trial": "", "race": "_race", "race2": "_race2", "obstacles": "_obstacles"}
CARS = {"time_trial": ["ego"], "race": ["ego", "opp1"], "race2": ["ego", "opp1", "opp2"], "obstacles": ["ego"]}
# sensor mounts (from the chassis CAD, rear-axle frame) -> static TFs
MOUNTS = {"laser": (0.302, 0.0, 0.133), "camera": (0.319, 0.0, 0.1795), "imu": (0.058, 0.0, 0.091)}


def setup(context):
    share = get_package_share_directory("roboracer_gazebo")
    lc = lambda n: LaunchConfiguration(n).perform(context)
    track, scenario, mode = lc("track"), lc("scenario"), lc("mode")
    world = os.path.join(share, "worlds", f"{track}{SUFFIX[scenario]}.sdf")
    bridge = os.path.join(share, "worlds", f"{track}{SUFFIX[scenario]}_bridge.yaml")
    track_dir = os.path.join(share, "tracks")
    cars = CARS[scenario]
    gui = lc("gui") == "true"
    actions = [
        IncludeLaunchDescription(
            PythonLaunchDescriptionSource(os.path.join(get_package_share_directory("ros_gz_sim"), "launch", "gz_sim.launch.py")),
            launch_arguments={"gz_args": f"-r {'' if gui else '-s '}{world}", "on_exit_shutdown": "true"}.items()),
        Node(package="ros_gz_bridge", executable="parameter_bridge", name="gz_bridge", output="screen",
             parameters=[{"config_file": bridge, "use_sim_time": True}]),
        Node(package="roboracer_autonomy", executable="race_monitor", output="screen",
             parameters=[{"track_dir": track_dir, "track": track, "cars": cars, "use_sim_time": True}]),
    ]
    for i, car in enumerate(cars):
        for frame, (x, y, z) in MOUNTS.items():
            actions.append(Node(package="tf2_ros", executable="static_transform_publisher", name=f"{car}_{frame}_tf",
                                arguments=["--x", str(x), "--y", str(y), "--z", str(z),
                                           "--frame-id", f"{car}/base_link", "--child-frame-id", f"{car}/{frame}"]))
        actions.append(Node(package="roboracer_autonomy", executable="ackermann_to_twist", namespace=car,
                            parameters=[{"use_sim_time": True}]))
        is_ego = car == "ego"
        if is_ego and lc("autodrive") != "true":
            continue
        params = {"use_sim_time": True, "track_dir": track_dir, "track": track,
                  "mode": mode if is_ego else "pure_pursuit",
                  "speed_scale": float(lc("speed_scale")) if is_ego else float(lc("opp_speed")) - 0.05 * (i - 1),
                  "model_path": lc("model_path")}
        # give the drivers 3 s for Gazebo + bridge to come up
        actions.append(TimerAction(period=3.0, actions=[
            Node(package="roboracer_autonomy", executable="driver", namespace=car, name="driver",
                 output="screen", parameters=[params])]))
    actions.append(Node(package="rviz2", executable="rviz2", arguments=["-d", os.path.join(share, "rviz", "roboracer.rviz")],
                        parameters=[{"use_sim_time": True}], condition=IfCondition(LaunchConfiguration("rviz"))))
    return actions


def generate_launch_description():
    args = [
        DeclareLaunchArgument("track", default_value="rr_hall_a"),
        DeclareLaunchArgument("scenario", default_value="time_trial", choices=list(SUFFIX)),
        DeclareLaunchArgument("mode", default_value="race_stack",
                              choices=["race_stack", "pure_pursuit", "gap_follow", "ml"]),
        DeclareLaunchArgument("speed_scale", default_value="1.0"),
        DeclareLaunchArgument("opp_speed", default_value="0.65"),
        DeclareLaunchArgument("model_path", default_value=""),
        DeclareLaunchArgument("autodrive", default_value="true"),
        DeclareLaunchArgument("gui", default_value="true"),
        DeclareLaunchArgument("rviz", default_value="true"),
    ]
    return LaunchDescription(args + [OpaqueFunction(function=setup)])
