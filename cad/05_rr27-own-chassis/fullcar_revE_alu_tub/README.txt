RR27 full car rev E (13 Dec 2026) - Traxxas Slash 4x4 VXL 68386-4 on the aluminium tub v3, built in Sd's Fusion
Fusion: NEW project "RR27 Full Car (Slash 68386-4)", design "RR27 full car rev E - Slash 68386-4 on aluminium tub v3".
Contents (one assembly, car frame: X forward, Z up, cm):
- Aluminium tub v3 (6061-T6 4 mm, 310 x 180) replacing the plastic 6822 tub, floor at z = 22 mm.
- Traxxas running gear: front/rear bulkheads + diffs, suspension, shocks, steering, driveline, transmission, wheels, body mounts.
  No real Traxxas CAD exists publicly; these are our models built from the Traxxas 68386-4 exploded views (dimensions VERIFY).
- Real maker CAD for electronics (from the team's Inventor/Fusion library): Jetson Orin Nano dev kit (P3766/P3768/P3767),
  Nucleo-F401RE, cameras, IMU, battery, plus wiring and fasteners from rev D.
- RR27 race kit: top brace CP02, electronics deck CP08, camera mast CP09/CP10, signature box CP11, IMU cradle CP12/13,
  encoder bracket CP14, front bumper CP15 + foam.
- Removed vs rev D: our own plate chassis CP01, motor mount CP03, servo blocks CP05, battery strap/stops CP06/07
  (the Traxxas stock mounts are used instead; stock motor mount and servo mount are not modelled yet).
Envelope 598 x 298 x 310 mm (incl. bumper foam) - inside the ICRA 2027 band (511-625 x 266-326, H <= 400).
Fusion mass readout is not valid (many maker models carry default material); use the rev C/D estimate (~3.9 kg) until weighed.
build_revE.py rebuilds it; probe*.py list what is in the roboraccer project.
