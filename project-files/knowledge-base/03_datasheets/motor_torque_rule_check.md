# Motor torque-rule check (ICRA 2027, General Rules v3.2026-draft)

Checked 9 Dec 2026. Status: **calculation, not an organiser ruling**. Ask the organisers (contact@roboracer.ai) before buying a motor.

## 1. What the rule says (verbatim)

> Motor: Electric motors only. Only a single motor can be used to operate the drivetrain.
> Torque: ≤ 0.237N·m (100A @ 3500RPM/V) + 10%
> Recommended: Velineon 3500

Source: `01_official_sites/rules/roboracer-general-rules-3.2026-draft_as-posted-2026-12-08.txt` (lines 112-117), also on https://icra2027-race.roboracer.ai/rules.html.

The older rules repo (f1tenth/roboracer_rules, Oct 2025) words it as: "The Velineon 3500 kV, its equivalent, or anything of lower specifications regarding power and torque are allowed."

## 2. How the 0.237 N·m number is built

The bracket "(100A @ 3500RPM/V)" tells us the organisers took a 3500 KV motor at 100 A. With the common hobby approximation **Kt ≈ 8.3 / KV** (N·m/A):

- Kt(3500 KV) = 8.3 / 3500 = 0.002371 N·m/A
- τ = 0.002371 × 100 A = **0.237 N·m**  ✔ matches the rule exactly.

So the rule's own convention is: **τ_rule = (8.3 / KV) × 100 A**, limit **0.237 × 1.10 = 0.2607 N·m**.

(The ideal physics value is Kt = 60 / (2π·KV) = 9.549 / KV, which gives 0.273 N·m for the Velineon at 100 A. The organisers clearly used 8.3/KV, so we use their convention for the compliance check and show the ideal value only for reference.)

Solving for the lowest legal KV under the rule's convention: 8.3 × 100 / KV ≤ 0.2607 → **KV ≥ 3184** (at 100 A).

## 3. Results for the motors we are considering

| Motor | KV | τ at 100 A, rule convention (8.3/KV) | τ at 100 A, ideal (9.549/KV) | Max current the system can actually push | τ at that current (8.3/KV) | Verdict |
|---|---|---|---|---|---|---|
| Traxxas Velineon 3500 (3351R) | 3500 | **0.237 N·m** | 0.273 | set by ESC (VESC: programmable) | - | ✅ Reference motor, legal by definition |
| Hobbywing EZRUN 3652SD G3 | 3300 | 0.252 N·m | 0.289 | VESC limit | - | ✅ Within +10% (used by ForzaETH, VAUL 2 at ICRA 2026; VAUL listed 0.289 N·m max) |
| Castle 1412 3200 KV | 3200 | 0.259 N·m | 0.298 | VESC limit | - | ⚠️ Just inside (0.259 vs 0.2607) |
| Hobbywing XeRun 4268SD G3 (1/8) | 1900-2200 | 0.38-0.44 N·m | - | - | - | ❌ by convention (was used in 1/8 cars at ICRA 2026, Master cup) |
| **Hobbywing QuicRun Fusion SE 1800 KV (ours)** | 1800 | **0.461 N·m** | 0.531 | ESC built in: **40 A cont / 120 A peak** | 0.184 N·m cont / **0.553 N·m peak** | ❌ **Fails** by the rule's own convention (77 % over the 0.2607 limit at 100 A; also over at its 120 A peak) |

### Fusion SE details that matter (from Hobbywing's product page, read 9 Dec 2026)
- Product numbers 1800 KV = 30404317, 1200 KV = 30404318; 1/10 **rock-crawler** system, motor and FOC ESC in one can.
- Cont./peak current 40 A / 120 A; input 2-3S LiPo (not 4S); BEC 6 V / 7.4 V @ 4 A (6 A peak); size Ø36 × 58.1 mm; shaft 3.175 mm, 16.5 mm exposed; 4 poles; 201 g; XT60; no firmware upgrade; programmed by SET button or LED program box only.
- No-load speed at 3S (11.1 V): 1800 × 11.1 ≈ 20,000 rpm, versus Velineon on 4S: 3500 × 14.8 ≈ 51,800 rpm. Even ignoring the torque rule, it is a slow crawler motor: with Slash gearing the car would top out at roughly 40 % of a Velineon car's speed.
- Its ESC cannot be commanded or read by ROS like a VESC (no UART/CAN telemetry, no current limit setting we could show the organisers).

## 4. Recommendation
1. **Race motor: Velineon 3500 + VESC 6 MkVI** (18 of 29 published ICRA 2026 hardware lists use a Velineon 3500 and 22 of 29 a VESC; see `02_github_repos/past_races/icra2026/icra2026_team_hardware.csv`). It is legal by definition and comes in the Slash 4x4 VXL.
2. If a sensored motor is wanted for smooth low-speed FOC: **Hobbywing EZRUN 3652SD G3 3300 KV** (0.252 N·m by the rule's convention, used by two top teams).
3. Keep the **Fusion SE 1800 KV for the BFMC development car / test mule only**. Do not plan to race it.
4. Put the KV, the 8.3/KV calculation and the VESC current limit in the registration hardware list, and email the organisers to confirm the interpretation (VERIFY).

## 5. Unverified points
- The 8.3/KV convention is inferred from the numbers (it reproduces 0.237 exactly); the organisers have not written it down. VERIFY.
- Whether a lower-KV motor becomes legal with a VESC current cap (e.g. 1800 KV capped at ~56 A gives 0.26 N·m) is not addressed by the rule text. Ask.
