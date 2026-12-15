# RR27 chassis brief for Prof. Shweta Agarwala (meeting 16 Dec 2026, 11:00)

5-page A4 PDF sent ahead of the chassis design / material selection meeting.
1. Cover: what we build, design status, accuracy caveats
2. CAD views (side, top, front) with overall dimensions; parts we make
3. Target weight, mass budget (CAD rev C roll-up = 3,877 g), plate+deck mass by material, CG table
4. Rules that affect the chassis (General Rules v3.2026 draft) + 3D off-road load cases (estimates)
5. Material options (3 mm CF, 3/4 mm 6061-T6, stock tub, G10), fabrication routes, questions for her

Numbers: CP01+CP02+CP08 in carbon = 393 g (fits 350-450 g); 6061 plate + CF deck = 523 g; all 6061 = 685 g.
Signature box 389 g + mast 230 g are the largest made-part masses.

Rebuild: CAD meshes from rr27-chassis/finalcar_revC/source/full_check.py (needs cadquery, shapely, vtk) ->
`xvfb-run python3 rend.py meshes.pkl img` -> `python3 figs.py` -> `node pdf.js pack.html out.pdf` (paths in pack.html are ../img/).
