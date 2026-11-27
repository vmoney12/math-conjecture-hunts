"""Probe: how fast can CP-SAT close the bound on the case-3 (split) model with a fixed pool?
Usage: bound_probe.py k s n pool.npy seconds workers subsolvers(comma list or 'default')"""
import sys, itertools as it, time, numpy as np
from math import comb
from ortools.sat.python import cp_model
k, s, n = map(int, sys.argv[1:4]); pf = sys.argv[4]; secs = float(sys.argv[5]); wk = int(sys.argv[6]); subs = sys.argv[7]
m = (s+1)*k
sets = list(it.combinations(range(1, m+1), k)); N = len(sets)
mask = lambda B: sum(1 << (b-1) for b in B); midx = {mask(B): i for i, B in enumerate(sets)}
def weight(B):
    for j in range(1, k+1):
        if B[j-1] == m-k+j: return comb(n-(m-k+j)+1, k-j+1)
    return 1
w = [weight(B) for B in sets]; assert sum(w) == comb(n, k)
conj = max(comb(m-1, k), comb(n, k)-comb(n-s, k))
md = cp_model.CpModel(); x = [md.NewBoolVar(f"x{i}") for i in range(N)]
for B in sets:
    Bs = set(B)
    for b in B:
        if b > 1 and (b-1) not in Bs:
            md.AddImplication(x[midx[mask(B)]], x[midx[mask(tuple(sorted(Bs - {b} | {b-1})))]])
for P in np.load(pf): md.AddBoolOr([x[midx[int(M)]].Not() for M in P])
md.Add(x[midx[mask(tuple(range(1, k)) + (m,))]] == 1); md.Add(x[midx[mask(tuple(range(s+1, s+k+1)))]] == 1)
md.Maximize(sum(w[i]*x[i] for i in range(N)))
sv = cp_model.CpSolver(); sv.parameters.num_workers = wk; sv.parameters.max_time_in_seconds = secs
if subs == "core1": sv.parameters.optimize_with_core = True
elif subs != "default": sv.parameters.subsolvers.extend(subs.split(","))
sv.parameters.log_search_progress = True; sv.parameters.log_to_stdout = True
st = sv.StatusName(sv.Solve(md))
print(f"PROBE k={k} s={s} n={n} subs={subs} status={st} best={sv.ObjectiveValue():.0f} bound={sv.BestObjectiveBound():.0f} conj={conj}", flush=True)
