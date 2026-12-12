# LiDAR: advantages, disadvantages, and how not to miss anything

Answered 11 Dec 2026 in the project chat (Sd asked: "what is the advantage and disadvantage of using LiDAR, and what can we do so we don't miss anything?").

## Advantages of LiDAR
- Accurate, fast distances to walls and cars (about 40 Hz, cm-level), in any lighting.
- The proven route: 22 of 29 cars at ICRA 2026 ran a Hokuyo, and the mature F1TENTH code (particle filter localisation, gap-follow, overtaking) is built around it.
- Needs little compute compared to vision.

## Disadvantages for ICRA 2027
- A 2D LiDAR scans one flat plane. On ramps and waves it sees the slope as a wall, or looks over obstacles. That is why the organisers' own 2027 car swaps the LiDAR for a depth camera.
- Expensive: a Hokuyo is roughly Rs 1.5 to 2.5 lakh, a big part of the ~$5,000 cost cap.
- No colour, so it can't tell grass or turf from track, or a car from a barrier.
- A 3D LiDAR fixes the ramp problem but is heavier, costlier and needs much more compute.

## If you don't want to miss anything
- Make the camera (stereo depth + IMU) the main sensor for localisation and the 3D track.
- Add one cheap 2D LiDAR (RPLidar or LD19, about Rs 8 to 25k), mounted flat and used only as a safety layer for wall and car distances on flat sections. Ignore it on ramps using IMU pitch.
- Keep ultrasonics for close-range sides and rear.
- The rules allow LiDAR (<= 40 Hz, >= 0.125 deg), so this is legal. Keep the 12 x 12 cm signature box either way.

**Recommendation:** camera-first, with a cheap LiDAR as backup rather than a Hokuyo.

**What happened next:** the team lead's report (same day) set the architecture to camera-only for now, with space, power and wiring reserved for a LiDAR. See CAD rev B/C/D in `cad/05_rr27-own-chassis/`.
