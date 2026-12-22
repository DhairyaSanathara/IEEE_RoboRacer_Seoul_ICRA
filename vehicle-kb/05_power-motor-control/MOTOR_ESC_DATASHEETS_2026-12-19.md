# Motor + ESC datasheets for both cars (19 Dec 2026)

Official maker files for the two drive systems:

- **Bosch / BFMC test car:** Hobbywing QuicRun Fusion SE 1800 Kv (motor and ESC in one unit, part 30404317). The 10 Dec voice note names this unit. The BFMC CAD only says "BLDC motor", so **check the label on the car**.
- **RR27 RoboRacer car:** Traxxas Velineon 3500 Kv (3351R, comes in the Slash 4x4 Ultimate 68277-4) driven by a Flipsky FSESC 6.7 PRO (VESC 6), aluminium case with anti-spark switch.

## Files

| Folder | File | Source |
|---|---|---|
| [`RRP-128_.../datasheet/`](RRP-128_Hobbywing-QuicRun-Fusion-SE-1800-KV-motor-ESC/datasheet/) | `Hobbywing_QuicRun_Fusion_SE_user_manual_official.pdf` (16.3 MB, scanned images only) | hobbywing.com product page "Manuals" link, downloaded again 19 Dec 2026. It is byte-identical to the 9 Dec knowledge-base copy |
| | `Hobbywing_QuicRun_Fusion_SE_leaflet.pdf` | 9 Dec knowledge base |
| | `Hobbywing_Fusion_SE_spec_table_2026-12-19.txt` | hobbywing.com spec table, copied word for word |
| [`../03_drivetrain/RRP-031_.../datasheet/`](../03_drivetrain/RRP-031_Brushless-motor-Velineon-3500-kV-sensorless/datasheet/) | `Traxxas_Velineon_3500_3351R_instructions_official.pdf` | Traxxas instruction sheet for 3351R (the motor's datasheet) |
| | `Traxxas_Velineon_3500_rebuild_3352R_official.pdf` | Traxxas rebuild instructions (bearings, bushings) |
| [`RRP-047_.../datasheet/`](RRP-047_VESC-motor-controller-FSESC-6-7-PRO-aluminium-ca/datasheet/) | `Flipsky_FSESC_6.7_PRO_aluminium_case_manual_official.pdf` | flipsky.net product page "Manual download" link (aluminium case version) |
| | `Flipsky_FSESC_6.7_PRO_heat_sink_manual_official.pdf` | flipsky.net product page (heat-sink version) |
| | `Flipsky_FSESC_6.7_PRO_product_page_text_2026-12-19.txt` | flipsky.net product page spec text, copied word for word |

Traxxas does not publish a full motor datasheet. Its instruction sheet is the only official spec source, and it gives no current rating or shaft size. traxxas.com product pages returned 404 to a script, so the numbers below come from the PDF.

## Key specs side by side

| Spec | Hobbywing Fusion SE 1800 Kv (Bosch car) | Traxxas Velineon 3500 (RR27) | Flipsky FSESC 6.7 PRO (RR27 ESC) |
|---|---|---|---|
| Kv | 1800 RPM/V (also sold as 1200) | 3500 RPM/V | n/a (VESC, ERPM limit 150,000) |
| Max current | 40 A continuous / 120 A peak (built-in ESC) | Not published by Traxxas | **Conflict:** product page says 60 A cont. / 150 A burst; the manual PDF says 70 A / 200 A |
| Voltage | 2-3S LiPo (6-9 cell NiMH), **no 4S** | No rating published. Made for the 3S VXL-3s ESC | **Conflict:** product page says 8-60 V; the manual PDF says **14-60 V (4S-13S)** |
| Motor type | Sensored, FOC, 4-pole, IP67 | Sensorless, sintered NdFeB | Modes DC / BLDC / FOC; sensors Hall, ABI, AS5047 |
| Can / size | Ø36 x 58.1 mm (540 size) | Ø36 x 56.1 mm (540 size) | Alu case 100 x 92 x 22.5 mm (page) vs 95 x 92 x 24.5 mm (manual) |
| Shaft | 3.175 mm (1/8 in), 16.5 mm exposed | Not in the Traxxas sheet. Community says 3.175 mm, one dealer says 2.8 mm. **Measure it** | n/a |
| Mounting | 540 standard: 2 x M3 on 25 mm circle (VERIFY, the manual is image-only) | 3 x 8 mm flat-head M3 screws (Traxxas 3931) into the motor plate. 540 pattern | Case tabs, not given in the datasheet (VERIFY) |
| Weight | 201 g with wires (motor **and** ESC) | 248 g (motor only) | 380 g with case |
| Wires / connectors | 14 AWG 200 mm input, XT60 | 12 AWG, Traxxas 3.5 mm bullets | 12 AWG motor wires. BEC 5 V 1.5 A + 3.3 V 1 A (page) or 5 V 1 A (manual). USB, CAN, UART, PPM |
| Bearings / rebuild | Sealed unit, no firmware upgrade | 5 x 11 x 4 mm ball bearings x2 (kit 3352R) | Firmware 7.0 from factory (VESC Tool) |

## What this changes

1. **FSESC 6.7 PRO on 3S: possible problem.** Our drive battery is a 3S pack (11.1 V nominal, 12.6 V full). The product page allows 8 V and up, which is fine. The manual PDF says 14 V minimum (4S). The manual's text matches the spec block of the *Mini* FSESC 6.7 PRO word for word, so it was probably copied from that product. Still, **ask Flipsky before ordering** whether the 6.7 PRO aluminium-case version runs on 3S, or plan on a 4S pack.
2. **The Fusion SE stays bench-only.** By the organisers' torque formula, 1800 Kv fails the rule. This was found on 9 Dec and the datasheet confirms the Kv. It also can't take 4S.
3. **Velineon shaft size and current are still unknown from the maker.** Measure the shaft with calipers when the Slash arrives, before buying pinions or a magnet collar. Set the VESC motor current limit from the motor-detect results, not from a datasheet.

## Where else these files are

- Google Drive: [Datasheets - motor and ESC, both cars (19 Dec 2026)](https://drive.google.com/drive/folders/150HcOQROiq6XqKa1ygonVu3Uw4bXALuQ) in 05_VEHICLE_KB. The 16 MB Hobbywing manual is too big to upload to Drive through Claude, so Drive has a 2 MB 300 dpi copy and the original is in this repo only.
- The PART.md pages for RRP-031, RRP-047 and RRP-128 (vehicle-kb, PR #21) still link to the older knowledge-base copies. Point them at these `datasheet/` folders when PR #21 is merged.
