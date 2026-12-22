# Fusion script: export EVERY sketch of the open design (all components, incl. x-refs)
# as DXF + a CSV of every sketch dimension and user/model parameter.
# Use: open "Final Assembly" (BFMC car) in Fusion > Utilities > Add-Ins > Scripts > + (create)
#      paste this file as the script body, Run. Output goes to Downloads\BFMC_sketches_<date>.
import adsk.core, adsk.fusion, os, csv, re, datetime, traceback

def run(context):
    ui = None
    try:
        app = adsk.core.Application.get(); ui = app.userInterface
        design = adsk.fusion.Design.cast(app.activeProduct)
        out = os.path.join(os.path.expanduser('~'), 'Downloads',
                           'BFMC_sketches_' + datetime.date.today().isoformat())
        os.makedirs(out, exist_ok=True)
        clean = lambda s: re.sub(r'[^A-Za-z0-9_.-]+', '_', s)
        rows = []; n = 0
        for comp in design.allComponents:
            cdir = os.path.join(out, clean(comp.name)); os.makedirs(cdir, exist_ok=True)
            for sk in comp.sketches:
                n += 1
                try: sk.saveAsDXF(os.path.join(cdir, clean(sk.name) + '.dxf'))
                except: pass
                for d in sk.sketchDimensions:
                    p = d.parameter
                    rows.append([comp.name, sk.name, p.name if p else '', p.expression if p else '',
                                 round(p.value * 10, 4) if p and p.unit == 'mm' else (p.value if p else '')])
        with open(os.path.join(out, 'sketch_dimensions.csv'), 'w', newline='') as f:
            w = csv.writer(f); w.writerow(['component', 'sketch', 'parameter', 'expression', 'value_mm_or_rad']); w.writerows(rows)
        with open(os.path.join(out, 'all_parameters.csv'), 'w', newline='') as f:
            w = csv.writer(f); w.writerow(['parameter', 'expression', 'unit', 'comment'])
            for p in design.allParameters: w.writerow([p.name, p.expression, p.unit, p.comment])
        ui.messageBox(f'Exported {n} sketches to\n{out}')
    except:
        if ui: ui.messageBox(traceback.format_exc())
