"""Second check for lazily generated cases: solve the reduced program with only the saved cut pool,
using CP-SAT and brute-force weights.  The pool is a subset of all partition constraints, so this is a
relaxation; an optimum equal to the conjectured value therefore proves the bound by itself."""
import itertools, sys, time
from math import comb
from collections import Counter
import numpy as np
from ortools.sat.python import cp_model
k, s = int(sys.argv[1]), int(sys.argv[2]); ns = [int(x) for x in sys.argv[3].split(",")]
m = (s + 1) * k
G = list(itertools.combinations(range(1, m + 1), k))
mk = lambda B: sum(1 << (b - 1) for b in B)
midx = {mk(B): i for i, B in enumerate(G)}
pool = np.load(f"cuts_k{k}_s{s}.npy")
full = (1 << m) - 1
for P in pool:  # sanity: every cut is a genuine partition of [m] into s+1 k-sets
    assert len(P) == s + 1 and all(int(M) in midx for M in P)
    acc = 0
    for M in P:
        assert acc & int(M) == 0; acc |= int(M)
    assert acc == full
print(f"pool: {len(pool)} partitions, all valid", flush=True)
for n in ns:
    w = Counter()
    for A in itertools.combinations(range(1, n + 1), k):
        w[tuple(min(A[i], m - k + 1 + i) for i in range(k))] += 1
    md = cp_model.CpModel(); x = [md.NewBoolVar("") for _ in G]
    idx = {B: i for i, B in enumerate(G)}
    for B in G:
        for i in range(k):
            lo = B[i - 1] if i > 0 else 0
            if B[i] - 1 > lo:
                md.AddImplication(x[idx[B]], x[idx[B[:i] + (B[i] - 1,) + B[i + 1:]]])
    for P in pool:
        md.Add(sum(x[midx[int(M)]] for M in P) <= s)
    md.Maximize(sum(w[B] * x[idx[B]] for B in G))
    sv = cp_model.CpSolver(); sv.parameters.max_time_in_seconds = 900; sv.parameters.num_workers = 4
    t = time.time(); st = sv.Solve(md)
    conj = max(comb(m - 1, k), comb(n, k) - comb(n - s, k))
    print(f"pool-CPSAT k={k} s={s} n={n}: {sv.StatusName(st)} obj={int(sv.ObjectiveValue())} bound={int(sv.BestObjectiveBound())} conj={conj} t={time.time()-t:.1f}s", flush=True)
