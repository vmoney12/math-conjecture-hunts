"""Independent second check for the EMC small cases.
Check A ("reduced", CP-SAT): same reduction as emc_ilp.py, but the weights are counted by
  brute force (for every A in C([n],k) compute its truncation and tally), and the solver is
  OR-tools CP-SAT (exact integer arithmetic), code written separately.
Check B ("direct"): no truncation at all.  Variables = every k-subset of [n]; constraints =
  shiftedness (covering moves) + for every (s+1)-tuple of pairwise disjoint k-sets inside [m]
  (m=(s+1)k) at most s chosen; optionally ALL (s+1)-matchings inside [n] (option full=True).
  Objective = number of chosen sets.  Solved with HiGHS.
"""
import itertools, sys, time
from math import comb
from collections import Counter

def ksubsets(N, k):
    return list(itertools.combinations(range(1, N + 1), k))

def shift_pairs(sets, idx, k):
    out = []
    for B in sets:
        for i in range(k):
            lo = B[i - 1] if i > 0 else 0
            if B[i] - 1 > lo:
                Bp = B[:i] + (B[i] - 1,) + B[i + 1:]
                out.append((idx[B], idx[Bp]))  # x_B <= x_B'
    return out

def matchings_of(ground, k, t):
    """all sets of t pairwise disjoint k-subsets of `ground` (sorted tuple), as tuples of k-sets.
    If len(ground)==t*k these are the perfect matchings."""
    res = []
    def rec(avail, parts, start_min):
        if len(parts) == t:
            res.append(tuple(parts)); return
        # choose next part with min element > min element of previous part (canonical order)
        for a in avail:
            if a <= start_min: continue
            rest_av = [x for x in avail if x > a]
            for rest in itertools.combinations(rest_av, k - 1):
                p = (a,) + rest
                rec([x for x in avail if x not in p], parts + [p], a)
    rec(list(ground), [], 0)
    return res

def check_A(k, s, n, timelimit=900):
    from ortools.sat.python import cp_model
    m = (s + 1) * k
    G = ksubsets(m, k); idx = {B: i for i, B in enumerate(G)}
    w = Counter()
    for A in itertools.combinations(range(1, n + 1), k):
        T = tuple(min(A[i], m - k + 1 + i) for i in range(k))
        w[T] += 1
    assert sum(w.values()) == comb(n, k) and set(w) <= set(G)
    md = cp_model.CpModel()
    x = [md.NewBoolVar(f"x{i}") for i in range(len(G))]
    for a, b in shift_pairs(G, idx, k):
        md.AddImplication(x[a], x[b])
    pm = matchings_of(tuple(range(1, m + 1)), k, s + 1)
    for M in pm:
        md.Add(sum(x[idx[B]] for B in M) <= s)
    md.Maximize(sum(w[B] * x[idx[B]] for B in G))
    sv = cp_model.CpSolver(); sv.parameters.max_time_in_seconds = timelimit
    sv.parameters.num_workers = 4
    t = time.time(); st = sv.Solve(md)
    return dict(status=sv.StatusName(st), obj=int(sv.ObjectiveValue()), bound=int(sv.BestObjectiveBound()),
                time=time.time() - t, npm=len(pm))

def check_B(k, s, n, full=False, timelimit=900):
    import highspy, numpy as np
    m = (s + 1) * k
    S = ksubsets(n, k); idx = {B: i for i, B in enumerate(S)}
    h = highspy.Highs(); h.setOptionValue("output_flag", False)
    h.setOptionValue("time_limit", float(timelimit))
    h.setOptionValue("mip_rel_gap", 0.0); h.setOptionValue("mip_abs_gap", 0.0)
    N = len(S)
    for _ in range(N): h.addVar(0.0, 1.0)
    h.changeColsIntegrality(N, np.arange(N, dtype=np.int32), np.array([highspy.HighsVarType.kInteger] * N))
    h.changeColsCost(N, np.arange(N, dtype=np.int32), -np.ones(N))
    for a, b in shift_pairs(S, idx, k):
        h.addRow(-highspy.kHighsInf, 0.0, 2, np.array([a, b], dtype=np.int32), np.array([1.0, -1.0]))
    ms = matchings_of(tuple(range(1, n + 1)) if full else tuple(range(1, m + 1)), k, s + 1)
    for M in ms:
        h.addRow(-highspy.kHighsInf, float(s), len(M), np.array([idx[B] for B in M], dtype=np.int32), np.ones(len(M)))
    t = time.time(); h.run()
    return dict(status=h.modelStatusToString(h.getModelStatus()), obj=round(-h.getInfo().objective_function_value),
                bound=-h.getInfo().mip_dual_bound, time=time.time() - t, nvars=N, nmatch=len(ms))

def conj(k, s, n):
    return max(comb((s + 1) * k - 1, k), comb(n, k) - comb(n - s, k))

def check_C(k, s, n, timelimit=900):
    """Check B's direct (untruncated) formulation, solved with CP-SAT instead of HiGHS."""
    from ortools.sat.python import cp_model
    m = (s + 1) * k
    S = ksubsets(n, k); idx = {B: i for i, B in enumerate(S)}
    md = cp_model.CpModel()
    x = [md.NewBoolVar(f"x{i}") for i in range(len(S))]
    for a, b in shift_pairs(S, idx, k):
        md.AddImplication(x[a], x[b])
    ms = matchings_of(tuple(range(1, m + 1)), k, s + 1)
    for M in ms:
        md.Add(sum(x[idx[B]] for B in M) <= s)
    md.Maximize(sum(x))
    sv = cp_model.CpSolver(); sv.parameters.max_time_in_seconds = timelimit; sv.parameters.num_workers = 4
    t = time.time(); st = sv.Solve(md)
    return dict(status=sv.StatusName(st), obj=int(sv.ObjectiveValue()), bound=int(sv.BestObjectiveBound()),
                time=time.time() - t, nvars=len(S), nmatch=len(ms))

if __name__ == "__main__":
    which, k, s = sys.argv[1], int(sys.argv[2]), int(sys.argv[3])
    ns = [int(v) for v in sys.argv[4].split(",")]
    full = len(sys.argv) > 5 and sys.argv[5] == "full"
    for n in ns:
        r = check_A(k, s, n) if which == "A" else (check_C(k, s, n) if which == "C" else check_B(k, s, n, full=full))
        print(f"check{which}{'-full' if full else ''} k={k} s={s} n={n}: {r} conj={conj(k,s,n)}", flush=True)
