# Independent check (numpy segmented sieve, no primesieve) of
#   a(n) = #{(k,m): k,m>0, pi(F(k)) + pi(G(m)) = n}
# usage: python3 v4.py F G n1 [n2 ...]
import sys, numpy as np
ev = {'T':lambda k:k*(k+1)//2, 'P':lambda k:k*(3*k-1)//2, 'H':lambda k:k*k//2, 'R':lambda k:3*k*k//2, 'S':lambda k:k*k, 'U':lambda k:(k*k+1)//2}
F, G = sys.argv[1], sys.argv[2]; ns = [int(x) for x in sys.argv[3:]]; N = max(ns)
def pi_at(points):
    pts = np.array(sorted(set(points)), dtype=np.int64); X = int(pts[-1])
    r = int(X**0.5) + 2; b = np.ones(r+1, bool); b[:2] = False
    for i in range(2, int(r**0.5)+1):
        if b[i]: b[i*i::i] = False
    base = np.flatnonzero(b)
    out = {}; cnt = 0; S = 1 << 26; lo = 0
    while lo <= X:
        hi = min(lo + S, X + 1); seg = np.ones(hi - lo, bool)
        if lo == 0: seg[:2] = False
        for p in base:
            p = int(p); st = max(p*p, ((lo + p - 1)//p)*p)
            if st >= hi: continue
            seg[st-lo::p] = False
        pp = np.flatnonzero(seg)
        sel = pts[(pts >= lo) & (pts < hi)]
        c = np.searchsorted(pp, sel - lo, side='right')
        for x, cc in zip(sel.tolist(), c.tolist()): out[x] = cnt + cc
        cnt += len(pp); lo = hi
    return out
# grow k until F(k) clearly exceeds the needed range: use pi(F(k)) > N
def seq(f):
    # crude bound: pi(x) > x/ln x for x>=17; stop when F(k)/ln F(k) > N
    import math; ks = []; k = 1
    while True:
        x = ev[f](k); ks.append(x)
        if x > 17 and x/math.log(x) > N * 1.0: break
        k += 1
    return ks
xa = seq(F); xb = seq(G)
pis = pi_at(xa + xb)
A = [pis[x] for x in xa]; B = [pis[x] for x in xb]
assert A[-1] > N and B[-1] > N
from collections import Counter
cb = Counter(B)
print(f"{F}{G}: k<={len(xa)} (F={xa[-1]}), m<={len(xb)} (G={xb[-1]}); pi(1e6)check={pi_at([10**6])[10**6]}")
for n in ns:
    hits = [(k+1, n - a) for k, a in enumerate(A) if cb.get(n - a, 0)]
    tot = sum(cb[n - a] for k, a in enumerate(A) if n - a in cb)
    # nearest misses: for a few k, show B values just around n-A[k]
    import bisect
    best = None
    for k, a in enumerate(A):
        t = n - a
        if t < 0: break
        j = bisect.bisect_left(B, t)
        for jj in (j-1, j):
            if 0 <= jj < len(B):
                d = abs(B[jj] - t)
                if best is None or d < best[0]: best = (d, k+1, jj+1, a, B[jj])
    print(f"n={n}: a(n)={tot} pairs={hits[:5]} nearest miss |diff|={best[0]} at k={best[1]} m={best[2]} (pi F={best[3]}, pi G={best[4]})")
