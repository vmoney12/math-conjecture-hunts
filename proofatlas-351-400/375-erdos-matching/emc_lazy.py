"""EMC small cases with lazy matching constraints (for cases with millions of perfect matchings).
Same reduction as emc_ilp.py: shifted G in C([m],k), m=(s+1)k, weights w_n(B) = size of the
truncation fiber (counted by brute force), no s+1 members of G partitioning [m].
Loop: solve ILP with current cuts -> enumerate perfect matchings of [m] inside the solution
(exhaustive, bitmask DFS) -> add violated ones -> repeat until none.  Cuts are shared across n.
Usage: python3 emc_lazy.py k s n1,n2,...
"""
import itertools, sys, time, json
from math import comb
from collections import Counter
import highspy, numpy as np

def mask(B): 
    r = 0
    for b in B: r |= 1 << (b - 1)
    return r

def find_pms(chosen_masks, m, k, t, cap, rng=None):
    """Enumerate perfect matchings of [m] into t members of chosen, up to cap.
    Returns [] only if there are none (the search is exhaustive when nothing is found).
    With rng: branching order shuffled and each choice of the part containing 1 gets a
    budget, so the cuts are spread over many different first parts."""
    bymin = {}
    for M in chosen_masks:
        low = (M & -M)
        bymin.setdefault(low, []).append(M)
    if rng is not None:
        for v in bymin.values(): rng.shuffle(v)
    cset = set(chosen_masks)
    out = []
    full = (1 << m) - 1
    def rec(R, parts, lim):
        if len(out) >= lim: return
        if len(parts) == t - 1:
            if R in cset: out.append(parts + [R])
            return
        low = R & -R
        for M in bymin.get(low, ()):
            if M & R == M:
                rec(R & ~M, parts + [M], lim)
                if len(out) >= lim: return
    if rng is None:
        rec(full, [], cap)
        return out
    tops = bymin.get(1, [])
    per = max(1, cap // max(1, len(tops)) * 2)
    for M in tops:
        rec(full & ~M, [M], min(cap, len(out) + per))
        if len(out) >= cap: break
    if not out:  # budgets only bind when something was found, so this is still exhaustive
        rec(full, [], cap)
    return out

def run(k, s, ns, cap=20000, timelimit=600, log=print):
    m = (s + 1) * k; t = s + 1
    G = list(itertools.combinations(range(1, m + 1), k)); idx = {B: i for i, B in enumerate(G)}
    masks = [mask(B) for B in G]; midx = {M: i for i, M in enumerate(masks)}
    N = len(G)
    h = highspy.Highs(); h.setOptionValue("output_flag", False)
    h.setOptionValue("mip_rel_gap", 0.0); h.setOptionValue("mip_abs_gap", 0.0)
    h.setOptionValue("time_limit", float(timelimit))
    for _ in range(N): h.addVar(0.0, 1.0)
    h.changeColsIntegrality(N, np.arange(N, dtype=np.int32), np.array([highspy.HighsVarType.kInteger] * N))
    for B in G:
        for i in range(k):
            lo = B[i - 1] if i > 0 else 0
            if B[i] - 1 > lo:
                Bp = B[:i] + (B[i] - 1,) + B[i + 1:]
                h.addRow(-highspy.kHighsInf, 0.0, 2, np.array([idx[B], idx[Bp]], dtype=np.int32), np.array([1.0, -1.0]))
    ncuts = 0; results = []; pool = []
    for n in ns:
        w = Counter()
        for A in itertools.combinations(range(1, n + 1), k):
            w[tuple(min(A[i], m - k + 1 + i) for i in range(k))] += 1
        h.changeColsCost(N, np.arange(N, dtype=np.int32), np.array([-float(w[B]) for B in G]))
        rounds = 0; t0 = time.time()
        # known feasible start (the conjectured extremal family's trace on [m]) so HiGHS always has an incumbent
        if n > m:
            start = [1.0 if B[0] <= s else 0.0 for B in G]
        else:
            start = [1.0 if B[-1] <= m - 1 else 0.0 for B in G]
        while True:
            rounds += 1
            hs = highspy.HighsSolution(); hs.col_value = start; hs.value_valid = True
            h.setSolution(hs)
            h.run()
            st = h.modelStatusToString(h.getModelStatus())
            sol = h.getSolution().col_value
            chosen = [masks[i] for i in range(N) if sol[i] > 0.5]
            # objective recomputed from the returned (incumbent) solution: after a time limit HiGHS's
            # reported objective need not match the vector it returns
            obj = int(sum(w[G[i]] for i in range(N) if sol[i] > 0.5))
            if st != "Optimal":
                log(f"  n={n} round {rounds}: status={st}, incumbent={obj}; not proven, stopping"); break
            bad = find_pms(chosen, m, k, t, cap)
            if not bad: break
            pool.extend(bad)
            for P in bad:
                cols = np.array([midx[M] for M in P], dtype=np.int32)
                h.addRow(-highspy.kHighsInf, float(s), len(cols), cols, np.ones(len(cols)))
            ncuts += len(bad)
            log(f"  n={n} round {rounds}: obj={obj} status={st} violated={len(bad)} cuts={ncuts} t={time.time()-t0:.0f}s")
        conj = max(comb(m - 1, k), comb(n, k) - comb(n - s, k))
        r = dict(k=k, s=s, n=n, status=st, opt=obj, bound=-h.getInfo().mip_dual_bound, conj=conj,
                 rounds=rounds, cuts=ncuts, time=round(time.time() - t0, 1), sizeG=len(chosen))
        log(f"k={k} s={s} n={n}: {r}")
        results.append(r)
        np.save(f"cuts_k{k}_s{s}.npy", np.array(pool, dtype=np.int64))
    return results

if __name__ == "__main__":
    k, s = int(sys.argv[1]), int(sys.argv[2]); ns = [int(x) for x in sys.argv[3].split(",")]
    res = run(k, s, ns, log=lambda x: print(x, flush=True))
    with open(f"lazy_k{k}_s{s}.json", "a") as f:
        for r in res: f.write(json.dumps(r) + "\n")
