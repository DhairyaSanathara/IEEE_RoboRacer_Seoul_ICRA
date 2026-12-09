# Software

| Folder | What it is |
|---|---|
| `sim2d-and-ros2/` | ROS 2 Jazzy + Gazebo Harmonic workspace (`ros2_ws/`), fast 2D race sim, race stack, ML driver and its training tools. Race-proofed version of 11 Nov 2026. LiDAR-based, now used as the code base. Install: `scripts/install_ubuntu24.sh`, `docs/INSTALL.md` |
| `sim3d/` | 3D-terrain sim, terrain-aware stack and learned driver for the 3D off-road race (12 Nov 2026) |

Gazebo fixes made on Sd's laptop (lidar visual name clash, node_runner shutdown, `timers` rename, `set +u` in the install script) are **not yet** in this copy. Merge them from the laptop; don't overwrite either side.

Before changing driving code, run `python3 tools/evaluate.py --suite all --gate` in `sim2d-and-ros2/` and compare before/after.

Videos of both sims are in [`../media/`](../media/).
