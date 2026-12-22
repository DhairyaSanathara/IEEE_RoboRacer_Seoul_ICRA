# RR27 industrial chassis: HPC readiness plan

Dec 11, 2026 · @Dhairya Sanathara

## Summary

We can reach an industrial-grade, simulation-backed chassis design pack
by early February 2027, a tested prototype by mid March, and a frozen
race batch by 26 April 2027. That only works if three things happen in
December: remote access to the Ahmedabad University HPC, a real Slash
(or its parts) on the bench for measuring, and one manufacturer who
agrees to review our drawings.

**Where we stand (9 Dec 2026):**

- Rev A manufacturing package. A plate chassis (carbon bottom plate and
  top deck, a 6061 motor mount, servo blocks and a battery strap) is
  built around bought Traxxas Slash 4x4 suspension and driveline parts.

- The Rev A package already includes a Fusion script, STEP and DXF
  files, PDF drawings and a parts list.

- It fits inside the ICRA 2027 size band (540 × 298 × 186 mm). It shows
  no clashes against the Slash parts.

- A detailed Slash reference model (233 parts) is saved in Fusion.

- Every position that meets a Slash part is still estimated from Traxxas
  diagrams. Nothing should be cut before those positions are measured.

**What the HPC changes:**

- It can run SolidWorks and Fusion with full assemblies and drawings.

- It can run real FEA and multibody simulation.

- It can run the organiser's Isaac Sim, which needs an RTX-class GPU.

**What it does not change:** someone still has to measure the parts, and
a manufacturer still has to review the drawings.

## What I need from you

The top four are blockers; the rest can follow in January.

| \#  | What                                                                                                                                                                                                                                                                                                                                                                                                             | Why                                                                                    | Priority |
|-----|------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|----------------------------------------------------------------------------------------|----------|
| 1   | **How I reach the HPC.** Best: install the Claude desktop app or Claude Code on the HPC and start a Remote Control session from a project folder. That lets me run scripts, open SolidWorks and Fusion through their APIs, and read and write files. Second best: the desktop app with folder access plus computer use (slow, screen clicks only). A plain RDP or SSH login that only you use does not reach me. | Without a shell or folder on that machine I can only send files for you to run by hand | Blocker  |
| 2   | **University permission** for an AI agent running jobs on the HPC, and the licence terms (SolidWorks campus/education licences usually forbid commercial use; fine for a student team, not for selling chassis)                                                                                                                                                                                                  | Avoids losing access mid-project                                                       | Blocker  |
| 3   | **A real Slash 4x4 or its key parts** (bulkheads, skid plates, diff housings, transmission, servo, motor) plus digital calipers (0.01 mm). If the budget allows, a 3D scan of the bare chassis.                                                                                                                                                                                                                  | Every interface hole is an estimate today                                              | Blocker  |
| 4   | **One manufacturer contact** for CNC carbon routing and aluminium milling (Ahmedabad has several), and their file and tolerance requirements                                                                                                                                                                                                                                                                     | They must review the drawings before we freeze them                                    | Blocker  |
| 5   | **HPC specs:** CPU cores, RAM (64 GB or more is ideal), GPU model (RTX 4070 or better also runs Isaac Sim), Windows version, disk space, internet access to pip and GitHub, and whether jobs queue (SLURM) or run on a desktop node                                                                                                                                                                              | Sizes the meshes and simulations                                                       | High     |
| 6   | **Software list with versions:** SolidWorks (which package: Standard, Professional or Premium; with Simulation, Motion, Flow Simulation?), Fusion, ANSYS (Mechanical, LS-DYNA?), MATLAB/Simulink (Vehicle Dynamics Blockset, Simscape Multibody?), Adams, Python                                                                                                                                                 | Decides which simulations run natively and which use open-source tools                 | High     |
| 7   | **Quantity and budget.** How many chassis is “mass produce”: 3 team cars, 20 to sell, 200? Budget per car?                                                                                                                                                                                                                                                                                                       | Process choice changes completely between 5 and 500 parts                              | High     |
| 8   | **Powertrain and battery decision:** motor and ESC (rule: one motor, 0.237 N·m +10%), cell count (4S max), battery pack dimensions                                                                                                                                                                                                                                                                               | Sets mounts, mass and thermal loads                                                    | High     |
| 9   | **Material preferences:** carbon fibre or G10 or aluminium plates, 6061 or 7075, any material you already stock                                                                                                                                                                                                                                                                                                  | Cost versus stiffness trade                                                            | Medium   |
| 10  | **Test equipment you can borrow:** scale for corner weights, an IMU or accelerometer logger, a drop-test rig, a torque wrench, a thermal camera                                                                                                                                                                                                                                                                  | Turns the simulations into validated ones                                              | Medium   |
| 11  | **Who signs off:** a faculty member or a mechanical-engineering student who reviews the drawings                                                                                                                                                                                                                                                                                                                 | An industrial pack needs a human checker's name on it                                  | Medium   |

## Design targets

The hard limits come from the ICRA 2027 General Rules draft v3.2026, as
posted on 8 Dec 2026. The race targets are my engineering proposals, so
they are open to change.

| Target           | Value                                                                                                       | Source                                |
|------------------|-------------------------------------------------------------------------------------------------------------|---------------------------------------|
| Width            | 266 to 326 mm (296 ±10%)                                                                                    | Rules                                 |
| Length           | 511 to 625 mm (568 ±10%)                                                                                    | Rules                                 |
| Height           | ≤ 400 mm                                                                                                    | Rules                                 |
| Mass, race-ready | ≤ 5 kg (aim 3.2 to 3.8 kg)                                                                                  | Rules / proposal                      |
| Motor            | one motor, ≤ 0.237 N·m +10%, battery ≤ 4S                                                                   | Rules                                 |
| Front bumper     | soft, ≥ 5 cm                                                                                                | Rules                                 |
| Signature box    | 12 × 12 cm, mounted 10 to 30 cm high                                                                        | Rules                                 |
| Cost cap         | about US\$5,000 per car (from 2027, still an estimate)                                                      | Rules                                 |
| Terrain          | ramps up to about 0.43 m, a 0.30 m jump, 0.20 m waves, 0.04 m curbs, turf                                   | Organiser off-road sim (likely track) |
| Jump landing     | survive a 0.5 m drop flat and a 0.3 m nose-first landing, with no yield                                     | Proposal                              |
| Wall hit         | survive a side impact at 6 m/s into a rigid wall, replacing only parts made to sacrifice                    | Proposal                              |
| Stiffness        | torsional stiffness at least the stock Slash's (measured on the bench)                                      | Proposal                              |
| Rollover         | lateral load-transfer ratio \< 0.8 at 1.0 g                                                                 | Proposal                              |
| Service          | change the battery in \< 30 s and a front arm in \< 5 min, with 3 tool sizes at most (1.5, 2.0, 2.5 mm hex) | Proposal                              |
| Sensors          | ZED X Mini stereo camera with a clear view over the bumper, Jetson cooled, 4 HC-SR04 ultrasonic sensors     | Strategy doc                          |

The rules are still a draft. The competition rules page says “To be
announced”, so I will re-check them before every design gate.

## End-to-end workflow

One parametric master model drives everything else. A change you ask for
is a change to one number or one feature. I then re-run the checks and
regenerate the drawings, BOM and exports, so every file stays in step.

1.  **Requirements sheet.** The targets above go into one spreadsheet,
    each with a pass/fail check that runs on every build.

2.  **Measurement campaign.** We measure the real Slash interfaces with
    calipers (and a scan if we have one). They go into a “measured
    interfaces” table, which replaces every VERIFY value in rev A.

3.  **Parametric master model.** This is a skeleton of wheelbase, track,
    ride height, suspension hard points, plate datums and mount
    positions.

    - Each part references the skeleton, so moving one hard point moves
      every part that depends on it.

    - Built by script in SolidWorks (API) or Fusion (Python), so it can
      be rebuilt from text and diffed in git.

4.  **Real parts only.** Every bought part is modelled from its
    datasheet or a measurement, never as a block: fasteners to ISO/DIN
    dimensions, bearings, standoffs, Slash parts, motor, ESC, servo,
    Jetson, ZED, battery.

5.  **Simulation loop.** The checks run in this order: FEA load cases,
    then multibody suspension kinematics, then vehicle-dynamics lap
    simulation, then thermal checks.

    - If a check fails, the master model changes and the loop runs
      again.

6.  **BOM and datasheets.** An indented make/buy BOM, with standard part
    numbers, supplier numbers, alternates, a datasheet link or our own
    spec sheet per line, and a cost roll-up against the cap.

7.  **Drawings with GD&T.** Datums, position tolerances on hole
    patterns, flatness on plates and H7 bores. Critical-to-quality
    dimensions are flagged for inspection.

8.  **DFM review.** Automated checks for hole-to-edge webs, minimum
    radii, tool access and sheet thickness, then a review by the
    manufacturer.

9.  **Prototype, then test and correlate.** We build 1 or 2 chassis, run
    the physical tests listed in the next section, and update the
    simulation inputs with the measured values.

10. **Release.** A frozen revision with the manufacturing pack, then a
    batch build for team cars and spares.

## Physics and simulation plan

Each simulation answers one design question and has a physical test that
checks it. Aerodynamics is left out: at 1/10 scale and under 15 m/s,
drag and downforce are too small to change the design. If the HPC lacks
a tool, the fallback column is open-source software I can install and
run myself.

| Analysis                        | Question it answers                                                                        | Preferred tool                                                                  | Fallback                                              | Physical check                                                                  |
|---------------------------------|--------------------------------------------------------------------------------------------|---------------------------------------------------------------------------------|-------------------------------------------------------|---------------------------------------------------------------------------------|
| Static and drop FEA             | Do the plates, motor mount and posts survive jump landings and wall hits without yielding? | SolidWorks Simulation (drop test needs the Premium package) or ANSYS Mechanical | CalculiX via FreeCAD, run by script                   | Drop rig plus an IMU for peak g; inspect for cracks or bending                  |
| Torsional and bending stiffness | Is the chassis at least as stiff as the stock Slash?                                       | Same FEA                                                                        | Same                                                  | Twist rig: clamp the rear, apply a known moment at the front, measure the angle |
| Crash (explicit)                | Do the sacrificial parts fail first in a 6 m/s wall hit?                                   | ANSYS LS-DYNA                                                                   | Skip; use test results                                | Instrumented crash into foam and then a wall                                    |
| Bolted joints                   | Preload, thread pull-out in aluminium, carbon bearing stress                               | VDI 2230 hand calculation in Python                                             | Same                                                  | Torque-to-yield test on scrap parts                                             |
| Suspension kinematics           | Camber and toe change, roll centres, bump steer, Ackermann                                 | SolidWorks Motion, Simscape Multibody or Adams                                  | Project Chrono (PyChrono)                             | Measure camber and toe at 3 ride heights                                        |
| Vehicle dynamics                | Rollover limit, weight transfer, jump pitch, cornering speed per corner of the track       | Simulink Vehicle Dynamics Blockset                                              | Python bicycle and 7-DOF model, plus Chrono for ramps | Corner weights, CG height by tilt test, IMU logs on the track                   |
| Track-level simulation          | Lap time and stability on the organiser terrain                                            | Isaac Sim with the organiser’s off-road car (needs an RTX GPU)                  | Our own roboracer-sim3d                               | Time trial on our test ramps                                                    |
| Thermal                         | Motor, ESC and Jetson temperatures over a 10-minute session                                | Flow Simulation or ANSYS Icepak                                                 | Lumped thermal model in Python                        | Thermal camera or thermocouples after a run                                     |
| Fatigue                         | Life of the carbon around holes and of the aluminium mount over about 200 runs             | FEA plus S-N data                                                               | Hand calculation with a safety factor                 | Visual inspection every 20 runs                                                 |

The simulation inputs need measured values: mass and CG height, spring
rates, damper settings, tyre grip on the track surfaces, and motor
curves. Until we have them, I use published data and label it as such.

## Materials

Use carbon fibre for flat stiff parts and 7075 aluminium for small
loaded blocks. Keep tough nylon for the parts that take crashes, so they
bend instead of shattering. No single material is best everywhere:
stiffness per gram matters for plates, toughness matters for parts that
get hit, and heat conduction matters for the motor mount.

For a plate of fixed weight, bending stiffness scales with E^(1/3)/ρ,
where E is the stiffness and ρ is the density. That is the “plate index”
column below. It is why carbon wins for the chassis plates even though
aluminium is the stiffer metal.

| Material                               | Density (g/cm³) | Stiffness E (GPa) | Plate index E^(1/3)/ρ | Toughness on impact                              | Workability                                                       | Relative cost          | Best use on our car                                  |
|----------------------------------------|-----------------|-------------------|-----------------------|--------------------------------------------------|-------------------------------------------------------------------|------------------------|------------------------------------------------------|
| Carbon fibre plate, 3K twill (0/90)    | 1.55            | 50 to 60          | **2.45**              | Cracks and delaminates; does not dent            | CNC routing only (dust is hazardous, so leave it to the supplier) | High                   | Bottom plate, top deck, shock towers, camera bracket |
| Magnesium AZ31                         | 1.77            | 45                | 2.01                  | Moderate                                         | Machinable, but chips can catch fire; hard to buy in India        | High                   | Not recommended                                      |
| Nylon PA-CF, 3D printed                | 1.15 to 1.2     | 5 to 8 (in-plane) | 1.63                  | Good                                             | Easy: in-house FDM printing                                       | Low                    | Prototype brackets, electronics trays                |
| Aluminium 6061-T6                      | 2.70            | 69                | 1.52                  | Good: dents before it breaks                     | Easy to mill and anodise; sold everywhere                         | Low                    | Prototype blocks, standoffs                          |
| Aluminium 7075-T6                      | 2.81            | 72                | 1.48                  | Good, and about 1.8× the yield strength of 6061  | Easy to mill                                                      | Medium                 | Motor mount, servo blocks, steering posts            |
| G10 / FR4 glass-epoxy                  | 1.85            | 18 to 22          | 1.47                  | Good: flexes, rarely cracks                      | CNC routing (dusty)                                               | Low                    | Low-cost plate option, signature box                 |
| Nylon PA12, MJF/SLS printed            | 1.01            | 1.7 to 1.9        | 1.21                  | Very good                                        | Printed by a bureau, no tooling                                   | Medium                 | Small-batch covers, ducts                            |
| Glass-filled nylon PA66-GF30 (moulded) | 1.36            | 7 to 9            | 1.53                  | Very good: this is what Traxxas arms are made of | Needs an injection mould                                          | Low per part at volume | Arms, hubs, bumpers (bought from Traxxas for 2027)   |
| TPU 95A                                | 1.2             | ~0.03             | n/a                   | Absorbs energy                                   | Easy: in-house printing                                           | Low                    | Soft-bumper core mounts, cable guards                |
| Titanium Ti-6Al-4V                     | 4.43            | 114               | 1.10                  | Excellent                                        | Hard to machine, so buy it as standard parts                      | High                   | Screws, turnbuckles and ball studs where grams count |

The values are typical handbook figures for those grades. They are
approximate and good enough for choosing a material. For final
simulations we use the supplier’s certificate values.

**Engineering points that matter for the build:**

- **Galvanic corrosion.** Carbon fibre touching bare aluminium corrodes
  the aluminium. Anodise every aluminium part and keep the car dry.

- **Holes in carbon.** Carbon is weakest at holes and edges. Keep at
  least 2 mm of material around each hole (rev A already does). Use
  washers or countersinks rather than point loads, and torque screws to
  the drawing value, not by feel.

- **Crash parts must be tough, not stiff.** Arms, bumpers and hub
  carriers should bend and come back. Carbon or 7075 there would make
  every crash into a break.

- **Heat path.** Carbon conducts heat poorly. The aluminium motor mount
  acts as the motor’s heat sink, and the Jetson needs its own airflow.

- **Screws.** Use 12.9 steel at the load joints (suspension, motor).
  Titanium Gr5 saves about 40% of the screw weight but costs 5 to 10
  times as much, so use it only where it pays.

- **Camera mount.** The ZED X Mini has its IMU inside the camera, so the
  camera body must be rigid. Mount the whole camera bracket on 4 soft
  silicone grommets to keep motor vibration out of the visual-inertial
  odometry. Test the grommet hardness on the real car.

## The ideal car for the 2027 race

The winning car is not the fastest car on paper. It sees well, survives
every ramp and hit, and keeps its handling the same from lap 1 to lap
20, because the time trial rewards consecutive clean laps. The physics
behind this points to the design rules below.

**Design rules:**

1.  **Low centre of gravity.** Rollover starts when lateral acceleration
    exceeds half the track divided by the CG height. With a 280 mm track
    and a 70 mm CG, that is about 2 g; with a 110 mm CG, about 1.3 g.
    Put the battery, Jetson and ESC as low as the plate allows. Only the
    camera and the signature box sit high.

2.  **Mass centralised between the axles.** This lowers the yaw and
    pitch inertia, so the car turns in faster and lands jumps level
    instead of nose-first.

3.  **Use the full size band.** Track near 300 mm (the limit is 326) and
    wheelbase near the Slash’s 324 mm give the most stability without
    failing inspection. Keep at least 10 mm of margin to every limit.

4.  **Four-wheel drive with soft, long-travel suspension.** Turf at a
    friction coefficient of 0.4 to 0.6, ramps and 0.2 m waves need
    traction and travel more than peak power. Set the slipper clutch so
    the wheels can’t spin on landing.

5.  **Sacrificial parts before structure.** Bumper, then arms, then hubs
    fail first, and each is cheap and fast to change. The plates and
    mounts must never be the parts that fail.

6.  **Rigid, protected sensors.** Mount the camera high enough to see
    over the bumper and ramps, in a stiff bracket on vibration
    isolators. Put the Jetson in a cage with airflow, and place the
    ultrasonic sensors where a wall hit won’t knock them out of line.

7.  **Every car identical and quick to service.** We build spares from
    the same drawings, use 3 hex-key sizes at most, swap the battery in
    under 30 s, and change an arm in under 5 minutes.

**Mass budget target: about 3.75 kg race-ready (rule limit 5 kg).** The
table shows the target per subsystem. These are estimates until we weigh
real parts; the stock Slash 4x4 VXL is listed at about 2.28 kg without
battery.

| Subsystem                                       | Target (g) | Main material or part                |
|-------------------------------------------------|------------|--------------------------------------|
| Chassis plates, deck, mounts (we make)          | 350        | Carbon fibre, 7075                   |
| Suspension, diffs, driveline, steering (bought) | 1,300      | Traxxas composite nylon, steel       |
| Wheels and tyres                                | 450        | Bought off-road tyres                |
| Motor, ESC, servo                               | 450        | Brushless motor, rule-limited torque |
| Battery                                         | 500        | LiPo, at most 4S                     |
| Jetson and carrier, cooling                     | 250        | Jetson Orin NX                       |
| ZED X Mini and bracket                          | 150        | Carbon bracket, isolators            |
| Ultrasonic sensors, wiring, power board         | 150        | 4 × HC-SR04, STM32                   |
| Bumper, signature box, body panels              | 150        | EVA foam, TPU, G10 or PETG           |
| **Total**                                       | **3,750**  |                                      |

The simulations listed above test each of these rules before we cut
metal. The lap and rollover runs check rules 1 to 4, and the drop and
crash FEA checks rule 5.

## IMU placement

The car uses two IMUs, each with one job:

- **The ZED X Mini’s built-in IMU** feeds visual-inertial odometry. It
  stays inside the camera, because its alignment to the lenses is
  calibrated at the factory.

- **A dedicated chassis IMU** feeds the control loop and the wheel/IMU
  state estimator through the STM32: yaw rate for stability,
  accelerations for slip and jump detection.

The chassis IMU goes on its own isolated mount, as close to the centre
of gravity as the layout allows, low on the bottom plate, and far from
the motor, the spur gear and hot or high-current parts. The exact spot
is fixed in CAD after we measure the real centre of gravity. I will add
a machined pocket for it to the bottom plate in rev B.

**Why each rule, with the physics:**

| Rule                                     | Physics                                                                                                                                                                                                                           | Number that proves it                                                                                                                                                                                                                                                                 |
|------------------------------------------|-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| Accelerometer near the centre of gravity | An accelerometer a distance r from the centre of gravity reads extra acceleration from rotation: a = a_CG + α × r + ω × (ω × r). The gyro does not have this problem, because every point of a rigid body turns at the same rate. | At a yaw rate of 3 rad/s, 100 mm from the CG adds ω²r = 0.9 m/s², about 9% of a 1 g corner. At 30 mm it is 0.27 m/s², about 3%.                                                                                                                                                       |
| Away from the motor and gears            | The motor spins at roughly 35,000 to 45,000 rpm (about 600 to 750 Hz), and the gear mesh vibrates even faster. When the IMU samples slower than that, the vibration aliases into false low-frequency readings and gyro bias.      | Each 100 mm of plate between the IMU and the motor damps the vibration, and the isolator does the rest (next row).                                                                                                                                                                    |
| Soft mount tuned to about 100 Hz         | A mount with natural frequency fₙ passes vibration at frequency f in the ratio T ≈ 1 / (r² − 1), where r = f / fₙ. It must cut vibration well above fₙ but pass the car’s real motion, which stays under about 20 Hz.             | At 650 Hz, r = 6.5 and only about 2.4% of the motor vibration gets through. The car’s own motion (under 20 Hz) passes almost unchanged.                                                                                                                                               |
| Not too soft                             | A very soft mount lets the IMU wobble and lag the chassis. That gives wrong angles in turns and on landings.                                                                                                                      | Keep fₙ at least 5 times the control bandwidth: 100 Hz versus a 20 Hz loop.                                                                                                                                                                                                           |
| Low on the plate                         | It keeps the sensor in the stiffest, least-flexing part of the chassis, near the CG height and out of crash zones.                                                                                                                | The bottom plate is the stiffest part we make. The deck and towers flex more on landings.                                                                                                                                                                                             |
| Away from heat                           | MEMS gyro bias drifts with temperature.                                                                                                                                                                                           | Typical MEMS gyro bias changes by a few hundredths of a °/s per °C, so a 20 °C rise next to the ESC or Jetson shifts the yaw estimate by several degrees per minute. Our fix: distance from those parts, a small foam cover against airflow, and a warm-up period before calibration. |
| Away from current and magnets            | Motor magnets and battery and motor currents distort magnetometer readings and induce noise in long cables.                                                                                                                       | We do not use the magnetometer indoors. Keep the IMU cable short, twisted and away from the motor phase wires.                                                                                                                                                                        |
| Pinned and aligned                       | Repeatable alignment means the calibration survives a rebuild.                                                                                                                                                                    | A machined pocket with 2 dowel pins puts the IMU axes square to the car axes within about 0.5°. We record the lever arm to the CG in the robot description.                                                                                                                           |

**Mount design (rev B):**

- A small aluminium carrier sits in a pocket in the bottom plate, on 4
  damped silicone isolators chosen for about 100 Hz with the carrier’s
  mass.

- The IMU chip is a vibration-tolerant 6-axis type, read over SPI at 1
  kHz with its internal low-pass filter at about 100 Hz. The Bosch
  BMI088 is the leading candidate, because its accelerometer range of
  ±24 g leaves headroom for jump landings. Bosch markets it for drones
  and robots because it tolerates vibration well ([Bosch BMI088
  page](https://www.bosch-sensortec.com/products/motion-sensors/imus/bmi088/),
  [datasheet](https://cdn.sparkfun.com/assets/c/c/e/4/7/BMI088_Datasheet.pdf)).

- A short shielded cable runs to the STM32. A foam cap keeps airflow off
  the sensor.

**How we prove it on the real car:**

1.  Log the IMU at 1 kHz with the wheels off the ground at full
    throttle, then compare the vibration with and without the isolators.

2.  Drop the car from 0.3 and 0.5 m and check that the accelerometer
    never hits its range limit.

3.  Spin the car on a turntable at a known rate, then check the gyro
    reading and the lever-arm correction.

4.  Leave the car still for 10 minutes while the electronics warm up,
    and record the gyro bias drift.

**Answers to likely cross-questions:**

- *Why not just use the ZED’s IMU for everything?* It sits high on a
  camera bracket, far from the CG, and its data reaches the Jetson
  rather than the STM32. The control loop needs a low-latency yaw rate
  on the microcontroller, so a second IMU removes a single point of
  failure.

- *Why near the CG and not anywhere?* Rotation adds ω²r and αr to every
  accelerometer reading away from the CG. At 100 mm that error is about
  9% of a hard corner; at 30 mm it is about 3%. Any remaining offset is
  a measured lever arm that we correct for in software.

- *Why isolate it? Doesn’t that add lag?* The mount is tuned to about
  100 Hz. The car’s motion stays under 20 Hz and passes through, while
  motor vibration at about 650 Hz is cut to about 2%. We show logs from
  before and after.

- *How do you know it doesn’t saturate on jumps?* We chose a sensor with
  an extra-wide range, and we show the drop-test logs that stay within
  it.

- *What if the mount loosens?* Dowel pins plus thread-locked screws, a
  check on the pre-run list, and a still-car bias check at startup that
  flags a bad mount.

## Build from parts, not a complete car

The cheapest car makes everything that is flat, printed or standard, and
buys only the precision drivetrain parts. We measure those parts with
calipers and model them ourselves. About 48 of the 82 part lines in our
Slash parts list (more than half) can be made in-house or bought as
generic hardware; the rest needs Traxxas or Traxxas-compatible parts.

**We make (CNC or 3D printed from our own CAD):**

| Part                                                          | Replaces Traxxas                 | How we make it                                                                 |
|---------------------------------------------------------------|----------------------------------|--------------------------------------------------------------------------------|
| Bottom plate, top deck                                        | 6822 tub, 6823 tie bars          | CNC carbon (CP01, CP02)                                                        |
| Shock towers, front and rear                                  | 9038, 9039                       | 4 mm carbon, CNC routed                                                        |
| Motor mount, servo blocks                                     | 6860A motor mount                | 7075 CNC (CP03, CP05)                                                          |
| Battery hold-down and stops                                   | 5827                             | Carbon strap plus printed stops (CP06, CP07)                                   |
| Gear cover, driveshaft cover                                  | 6877, 6841                       | Printed PETG                                                                   |
| Front and rear bumpers, body mounts                           | 6836, 6976, 10125                | EVA foam plus printed TPU mounts (the rules ask for a soft 5 cm bumper anyway) |
| Camera bracket, IMU carrier, signature box, electronics trays | (none: these are race additions) | Carbon or G10, and print                                                       |

**We buy generic, locally (standard sizes, no Traxxas markup):**

- **Bearings:** 5×8×2.5, 6×12×4, 8×16×5, 10×15×4 and 12×18×4 mm, rubber
  sealed.

- **Fasteners:** all screws, nuts, washers and set screws (M2.5, M3, M4)
  and the standoffs.

- **Pins and links:** hinge pins and kingpins cut from 3 mm silver-steel
  rod; M3 turnbuckles and rod ends for the camber, toe and steering
  links.

- **Electronics:** any standard 20 kg servo, the motor and ESC chosen
  for the torque rule, the LiPo battery, and 1/10 short-course wheels
  and tyres on 12 mm hex.

**We buy Traxxas or compatible parts (precision gears, CV joints and
moulded geometry we can’t match cheaply):**

- **Differentials and housings:** front and rear diffs complete (6788,
  6789), and the diff housings with bulkheads (6880, 6881).

- **Drive shafts:** driveshafts and stub axles (9051, 9052, 9055, 9056),
  output yokes (9057), and 12 mm hex hubs (9069).

- **Suspension and steering:** suspension arms (3655), caster blocks
  (9032), steering blocks (9037), rear carriers (9050), the bellcrank
  set (6845X), and 4 shocks.

- **Centre drivetrain:** slipper clutch (6878), input shaft (6893), spur
  gear (3956), and centre driveshaft (6855).

**Cost check, Indian prices found on 11 Dec 2026 (full list in
RR27_car1_buy_list_India.xlsx):**

- Most Traxxas drivetrain parts are stocked in India at
  [Cinerigs](https://cinerigs.in/product-category/traxxas-spares/driveline-components/page/2/),
  close to overseas prices. Examples: driveshafts Rs 1,800 each, arms Rs
  1,495 a pair, caster blocks Rs 875, steering blocks Rs 850, hubs Rs
  1,350 for 4, and front shocks Rs 2,500 a pair. Stock is often only 1
  or 2 units.

- The Traxxas drivetrain parts for one car come to about **Rs 43,100**.
  The complete diffs are the biggest item, at about Rs 14,000 for the
  pair, and are the line to cut next.

- Generic parts add about **Rs 16,300**: bearings, screws, pins, links,
  servo, wheels and tyres, and a motor.

- The total is about **Rs 59,400**, against **Rs 59,000** for a complete
  Slash 4x4 at Cinerigs. So for car 1 the two routes cost about the
  same.

- The parts route still wins because:

  - we skip the motor line (about Rs 6,000) if the team already has a
    race motor;

  - we pay nothing for the ESC, receiver, transmitter, body and tub that
    we would throw away;

  - car 2 and every spare cost only the parts that break;

  - cheaper diffs, built from gear sets in our own housings, would push
    the saving further.

- The biggest saving in every case is the more-than-half of the parts we
  make or buy generically, and never buying Traxxas aluminium upgrades.

**Measuring without a complete car:**

- Each part we buy is measured on the bench: hole patterns on the diff
  housings and bulkheads, arm hinge-pin positions, shock lengths,
  driveshaft lengths, gear sizes. We record everything in the
  measured-interfaces table, and I model each part from it.

- A 2 mm-grid photo of each part next to a steel rule, plus caliper
  readings of every hole, is enough for me to build the CAD.

- The few dimensions that only exist once the car is assembled (ride
  height, steering lock, droop) come from a trial assembly on our own
  CP01 plate cut in cheap 3 mm G10 or MDF first.

[Price anchor: TRA6788 front differential, Big Boys With Cool
Toys](https://www.bigboyswithcooltoys.ca/products/tra6788-differential-front-complete-with-pinion-gear-and-differential-plastics-fits-1-10-scale-4x4-slash-stampede-rustler-rally)
· [Slash 4x4 parts price list, RC Model
Aircraft](https://www.rcmodelaircraft.com.au/traxxas-slash-4x4-ultimate-parts/)

## Fitting the F1TENTH / RoboRacer ecosystem

The chassis stays compatible with the official [F1TENTH
GitHub](https://github.com/f1tenth) hardware and software, so we can
reuse proven parts and code instead of reinventing them. Our knowledge
base already holds the details: the platform deck, the repo analysis and
the ICRA 2026 hardware lists.

| F1TENTH resource                                                                                        | What it gives us                                                                                                                               | How the chassis design uses it                                                                                                                                     |
|---------------------------------------------------------------------------------------------------------|------------------------------------------------------------------------------------------------------------------------------------------------|--------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| [f1tenth_doc](https://github.com/f1tenth/f1tenth_doc) build guide and platform deck (MIT)               | The standard deck DXF, plus a mount pattern of 4 × Ø5.5 holes at 40 × 67 mm onto the Slash body posts                                          | Our top deck (CP02) keeps that mount pattern, so official and community mounts bolt straight on                                                                    |
| [f1tenth_system](https://github.com/f1tenth/f1tenth_system) and [vesc](https://github.com/f1tenth/vesc) | ROS 2 drivers, VESC odometry, the Ackermann safety mux                                                                                         | We keep the VESC, so wheel odometry and the drivers work unchanged. The VESC sits near the motor, so its built-in IMU is not used for control (see IMU placement). |
| [f1tenth_powerboard_v10](https://github.com/f1tenth/f1tenth_powerboard_v10)                             | A proven power-distribution board with its mechanical drawing                                                                                  | We reserve a footprint for it on the electronics grid of the bottom plate                                                                                          |
| [f1tenth_gym_ros](https://github.com/f1tenth/f1tenth_gym_ros)                                           | The URDF and meshes of the standard car                                                                                                        | We export our CAD as a URDF with the same frame names, so the sim and the real car match                                                                           |
| [icra2026_race](https://github.com/f1tenth/icra2026_race) hardware lists                                | 23 of 29 cars ran a Traxxas 1/10 chassis and 22 ran a VESC. The classic-cup winner ran a Slash 4x4, a 3300 kV motor on 4S, a VESC and an Orin. | This confirms the Slash-based plate chassis and the VESC-plus-4S drivetrain                                                                                        |
| Rules torque limit (in our knowledge base)                                                              | The motor torque limit sets a minimum motor kV of about 3,184                                                                                  | The motor for the buy list must be about 3,200 kV or more. The Velineon 3500 and the 3300 kV sensored motors pass; an 1800 kV motor fails.                         |

The [roboracer.ai](https://roboracer.ai) organiser car for ICRA 2027 is
the same 1/10 chassis with a depth camera, so these resources stay valid
for the 3D race.

## Manufacturing pack contents

This is what a manufacturer receives for each release. The parts marked
“new” go beyond the rev A package.

**For every part we make:**

- A STEP file and the native SolidWorks or Fusion file.

- A PDF drawing with GD&T: datums, position tolerances on hole patterns,
  flatness on plates, H7 bores, and thread callouts. Critical dimensions
  are flagged for inspection. (new)

- A DXF file for flat plates.

- A material specification that names the grade and standard, for
  example 6061-T6 to ASTM B209, or a 3K twill T300 carbon plate with its
  epoxy, thickness tolerance and Tg. (new)

- A finish specification, for example Type II black anodise to
  MIL-A-8625, or sealed carbon edges. (new)

- An inspection plan: which dimensions to check, which gauge to use, and
  the sample size per batch. (new)

- A revision block and a change note.

**For the whole chassis:**

- An indented BOM that marks every line make or buy. (new)

- A part number per line: our own CPxx numbers, ISO/DIN numbers for
  fasteners, and Traxxas numbers for bought parts. Each line also
  carries a supplier part number and an alternate. (new)

- A datasheet per line. Bought parts link to the vendor’s datasheet.
  Parts we make get a one-page spec sheet that we write ourselves:
  dimensions, mass, material, loads it is rated for, and fit. (new)

- A cost roll-up for 1, 10 and 100 units. (new)

- A fastener torque table and a thread-locker list. (new)

- Assembly instructions with exploded views, step by step. (new)

- Simulation and test reports that show each requirement met. (new)

**Process choice depends on quantity, so item 7 in the needs list
decides this:**

| Quantity    | Plates                                           | Brackets and blocks                                             | Plastic parts                                                                                                 |
|-------------|--------------------------------------------------|-----------------------------------------------------------------|---------------------------------------------------------------------------------------------------------------|
| 1 to 10     | CNC routed carbon                                | CNC milled 6061                                                 | FDM 3D printing (PETG or nylon)                                                                               |
| 10 to 200   | CNC routed or waterjet cut, with a fixture       | CNC milled on fixtures; laser-cut and bent sheet where possible | SLS nylon (MJF)                                                                                               |
| 200 or more | Waterjet or die-cut carbon, or stamped aluminium | CNC, or extrusion plus machining                                | Injection moulding (a mould costs roughly Rs 1.5 to 5 lakh, my rough estimate, so it pays off only at volume) |

## What I can and can’t do remotely

Scripting through the CAD APIs is fast, repeatable and reliable.
Clicking through the GUI with computer use works, but it is slow and
breaks easily, so I use it only for a step that has no API.

| Area                      | I can do                                                                                                                                                                                                                                                               | Limits                                                                                                                                                                                                                        |
|---------------------------|------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| Fusion                    | I build full assemblies with the Python API: parts, components, placement, appearances, STEP/DXF export and saving. This is proven here: the 233-part Slash model and the rev A script.                                                                                | Large builds can crash Fusion, so the scripts save as they go and can resume. Fusion’s drawing workspace has almost no API, so I lay out drawing views and dimensions by hand in the GUI or make the drawings outside Fusion. |
| SolidWorks                | I drive it through its COM API (C# or Python via pywin32) for parts, sketches, features, mates, configurations, design tables, drawings with views and dimensions, BOM tables, and STEP/DXF/PDF export. The Simulation API can set up and run static and drop studies. | Windows only, and it needs a session where SolidWorks is installed and licensed. Auto-placed drawing dimensions need a human tidy-up. Untested on this HPC until I have access.                                               |
| Simulation                | I set up, run and post-process FEA, multibody and vehicle-dynamics runs from scripts: ANSYS (PyMAPDL), MATLAB Engine, Chrono and CalculiX. I write the reports with plots.                                                                                             | I cannot judge mesh quality by eye as fast as a trained analyst. Results are only as good as the measured inputs.                                                                                                             |
| BOM, datasheets, drawings | I generate everything from the master model, so they never disagree with it.                                                                                                                                                                                           | Vendor datasheets have to come from the vendors. I link them, and I don’t invent their figures.                                                                                                                               |
| Physical work             | I can’t do any of it.                                                                                                                                                                                                                                                  | Measuring, test-fitting, crash and drop tests, and checking first articles need people.                                                                                                                                       |
| Sign-off                  | I can’t sign off.                                                                                                                                                                                                                                                      | A human engineer has to approve each release. I flag every assumption so that review goes quickly.                                                                                                                            |

## Timeline to May 2027

<img src="media/image1.png" style="width:6in;height:3.53571in"
alt="RR27 chassis timeline · Dec 2026 to May 2027" />

RR27 chassis timeline · Dec 2026 to May 2027

Everything works backward from registration, which needs an autonomous
video and a priced hardware list. The master plan targets 15 March for
both, ahead of the expected close around 18 April. The real Slash
measurements, due by 15 January, gate everything after them. If they
slip, the BFMC car stays the development car and this chassis moves to
the April batch.

## Risks and open decisions

| Risk or decision                                                             | Impact                                                             | Plan                                                                                                                                                                       |
|------------------------------------------------------------------------------|--------------------------------------------------------------------|----------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| No real Slash to measure (it was out of stock in India on 9 Dec)             | Interfaces stay estimates, and parts may not fit                   | Order one by **1 Mar 2027** at the latest, from India or by import. A Remo Hobby 1025 is a cheaper stand-in, but its interfaces differ, so the model would need re-basing. |
| Keep bought Slash suspension or design our own arms and hubs                 | Our own design means real ownership but 2 to 3 more months of work | Keep the Slash parts for 2027. Design our own as a 2028 project.                                                                                                           |
| HPC access arrives late or blocks agents                                     | Simulation slips                                                   | Do the scripting and open-source simulations in the cloud container now; the HPC only adds the licensed tools.                                                             |
| SolidWorks or Fusion licence terms forbid selling parts                      | “Mass production” for sale would need a commercial licence         | Check with the university before selling anything.                                                                                                                         |
| Rules still a draft (size, weight, cost cap)                                 | A redesign late in the season                                      | Every target is a parameter in the master model. I re-check the rules at each gate.                                                                                        |
| Manufacturer lead times (2 to 3 weeks for carbon and aluminium, my estimate) | Prototype misses the mid-March video                               | Lock in a supplier in January and send the drawings for review before the freeze.                                                                                          |
| Team bandwidth for testing                                                   | Simulations go unvalidated                                         | Name one person who owns the test rig and logs the data.                                                                                                                   |

**Decisions I need from you:**

- [ ] Quantity and budget per car

- [ ] SolidWorks or Fusion as the master CAD. I recommend SolidWorks if
  the HPC has Simulation Premium; Fusion otherwise.

- [ ] Buy a real Slash now (yes or no)

- [ ] Motor, ESC and battery choice
