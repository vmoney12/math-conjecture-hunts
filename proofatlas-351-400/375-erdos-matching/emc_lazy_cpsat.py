"""Lazy-constraint loop with CP-SAT (exact integers) instead of HiGHS; otherwise as emc_lazy.py.
Each partition constraint 'not all s+1 parts chosen' is a clause.  Weights counted by brute force.
Usage: python3 emc_lazy_cpsat.py k s n1,n2,... [workers]"""
import itertools, sys, time, json, os
from math import comb
from collections import Counter
import numpy as np
from ortools.sat.python import cp_model
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from emc_lazy import mask, find_pms

def run(k, s, ns, cap=50000, workers=3, roundlimit=900, log=print, shuffle=False, wall=None):
    import random; rng = random.Random(12345) if shuffle else None; T0 = time.time()
    m = (s + 1) * k; t = s + 1
    G = list(itertools.combinations(range(1, m + 1), k)); idx = {B: i for i, B in enumerate(G)}
    masks = [mask(B) for B in G]; midx = {M: i for i, M in enumerate(masks)}; N = len(G)
    md = cp_model.CpModel(); x = [md.NewBoolVar(f"x{i}") for i in range(N)]
    for B in G:
        for i in range(k):
            lo = B[i - 1] if i > 0 else 0
            if B[i] - 1 > lo:
                md.AddImplication(x[idx[B]], x[idx[B[:i] + (B[i] - 1,) + B[i + 1:]]])
    pool = []
    fn = f"cuts_k{k}_s{s}.npy"
    if os.path.exists(fn):
        pool = [list(map(int, P)) for P in np.load(fn)]
        for P in pool: md.AddBoolOr([x[midx[M]].Not() for M in P])
        log(f"loaded {len(pool)} cuts from {fn}")
    results = []
    for n in ns:
        w = Counter()
        for A in itertools.combinations(range(1, n + 1), k):
            w[tuple(min(A[i], m - k + 1 + i) for i in range(k))] += 1
        md.Maximize(sum(w[B] * x[idx[B]] for B in G))
        conj = max(comb(m - 1, k), comb(n, k) - comb(n - s, k))
        rounds = 0; t0 = time.time()
        while True:
            rounds += 1
            md.ClearHints()
            for i, B in enumerate(G): md.AddHint(x[i], (B[0] <= s) if n > m else (B[-1] <= m - 1))
            sv = cp_model.CpSolver(); sv.parameters.max_time_in_seconds = roundlimit; sv.parameters.num_workers = workers
            st = sv.StatusName(sv.Solve(md))
            chosen = [masks[i] for i in range(N) if sv.Value(x[i])]
            obj = int(sum(w[G[i]] for i in range(N) if sv.Value(x[i]))); bound = int(sv.BestObjectiveBound())
            if st != "OPTIMAL":
                log(f"  n={n} round {rounds}: status={st} incumbent={obj} bound={bound}; not proven, stopping"); break
            bad = find_pms(chosen, m, k, t, cap, rng)
            if not bad: break
            for P in bad: md.AddBoolOr([x[midx[M]].Not() for M in P])
            pool.extend(bad)
            np.save(fn, np.array(pool, dtype=np.int64))
            log(f"  n={n} round {rounds}: obj={obj} violated={len(bad)} cuts={len(pool)} t={time.time()-t0:.0f}s")
            if wall and time.time() - T0 > wall:
                log(f"  wall-clock chunk limit reached; pool saved ({len(pool)} cuts)"); return results
        r = dict(k=k, s=s, n=n, status=st, opt=obj, bound=bound, conj=conj, rounds=rounds, cuts=len(pool),
                 time=round(time.time() - t0, 1), sizeG=len(chosen))
        log(f"k={k} s={s} n={n}: {r}")
        results.append(r)
        with open(f"lazycp_k{k}_s{s}.json", "a") as f: f.write(json.dumps(r) + "\n")
        if st != "OPTIMAL": break
    return results

if __name__ == "__main__":
    k, s = int(sys.argv[1]), int(sys.argv[2]); ns = [int(v) for v in sys.argv[3].split(",")]
    wk = int(sys.argv[4]) if len(sys.argv) > 4 else 3
    shuf = len(sys.argv) > 5 and sys.argv[5] == "shuffle"
    wall = float(sys.argv[6]) if len(sys.argv) > 6 else None
    run(k, s, ns, workers=wk, log=lambda z: print(z, flush=True), shuffle=shuf, wall=wall)
