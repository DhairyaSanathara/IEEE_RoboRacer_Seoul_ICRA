"""Writes fusion/RR27_Chassis/rr27_data.json for the Fusion script."""
import sys, os, json
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import slash_model as S, rr27_chassis_design as R
from ref_filter import REF
D = dict(mine=[p.data() for p in R.PARTS], flat=['CP01', 'CP02', 'CP06'],
         ref_parts=[S.PARTS[k].data() for k in sorted(set(k for k, *_ in REF))],
         ref_inst=[(k, [list(r) for r in Rm], list(t), g) for k, Rm, t, g in REF],
         bought=R.BOUGHT)
p = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'fusion/RR27_Chassis/rr27_data.json')
json.dump(D, open(p, 'w'), separators=(',', ':'))
print(len(D['mine']), 'mine', len(D['ref_parts']), 'ref parts', len(D['ref_inst']), 'ref inst', os.path.getsize(p), 'bytes')
