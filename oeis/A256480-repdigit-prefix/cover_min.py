# Solve A256480 covering for period L with primes <= maxp, then drop unneeded moduli (largest first).
import sys, time, math
from pysat.solvers import Solver
import cover
L = int(sys.argv[1]); maxp = int(float(sys.argv[2])); tl = float(sys.argv[3]) if len(sys.argv) > 3 else 1e9
P = cover.load_primes('fac.out', L, maxp)
r, bad = cover.build(L, P)
if r is None: print('L', L, 'maxp', maxp, 'cell never coverable', bad); sys.exit()
clauses, pool, info = r
def cells_of(p, v):
    o = P[p]; c = set()
    for (vv, cc) in cover.options_for(p, o, 20000):
        if vv == v:
            for (d, m0, oo) in cc: c.update((d, m) for m in range(m0, L, oo))
            return c
    return c
c3 = {(d, m) for d in range(1, 10) for m in range(L) if (d * m) % 3 == 0 and (L % 3 == 0 or d % 3 == 0)}
allc = {(d, m) for d in range(1, 10) for m in range(L)}
t = time.time()
s = Solver(name='cadical153', bootstrap_with=clauses)
ok = s.solve_limited(expect_interrupt=False) if False else s.solve()
if not ok: print('L', L, 'maxp', maxp, 'UNSAT', round(time.time()-t,1)); sys.exit()
model = set(x for x in s.get_model() if x > 0)
chosen = sorted((info[x] for x in model if x in info), key=lambda pv: -pv[0])
cov = {pv: cells_of(*pv) for pv in chosen}
cur = list(chosen)
for pv in chosen:
    rest = [q for q in cur if q != pv]
    u = set(c3).union(*(cov[q] for q in rest))
    if u >= allc: cur = rest
digits = sum(math.log10(p) for p, v in cur) + math.log10(30)
print('L', L, 'maxp', maxp, 'SAT', round(time.time()-t,1), 's; moduli kept', len(cur), 'of', len(chosen), '; n about', math.ceil(digits)+1, 'digits', flush=True)
with open(f'min_{L}_{maxp}.out', 'w') as f:
    f.write('n mod 3 = [0]\n')
    for p, v in sorted(cur): f.write(f'p {p} ord {P[p]} v {v}\n')
