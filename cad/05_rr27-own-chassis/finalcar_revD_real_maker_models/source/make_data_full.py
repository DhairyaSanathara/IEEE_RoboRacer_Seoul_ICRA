"""Writes fusion/RR27_FullCar/rr27_fullcar_data.json (rev B full car)."""
import sys, os, json
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import slash_model as S, rr27_chassis_design as R, rr27_full_car as F
from ref_filter import REF
FLAT = ['CP01', 'CP02', 'CP06', 'CP08', 'CP09', 'CP11a', 'CP11b', 'CP11c', 'CP11d', 'CP11e', 'CP11f', 'CP15']
D = dict(mine=[p.data() for p in R.PARTS], flat=FLAT,
         ref_parts=[S.PARTS[k].data() for k in sorted(set(k for k, *_ in REF))],
         ref_inst=[(k, [list(r) for r in Rm], list(t), g) for k, Rm, t, g in REF],
         elec=[dict(part=p.data(), group=g, reserved=r) for p, g, r in F.ELEC],
         bought=R.BOUGHT + F.BOUGHT_B,
         step_models=[dict(key=k, name=n, pn=pn, group=g, file=fn, R=[list(r) for r in Rm], t=list(t)) for k, n, pn, g, fn, Rm, t in F.STEP_MODELS])
p = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'fusion/RR27_FullCar/rr27_fullcar_data.json')
json.dump(D, open(p, 'w'), separators=(',', ':'))
print(len(D['mine']), 'mine', len(D['elec']), 'elec', len(D['ref_inst']), 'ref inst', os.path.getsize(p), 'bytes')
