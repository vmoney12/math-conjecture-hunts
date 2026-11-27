"""Erdős Matching Conjecture, small cases, via shifting reduction + ILP (HiGHS).

Standard notation: F subset of C([n],k), nu(F) <= s (no s+1 pairwise disjoint sets),
n >= (s+1)k.  Conjecture: |F| <= max( C((s+1)k-1, k), C(n,k) - C(n-s,k) ).
(ProofAtlas writes s' = s+1 for the forbidden number of disjoint sets.)

Reduction: WLOG F shifted.  For shifted F, nu(F) <= s iff G = F cap C([m],k), m=(s+1)k,
has no perfect matching of [m] into s+1 members.  The largest shifted F with a given
shifted G is ext(G) = {A : trunc(A) in G}, trunc(A)_i = min(a_i, m-k+i), so
|F| <= sum_{B in G} w_n(B).
"""
import itertools, sys, math, time
from math import comb
import highspy
import numpy as np

def setup(k, s):
    m = (s + 1) * k
    sets = list(itertools.combinations(range(1, m + 1), k))
    idx = {B: i for i, B in enumerate(sets)}
    # shift covering relations: x_B <= x_B' where B' lowers one element by 1
    cover = []
    for B in sets:
        for i in range(k):
            lo = B[i - 1] if i > 0 else 0
            if B[i] - 1 > lo:
                Bp = B[:i] + (B[i] - 1,) + B[i + 1:]
                cover.append((idx[B], idx[Bp]))
    # perfect matchings of [m] into s+1 k-sets (only those with all parts' indices)
    matchings = []
    def rec(remaining, parts):
        if not remaining:
            matchings.append(tuple(idx[p] for p in parts)); return
        first = remaining[0]
        for rest in itertools.combinations(remaining[1:], k - 1):
            p = (first,) + rest
            rem = tuple(x for x in remaining if x not in p)
            rec(rem, parts + [p])
    rec(tuple(range(1, m + 1)), [])
    return m, sets, idx, cover, matchings

def weight(B, k, m, n):
    for j in range(k):  # 0-based j
        if B[j] == m - k + j + 1:
            # elements j..k-1 free in {m-k+j+1..n}
            return comb(n - (m - k + j + 1) + 1, k - j)
    return 1

def solve(k, s, n, timelimit=600):
    m, sets, idx, cover, matchings = setup(k, s)
    w = [weight(B, k, m, n) for B in sets]
    h = highspy.Highs(); h.setOptionValue("output_flag", False)
    h.setOptionValue("time_limit", float(timelimit))
    h.setOptionValue("mip_rel_gap", 0.0); h.setOptionValue("mip_abs_gap", 0.0)
    N = len(sets)
    for i in range(N):
        h.addVar(0.0, 1.0)
    h.changeColsIntegrality(N, np.arange(N, dtype=np.int32), np.array([highspy.HighsVarType.kInteger]*N))
    h.changeColsCost(N, np.arange(N, dtype=np.int32), np.array([-float(x) for x in w]))
    for a, b in cover:  # x_a - x_b <= 0
        h.addRow(-highspy.kHighsInf, 0.0, 2, np.array([a, b], dtype=np.int32), np.array([1.0, -1.0]))
    for M in matchings:
        h.addRow(-highspy.kHighsInf, float(s), len(M), np.array(M, dtype=np.int32), np.ones(len(M)))
    t = time.time(); h.run(); dt = time.time() - t
    st = h.getModelStatus()
    obj = -h.getInfo().objective_function_value
    bound = -h.getInfo().mip_dual_bound
    sol = h.getSolution().col_value
    G = [sets[i] for i in range(N) if sol[i] > 0.5]
    return dict(status=h.modelStatusToString(st), obj=obj, bound=bound, time=dt,
                G=G, nvars=N, nmatch=len(matchings), weight_sum=sum(w[i] for i in range(N) if sol[i] > 0.5))

def conj(k, s, n):
    return max(comb((s + 1) * k - 1, k), comb(n, k) - comb(n - s, k))

if __name__ == "__main__":
    k, s = int(sys.argv[1]), int(sys.argv[2])
    ns = [int(x) for x in sys.argv[3].split(",")]
    for n in ns:
        r = solve(k, s, n)
        print(f"k={k} s={s} n={n}: status={r['status']} opt={r['obj']:.0f} bound={r['bound']:.3f} conj={conj(k,s,n)} "
              f"vars={r['nvars']} matchings={r['nmatch']} time={r['time']:.1f}s |G|={len(r['G'])}", flush=True)
