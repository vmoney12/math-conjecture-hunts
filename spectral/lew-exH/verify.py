#!/usr/bin/env python3
"""Counterexamples to Lew's Conjecture 7.1 (arXiv 2601.17575 v1):
   for k >= 1, any graph H and every H-free G = (V,E) with |V| >= k,  eps_k(G) <= ex(k+1; H),
   where eps_k(G) = (sum of the k largest Laplacian eigenvalues) - |E|.
No nauty: Turan numbers ex(n; H) are computed here by brute force over networkx's graph atlas
(all graphs on <= 7 vertices), and H-freeness by networkx subgraph monomorphism."""
import itertools
import networkx as nx
import numpy as np
import sympy as sp
from networkx.algorithms import isomorphism as iso

x = sp.symbols('x')
ok = True
def check(c, msg):
    global ok
    print(("OK   " if c else "FAIL ") + msg); ok = ok and c

def contains(G, H):
    return iso.GraphMatcher(G, H).subgraph_is_monomorphic()

ATLAS = nx.graph_atlas_g()          # all graphs on 0..7 vertices
def ex(n, H):
    best = None
    for F in ATLAS:
        if F.number_of_nodes() == n and not contains(F, H):
            if best is None or F.number_of_edges() > best.number_of_edges():
                best = F
    return best.number_of_edges(), best

def eps_num(G, k):
    ev = np.sort(np.linalg.eigvalsh(nx.laplacian_matrix(G).toarray().astype(float)))[::-1]
    return ev[:k].sum() - G.number_of_edges()

def laplacian_int(G):
    nodes = sorted(G.nodes())
    return sp.Matrix(nx.laplacian_matrix(G, nodelist=nodes).toarray().astype(int).tolist())

def eps_exact_lower(G, k):
    """Exact lower bound for eps_k(G): sum of lower ends of isolating intervals of the k largest roots."""
    p = sp.Poly(laplacian_int(G).charpoly(x).as_expr(), x)
    roots = []
    for (lo, hi), mult in p.intervals(eps=sp.Rational(1, 10**12)):
        roots += [sp.Rational(lo)] * mult
    roots.sort(reverse=True)
    return sum(roots[:k]) - G.number_of_edges()

def add_pendant(F, v):
    G = nx.convert_node_labels_to_integers(F)
    G.add_edge(v, G.number_of_nodes())
    return G

# 1. Smallest counterexample, H = K_3 (the paper's main case K_{r+1}, r = 2), k = 2, G = P_4.
K3 = nx.complete_graph(3); P4 = nx.path_graph(4)
e3, _ = ex(3, K3)
ev = sorted(laplacian_int(P4).eigenvals(multiple=True), key=lambda t: float(t), reverse=True)
eps2 = sp.nsimplify(ev[0] + ev[1] - 3)
check(e3 == 2 and not contains(P4, K3) and sp.simplify(eps2 - (1 + sp.sqrt(2))) == 0 and (1 + sp.sqrt(2) > 2),
      f"H=K3, k=2, G=P4 (triangle-free, connected): eps_2 = {eps2} = {float(eps2):.6f} > ex(3;K3) = {e3}")

# 2. The construction: F extremal H-free on k+1 vertices, plus a pendant edge at a vertex of degree < k.
#    If delta(H) >= 2 the pendant edge cannot create H. G has k+2 vertices, so eps_k(G) = |E(G)| - a(G)
#    = ex(k+1;H) + 1 - a(G), and a(G) < 1 by the Rayleigh test vector (leaf: 1, v: 0, others: -1/k).
def rayleigh_bound(G, leaf, v):
    n = G.number_of_nodes(); t = sp.Rational(1, n - 2)
    xv = {u: (1 if u == leaf else 0 if u == v else -t) for u in G}
    assert sum(xv.values()) == 0
    num = sum((xv[a] - xv[b])**2 for a, b in G.edges()); den = sum(c**2 for c in xv.values())
    return num / den
HS = {"K3": nx.complete_graph(3), "K4": nx.complete_graph(4), "K5": nx.complete_graph(5),
      "C4": nx.cycle_graph(4), "C5": nx.cycle_graph(5), "diamond": nx.complete_graph(4),
      "K23": nx.complete_bipartite_graph(2, 3), "W4": nx.wheel_graph(5), "C6": nx.cycle_graph(6),
      "Petersen-free test K33": nx.complete_bipartite_graph(3, 3)}
HS["diamond"].remove_edge(0, 1)
for name, H in HS.items():
    assert min(d for _, d in H.degree()) >= 2
    for k in range(H.number_of_nodes() - 1, 6):      # k+1 <= 6 keeps the atlas small; k+2 <= 7
        e, F = ex(k + 1, H)
        F = nx.convert_node_labels_to_integers(F)
        v = min(F.nodes(), key=lambda u: F.degree(u))
        G = add_pendant(F, v); leaf = G.number_of_nodes() - 1
        R = rayleigh_bound(G, leaf, v)
        lo = eps_exact_lower(G, k)
        good = (not contains(G, H)) and R < 1 and lo > e
        if not good:
            print("   detail:", name, k, e, R, float(lo))
        check(good, f"H={name}, k={k}: ex({k+1})={e}; F+pendant is H-free, a(G) <= {R} < 1, eps_k >= {float(lo):.6f} > {e}")

# 3. Turan graphs T(k+1, r) plus a pendant edge, r = 2..6, k = r..30 (numeric): K_{r+1}-free, eps_k > t_r(k+1).
def turan(N, r):
    parts = [list(range(i, N, r)) for i in range(r)]
    G = nx.complete_multipartite_graph(*[len(p) for p in parts]); return G
worst = 9
for r in range(2, 7):
    for k in range(r, 31):
        T = turan(k + 1, r); te = T.number_of_edges()
        v = min(T.nodes(), key=lambda u: T.degree(u)); G = add_pendant(T, v)
        worst = min(worst, eps_num(G, k) - te)
check(worst > 0, f"T(k+1,r) + pendant, r=2..6, k=r..30: eps_k - ex(k+1;K_(r+1)) >= {worst:.4f} > 0 (numeric)")

# 4. Claw H = K_{1,3}, connected G: C_7 and P_7 at k = 4; ex(5; K_{1,3}) = 5.
K13 = nx.star_graph(3)
e5, _ = ex(5, K13)
for name, G in [("C7", nx.cycle_graph(7)), ("P7", nx.path_graph(7))]:
    lo = eps_exact_lower(G, 4)
    check(e5 == 5 and not contains(G, K13) and lo > 5, f"H=K13, k=4, G={name}: eps_4 >= {float(lo):.6f} > ex(5;K13) = {e5}")

# 5. Leafy H where the pendant trick does not apply directly: P_3 (G = 2K_2), P_4 (G = 2K_3).
P3 = nx.path_graph(3)
check(ex(3, P3)[0] == 1 and not contains(nx.disjoint_union(nx.complete_graph(2), nx.complete_graph(2)), P3)
      and abs(eps_num(nx.disjoint_union(nx.complete_graph(2), nx.complete_graph(2)), 2) - 2) < 1e-12,
      "H=P3, k=2, G=2K2: eps_2 = 2 > ex(3;P3) = 1")
G = nx.disjoint_union(nx.complete_graph(3), nx.complete_graph(3))
check(ex(5, nx.path_graph(4))[0] == 4 and not contains(G, nx.path_graph(4)) and abs(eps_num(G, 4) - 6) < 1e-12,
      "H=P4, k=4, G=2K3: eps_4 = 6 > ex(5;P4) = 4")

# 6. Sanity: Brouwer's case H = K_{k+2} is untouched: K_{k+1} + pendant gives equality, a(G) = 1.
for k in range(1, 7):
    G = add_pendant(nx.complete_graph(k + 1), 0)
    check(abs(eps_num(G, k) - (k * (k + 1)) / 2) < 1e-9, f"Brouwer case k={k}: K_(k+1)+pendant gives eps_k = C(k+1,2) exactly")
print("ALL CONFIRMED" if ok else "SOMETHING FAILED")
