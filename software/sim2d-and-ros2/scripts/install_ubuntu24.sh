#!/usr/bin/env bash
# One-shot setup for Ubuntu 24.04: ROS 2 Jazzy + Gazebo Harmonic + everything this repo needs.
# Run from the repo root:   bash scripts/install_ubuntu24.sh
# Takes ~20-40 min and ~6 GB. Safe to re-run.
set -euo pipefail

if [ "$(. /etc/os-release && echo "$VERSION_ID")" != "24.04" ]; then
  echo "This script is for Ubuntu 24.04 (ROS 2 Jazzy). See docs/INSTALL.md for other setups." >&2
  exit 1
fi

echo "== 1/5 locale + base tools"
sudo apt update
sudo apt install -y locales software-properties-common curl git python3-pip python3-venv
sudo locale-gen en_US en_US.UTF-8
sudo update-locale LC_ALL=en_US.UTF-8 LANG=en_US.UTF-8
sudo add-apt-repository -y universe

echo "== 2/5 ROS 2 apt source (official ros2-apt-source package)"
if ! dpkg -s ros2-apt-source >/dev/null 2>&1; then
  V=$(curl -s https://api.github.com/repos/ros-infrastructure/ros-apt-source/releases/latest | grep -F '"tag_name"' | awk -F'"' '{print $4}')
  curl -L -o /tmp/ros2-apt-source.deb \
    "https://github.com/ros-infrastructure/ros-apt-source/releases/download/${V}/ros2-apt-source_${V}.$(. /etc/os-release && echo "$VERSION_CODENAME")_all.deb"
  sudo dpkg -i /tmp/ros2-apt-source.deb
fi
sudo apt update
sudo apt upgrade -y

echo "== 3/5 ROS 2 Jazzy desktop + Gazebo Harmonic (via ros_gz) + racing packages"
sudo apt install -y \
  ros-jazzy-desktop ros-dev-tools \
  ros-jazzy-ros-gz \
  ros-jazzy-ackermann-msgs \
  ros-jazzy-teleop-twist-keyboard \
  ros-jazzy-slam-toolbox \
  ros-jazzy-nav2-map-server ros-jazzy-nav2-lifecycle-manager \
  ros-jazzy-tf2-tools \
  python3-scipy python3-numpy python3-pil python3-matplotlib python3-yaml python3-pytest

echo "== 4/5 rosdep"
sudo rosdep init 2>/dev/null || true
rosdep update

echo "== 5/5 build this workspace"
source /opt/ros/jazzy/setup.bash
python3 tools/make_tracks.py
cd ros2_ws
rosdep install --from-paths src --ignore-src -y || true
colcon build --symlink-install
cd ..
LINE="source $(pwd)/ros2_ws/install/setup.bash"
grep -qxF "source /opt/ros/jazzy/setup.bash" ~/.bashrc || echo "source /opt/ros/jazzy/setup.bash" >> ~/.bashrc
grep -qxF "$LINE" ~/.bashrc || echo "$LINE" >> ~/.bashrc

echo
echo "Done. Open a NEW terminal and run:"
echo "  ros2 launch roboracer_gazebo sim.launch.py"
