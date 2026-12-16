"""RoboRacer GP 3D training circuit in Gazebo Harmonic, one command.

    export RR_SIM3D_PATH=~/IEEE_RoboRacer_Seoul_ICRA/software/sim3d      # the 3D race stack (once)
    ros2 launch roboracer_tracks3d gp.launch.py                          # time trial, our stack drives
    ros2 launch roboracer_tracks3d gp.launch.py scenario:=race4          # 4 cars, we start last
    ros2 launch roboracer_tracks3d gp.launch.py driver:=none             # drive it yourself: publish /ego/cmd_vel
    ros2 launch roboracer_tracks3d gp.launch.py cameras:=false gui:=false  # fast headless physics only (training)

Args: scenario time_trial|race4, driver stack3d|none, pace (ego speed scale), rival_pace (fastest rival),
      cameras true|false, gui true|false, sim3d_path.
Lap times: watch the terminal ([ego] lap 1: ...), or `ros2 topic echo /race/lap_times`.
"""
import os

from ament_index_python.packages import get_package_share_directory
from launch import LaunchDescription
from launch.actions import DeclareLaunchArgument, IncludeLaunchDescription, OpaqueFunction, SetEnvironmentVariable
from launch.launch_description_sources import PythonLaunchDescriptionSource
from launch.substitutions import LaunchConfiguration
from launch_ros.actions import Node

CARS = {"time_trial": ["ego"], "race4": ["opp1", "opp2", "opp3", "ego"]}
# camera mounts (base_link = ground under the rear axle) -> static TFs, same numbers as world_gen.py
MOUNTS = {"front_camera_link": (0.36, 0.0, 0.211, 0.0), "rear_camera_link": (-0.17, 0.0, 0.230, 3.14159), "imu": (0.10, 0.0, 0.09, 0.0)}


def setup(context):
    share = get_package_share_directory("roboracer_tracks3d")
    lc = lambda n: LaunchConfiguration(n).perform(context)
    track, scenario = lc("track"), lc("scenario")
    cams = lc("cameras") == "true"
    suffix = {"time_trial": "", "race4": "_race4"}[scenario] + ("" if cams else "_physics")
    world = os.path.join(share, "worlds", f"{track}{suffix}.sdf")
    bridge = os.path.join(share, "worlds", f"{track}{suffix}_bridge.yaml")
    gui = lc("gui") == "true"
    cars = CARS[scenario]
    models = os.path.join(share, "models")
    actions = [
        SetEnvironmentVariable("GZ_SIM_RESOURCE_PATH", models + os.pathsep + os.environ.get("GZ_SIM_RESOURCE_PATH", "")),
        IncludeLaunchDescription(
            PythonLaunchDescriptionSource(os.path.join(get_package_share_directory("ros_gz_sim"), "launch", "gz_sim.launch.py")),
            launch_arguments={"gz_args": f"-r {'' if gui else '-s '}{world}", "on_exit_shutdown": "true"}.items()),
        Node(package="ros_gz_bridge", executable="parameter_bridge", name="gz_bridge", output="screen",
             parameters=[{"config_file": bridge, "use_sim_time": True}]),
        Node(package="roboracer_tracks3d", executable="gate_timer", output="screen",
             parameters=[{"track_dir": os.path.join(share, "tracks"), "track": track, "cars": cars, "use_sim_time": True}]),
    ]
    rival_pace = float(lc("rival_pace"))
    for i, car in enumerate(cars):
        for frame, (x, y, z, yaw) in MOUNTS.items():
            actions.append(Node(package="tf2_ros", executable="static_transform_publisher", name=f"{car}_{frame}_tf",
                                arguments=["--x", str(x), "--y", str(y), "--z", str(z), "--yaw", str(yaw),
                                           "--frame-id", f"{car}/base_link", "--child-frame-id", f"{car}/{frame}"]))
        is_ego = car == "ego"
        if lc("driver") != "stack3d" and is_ego:
            continue
        pace = float(lc("pace")) if is_ego else rival_pace - 0.10 * i
        actions.append(Node(package="roboracer_tracks3d", executable="stack3d_driver", namespace=car, name="driver",
                            output="screen",
                            parameters=[{"use_sim_time": True, "track": track, "sim3d_path": lc("sim3d_path"), "pace": pace,
                                         "overtake": is_ego, "others": [c for c in cars if c != car] or [""]}]))
    return actions


def generate_launch_description():
    args = [
        DeclareLaunchArgument("track", default_value="rr3d_gp"),
        DeclareLaunchArgument("scenario", default_value="time_trial", choices=list(CARS)),
        DeclareLaunchArgument("driver", default_value="stack3d", choices=["stack3d", "none"]),
        DeclareLaunchArgument("pace", default_value="1.0"),
        DeclareLaunchArgument("rival_pace", default_value="0.85"),
        DeclareLaunchArgument("cameras", default_value="true"),
        DeclareLaunchArgument("gui", default_value="true"),
        DeclareLaunchArgument("sim3d_path", default_value=os.environ.get("RR_SIM3D_PATH", "")),
    ]
    return LaunchDescription(args + [OpaqueFunction(function=setup)])
