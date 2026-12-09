# 05 BFMC stack and STM32 code (placeholder: Sd will supply)

Our teammate with Bosch Future Mobility Challenge (BFMC) experience has the full BFMC software stack and the STM32 firmware. Put it here when it arrives.

## What to add (checklist)
- [ ] `stack/`: the BFMC ROS (1 or 2?) workspace or Python stack as used in BFMC 2026 (team Odysiix car). Note ROS version, Ubuntu version, compute board.
- [ ] `stm32/`: the STM32 firmware project (CubeIDE / Mbed?), target board (Nucleo-F401RE?), how it is flashed, the serial protocol to the computer (message format, baud rate).
- [ ] `hardware/`: wiring diagram, motor/ESC/servo used on the BFMC car, sensors (camera, IMU, encoders).
- [ ] `notes.md`: what worked at BFMC, what failed, known bugs, lap/track data.
- [ ] Licence/ownership: is the code the teammate's own, the team's, or Bosch's starter code (BFMC provides an official starter "Brain" + "Embedded" repo)? Record it before sharing in the team repo.

## What we already know (project memory)
- The team's existing car is the BFMC 2026 car by team Odysiix; real CAD in `/mnt/project-files/bfmc-odysiix-original/` and `Final+Assembly.stl/.dwg`.
- As built it is ~443 × 194 mm: **too small for the ICRA 2027 size band** (511-625 × 266-326 mm). Use it as the development / test car.
- A "Bosch chassis" is expected by February 2027.
- Sd's Windows PC has a folder `~/BFMC2026` (not opened yet: tell Claude if it should be read and copied here).

## Why it matters
The voice note's plan is manual driving → SIL → HIL → controller-in-the-loop on the BFMC car, then moving the same code base to the race chassis without rewrites. The BFMC STM32 code (servo PWM, encoder reading, serial link) is the likely starting point for our low-level board.
