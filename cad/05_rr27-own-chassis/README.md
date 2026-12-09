# RR27 chassis work (9 Dec 2026)

Two layouts, both built by one Python file that runs in Fusion (Text Commands, Py: paste the *_oneliner.txt) or in plain Python.
Both pass the General Rules v3.2026-draft envelope. Geometry is simple blocks for parts that are bought or not yet designed.

- `custom_suspension_starter/` : our own chassis plate, diff housings, A-arms, knuckles, rack steering, bought shocks/diffs/CVDs.
  608 x 297 x 330 mm. WB 325, track 252, 110 mm tyres. Front RC 21 mm, rear 30 mm, camber gain -0.6/-0.7 deg per 10 mm,
  shock stroke 34 mm, CVD max 29 deg. Built in Fusion on Sd's PC without errors (84 parts). analysis.json, layout PNG/PDF, DXF.
- `slash_based_layout/` : Traxxas Slash 4x4 (what the official build, ForzaETH, TUM and the organisers use) + our deck on
  4 x 45 mm standoffs, ZED X Mini mast, 4 HC-SR04, foam bumper, raised rear bumper, signature box with VESC inside.
  550 x 296 x 330 mm. Slash shapes are placeholders (VERIFY on the real car).

Open question to Sd (9 Dec): which real chassis to model in full detail (Slash / own detailed like Odysiix BFMC / scaled BFMC).
