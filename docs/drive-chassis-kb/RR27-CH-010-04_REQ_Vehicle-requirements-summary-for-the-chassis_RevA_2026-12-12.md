# RR27-CH-010-04 Vehicle requirements summary for the chassis

| Field | Value |
|---|---|
| Document | RR27-CH-010-04 |
| Rev | A |
| Date | 2026-12-12 |
| Status | RELEASED |
| Source | RR27-CH-010-03 (RoboRacer general rules 3.2026 draft, posted 8 Dec 2026), RR27-CH-010-02 (ICRA 2027 race rules PDF) |

Always check the live rules before a design freeze. These limits apply to the **fully equipped car as raced**.

| Requirement | Limit (rules) | RR27 rev D (310) | OK? |
|---|---|---|---|
| Width | 296 mm ± 10% = 266 to 326 mm | 298 mm | Yes |
| Length | 568 mm ± 10% = 511 to 625 mm | 598 mm (with 55 mm foam) | Yes |
| Height | ≤ 400 mm at all times (springs included) | ~310 mm (373 mm with reserved LiDAR) | Yes |
| Weight | ≤ 5 kg | ~3.9 kg (estimate) | Yes, weigh the real car |
| Front bumper | Soft material, at least 5 cm thick, must never fall off | CP15 + 55 mm EVA foam | Yes, mount still open |
| Signature box | Car must fill a 12 x 12 cm square at every height from 10 to 30 cm; LiDAR-visible material | Box CP11, 120 x 120 mm, walls z 91 to 306 mm | Yes |
| Chassis | No limits (Traxxas 1:10 recommended: TRA74054, TRA6804R, TRA68086) | Plate chassis + Slash 4x4 running gear | Yes |
| Motor | One electric motor; torque ≤ 0.237 N·m (100 A at 3500 RPM/V) + 10% | Velineon 3500 class planned | Check motor choice |
| Battery | Up to 4S LiPo for the motor; other batteries free | 2S to 4S | Yes |
| Kill switch | Remote, immediate stop | E-stop RX + push button in CP11 | Yes |
| Compute | Onboard only | Jetson Orin Nano | Yes |
| LiDAR (if fitted) | ≤ 40 Hz, ≥ 0.125° resolution | Camera-only race config; space reserved | n/a |
| Reflectivity | Must not hide the car from other cars' sensors | White PVC foam box | Yes |
| Cost | ~US$5,000 cap expected from 2027 (retail price + quote for custom parts) | Track in 04_SOURCING | Keep a priced BOM |

Why the old BFMC car failed: it is far below the 266 mm width and 511 mm length minimums, so it cannot be used (see package 100 and 930).
