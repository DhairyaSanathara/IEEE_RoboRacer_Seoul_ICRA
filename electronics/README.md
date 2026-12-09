# Electronics

To be filled by the team: wiring diagram, power distribution, STM32 firmware, sensor mounting data.

## Hardware on hand (team voice note, 10 Dec 2026)
| Part | Notes |
|---|---|
| Hobbywing QuicRun Fusion SE 1800 KV motor | Fails the 0.237 N·m torque rule by the organisers' formula. See `knowledge-base/03_datasheets/motor_torque_rule_check.md` |
| NVIDIA Jetson Nano | JetPack 4, no ROS 2 Jazzy. Orin Nano Super / Orin NX planned |
| Intel RealSense D435 | No IMU (D435i has one). Add an IMU or switch for VIO |
| STM32 Nucleo-F401RE | Low-level control, STM32CubeIDE. BFMC teammate has existing code |

Datasheets and spec tables: [`../knowledge-base/03_datasheets/`](../knowledge-base/03_datasheets/).

## Suggested layout
- `wiring/`: schematics, harness drawings
- `power/`: battery, BEC/buck, e-stop circuit
- `firmware/stm32/`: CubeIDE project
- `datasheets/`: only parts not already in the knowledge base
