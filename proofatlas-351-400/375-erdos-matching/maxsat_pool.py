"""MaxSAT recheck of a saved EMC pool (PySAT RC2, core-guided, SAT-solver based;
shares no code with the MIP/CP-SAT checks).  Variables: one per k-subset of [m].
Hard: shift implications and the pool's partition clauses (each validated).
Soft: x_B with weight |tau^{-1}(B)|, counted by brute force over C([n],k).
Max |F| <= total - (min cost).   Usage: maxsat_pool.py k s n [pool.npy] [split]
With 'split': hard units x_A, x_B for A={1..k-1,m}, B={s+1..s+k} (case 3 of emc_split_cpsat.py)."""
import sys, time, itertools as it
from math import comb
import numpy as np
from pysat.formula import WCNF
from pysat.examples.rc2 import RC2Stratified

k, s, n = map(int, sys.argv[1:4])
pool = sys.argv[4] if len(sys.argv) > 4 else f"cuts_k{k}_s{s}.npy"
split = len(sys.argv) > 5 and sys.argv[5] == "split"
m = (s+1)*k
sets = list(it.combinations(range(1, m+1), k))
idx = {B: i+1 for i, B in enumerate(sets)}
bym = {sum(1 << (b-1) for b in B): i+1 for i, B in enumerate(sets)}
w = [0]*(len(sets)+1)
for A in it.combinations(range(1, n+1), k):
    w[idx[tuple(min(a, m-k+i+1) for i, a in enumerate(A))]] += 1
assert sum(w) == comb(n, k)
W = WCNF()
for B in sets:
    Bs = set(B)
    for b in B:
        if b > 1 and (b-1) not in Bs:
            W.append([-idx[B], idx[tuple(sorted(Bs - {b} | {b-1}))]])
P = np.load(pool)
full = (1 << m) - 1
for row in P:
    ms = [int(x) for x in row]
    assert len(ms) == s+1 and all(bin(x).count("1") == k for x in ms)
    acc = 0
    for x in ms:
        assert acc & x == 0; acc |= x
    assert acc == full
    W.append([-bym[x] for x in ms])
if split:
    W.append([idx[tuple(range(1, k)) + (m,)]]); W.append([idx[tuple(range(s+1, s+k+1))]])
for i in range(1, len(sets)+1):
    W.append([i], weight=w[i])
conj = max(comb(m-1, k), comb(n, k)-comb(n-s, k))
t0 = time.time()
# optional RC2 settings (env RC2CFG = "stratified|plain,solver,exhaust01,minz01"); default as before
import os
cfg = os.environ.get("RC2CFG", "stratified,g4,1,1").split(",")
from pysat.examples.rc2 import RC2
Cls = RC2Stratified if cfg[0] == "stratified" else RC2
with Cls(W, solver=cfg[1], adapt=True, exhaust=cfg[2] == "1", minz=cfg[3] == "1") as r:
    model = r.compute()
    cost = r.cost
best = comb(n, k) - cost
print(f"maxsat{' split' if split else ''} [{','.join(cfg)}] k={k} s={s} n={n}: max={best} conj={conj} pool={len(P)} t={time.time()-t0:.0f}s", flush=True)
