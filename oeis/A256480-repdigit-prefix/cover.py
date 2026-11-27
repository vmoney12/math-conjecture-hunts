# Covering search for A256480: find residues of n mod primes p (ord_10(p) | L) so that
# N(d,m) = d*R_m*10^k + n is divisible by some chosen p for every digit d=1..9 and m mod L.
# v = 9*n*10^(-k) mod p; p | N  <=>  d*(10^m-1) == -v (mod p)  <=> 10^m == 1 - v/d.
import sys, itertools, random, time
from pysat.solvers import Solver
from pysat.card import CardEnc, EncType
from pysat.formula import IDPool

def load_primes(fn, L, maxp=None):
    P = {}
    for line in open(fn):
        f = line.split()
        if f[0] == 'intr': continue
        j, p, pr, o = int(f[0]), int(f[1]), int(f[2]), int(f[3])
        if pr != 1 or o != j: continue
        if L % o: continue
        if p in (2, 3, 5): continue
        if maxp and p > maxp: continue
        P[p] = o
    return P

def options_for(p, o, small_limit):
    pw = {}
    x = 1
    for m in range(o):
        pw[x] = m; x = x * 10 % p
    opts = []
    def cov(v):
        c = []
        for d in range(1, 10):
            if d % p == 0:
                if v == 0: c.extend((d, m, o) for m in range(o))
                continue
            t = (1 - v * pow(d, -1, p)) % p
            if t in pw: c.append((d, pw[t], o))
        return c
    if p <= small_limit:
        for v in range(p):
            opts.append((v, cov(v)))
    else:
        seen = set()
        cand = [0] + [ (d0 * (1 - pow(10, m0, p))) % p for d0 in range(1, 10) for m0 in range(1, o)]
        for v in cand:
            if v in seen: continue
            seen.add(v); opts.append((v, cov(v)))
    # drop dominated-empty
    return [(v, c) for (v, c) in opts if c]

def build(L, P, use3=True, small_limit=20000):
    pool = IDPool()
    cells = {(d, m): [] for d in range(1, 10) for m in range(L)}
    groups = []
    if use3:
        g = []
        for s in range(3):
            var = pool.id(('3', s)); g.append(var)
            for d in range(1, 10):
                for m in range(L):
                    if (d * m + s) % 3 == 0 and (L % 3 == 0 or d % 3 == 0):
                        cells[(d, m)].append(var)
        groups.append(g)
    info = {}
    for p, o in sorted(P.items()):
        g = []
        for v, c in options_for(p, o, small_limit):
            var = pool.id((p, v)); g.append(var); info[var] = (p, v)
            for (d, m0, oo) in c:
                for m in range(m0, L, oo):
                    cells[(d, m)].append(var)
        groups.append(g)
    clauses = []
    for key, lits in cells.items():
        if not lits: return None, key
        clauses.append(lits)
    for g in groups:
        if len(g) > 1:
            enc = CardEnc.atmost(lits=g, bound=1, vpool=pool, encoding=EncType.seqcounter)
            clauses.extend(enc.clauses)
    return (clauses, pool, info), None

if __name__ == '__main__':
    L = int(sys.argv[1]); maxp = int(float(sys.argv[2])) if len(sys.argv) > 2 else None
    P = load_primes('fac.out', L, maxp)
    print('L', L, 'primes', len(P), 'density per digit <=', round(sum(1/o for o in P.values()) + 1/3, 3), flush=True)
    r, bad = build(L, P)
    if r is None:
        print('cell never coverable', bad); sys.exit()
    clauses, pool, info = r
    print('clauses', len(clauses), 'vars', pool.top, flush=True)
    t = time.time()
    with Solver(name='cadical153', bootstrap_with=clauses) as s:
        ok = s.solve()
        print('SAT' if ok else 'UNSAT', round(time.time() - t, 1), 's', flush=True)
        if ok:
            model = set(x for x in s.get_model() if x > 0)
            sol = sorted(info[x] for x in model if x in info)
            s3 = [k[1] for k in [pool.obj(x) for x in model] if isinstance(k, tuple) and k[0] == '3']
            print('n mod 3 =', s3)
            for p, v in sol: print('p', p, 'ord', P[p], 'v', v)
