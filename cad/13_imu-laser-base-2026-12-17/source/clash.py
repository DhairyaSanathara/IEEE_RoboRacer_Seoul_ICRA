import sys, os, itertools, importlib.util, cadquery as cq
a = cq.importers.importStep(sys.argv[1]).val()
sol = a.Solids(); print(len(sol))
bad = 0
for i, j in itertools.combinations(range(len(sol)), 2):
    v = sol[i].intersect(sol[j]).Volume()
    if v > 0.01: bad += 1; print('overlap', i, j, round(v, 3))
print('overlaps', bad)
