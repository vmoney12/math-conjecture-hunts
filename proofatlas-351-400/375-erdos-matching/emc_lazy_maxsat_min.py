"""emc_lazy_maxsat.py with strengthened cuts (cutmin.Lowerer).  Same output format; pool file
cuts_min_k{k}_s{s}.npy (cwd).  Usage: emc_lazy_maxsat_min.py k s n1,n2,... [cap] [wall_seconds] [noadapt]"""
import sys, os, time, json, random, itertools as it
from math import comb
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from emc_lazy import mask
from fastpm2 import find_pms   # pruned C search (fastpm2.c), same partitions as fastpm on shifted families
from cutmin import Lowerer
from pysat.formula import WCNF
from pysat.examples.rc2 import RC2Stratified

k, s = int(sys.argv[1]), int(sys.argv[2])
ns = [int(x) for x in sys.argv[3].split(",")]
cap = int(sys.argv[4]) if len(sys.argv) > 4 else 20000
wall = float(sys.argv[5]) if len(sys.argv) > 5 else 1e9
adapt = (sys.argv[6] != "noadapt") if len(sys.argv) > 6 else True
T0 = time.time()
m = (s+1)*k
sets = list(it.combinations(range(1, m+1), k))
var = {mask(B): i+1 for i, B in enumerate(sets)}
masks = [mask(B) for B in sets]
L = Lowerer(m, k)
def weight(B, n):
    for j in range(1, k+1):
        if B[j-1] == m-k+j:
            return comb(n-(m-k+j)+1, k-j+1)
    return 1
shift = []
for B in sets:
    Bs = set(B)
    for b in B:
        if b > 1 and (b-1) not in Bs:
            shift.append([-var[mask(B)], var[mask(tuple(sorted(Bs - {b} | {b-1})))]])
pf = f"cuts_min_k{k}_s{s}.npy"
pool = [tuple(int(x) for x in r) for r in np.load(pf)] if os.path.exists(pf) else []
seen = set(tuple(sorted(r)) for r in pool)
print(f"loaded {len(pool)} cuts", flush=True)
rng = random.Random(1)
for n in ns:
    t0 = time.time()
    conj = max(comb(m-1, k), comb(n, k)-comb(n-s, k))
    rounds, status = 0, "OPEN"
    while True:
        if time.time() - T0 > wall:
            status = "WALL"; break
        W = WCNF()
        for c in shift: W.append(c)
        for r in pool: W.append([-var[x] for x in r])
        for i, B in enumerate(sets): W.append([i+1], weight=weight(B, n))
        ts = time.time()
        with RC2Stratified(W, solver="g4", adapt=adapt, exhaust=True, minz=True) as rc:
            model = rc.compute(); rounds += 1
            assert model is not None
            val = comb(n, k) - rc.cost
        tsolve = time.time() - ts
        chosen = [masks[l-1] for l in model if l > 0]
        new = find_pms(chosen, m, k, s+1, cap, rng)
        added = 0
        for r in new:
            key = tuple(sorted(L.lower(r)))
            if key not in seen:
                seen.add(key); pool.append(key); added += 1
        print(f"  n={n} round {rounds}: relax opt {val} (conj {conj}), |G|={len(chosen)}, found {len(new)}, added {added}, solve {tsolve:.0f}s, t={time.time()-t0:.0f}s", flush=True)
        if not new:
            status = "OPTIMAL"; break
        np.save(pf, np.array(pool, dtype=np.int64))
    rec = dict(k=k, s=s, n=n, status=status, opt=val, conj=conj, rounds=rounds, cuts=len(pool), time=round(time.time()-t0, 1))
    print(json.dumps(rec), flush=True)
    open(f"lazymsmin_k{k}_s{s}.json", "a").write(json.dumps(rec) + "\n")
    if status != "OPTIMAL": break
