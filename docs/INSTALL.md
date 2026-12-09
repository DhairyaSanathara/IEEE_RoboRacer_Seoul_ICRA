# Applications we need, and how to install them

## The short answer

| # | Application | Version | Why we need it | Required? |
|---|---|---|---|---|
| 1 | **Ubuntu** | 24.04 LTS | ROS 2 and Gazebo are built for Ubuntu; the real car's Jetson runs Ubuntu too | Yes |
| 2 | **ROS 2** | Jazzy Jalisco (LTS to 2029) | the robot software framework: every sensor, planner and motor driver is a ROS 2 node | Yes |
| 3 | **Gazebo** | Harmonic (gz-sim 8, LTS) | 3D physics simulator: car, tracks, LiDAR, camera, IMU | Yes |
| 4 | **ros_gz** (bridge) | Jazzy package | connects Gazebo topics to ROS 2 topics | Yes |
| 5 | **RViz 2** | comes with ROS 2 desktop | see what the car sees: LiDAR, planned path, map, camera | Yes |
| 6 | **Python 3** + numpy, scipy, Pillow, matplotlib | Ubuntu default (3.12) | our planning, control, ML and test code | Yes |
| 7 | **colcon, rosdep** (`ros-dev-tools`) | | build the ROS 2 workspace and install dependencies | Yes |
| 8 | **Git + GitHub** | | version control for the team's code | Yes |
| 9 | **VS Code** (+ Python and ROS extensions) | latest | code editor | Recommended |
| 10 | **slam_toolbox** | Jazzy package | build a map of the real track from LiDAR (we will need this at the event) | Recommended |
| 11 | **f1tenth_gym_ros** | official RoboRacer 2D sim | the organisers' own simulator; our nodes use the same topics, so we can cross-check | Optional |
| 12 | **AutoDRIVE Simulator** | latest | used for the official RoboRacer Sim Racing League | Optional (only if we enter the sim league) |
| 13 | **Foxglove** | latest | nicer web-based alternative to RViz for logs/bags | Optional |
| 14 | **PyTorch + stable-baselines3** | latest CPU/GPU | only for the reinforcement-learning step later; the imitation-learning driver needs numpy only | Later |

**Laptop:** 16 GB RAM, 4+ CPU cores, ~40 GB free disk. An NVIDIA GPU makes Gazebo's GPU LiDAR and
camera smooth; integrated graphics work but slower (use `gui:=false` and RViz if it lags).

**Which operating system is on the laptop?**
- **Linux (Ubuntu 24.04):** perfect, run `scripts/install_ubuntu24.sh`.
- **Windows:** best is a dual-boot with Ubuntu 24.04 (full speed, GPU works). Second best is WSL2
  (Windows Subsystem for Linux) with Ubuntu 24.04: everything installs the same way and Gazebo's
  window shows through WSLg, but 3D is slower.
- **macOS:** ROS 2 + Gazebo are not supported natively. Use an Ubuntu 24.04 VM (UTM on Apple
  Silicon, slow 3D) or a team member's Linux machine. The 2D test sim (`tools/evaluate.py`) runs on
  macOS directly.

## Step by step (Ubuntu 24.04)

The script `scripts/install_ubuntu24.sh` does all of this. Manual version:

```bash
# 1. base tools + locale
sudo apt update && sudo apt install -y locales software-properties-common curl git python3-pip
sudo locale-gen en_US en_US.UTF-8 && sudo update-locale LC_ALL=en_US.UTF-8 LANG=en_US.UTF-8
sudo add-apt-repository -y universe

# 2. ROS 2 apt source (official method)
export ROS_APT_SOURCE_VERSION=$(curl -s https://api.github.com/repos/ros-infrastructure/ros-apt-source/releases/latest | grep -F "tag_name" | awk -F\" '{print $4}')
curl -L -o /tmp/ros2-apt-source.deb "https://github.com/ros-infrastructure/ros-apt-source/releases/download/${ROS_APT_SOURCE_VERSION}/ros2-apt-source_${ROS_APT_SOURCE_VERSION}.$(. /etc/os-release && echo $VERSION_CODENAME)_all.deb"
sudo dpkg -i /tmp/ros2-apt-source.deb
sudo apt update && sudo apt upgrade -y

# 3. ROS 2 Jazzy + Gazebo Harmonic (ros-jazzy-ros-gz pulls in Gazebo Harmonic) + racing packages
sudo apt install -y ros-jazzy-desktop ros-dev-tools ros-jazzy-ros-gz ros-jazzy-ackermann-msgs \
  ros-jazzy-teleop-twist-keyboard ros-jazzy-slam-toolbox ros-jazzy-nav2-map-server \
  python3-scipy python3-numpy python3-pil python3-matplotlib python3-yaml python3-pytest

# 4. rosdep
sudo rosdep init; rosdep update

# 5. build our workspace
source /opt/ros/jazzy/setup.bash
python3 tools/make_tracks.py
cd ros2_ws && colcon build --symlink-install && source install/setup.bash

# 6. run
ros2 launch roboracer_gazebo sim.launch.py
```

Check it worked: `gz sim --version` prints 8.x, `ros2 topic list` (while the sim runs) shows
`/ego/scan`, `/ego/odom`, `/ego/drive`, `/ego/camera/image_raw`, `/ego/imu`.

## Optional: the official RoboRacer 2D simulator (f1tenth_gym_ros)

It is ROS 2 Humble based and easiest through Docker:
```bash
git clone https://github.com/f1tenth/f1tenth_gym_ros && cd f1tenth_gym_ros
docker compose up      # see its README for the NVIDIA / noVNC variants
```
Point its `config/sim.yaml` `map_path` at one of our `ros2_ws/src/roboracer_gazebo/tracks/<track>/<track>_map`
files and run our `driver` node with `scan`/`odom`/`drive` remapped to its topics (`/scan`,
`/ego_racecar/odom`, `/drive`).

## Common problems

| symptom | fix |
|---|---|
| Gazebo window black / very slow | install the proprietary NVIDIA driver (`sudo ubuntu-drivers autoinstall`), or run `gui:=false` and watch in RViz |
| `/ego/scan` has no data | GPU LiDAR needs OpenGL 3.3+; in a VM change `<render_engine>ogre2</render_engine>` to `ogre` in `tools/gazebo_world.py` and regenerate |
| car does not move | check `ros2 topic echo /ego/drive`; the driver waits ~3 s for Gazebo; `speed_scale` > 0 |
| `package 'roboracer_gazebo' not found` | `source ros2_ws/install/setup.bash` in every new terminal (the installer adds it to `~/.bashrc`) |
