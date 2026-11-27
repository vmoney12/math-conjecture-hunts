"""Exact check of counterexamples to the Fan-Yu-Wang minimiser conjecture.

Conjecture (FYW, Electron. J. Combin. 19 (2012) #P39, end of Sec. 3; restated as open for the
non-both-even parity cases by Tang-Elphick, Electron. J. Combin. 33(2) (2026) #P2.65):
among all graphs of order n with chromatic number chi, 3 <= chi <= n-1, the graph
G(ceil(chi/2), floor((n-chi)/2)) is the unique graph whose least adjacency eigenvalue is minimum,
where G(a, a0) = (K_a + O_a0) v (K_b + O_b0), b = chi - a, a0 + b0 = n - chi.

For each (n, chi) in CASES we build the conjectured graph C and a competitor W in the same
family, and check:
  * both have order n and chromatic number chi (clique of size chi plus an explicit chi-colouring);
  * lambda_min(W) < lambda_min(C), exactly: the integer characteristic polynomials are factored
    over Q and every real root is isolated in a rational interval (sympy); the competitor's
    least root has an interval lying strictly below the conjectured graph's least-root interval.
  * second path: 50-digit mpmath eigenvalues of the full adjacency matrices agree.
"""
import itertools, sys
import sympy as sp
import mpmath as mp
import networkx as nx

def build(a, a0, b, b0):
    g = nx.Graph(); n = a + a0 + b + b0; g.add_nodes_from(range(n))
    A = list(range(a)); A0 = list(range(a, a + a0)); B = list(range(a + a0, a + a0 + b)); B0 = list(range(a + a0 + b, n))
    g.add_edges_from(itertools.combinations(A, 2)); g.add_edges_from(itertools.combinations(B, 2))
    g.add_edges_from((u, v) for u in A + A0 for v in B + B0)
    # explicit colouring: A gets 0..a-1, B gets a..a+b-1, A0 reuses B's first colour, B0 reuses A's first colour
    col = {}
    for i, v in enumerate(A): col[v] = i
    for i, v in enumerate(B): col[v] = a + i
    for v in A0: col[v] = a          # A0 vertices are adjacent only to B and B0; colour a is used by B[0]... adjust below
    for v in B0: col[v] = 0
    # A0 is adjacent to all of B, so it cannot reuse a B colour; it can reuse an A colour (A0 not adjacent to A).
    for v in A0: col[v] = 0
    # B0 is adjacent to all of A, so it reuses a B colour.
    for v in B0: col[v] = a
    return g, col, A + B

def chi_ok(g, col, clique, chi):
    assert all(col[u] != col[v] for u, v in g.edges()), "bad colouring"
    assert len(set(col.values())) == chi
    assert len(clique) == chi and all(g.has_edge(u, v) for u, v in itertools.combinations(clique, 2))
    return True

x = sp.symbols('x')
def least_root_interval(g):
    M = sp.Matrix(nx.to_numpy_array(g, dtype=int).tolist())
    p = M.charpoly(x).as_expr()
    ivs = []
    for fac, _ in sp.factor_list(p)[1]:
        for (lo, hi), _ in sp.Poly(fac, x).intervals(eps=sp.Rational(1, 10**15)):
            ivs.append((sp.Rational(lo), sp.Rational(hi)))
    return min(ivs, key=lambda t: t[0]), p

def mp_lmin(g):
    mp.mp.dps = 50
    A = mp.matrix(nx.to_numpy_array(g, dtype=int).tolist())
    return min(mp.eigsy(A, eigvals_only=True))

def check(n, chi, comp):
    a = (chi + 1) // 2; a0 = (n - chi) // 2; b = chi - a; b0 = n - chi - a0
    C, colC, kC = build(a, a0, b, b0)
    W, colW, kW = build(*comp)
    assert C.number_of_nodes() == n and W.number_of_nodes() == n
    assert sum(comp) == n and comp[0] + comp[2] == chi
    chi_ok(C, colC, kC, chi); chi_ok(W, colW, kW, chi)
    assert not nx.is_isomorphic(C, W)
    (cl, ch), _ = least_root_interval(C)
    (wl, wh), _ = least_root_interval(W)
    exact = wh < cl
    mc, mw = mp_lmin(C), mp_lmin(W)
    num = mw < mc and cl <= mc <= ch and wl <= mw <= wh
    print(f"n={n:2d} chi={chi:2d}  conjectured G({a},{a0}) = (K{a}+O{a0}) v (K{b}+O{b0}): lmin = {mp.nstr(mc,15)}   "
          f"competitor (K{comp[0]}+O{comp[1]}) v (K{comp[2]}+O{comp[3]}): lmin = {mp.nstr(mw,15)}   exact={exact} numeric={num}")
    return exact and num

CASES = [  # (n, chi, competitor (a, a0, b, b0)) -- from family.py, n <= 40
 (9,8,(3,1,5,0)),(11,10,(4,1,6,0)),(13,12,(5,1,7,0)),(15,14,(6,1,8,0)),(17,14,(6,2,8,1)),(17,16,(7,1,9,0)),
 (19,16,(7,2,9,1)),(19,18,(8,1,10,0)),(21,18,(8,2,10,1)),(21,20,(9,1,11,0)),(23,20,(9,2,11,1)),(23,22,(10,1,12,0)),
 (24,23,(10,1,13,0)),(25,22,(10,2,12,1)),(25,24,(11,1,13,0)),(26,25,(11,1,14,0)),(27,22,(10,3,12,2)),
]
if __name__ == "__main__":
    ok = all(check(*c) for c in CASES)
    print("ALL CONFIRMED" if ok else "FAILED")
