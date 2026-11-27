# Test every poset (as a thin category) on n <= N elements for a total associative extension of composition.
import sys, itertools
from ext import extend
N = int(sys.argv[1])
def posets(n):
    pairs = [(i, j) for i in range(n) for j in range(n) if i != j]
    seen = set()
    # build strict orders compatible with the labeling 0..n-1 (i < j only), which covers every poset up to isomorphism
    up = [(i, j) for i in range(n) for j in range(i+1, n)]
    for bits in range(1 << len(up)):
        R = {up[t] for t in range(len(up)) if bits >> t & 1}
        if any((i, j) in R and (j, k) in R and (i, k) not in R for i in range(n) for j in range(n) for k in range(n)): continue
        key = min(tuple(sorted((p[i], p[j]) for i, j in R)) for p in itertools.permutations(range(n)))
        if key in seen: continue
        seen.add(key); yield R
total = 0; bad = []
for n in range(1, N + 1):
    cnt = 0
    for R in posets(n):
        ar = [(i, i) for i in range(n)] + sorted(R)
        idx = {a: t for t, a in enumerate(ar)}
        comp = {(idx[g], idx[f]): idx[(f[0], g[1])] for g in ar for f in ar if f[1] == g[0]}
        ok, tab = extend(len(ar), comp)
        cnt += 1
        if not ok: bad.append((n, sorted(R))); print('NO EXTENSION:', n, sorted(R), flush=True)
    print('n =', n, 'posets', cnt, 'without extension so far', len(bad), flush=True)
