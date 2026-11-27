"""Recheck a saved cut pool with HiGHS (reduced model, formula weights from emc_ilp.weight).
Relaxation of the true problem, so optimum == conjectured value proves the bound."""
import itertools, sys, time
from math import comb
import numpy as np, highspy
sys.path.insert(0, '.')
from emc_ilp import weight
k, s = int(sys.argv[1]), int(sys.argv[2]); ns = [int(x) for x in sys.argv[3].split(",")]
pooldir = sys.argv[4] if len(sys.argv) > 4 else "."
m = (s + 1) * k
G = list(itertools.combinations(range(1, m + 1), k)); idx = {B: i for i, B in enumerate(G)}
mk = lambda B: sum(1 << (b - 1) for b in B); midx = {mk(B): i for i, B in enumerate(G)}
pool = np.load(f"{pooldir}/cuts_k{k}_s{s}.npy"); N = len(G)
for n in ns:
    h = highspy.Highs(); h.setOptionValue("output_flag", False); h.setOptionValue("time_limit", 900.0)
    h.setOptionValue("mip_rel_gap", 0.0); h.setOptionValue("mip_abs_gap", 0.0)
    for _ in range(N): h.addVar(0.0, 1.0)
    h.changeColsIntegrality(N, np.arange(N, dtype=np.int32), np.array([highspy.HighsVarType.kInteger] * N))
    h.changeColsCost(N, np.arange(N, dtype=np.int32), np.array([-float(weight(B, k, m, n)) for B in G]))
    for B in G:
        for i in range(k):
            lo = B[i - 1] if i > 0 else 0
            if B[i] - 1 > lo:
                h.addRow(-highspy.kHighsInf, 0.0, 2, np.array([idx[B], idx[B[:i] + (B[i] - 1,) + B[i + 1:]]], dtype=np.int32), np.array([1.0, -1.0]))
    R = len(pool)
    cols = np.array([midx[int(M)] for P in pool for M in P], dtype=np.int32)
    starts = np.arange(0, R * (s + 1), s + 1, dtype=np.int32)
    h.addRows(R, np.full(R, -highspy.kHighsInf), np.full(R, float(s)), len(cols), starts, cols, np.ones(len(cols)))
    hs = highspy.HighsSolution(); hs.col_value = [1.0 if B[0] <= s else 0.0 for B in G]; hs.value_valid = True; h.setSolution(hs)
    t = time.time(); h.run()
    conj = max(comb(m - 1, k), comb(n, k) - comb(n - s, k))
    print(f"pool-HiGHS k={k} s={s} n={n}: {h.modelStatusToString(h.getModelStatus())} bound={-h.getInfo().mip_dual_bound:.3f} conj={conj} t={time.time()-t:.0f}s", flush=True)
