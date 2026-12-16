"""Write the controlling sections: SolidWorks 'Curve Through XYZ Points' files (.sldcrv, mm), one 3D DXF with every
section in place, a 2D DXF sheet of sections, and a CSV of the station tables."""
import sys, os, csv, math
import ezdxf
sys.path.insert(0, os.path.dirname(__file__))
import aero_body as A

od = sys.argv[1]; cd = os.path.join(od, 'sections_sldcrv'); os.makedirs(cd, exist_ok=True)
groups = [('MAIN', A.MAIN, 0.0), ('PODL', A.PODS, A.POD_YC), ('PODR', A.PODS, -A.POD_YC), ('CAMPOD', A.CAMPOD, 0.0),
          ('SCOOP', [(x, w, w, 160.0, zt, 6.0, 6.0) for x, w, zt in A.SCOOP], A.SCOOP_YC)]
d3 = ezdxf.new('R2010'); m3 = d3.modelspace()
d2 = ezdxf.new('R2010'); m2 = d2.modelspace()
rows = []
for gi, (g, st, yc) in enumerate(groups):
    if g not in d3.layers: d3.layers.add(g, color=gi + 1); d2.layers.add(g, color=gi + 1)
    for j, s in enumerate(st):
        pts = A.sec_pts(s, yc, 72)
        fn = os.path.join(cd, '%s_%02d_x%+06.1f.sldcrv' % (g, j, s[0]))
        with open(fn, 'w') as f:
            for p in pts + [pts[0]]:
                f.write('%.3fmm %.3fmm %.3fmm\n' % p)
        m3.add_polyline3d([p for p in pts], close=True, dxfattribs={'layer': g})
        # 2D: section drawn in YZ, offset in a grid per group
        ox = j * 300.0; oy = -gi * 300.0
        m2.add_lwpolyline([(p[1] + ox, p[2] + oy) for p in pts], close=True, dxfattribs={'layer': g})
        m2.add_text('%s x=%+.0f' % (g, s[0]), height=8, dxfattribs={'layer': g}).set_placement((ox - 60, oy + 20))
        rows.append(dict(group=g, idx=j, x=s[0], y_centre=yc, half_w_bottom=s[1], half_w_top=s[2], z_bottom=s[3], z_top=s[4], exp_top=s[5], exp_bottom=s[6], width_blend_p=(s[7] if len(s) > 7 else 1.0)))
# ground line + reference in 2D sheet
d3.saveas(os.path.join(od, 'RR27_aero_sections_3D.dxf'))
d2.saveas(os.path.join(od, 'RR27_aero_sections_2D_sheet.dxf'))
with open(os.path.join(od, 'RR27_aero_stations.csv'), 'w', newline='') as f:
    w = csv.DictWriter(f, fieldnames=list(rows[0].keys())); w.writeheader(); w.writerows(rows)
print(len(rows), 'sections')
