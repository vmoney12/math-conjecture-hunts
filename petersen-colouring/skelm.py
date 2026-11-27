# Skeletons with doubled edges. Two blocks may be joined by two parallel skeleton edges (they land on
# different ports, so the glued cubic graph is still simple). Any other multi-edge gives a cut of size
# 2 or a nontrivial 3-cut, which a smallest counterexample cannot have.
# Input: lines of nauty multig -T output (nv ne v1 v2 mult ...). Argument: number of blocks m.
import sys, time
from skel import solve_skeleton
from cut3 import ok
m = int(sys.argv[1]); tot = 0; found = 0
for line in sys.stdin:
    a = line.split()
    if len(a) < 2: continue
    n, ne = int(a[0]), int(a[1])
    E = []; dbl = []
    for i in range(ne):
        u, v, mu = int(a[2+3*i]), int(a[3+3*i]), int(a[4+3*i])
        E += [(u, v)] * mu
        if mu > 1: dbl.append((u, v))
    if not dbl: continue          # simple skeletons were searched before
    deg = [0]*n
    for u, v in E: deg[u] += 1; deg[v] += 1
    mn = [v for v in range(n) if deg[v] == 4]
    if len(mn) != m or any(d not in (3, 4) for d in deg): continue
    if any(deg[u] != 4 or deg[v] != 4 for u, v in dbl): continue
    if not ok(n, E, deg): continue
    tot += 1
    bad = solve_skeleton(n, E, mn)
    if bad:
        found += 1
        print('NONCOL', n, E, 'Wnodes', mn, 'choices', bad[:5], 'count', len(bad), flush=True)
print('done multi-skeletons', tot, 'with non-colourable choice', found, time.strftime('%H:%M'), flush=True)
