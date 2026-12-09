"""Fast 3D (terrain) multi-car race simulator. No ROS, no GPU: runs on a laptop CPU.

What it models that the old flat 2D sim did not:
  * dynamic single-track car (lateral slip, yaw dynamics, saturating tyres, friction circle)
  * slopes: gravity along and across the car, pitch and roll from the terrain
  * vertical dynamics: normal force rises in dips and falls on crests; when it reaches zero the
    car is AIRBORNE (no steering, no drive, ballistic flight) until it lands; hard landings crash
  * grip that changes with the surface (carpet / turf / gravel / grass) and with the normal force
  * roll-over, cliffs (ramp faces and ramp sides), walls or open grass borders
  * many cars at once
  * camera-style sensing: a forward elevation + drivable patch with range-dependent noise,
    field-of-view limit and occlusion behind crests, and noisy/drifting visual-inertial pose

It is NOT Isaac Sim: one rigid body per car, no suspension travel, no pitch rotation in the air.
Use it for thousands of laps of tuning / training, then confirm in the organisers' Isaac Sim.
"""
from __future__ import annotations

from dataclasses import dataclass

import numpy as np

from .terrain import Terrain, njit, sample_one

G = 9.81


@dataclass
class CarParams:
    name: str = "offroad10"
    wheelbase: float = 0.325        # from roboracer_offroad.usd
    track_w: float = 0.255
    width: float = 0.33             # outside of tyres
    length: float = 0.52
    wheel_r: float = 0.055
    h_cg: float = 0.085
    max_steer: float = 0.40         # organiser sim: max_steer_rad 0.4
    max_speed: float = 8.0
    a_max: float = 6.0              # motor limit m/s^2
    b_max: float = 8.0
    steer_rate: float = 3.2         # rad/s
    speed_tau: float = 0.10         # speed loop lag s
    c_alpha: float = 9.0            # tyre: lateral force saturates like tanh(c_alpha * slip)
    c_rr: float = 0.03              # rolling resistance (x normal accel)
    v_impact_max: float = 3.2       # m/s vertical landing speed that breaks the car (about 0.5 m free drop)
    cam_x: float = 0.25             # camera ahead of the rear axle
    cam_h: float = 0.22             # camera above ground
    fov: float = np.radians(110)    # ZED X Mini 2.2 mm horizontal field of view
    sense_range: float = 6.0


def max_params() -> CarParams:      # 1/5-scale RoboRacer-Max (roboracer_max.usd)
    return CarParams(name="max5", wheelbase=0.48, track_w=0.44, width=0.56, length=0.76, wheel_r=0.10, h_cg=0.16,
                     max_speed=10.0, a_max=5.0, b_max=7.0, steer_rate=2.6, speed_tau=0.14, c_alpha=8.0,
                     v_impact_max=3.4, cam_x=0.40, cam_h=0.42, fov=np.radians(360), sense_range=10.0)


CARS = {"offroad10": CarParams, "max5": max_params}

# state vector indices
X, Y, YAW, VX, VY, R, STEER, Z, VZ, AIR, NF, PITCH, ROLL, AX, STATUS, AIRT, IMPACT, HP = range(18)
OK, CRASH_WALL, CRASH_CAR, CRASH_LANDING, CRASH_CLIFF, CRASH_ROLL, OFF_COURSE = range(7)
STATUS_NAMES = ["ok", "hit wall", "hit car", "hard landing", "cliff / ramp face", "rolled over", "left the course"]


def car_vec(p: CarParams):
    return np.array([p.wheelbase, p.track_w, p.h_cg, p.max_steer, p.a_max, p.b_max, p.steer_rate, p.speed_tau,
                     p.c_alpha, p.c_rr, p.v_impact_max, p.width, p.max_speed, p.wheel_r], float)


@njit(cache=True)
def step_car(st, steer_cmd, speed_cmd, cp, maps, x0, y0, res, mu_scale, dt):
    """Advance one car by dt. st is modified in place."""
    L, tw, hcg, max_steer, a_max, b_max, steer_rate, tau, c_al, c_rr, v_imp_max = cp[0], cp[1], cp[2], cp[3], cp[4], cp[5], cp[6], cp[7], cp[8], cp[9], cp[10]
    if st[STATUS] != 0:
        st[VX] = 0.0
        st[VY] = 0.0
        st[R] = 0.0
        return
    lf = 0.5 * L
    lr = 0.5 * L
    m = np.empty(8, np.float32)
    cy = np.cos(st[YAW])
    sy = np.sin(st[YAW])
    cgx = st[X] + lr * cy          # state x,y = rear axle (same convention as the 2D stack); dynamics at the CG
    cgy = st[Y] + lr * sy
    sample_one(maps, x0, y0, res, cgx, cgy, m)
    h, gx, gy, hxx, hxy, hyy, mu = m[0], m[1], m[2], m[3], m[4], m[5], m[6] * mu_scale
    fx = st[X] + L * cy
    fy = st[Y] + L * sy
    sample_one(maps, x0, y0, res, fx, fy, m)
    h_f = m[0]
    wr = cp[13]
    sample_one(maps, x0, y0, res, fx + wr * cy, fy + wr * sy, m)
    step_up = m[0] - h_f            # rise within one wheel radius ahead of the front wheels
    gs = gx * cy + gy * sy          # slope along the car
    gl = -gx * sy + gy * cy         # slope across the car (left +)
    cosn = 1.0 / np.sqrt(1.0 + gs * gs + gl * gl)
    ux = st[VX] * cy - st[VY] * sy  # ground velocity, world
    uy = st[VX] * sy + st[VY] * cy
    az_req = ux * ux * hxx + 2 * ux * uy * hxy + uy * uy * hyy    # vertical accel needed to follow the ground
    vz_ground = (h - st[HP]) / dt      # how fast the ground under the car rises (measured along the trajectory)
    st[HP] = h
    # steering servo always moves
    d = steer_cmd
    if d > max_steer:
        d = max_steer
    if d < -max_steer:
        d = -max_steer
    ds = d - st[STEER]
    lim = steer_rate * dt
    if ds > lim:
        ds = lim
    if ds < -lim:
        ds = -lim
    st[STEER] += ds
    st[PITCH] = np.arctan(gs)
    st[ROLL] = np.arctan(gl)
    # ---------------- vertical motion: the body cannot fall faster than gravity allows
    vz_ff = st[VZ] - G * dt
    z_ff = st[Z] + vz_ff * dt
    if z_ff > h + 0.015 and (st[VX] > 0.8 or st[AIR] > 0.5):      # wheels off the ground: ballistic flight
        if st[AIR] < 0.5:
            st[AIRT] = 0.0
        st[AIR] = 1.0
        st[VZ] = vz_ff
        st[Z] = z_ff
        st[X] += ux * dt
        st[Y] += uy * dt
        st[YAW] += st[R] * dt
        st[AIRT] += dt
        st[NF] = 0.0
        st[AX] = 0.0
        return
    if st[AIR] > 0.5:               # touch-down
        pen = h - z_ff
        v_imp = vz_ground - vz_ff
        st[IMPACT] = v_imp
        st[AIR] = 0.0
        if st[AIRT] > 0.06:
            if pen > 0.10:
                st[STATUS] = 4      # flew into a ramp face
            elif v_imp > v_imp_max:
                st[STATUS] = 3
            loss = 0.06 * v_imp
            if loss > 0.5:
                loss = 0.5
            if loss > 0:
                st[VX] *= (1.0 - loss)
    if z_ff > h:                    # ground falling away, wheels still reach it (suspension droop)
        st[Z] = z_ff
        st[VZ] = vz_ff
    else:
        st[Z] = h
        st[VZ] = vz_ground
    n_raw = (G + az_req) * cosn
    if n_raw < 0.0:
        n_raw = 0.0
    if n_raw > 4 * G:
        n_raw = 4 * G
    a_f = dt / 0.03                 # suspension: load changes reach the tyres over ~30 ms
    if a_f > 1:
        a_f = 1.0
    st[NF] += (n_raw - st[NF]) * a_f
    n = st[NF]
    if step_up > wr or gl * gl > 1.2 * 1.2:   # a step taller than the wheel radius (ramp face), or the side of a ramp
        st[STATUS] = 4
        return
    # longitudinal
    a_cmd = (speed_cmd - st[VX]) / tau
    if a_cmd > a_max:
        a_cmd = a_max
    if a_cmd < -b_max:
        a_cmd = -b_max
    cap = mu * n
    if a_cmd > cap:
        a_cmd = cap
    if a_cmd < -cap:
        a_cmd = -cap
    used = a_cmd / cap if cap > 1e-6 else 1.0
    lat_cap = np.sqrt(max(0.0, 1.0 - used * used))
    if lat_cap < 0.25:
        lat_cap = 0.25
    vx = st[VX]
    vy = st[VY]
    r = st[R]
    dlt = st[STEER]
    vxe = vx if vx > 0.6 else 0.6
    alf = dlt - np.arctan2(vy + lf * r, vxe)
    alr = -np.arctan2(vy - lr * r, vxe)
    fzf = n * lr / L - a_cmd * hcg / L
    fzr = n * lf / L + a_cmd * hcg / L
    if fzf < 0:
        fzf = 0.0
    if fzr < 0:
        fzr = 0.0
    fyf = mu * fzf * lat_cap * np.tanh(c_al * alf)
    fyr = mu * fzr * lat_cap * np.tanh(c_al * alr)
    drag = c_rr * n * (1.0 if vx > 0 else -1.0) + 0.02 * vx
    ax = a_cmd - fyf * np.sin(dlt) + vy * r - G * gs * cosn - drag
    ay = fyf * np.cos(dlt) + fyr - vx * r - G * gl * cosn
    rdot = (lf * fyf * np.cos(dlt) - lr * fyr) / (lf * lr)
    vx_new = vx + ax * dt
    if speed_cmd >= 0 and vx_new < 0 and vx >= 0:
        vx_new = 0.0
    if vx_new < -1.5:
        vx_new = -1.5
    vy += ay * dt
    r += rdot * dt
    if abs(vx_new) < 1.2:                     # low speed: blend to the kinematic model (tyre model is singular at v=0)
        w = abs(vx_new) / 1.2
        vy = w * vy
        r = w * r + (1 - w) * vx_new * np.tan(dlt) / L
    # roll-over: lateral tyre force about the outer wheels vs normal force
    if abs(fyf + fyr + 0.0) * hcg > n * 0.5 * tw + 1e-9 and n > 0.5 and abs(vx) > 1.0:
        st[STATUS] = 5
        return
    st[VX] = vx_new
    st[VY] = vy
    st[R] = r
    st[AX] = ax
    # the rear axle moves with the body: v_rear = v_cg - r x lr
    st[YAW] += r * dt
    st[X] += (vx_new * cy - (vy - lr * r) * sy) * dt
    st[Y] += (vx_new * sy + (vy - lr * r) * cy) * dt


@njit(cache=True)
def elevation_patch(maps, x0, y0, res, cx, cy, cyaw, cz, cam_x, cam_h, fov, rng_max, gx0, gdx, nx, gy0, gdy, ny,
                    others, oth_r, oth_h, out_h, out_d, out_v):
    """What a forward stereo camera + elevation mapping gives: height (relative to the car) and
    track/not-track for every cell of a car-frame grid; cells outside the field of view or hidden
    behind a crest are marked not visible. Other cars appear as raised blobs."""
    c = np.cos(cyaw)
    s = np.sin(cyaw)
    camx = cx + cam_x * c
    camy = cy + cam_x * s
    m = np.empty(8, np.float32)
    sample_one(maps, x0, y0, res, camx, camy, m)
    camz = m[0] + cam_h
    for i in range(nx):
        lx = gx0 + i * gdx
        for j in range(ny):
            ly = gy0 + j * gdy
            wx = cx + lx * c - ly * s
            wy = cy + lx * s + ly * c
            sample_one(maps, x0, y0, res, wx, wy, m)
            hz = m[0]
            for k in range(others.shape[0]):
                dd = (wx - others[k, 0]) ** 2 + (wy - others[k, 1]) ** 2
                if dd < oth_r * oth_r:
                    hz = m[0] + oth_h
            rx = lx - cam_x
            dist = np.sqrt(rx * rx + ly * ly)
            vis = 1.0
            if dist > rng_max or dist < 0.15:
                vis = 0.0
            elif fov < 6.0 and abs(np.arctan2(ly, rx)) > 0.5 * fov:
                vis = 0.0
            else:
                nstep = int(dist / 0.15) + 1
                for q in range(1, nstep):
                    f = q / nstep
                    px = camx + (wx - camx) * f
                    py = camy + (wy - camy) * f
                    sample_one(maps, x0, y0, res, px, py, m)
                    if m[0] > camz + (hz - camz) * f + 0.03:
                        vis = 0.0
                        break
            sample_one(maps, x0, y0, res, wx, wy, m)
            out_h[i, j] = hz - cz
            out_d[i, j] = 1.0 if m[7] > 0 else 0.0
            out_v[i, j] = vis


@dataclass
class Stress:
    """What is worse on the real car than in a clean sim (applied to the ego car only)."""
    name: str = "nominal"
    mu_scale: float = 1.0           # real grip / grip in the car's map
    pose_noise: float = 0.01        # m, visual-inertial jitter
    yaw_noise: float = 0.004        # rad
    pose_drift: float = 0.0         # m, slowly wandering bias (visual SLAM drift between loop closures)
    landing_kick: float = 0.0       # m, pose jump after every landing (camera shock / motion blur)
    elev_noise: float = 1.0         # multiplier on the stereo depth noise (sigma = 0.002 * range^2 m)
    frame_drop: float = 0.0         # fraction of camera frames lost (patch + detections missing)
    blur_after_landing: float = 0.0  # s without usable camera frames after a landing
    sense_delay: float = 0.0        # s
    act_delay: float = 0.0          # s
    v_noise: float = 0.0            # odometry speed gain error
    steer_bias: float = 0.0         # rad
    map_shift: float = 0.0          # m, features in the car's map are this far from where they really are
    map_height: float = 1.0         # height scale error of the car's map
    det_noise: float = 0.05         # m, opponent position noise


# car-frame perception grid (metres): 0.4..6.2 m ahead, +-2.0 m sideways, 0.2 m cells
GX0, GDX, NX = 0.4, 0.2, 30
GY0, GDY, NY = -2.0, 0.2, 21


class Sim3D:
    def __init__(self, terrain: Terrain, dt: float = 0.005, seed: int = 0, mu_scale: float = 1.0):
        self.ter, self.track, self.dt = terrain, terrain.track, dt
        self.rng = np.random.default_rng(seed)
        self.states: list[np.ndarray] = []
        self.params: list[CarParams] = []
        self.cvecs: list[np.ndarray] = []
        self.mu_scale = [] 
        self.default_mu_scale = mu_scale
        self.t = 0.0
        self.obstacles = np.zeros((0, 3))        # x, y, radius (boxes / stopped cars)
        self.off_time: list[float] = []
        self.proj_hint: list = []
        self.progress: list[float] = []          # metres driven along the track since start
        self._last_s: list[float] = []
        self.air_events: list[int] = []
        self.max_impact: list[float] = []

    # ------------------------------------------------------------ world
    def add_car(self, s: float = 0.0, d: float = 0.0, params: CarParams | None = None, v: float = 0.0, dyaw: float = 0.0):
        params = params or CarParams()
        x, y, yaw = self.track.pose_at(s, d)
        st = np.zeros(18)
        st[X], st[Y], st[YAW], st[VX] = x - 0.0, y, yaw + dyaw, v
        st[Z] = float(self.ter.height(x + 0.5 * params.wheelbase * np.cos(yaw + dyaw), y + 0.5 * params.wheelbase * np.sin(yaw + dyaw))[0])
        st[HP] = st[Z]
        st[NF] = G
        self.states.append(st)
        self.params.append(params)
        self.cvecs.append(car_vec(params))
        self.mu_scale.append(self.default_mu_scale)
        self.off_time.append(0.0)
        self.proj_hint.append(None)
        self.progress.append(0.0)
        self._last_s.append(self.track.project([x, y])[0])
        self.air_events.append(0)
        self.max_impact.append(0.0)
        return len(self.states) - 1

    def add_car_on(self, path_xy: np.ndarray, s_track: float, d_off: float = 0.0, params: CarParams | None = None, v: float = 0.0):
        """Place a car on a driving line (e.g. its raceline) at track position s_track, d_off metres left of the line."""
        cx, cy, _ = self.track.pose_at(s_track, 0.0)
        k = int(np.argmin(np.hypot(path_xy[:, 0] - cx, path_xy[:, 1] - cy)))
        s, d, _ = self.track.project(path_xy[k])
        return self.add_car(s, d + d_off, params, v)

    def add_obstacle(self, s: float, d: float, radius: float = 0.2):
        x, y, _ = self.track.pose_at(s, d)
        self.obstacles = np.vstack([self.obstacles, [x, y, radius]])

    def circles(self, i):
        st, p = self.states[i], self.params[i]
        offs = np.array([-0.05, p.wheelbase / 2, p.wheelbase + 0.07])
        return np.column_stack([st[X] + offs * np.cos(st[YAW]), st[Y] + offs * np.sin(st[YAW])])

    # ------------------------------------------------------------ stepping
    def step(self, commands, control_dt: float = 0.02):
        n = max(1, int(round(control_dt / self.dt)))
        ter = self.ter
        for _ in range(n):
            for i, (st, (sc, vc)) in enumerate(zip(self.states, commands)):
                was_air = st[AIR]
                step_car(st, float(sc), float(vc), self.cvecs[i], ter.maps, ter.x0, ter.y0, ter.res, self.mu_scale[i], self.dt)
                if was_air > 0.5 and st[AIR] < 0.5:
                    if st[AIRT] > 0.06:             # a real flight, not a wheel hop
                        self.air_events[i] += 1
                    self.max_impact[i] = max(self.max_impact[i], st[IMPACT])
            self.t += self.dt
        self._collisions(control_dt)

    def _collisions(self, cdt):
        ter = self.ter
        circ = [self.circles(i) for i in range(len(self.states))]
        for i, st in enumerate(self.states):
            p = self.params[i]
            s, d, hint = self.track.project([st[X], st[Y]], self.proj_hint[i])
            self.proj_hint[i] = hint
            ds = (s - self._last_s[i] + self.track.length / 2) % self.track.length - self.track.length / 2
            self.progress[i] += ds
            self._last_s[i] = s
            if st[STATUS] != OK:
                continue
            edge = ter.sample(circ[i][:, 0], circ[i][:, 1])[7]
            rad = p.width / 2
            if ter.bounded:
                if st[AIR] < 0.5 and np.any(edge < rad):
                    st[STATUS] = CRASH_WALL
                elif st[AIR] > 0.5 and np.any(edge < 0):
                    st[STATUS] = CRASH_WALL
            else:
                if np.all(edge < 0):
                    self.off_time[i] += cdt
                if np.any(edge < -2.0):
                    st[STATUS] = OFF_COURSE
            for o in self.obstacles:
                if np.any(np.hypot(circ[i][:, 0] - o[0], circ[i][:, 1] - o[1]) < rad + o[2]):
                    st[STATUS] = CRASH_CAR
        for i in range(len(self.states)):
            for j in range(i + 1, len(self.states)):
                a, b = self.states[i], self.states[j]
                if abs(a[Z] - b[Z]) > 0.35:
                    continue
                dd = np.linalg.norm(circ[i][:, None] - circ[j][None], axis=2)
                if np.any(dd < (self.params[i].width + self.params[j].width) / 2):
                    # the car that is behind (along the track) is at fault; a stopped wreck stays an obstacle
                    if a[STATUS] == OK:
                        a[STATUS] = CRASH_CAR
                    if b[STATUS] == OK:
                        b[STATUS] = CRASH_CAR

    # ------------------------------------------------------------ sensing (true values)
    def obs(self, i, patch: bool = True):
        st, p, ter = self.states[i], self.params[i], self.ter
        o = dict(t=self.t, x=st[X], y=st[Y], yaw=st[YAW], z=st[Z], v=st[VX], vy=st[VY], yaw_rate=st[R],
                 pitch=st[PITCH], roll=st[ROLL], air=bool(st[AIR] > 0.5), nf=st[NF], steer=st[STEER], ax=st[AX])
        dets = []
        for j, sj in enumerate(self.states):
            if j == i:
                continue
            rx, ry = sj[X] - st[X], sj[Y] - st[Y]
            dist = np.hypot(rx, ry)
            bearing = np.arctan2(ry, rx) - st[YAW]
            bearing = (bearing + np.pi) % (2 * np.pi) - np.pi
            if dist < p.sense_range and (p.fov > 6.0 or abs(bearing) < p.fov / 2):
                dets.append((sj[X], sj[Y], sj[YAW], sj[VX] if sj[STATUS] == OK else 0.0))
        for ob in self.obstacles:
            rx, ry = ob[0] - st[X], ob[1] - st[Y]
            bearing = (np.arctan2(ry, rx) - st[YAW] + np.pi) % (2 * np.pi) - np.pi
            if np.hypot(rx, ry) < p.sense_range and (p.fov > 6.0 or abs(bearing) < p.fov / 2):
                dets.append((ob[0], ob[1], 0.0, 0.0))
        o["dets"] = np.array(dets, float).reshape(-1, 4)
        if patch:
            oh = np.empty((NX, NY), np.float32)
            od = np.empty((NX, NY), np.float32)
            ov = np.empty((NX, NY), np.float32)
            others = np.array([[d[0] + 0.5 * p.wheelbase * np.cos(d[2]), d[1] + 0.5 * p.wheelbase * np.sin(d[2])] for d in dets], float).reshape(-1, 2)
            elevation_patch(ter.maps, ter.x0, ter.y0, ter.res, st[X], st[Y], st[YAW], st[Z], p.cam_x, p.cam_h, p.fov,
                            p.sense_range, GX0, GDX, NX, GY0, GDY, NY, others, 0.28, 0.18, oh, od, ov)
            o["patch_h"], o["patch_d"], o["patch_v"] = oh, od, ov
        return o


class EgoIO:
    """Imperfect sensing / actuation between the world and the ego driver (see Stress)."""

    def __init__(self, sim: Sim3D, i: int, stress: Stress = Stress(), seed: int = 0, control_dt: float = 0.02):
        self.sim, self.i, self.st = sim, i, stress
        self.rng = np.random.default_rng(2000 + seed)
        self.n_sense = int(round(stress.sense_delay / control_dt))
        self.n_act = int(round(stress.act_delay / control_dt))
        self.obs_q, self.cmd_q = [], []
        self.last_cmd = (0.0, 0.0)
        self.drift = np.zeros(2)
        self.dt = control_dt
        self.v_gain = 1.0 + stress.v_noise * self.rng.choice([-1.0, 1.0]) if stress.v_noise else 1.0
        self.was_air = False
        self.blind_until = -1.0
        self.last_patch = None
        sim.mu_scale[i] = stress.mu_scale
        ii = np.arange(NX)[:, None] * GDX + GX0
        jj = np.arange(NY)[None, :] * GDY + GY0
        self.range2 = (ii ** 2 + jj ** 2).astype(np.float32)

    def _sense(self):
        st, rng, sim = self.st, self.rng, self.sim
        o = sim.obs(self.i)
        if self.was_air and not o["air"]:           # just landed
            if st.landing_kick > 0:
                self.drift += rng.normal(0, st.landing_kick, 2)
            if st.blur_after_landing > 0:
                self.blind_until = o["t"] + st.blur_after_landing
        self.was_air = o["air"]
        lost = (st.frame_drop > 0 and rng.random() < st.frame_drop) or o["t"] < self.blind_until
        if lost:
            o["patch_v"] = np.zeros_like(o["patch_v"])
            o["dets"] = np.zeros((0, 4))
        else:
            o["patch_h"] = o["patch_h"] + rng.normal(0, 1, o["patch_h"].shape).astype(np.float32) * (0.002 * st.elev_noise) * self.range2
            if len(o["dets"]):
                o["dets"][:, :2] += rng.normal(0, st.det_noise, (len(o["dets"]), 2))
                o["dets"][:, 3] += rng.normal(0, 0.15, len(o["dets"]))
        o["camera_ok"] = not lost
        if st.pose_drift > 0:
            self.drift += -self.drift * self.dt / 4.0 + rng.normal(0, st.pose_drift * np.sqrt(self.dt), 2)
        o["x"] += self.drift[0] + rng.normal(0, st.pose_noise)
        o["y"] += self.drift[1] + rng.normal(0, st.pose_noise)
        o["yaw"] += rng.normal(0, st.yaw_noise)
        o["v"] *= self.v_gain
        o["steer"] = self.last_cmd[0]
        return o

    def control(self, policy):
        st = self.st
        self.obs_q.append(self._sense())
        if len(self.obs_q) > self.n_sense + 1:
            self.obs_q.pop(0)
        if len(self.obs_q) <= self.n_sense:
            cmd = self.last_cmd
        else:
            cmd = policy(self.obs_q[0])
            self.last_cmd = cmd
        self.cmd_q.append(cmd)
        if len(self.cmd_q) > self.n_act + 1:
            self.cmd_q.pop(0)
        out = self.cmd_q[0] if len(self.cmd_q) > self.n_act else (0.0, 0.0)
        return out[0] + st.steer_bias, out[1] / self.v_gain
