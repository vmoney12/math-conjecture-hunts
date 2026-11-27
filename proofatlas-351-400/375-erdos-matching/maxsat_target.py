"""MaxSAT check that stops as soon as RC2's core lower bound shows max |F| <= target (default: the
conjectured value).  Same model as maxsat_pool.py (shift implications, validated pool, brute-force
weights, optional 'split' = case 3).  RC2's running cost is the sum of the weights of the cores found
so far, a lower bound on the minimum cost; hardening is switched off so the bound is for the
original formula.  Stops with PROVED when C(n,k) - cost <= target, or reports the optimum if the
search ends first.   Usage: maxsat_target.py k s n pool.npy [split] [plain|stratified] [solver]"""
import sys, time, itertools as it
from math import comb
import numpy as np
from pysat.formula import WCNF
from pysat.examples.rc2 import RC2, RC2Stratified

k, s, n = map(int, sys.argv[1:4]); pool = sys.argv[4]
split = len(sys.argv) > 5 and sys.argv[5] == "split"
kind = sys.argv[6] if len(sys.argv) > 6 else "stratified"
solver = sys.argv[7] if len(sys.argv) > 7 else "g4"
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
P = np.load(pool); full = (1 << m) - 1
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
target_cost = comb(n, k) - conj
class Reached(Exception): pass
def mk(Base):
    class T(Base):
        def _call_oracle(self, assumptions=[], expect_interrupt=False):
            if self.cost >= target_cost: raise Reached()
            return super()._call_oracle(assumptions=assumptions, expect_interrupt=expect_interrupt)
    return T
t0 = time.time(); tag = f"maxsat-target{' split' if split else ''} [{kind},{solver}] k={k} s={s} n={n}"
kw = dict(solver=solver, adapt=True, exhaust=True, minz=True)
if kind == "stratified": kw["nohard"] = True
r = mk(RC2Stratified if kind == "stratified" else RC2)(W, **kw)
try:
    model = r.compute()
    best = comb(n, k) - r.cost
    print(f"{tag}: search ended, max={best} conj={conj} pool={len(P)} t={time.time()-t0:.0f}s", flush=True)
except Reached:
    print(f"{tag}: PROVED, core lower bound {r.cost} >= {target_cost}, so max <= {comb(n,k)-r.cost} <= conj={conj} pool={len(P)} t={time.time()-t0:.0f}s", flush=True)
