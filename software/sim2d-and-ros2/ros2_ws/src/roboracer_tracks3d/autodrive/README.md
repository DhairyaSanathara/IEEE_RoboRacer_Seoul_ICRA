# RoboRacer GP for AutoDRIVE (Unity)

AutoDRIVE (autodrive-ecosystem.github.io) is a Unity simulator; its RoboRacer / F1TENTH scenes are Unity scenes
with the track mesh baked in (`Assets/Scenes/RoboRacer - Sim Racing*.unity`, tracks under
`Assets/Models/Infrastructure/F1TENTH Tracks/`, Unity 2022.3.52f1). The released simulator builds (Docker
`autodriveecosystem/autodrive_roboracer_sim`, tags `2026-icra-*`) load only the organisers' tracks, so a new track
needs the Unity editor and the AutoDRIVE source (branch `AutoDRIVE-Simulator` of github.com/AutoDRIVE-Ecosystem/AutoDRIVE).
That cannot run in our cloud workspace (no Unity editor, no GPU), so this folder is the export, not a finished
AutoDRIVE scene. It has not been opened in Unity yet.

| File | What |
|---|---|
| `rr3d_gp_unity.obj` + `.mtl` | whole track, metres, Y-up, one object per material (carpet, turf, ramp, kerbs, barriers, line, gates). Written so that Unity's OBJ importer (which mirrors X) lands it in Unity coordinates (x = -y_ros, y = z_ros, z = x_ros) |
| `rr3d_gp_waypoints_unity.csv` | racing line in the same Unity coordinates + planned speed |
| `rr3d_gp_zup.obj` + `.mtl` | the same mesh Z-up in ROS coordinates (Blender, MeshLab, Isaac Sim, the organisers' Isaac sim) |

## Steps (on a PC with Unity 2022.3.52f1, about an hour)

1. Clone the simulator source: `git clone -b AutoDRIVE-Simulator https://github.com/AutoDRIVE-Ecosystem/AutoDRIVE.git`
   and open the folder in Unity Hub with editor 2022.3.52f1.
2. Copy `rr3d_gp_unity.obj` and `.mtl` into `Assets/Models/Infrastructure/F1TENTH Tracks/`.
3. Open `Assets/Scenes/RoboRacer - Sim Racing - Explore.unity`, save it as `RoboRacer - GP Training.unity`.
4. Disable the existing track object, drag `rr3d_gp_unity` into the scene at position 0,0,0, rotation 0,0,0, scale 1.
5. Select the imported children and add a **Mesh Collider** to each (carpet, turf, ramp, kerb_*, wall_*). For turf
   give its collider a Physic Material with friction 0.6 (carpet 0.9) if the vehicle uses Unity friction.
6. Move the RoboRacer vehicle to the start: Unity position (-0.795, 0.05, -1.50) (= ROS x -1.50, y 0.795), facing +Z.
7. Play: check the car sits on the surface and the barriers stop it; then File > Build for your OS, or run from the editor
   with the AutoDRIVE devkit (same topics as the competition build).
8. If the track appears mirrored, scale X by -1 on the parent object (importer behaviour differs between Unity versions).
