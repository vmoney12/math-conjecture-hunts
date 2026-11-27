"""Recheck a saved cut pool with SCIP (a third, independent MIP solver).  Reduced model,
formula weights (emc_ilp.weight).  Relaxation of the true problem: optimum == conjectured value proves the bound."""
import itertools, sys, time
from math import comb
import numpy as np
from pyscipopt import Model, quicksum
sys.path.insert(0, '.')
from emc_ilp import weight
k, s, n = int(sys.argv[1]), int(sys.argv[2]), int(sys.argv[3])
m = (s + 1) * k
G = list(itertools.combinations(range(1, m + 1), k)); idx = {B: i for i, B in enumerate(G)}
mk = lambda B: sum(1 << (b - 1) for b in B); midx = {mk(B): i for i, B in enumerate(G)}
pool = np.load(f"cuts_k{k}_s{s}.npy")
md = Model(); md.hideOutput(); md.setParam("limits/time", 1100); md.setParam("limits/gap", 0.0)
x = [md.addVar(vtype="B") for _ in G]
for B in G:
    for i in range(k):
        lo = B[i - 1] if i > 0 else 0
        if B[i] - 1 > lo:
            md.addCons(x[idx[B]] <= x[idx[B[:i] + (B[i] - 1,) + B[i + 1:]]])
for P in pool:
    md.addCons(quicksum(x[midx[int(M)]] for M in P) <= s)
md.setObjective(quicksum(weight(B, k, m, n) * x[idx[B]] for B in G), "maximize")
t = time.time(); md.optimize()
conj = max(comb(m - 1, k), comb(n, k) - comb(n - s, k))
print(f"pool-SCIP k={k} s={s} n={n}: {md.getStatus()} obj={md.getObjVal() if md.getNSols() else None} bound={md.getDualbound():.3f} conj={conj} t={time.time()-t:.0f}s", flush=True)
