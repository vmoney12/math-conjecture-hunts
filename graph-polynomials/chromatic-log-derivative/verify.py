"""Exact check of a counterexample to the chromatic log-derivative conjecture
(Dong, Ge, Gong, Ning, Ouyang, Tay, J. Graph Theory 96 (2021) 343-360):
   d^k/dx^k ln[(-1)^n P(G,x)] < 0  for all k >= 2 and all x < 0.
Pure Python, exact rational arithmetic. No third-party packages needed.
"""
from fractions import Fraction as F
from functools import lru_cache
from math import factorial

# ---------- polynomials as low->high integer coefficient lists ----------
def padd(a, b):
    n = max(len(a), len(b)); r = [0]*n
    for i, c in enumerate(a): r[i] += c
    for i, c in enumerate(b): r[i] += c
    return r
def psub(a, b): return padd(a, [-c for c in b])
def pmul(a, b):
    r = [0]*(len(a)+len(b)-1)
    for i, x in enumerate(a):
        for j, y in enumerate(b): r[i+j] += x*y
    return r
def ppow(a, e):
    r = [1]
    for _ in range(e): r = pmul(r, a)
    return r
def pdiv_q(a):  # exact division by q
    assert a[0] == 0; return a[1:]
def trim(a):
    while len(a) > 1 and a[-1] == 0: a = a[:-1]
    return list(a)

# ---------- theta graph: poles 0 and 1, internally disjoint paths ----------
def theta(ls):
    edges = set(); nxt = 2
    for l in ls:
        prev = 0
        for _ in range(l-1):
            edges.add((min(prev, nxt), max(prev, nxt))); prev = nxt; nxt += 1
        edges.add((min(prev, 1), max(prev, 1)))
    return nxt, frozenset(edges)

# ---------- chromatic polynomial by deletion-contraction ----------
@lru_cache(maxsize=None)
def chrom(nv, edges):
    if not edges: return tuple([0]*nv + [1])
    e = min(edges); u, v = e; rest = edges - {e}
    d = chrom(nv, rest)
    def rl(w):
        w = u if w == v else w
        return w-1 if w > v else w
    ce = set()
    for (a, b) in rest:
        a2, b2 = rl(a), rl(b)
        if a2 != b2: ce.add((min(a2, b2), max(a2, b2)))
    c = chrom(nv-1, frozenset(ce))
    return tuple(trim(psub(list(d), list(c))))

# ---------- independent closed form for theta graphs ----------
def theta_closed(ls):
    qm1 = [-1, 1]
    s = lambda l: pdiv_q(padd(ppow(qm1, l), [(-1)**l * c for c in qm1]))
    d = lambda l: pdiv_q(psub(ppow(qm1, l), [(-1)**l]))
    S = [1]; D = [1]
    for l in ls: S = pmul(S, s(l)); D = pmul(D, d(l))
    return trim(padd(pmul([0, 1], S), pmul([0, -1, 1], D)))

# ---------- exact k-th derivative of ln((-1)^n P) at a rational x0 ----------
def taylor_shift(p, x0):          # coefficients of p(x0 + h)
    p = [F(c) for c in p]; n = len(p)
    out = [F(0)]*n
    for j in range(n):            # j-th coefficient = p^{(j)}(x0)/j!
        out[j] = sum(F(p[i]) * F(factorial(i), factorial(j)*factorial(i-j)) * x0**(i-j)
                     for i in range(j, n))
    return out
def logderivs(p, x0, K):
    n = len(p) - 1
    a = taylor_shift([(-1)**n * c for c in p], x0)
    assert a[0] > 0, "(-1)^n P(x0) must be positive for x0 < 0"
    b = [x / a[0] for x in a] + [F(0)]*(K+1)
    c = [F(0)]*(K+1)
    for j in range(1, K+1):       # c = coefficients of ln(a(h)/a(0))
        c[j] = (j*b[j] - sum(i*c[i]*b[j-i] for i in range(1, j))) / j
    return [factorial(k) * c[k] for k in range(K+1)]   # k-th derivative at x0

if __name__ == "__main__":
    ok = True
    for ls in [(4, 4, 5), (3, 5, 5), (4, 5, 5), (3, 3, 3), (4, 4, 4)]:
        nv, E = theta(ls)
        a = list(chrom(nv, E)); b = theta_closed(ls)
        same = a == b; ok &= same
        print(f"theta{ls}: {nv} vertices, {len(E)} edges, deletion-contraction == closed form: {same}")
    print()
    certs = [((4, 4, 5), F(-27, 2), [44, 45]),
             ((3, 5, 5), F(-27),    [87, 88]),
             ((4, 5, 5), F(-8),     list(range(25, 33)))]
    for ls, x0, ks in certs:
        nv, E = theta(ls); P = list(chrom(nv, E))
        D = logderivs(P, x0, max(ks) + 1)
        for k in ks:
            print(f"theta{ls} (n={nv}), x = {x0}, k = {k}: derivative = {float(D[k]):.6e}  positive: {D[k] > 0}")
            ok &= D[k] > 0
        # neighbours on either side are negative, as the conjecture expects
        for k in (min(ks) - 1, max(ks) + 1):
            print(f"   control k = {k}: derivative = {float(D[k]):.6e}  negative: {D[k] < 0}")
            ok &= D[k] < 0
        print()
    print("polynomial theta(4,4,5):", list(chrom(*theta((4, 4, 5)))))
    print("polynomial theta(3,5,5):", list(chrom(*theta((3, 5, 5)))))
    print("polynomial theta(4,5,5):", list(chrom(*theta((4, 5, 5)))))
    print("ALL CHECKS PASSED" if ok else "SOME CHECK FAILED")
