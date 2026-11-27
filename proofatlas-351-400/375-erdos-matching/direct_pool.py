"""Untruncated check with a saved cut pool: one CP-SAT variable per k-subset of [n], shiftedness,
and the pool's partition constraints (on [m]).  A relaxation of the true problem (Lemma 1), so an
optimum equal to the conjectured value proves the bound with no use of the truncation weights."""
import itertools, sys, time
from math import comb
import numpy as np
from ortools.sat.python import cp_model
k, s = int(sys.argv[1]), int(sys.argv[2]); ns = [int(x) for x in sys.argv[3].split(",")]
m = (s + 1) * k
pool = np.load(f"cuts_k{k}_s{s}.npy")
def unmask(M):
    return tuple(i + 1 for i in range(m) if (M >> i) & 1)
pool_sets = [[unmask(int(M)) for M in P] for P in pool]
for n in ns:
    S = list(itertools.combinations(range(1, n + 1), k)); idx = {B: i for i, B in enumerate(S)}
    md = cp_model.CpModel(); x = [md.NewBoolVar("") for _ in S]
    for B in S:
        for i in range(k):
            lo = B[i - 1] if i > 0 else 0
            if B[i] - 1 > lo:
                md.AddImplication(x[idx[B]], x[idx[B[:i] + (B[i] - 1,) + B[i + 1:]]])
    for P in pool_sets:
        md.Add(sum(x[idx[B]] for B in P) <= s)
    md.Maximize(sum(x))
    sv = cp_model.CpSolver(); sv.parameters.max_time_in_seconds = 900; sv.parameters.num_workers = 3
    t = time.time(); st = sv.Solve(md)
    conj = max(comb(m - 1, k), comb(n, k) - comb(n - s, k))
    print(f"direct-pool k={k} s={s} n={n}: {sv.StatusName(st)} obj={int(sv.ObjectiveValue())} bound={int(sv.BestObjectiveBound())} conj={conj} vars={len(S)} t={time.time()-t:.1f}s", flush=True)
