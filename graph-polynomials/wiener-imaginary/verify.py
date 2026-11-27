"""Exact check that Wang's Conjecture 6.1 (Discrete Math 343 (2020) 111643; arXiv 1807.10967) fails.
Conjecture: for n >= 9 the tree of order n whose Wiener root has the largest imaginary part is T~_n
(found by computation for 9 <= n <= 24 to be the spider: a centre with two pendant paths of
3 edges and n-7 pendant leaves).  Claim: for n = 29 the tree A_n (a centre with two pendant
paths of 4 edges and one neighbour carrying n-10 leaves) has a Wiener root with larger imaginary part.
Roots are isolated exactly with sympy (rational isolating rectangles), so the comparison is rigorous.
"""
import sympy as sp
from collections import deque
x = sp.symbols('x')

def reduced_wiener(n, edges):
    adj = [[] for _ in range(n)]
    for a, b in edges: adj[a].append(b); adj[b].append(a)
    W = {}
    for s in range(n):
        d = [-1]*n; d[s] = 0; q = deque([s])
        while q:
            v = q.popleft()
            for u in adj[v]:
                if d[u] < 0: d[u] = d[v]+1; q.append(u)
        for t in range(s+1, n): W[d[t]] = W.get(d[t], 0) + 1
    assert sum(W.values()) == n*(n-1)//2
    return [W.get(i, 0) for i in range(1, max(W)+1)]   # coefficient of x^(i-1)

def spider(n):   # T~_n
    e = [(0,1),(1,2),(2,3),(0,4),(4,5),(5,6)] + [(0,v) for v in range(7, n)]
    return e
def A(n):        # two legs of 4 edges at vertex 0, vertex 9 adjacent to 0 carries n-10 leaves
    e = [(0,1),(1,2),(2,3),(3,4),(0,5),(5,6),(6,7),(7,8),(0,9)] + [(9,v) for v in range(10, n)]
    return e

def is_tree(n, e):
    if len(e) != n-1: return False
    p = list(range(n))
    def f(a):
        while p[a] != a: p[a] = p[p[a]]; a = p[a]
        return a
    for a, b in e:
        ra, rb = f(a), f(b)
        if ra == rb: return False
        p[ra] = rb
    return True

def im_range(c, eps=sp.Rational(1, 10**10)):
    """exact bounds (lo, hi): lo <= the largest imaginary part of a root <= hi"""
    P = sp.Poly(sum(ci*x**i for i, ci in enumerate(c)), x)
    real, cplx = P.intervals(all=True, eps=eps)
    if not cplx: return (0, 0)
    lo = max(sp.im(a) for ((a, b), m) in cplx)      # every rectangle holds a root
    hi = max(sp.im(b) for ((a, b), m) in cplx)
    return lo, hi

if __name__ == "__main__":
    ok = True
    for n in range(26, 41):
        es, ea = spider(n), A(n)
        assert is_tree(n, es) and is_tree(n, ea)
        cs, ca = reduced_wiener(n, es), reduced_wiener(n, ea)
        (sl, sh), (al, ah) = im_range(cs), im_range(ca)
        verdict = "A_n WINS (counterexample)" if al > sh else ("spider wins" if sl > ah else "unclear")
        print(f"n={n}: spider max Im in [{float(sl):.9f}, {float(sh):.9f}]   A_n max Im in [{float(al):.9f}, {float(ah):.9f}]   {verdict}")
        if n == 29:
            print("   spider reduced Wiener polynomial coefficients (x^0 up):", cs)
            print("   A_29   reduced Wiener polynomial coefficients (x^0 up):", ca)
            ok &= al > sh
        if n >= 29: ok &= al > sh
        if n <= 28: ok &= sl > ah
    print("ALL CHECKS PASSED" if ok else "SOME CHECK FAILED")
