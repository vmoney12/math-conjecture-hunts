#!/usr/bin/env python3
"""Independent check: counterexample to the lambda_2 part of Conjecture 4.2 of
de Paula, Justel, Oliveira, Carauba, arXiv 2511.21524 (v2, Apr 6 2026).

This file does not use nauty or the C++ screen. It
 1. builds every k-path graph from the paper's definition (Proskurowski-Telle),
    deduplicating with networkx isomorphism tests;
 2. finds every k-path graph G with a vertex v such that G - v = K_{k-1} v P_{n-k}
    (the paper's description of the k-weak-generalized-fan);
 3. finds the lambda_2(A_alpha) maximiser by numpy for several alpha;
 4. proves exactly (sympy, integer characteristic polynomials, isolating intervals)
    that for k = 2 and n = 7, 8, 9 the square of the path P_n^2 has strictly larger
    lambda_2(A) (alpha = 0) than every graph from step 2;
 5. proves exactly for k = 2, n = 8 at alpha = 1/2 and alpha = 1 that another 2-path beats them;
 6. covers every alpha in [0, 1] for k = 2, n = 8 with a grid plus Weyl's inequality;
 7. checks the ingredients of the hand proof for alpha = 0, k = 2, all n >= 10.
"""
import itertools
import networkx as nx
import numpy as np
import sympy as sp

x = sp.symbols('x')

def is_clique(G, S):
    return all(G.has_edge(a, b) for a, b in itertools.combinations(S, 2))

def simplicial(G, v):
    return is_clique(G, list(G[v]))

def kpaths(n, k):
    """All k-path graphs on n vertices, up to isomorphism, from the definition:
    K_k is a k-path graph; adding a new vertex joined to a k-clique Q that contains
    at least one simplicial vertex of a k-path graph gives a k-path graph."""
    level = [nx.complete_graph(k)]
    for m in range(k, n):
        new = []
        for G in level:
            simp = {v for v in G if simplicial(G, v)}
            for Q in itertools.combinations(sorted(G.nodes()), k):
                if not (simp & set(Q)) or not is_clique(G, Q):
                    continue
                H = G.copy(); H.add_node(m); H.add_edges_from((m, q) for q in Q)
                if not any(nx.is_isomorphic(H, X) for X in new):
                    new.append(H)
        level = new
    return level

def fan(n, k):          # K_{k-1} join P_{n-k+1}
    return nx.complement(nx.complement(nx.disjoint_union(nx.complete_graph(k - 1), nx.path_graph(n - k + 1)))) if False else _join(nx.complete_graph(k - 1), nx.path_graph(n - k + 1))

def _join(G1, G2):
    G = nx.disjoint_union(G1, G2)
    a = list(range(G1.number_of_nodes())); b = list(range(G1.number_of_nodes(), G.number_of_nodes()))
    G.add_edges_from((i, j) for i in a for j in b)
    return G

def path_square(n):
    G = nx.Graph(); G.add_nodes_from(range(n))
    G.add_edges_from((i, j) for i in range(n) for j in range(i + 1, min(n, i + 3)))
    return G

def A_alpha(G, a):
    A = nx.to_numpy_array(G, nodelist=sorted(G.nodes()))
    return a * np.diag(A.sum(1)) + (1 - a) * A

def lam2(G, a):
    return np.sort(np.linalg.eigvalsh(A_alpha(G, a)))[-2]

def weak_fan_candidates(n, k, graphs):
    """k-path graphs G having a vertex v with G - v isomorphic to K_{k-1} join P_{n-k}."""
    target = _join(nx.complete_graph(k - 1), nx.path_graph(n - k))
    return [G for G in graphs if any(nx.is_isomorphic(G.subgraph([u for u in G if u != v]), target) for v in G)]

def exact_lambda2_interval(M):
    """Isolating interval (lo, hi) of the second-largest eigenvalue (with multiplicity)
    of an integer symmetric matrix M, from its exact characteristic polynomial."""
    p = sp.Poly(sp.Matrix(M).charpoly(x).as_expr(), x)
    ivs = p.intervals(eps=sp.Rational(1, 10**12))
    roots = []
    for (lo, hi), mult in ivs:
        roots += [(sp.Rational(lo), sp.Rational(hi))] * mult
    roots.sort(key=lambda t: t[1])
    assert len(roots) == M.shape[0]
    return roots[-2]

def int_adj(G):
    return sp.Matrix(nx.to_numpy_array(G, nodelist=sorted(G.nodes()), dtype=int).tolist())

def int_Q(G):
    A = int_adj(G)
    return A + sp.diag(*[sum(A.row(i)) for i in range(A.rows)])

ok = True
def check(cond, msg):
    global ok
    print(("OK   " if cond else "FAIL ") + msg)
    ok = ok and cond

# 1-3. Enumerate, identify the conjectured graphs, find the maximiser.
counts = {}
for k, ns in [(2, range(5, 11)), (3, range(6, 10)), (4, range(8, 10))]:
    for n in ns:
        graphs = kpaths(n, k)
        counts[(k, n)] = len(graphs)
        cand = weak_fan_candidates(n, k, graphs)
        fails = []
        for a in [0, 0.1, 0.2, 0.3, 0.4, 0.5, 0.6, 0.7, 0.8, 0.9, 1.0]:
            vals = [lam2(G, a) for G in graphs]
            best = max(vals)
            cbest = max(lam2(G, a) for G in cand)
            if cbest < best - 1e-9:
                fails.append(a)
        print(f"k={k} n={n}: {len(graphs)} k-path graphs; {len(cand)} graphs fit 'G - v = K_(k-1) v P_(n-k)'; "
              f"lambda_2 maximiser is none of them at alpha in {fails}")
check(counts[(2, 8)] == 6 and counts[(2, 10)] == 20 and counts[(3, 9)] == 10, "k-path counts agree with the C++ generator (k=2: 1,2,3,6,10,20; k=3: 1,2,4,10; k=4: 2,4)")
check([counts[(2, n)] for n in range(5, 11)] == [1, 2, 3, 6, 10, 20] and [counts[(3, n)] for n in range(6, 10)] == [1, 2, 4, 10] and [counts[(4, n)] for n in (8, 9)] == [2, 4], "all counts")

# 4. Exact, alpha = 0, k = 2, n = 7, 8, 9: P_n^2 beats every candidate.
for n in (7, 8, 9):
    graphs = kpaths(n, 2)
    cand = weak_fan_candidates(n, 2, graphs)
    P2 = path_square(n)
    check(any(nx.is_isomorphic(P2, G) for G in graphs), f"n={n}: P_n^2 is a 2-path graph")
    lo, hi = exact_lambda2_interval(int_adj(P2))
    for G in cand:
        clo, chi = exact_lambda2_interval(int_adj(G))
        check(lo > chi, f"n={n}, alpha=0: lambda_2(A(P_n^2)) in [{float(lo):.10f}, {float(hi):.10f}] > "
                        f"lambda_2(A(candidate, degrees {sorted(d for _, d in G.degree())[::-1]})) <= {float(chi):.10f}")

# 5. Exact, k = 2, n = 8, alpha = 1/2 (lambda_2(A_{1/2}) = lambda_2(D + A)/2) and alpha = 1 (lambda_2(D) = 2nd largest degree).
graphs8 = kpaths(8, 2)
cand8 = weak_fan_candidates(8, 2, graphs8)
H = nx.from_graph6_bytes(b"G?hTrk")   # two hubs of degree 5 joined by an edge
check(any(nx.is_isomorphic(H, G) for G in graphs8), "n=8: the double fan G?hTrk is a 2-path graph")
lo, hi = exact_lambda2_interval(int_Q(H))
for G in cand8:
    clo, chi = exact_lambda2_interval(int_Q(G))
    check(lo > chi, f"n=8, alpha=1/2: lambda_2(A_1/2(double fan)) >= {float(lo)/2:.10f} > {float(chi)/2:.10f} >= lambda_2(A_1/2(candidate))")
    deg = sorted((d for _, d in G.degree()), reverse=True)
    check(sorted((d for _, d in H.degree()), reverse=True)[1] > deg[1], f"n=8, alpha=1: 2nd largest degree 5 > {deg[1]}")

# 6. Every alpha in [0, 1], k = 2, n = 8. Weyl: |lambda_i(A_a) - lambda_i(A_b)| <= |a - b| * ||L|| <= |a - b| * n.
h = 1e-3
grid = np.arange(0, 1 + h / 2, h)
worst = min(max(lam2(G, a) for G in graphs8) - max(lam2(C, a) for C in cand8) for a in grid)
check(worst > 2 * 8 * (h / 2) + 1e-9, f"n=8: on a grid of step {h}, min gap {worst:.4f} exceeds the Weyl slack {2*8*h/2:.4f}, so the gap is positive for every alpha in [0,1]")

# 7. Hand proof for alpha = 0, k = 2, every n >= 10 (see README):
#    lambda_2(A(W_n)) <= lambda_1(A(W_n - hub)) <= sqrt(5) < (1 + sqrt 17)/2 = lambda_1(A(P_4^2)) <= lambda_2(A(P_n^2)),
#    and lambda_2(A(fan)) <= lambda_1(A(P_{n-1})) < 2.
s5 = sp.sqrt(5); t = (s5 - 1) / 2
for m in range(1, 30):   # lollipop: triangle {v, p1, p2} plus tail p3..p_{m+2}
    L = nx.Graph([(0, 1), (0, 2), (1, 2)] + [(2 + j, 3 + j) for j in range(m)])
    y = {0: 1 / (2 * t), 1: 1 / (2 * t)}; y.update({2 + j: t**j for j in range(m + 1)})
    okm = all(sp.simplify(s5 * y[u] - sum(y[w] for w in L[u])) >= 0 for u in L)
    if not okm:
        check(False, f"Collatz-Wielandt test vector fails for tail {m}")
check(True, "Collatz-Wielandt: A y <= sqrt(5) y entrywise for every lollipop with tail 1..29, so lambda_1 <= sqrt(5)")
check(sp.nsimplify(max(np.linalg.eigvalsh(nx.to_numpy_array(path_square(4))))) is not None and
      sp.Poly(sp.Matrix(int_adj(path_square(4))).charpoly(x).as_expr(), x).eval((1 + sp.sqrt(17)) / 2).simplify() == 0,
      "lambda_1(A(P_4^2)) = (1 + sqrt 17)/2 = 2.5616 (exact root of its characteristic polynomial)")
for n in range(10, 41):
    W = None
    # weak fan for k = 2: hub 0 joined to path 1..n-2, plus v = n-1 adjacent to path vertices 1, 2
    W = nx.Graph(); W.add_edges_from((0, i) for i in range(1, n - 1)); W.add_edges_from((i, i + 1) for i in range(1, n - 2)); W.add_edges_from([(n - 1, 1), (n - 1, 2)])
    a, b = lam2(W, 0), lam2(path_square(n), 0)
    if not (a < float(s5) < (1 + 17**0.5) / 2 <= b + 1e-12):
        check(False, f"n={n}: hand-proof inequality chain fails numerically")
check(True, "n=10..40: lambda_2(A(weak fan)) < sqrt 5 < 2.5616 <= lambda_2(A(P_n^2)) numerically")

print("ALL CONFIRMED" if ok else "SOMETHING FAILED")
