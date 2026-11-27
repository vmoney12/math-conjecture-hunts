# Covering search for Wu's Conjecture 2 (A090287 sandwich), with 3 not dividing n.
# f(d,m,n) = d*R_m*10^(k+m) + n*10^m + d*R_m, k = digits of n, R_m = (10^m-1)/9.
# Only d in {1,3,7,9} matter (else f ends in an even digit or 5).
# Mod p (p not 2,3,5): with x = 10^m, c = 10^k:  f = (d/9)(x-1)(c x+1) + n x.
# Mod 3: f = 2 d m + n.
# Usage: python3 cover_sand.py L k maxp [out]
import sys, math, time
from collections import defaultdict
from pysat.solvers import Solver
from pysat.card import CardEnc, EncType
from pysat.formula import IDPool

L = int(sys.argv[1]); k = int(sys.argv[2]); maxp = float(sys.argv[3])
out = sys.argv[4] if len(sys.argv) > 4 else f'sand_{L}_{k}.out'
D = [1, 3, 7, 9]
import os; NO11 = os.environ.get('NO11') == '1'

P = {}
for line in open('fac.out'):
    w = line.split()
    if len(w) < 4 or not w[0].isdigit(): continue
    p, isp, o = int(w[1]), int(w[2]), int(w[3])
    if isp == 1 and L % o == 0 and p not in (2, 3, 5) and p <= maxp: P[p] = o

def options(p, o):
    c = pow(10, k, p); i9 = pow(9, -1, p)
    opts = defaultdict(set)
    for d in D:
        for m0 in range(o):
            x = pow(10, m0, p)
            r = (-(d * i9) * (x - 1) * (c * x + 1) * pow(x, -1, p)) % p
            opts[r].add((d, m0))
    if p == 11 and (k % 2 == 0 or NO11): opts.pop(0, None)   # excluded case of the conjecture (NO11: also keep 11 from dividing n)
    return opts

cells = [(d, m) for d in D for m in range(L)]
cid = {c: i for i, c in enumerate(cells)}
pool = IDPool(start_from=1)
cover = defaultdict(list)
info = {}
clauses = []
covset = {}
# modulus 3: n mod 3 in {1,2}; covers d in {1,7} with m = r mod 3 (needs 3 | L)
if L % 3 == 0:
    lits = []
    for r in (1, 2):
        v = pool.id(('p', 3, r)); lits.append(v); info[v] = (3, r)
        cs = {(d, m) for d in (1, 7) for m in range(L) if m % 3 == r}
        covset[(3, r)] = cs
        for cc in cs: cover[cc].append(v)
    clauses += CardEnc.atmost(lits, 1, vpool=pool, encoding=EncType.pairwise).clauses
for p, o in sorted(P.items()):
    opts = options(p, o)
    lits = []
    for r, s in opts.items():
        v = pool.id(('p', p, r)); lits.append(v); info[v] = (p, r)
        cs = {(d, m) for (d, m0) in s for m in range(m0, L, o)}
        covset[(p, r)] = cs
        for cc in cs: cover[cc].append(v)
    if len(lits) > 1:
        clauses += CardEnc.atmost(lits, 1, vpool=pool, encoding=EncType.seqcounter).clauses
bad = [cc for cc in cells if not cover[cc]]
if bad: print('uncoverable cells', bad[:5]); sys.exit()
for cc in cells: clauses.append(cover[cc])
t = time.time()
s = Solver(name='cadical153', bootstrap_with=clauses)
if not s.solve(): print('L', L, 'k', k, 'maxp', maxp, 'UNSAT', round(time.time() - t, 1), flush=True); sys.exit()
model = [x for x in s.get_model() if x > 0 and x in info]
chosen = sorted((info[x] for x in model), key=lambda pr: -pr[0])
cur = list(chosen)
allc = set(cells)
for pr in chosen:
    rest = [q for q in cur if q != pr]
    if set().union(*(covset[q] for q in rest)) >= allc: cur = rest
dig = sum(math.log10(p) for p, r in cur)
print('L', L, 'k', k, 'maxp', maxp, 'SAT', round(time.time() - t, 1), 's; moduli kept', len(cur), 'of', len(chosen),
      '; modulus product about', math.ceil(dig), 'digits', flush=True)
with open(out, 'w') as f:
    f.write(f'k {k} L {L}\n')
    for p, r in sorted(cur): f.write(f'p {p} ord {P.get(p, 1)} r {r}\n')
