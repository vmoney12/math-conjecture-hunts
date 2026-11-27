"""Exact checks for counterexamples to Zhou-Chen-Li-Fan Conjecture 1 (arXiv 2610.38539)
and to the paper's Theorems 3 and 4.

Run: python3 verify.py
Needs: networkx, sympy, mpmath.

For each pair (claimed minimiser C, competitor A) it checks:
  * both are connected unicyclic graphs of the same order n;
  * phi(C) == phi(A) by two independent methods
      (1) brute force over all vertex subsets (n <= 20),
      (2) a tree DP after cutting one cycle edge (all n);
  * rho(A) < rho(C) exactly: integer characteristic polynomials (sympy),
      largest real roots isolated in disjoint rational intervals;
  * the same inequality again with 50-digit mpmath eigenvalues.
"""
import itertools, sys
import networkx as nx
import sympy as sp
import mpmath as mp

# ---------- constructions ----------
def S2C(k, paths, singles=()):
    """S_2(C_k) = C_{3k}; original vertex i is cycle position 3i.
    paths[i] pendant P3-paths (2 new vertices each) at original vertex i;
    one pendant vertex at original vertex s for each s in singles."""
    G = nx.cycle_graph(3 * k); nxt = 3 * k
    for i, p in enumerate(paths):
        for _ in range(p):
            G.add_edge(3 * i, nxt); G.add_edge(nxt, nxt + 1); nxt += 2
    for s in singles:
        G.add_edge(3 * s, nxt); nxt += 1
    return G

def from_g6(s):
    return nx.from_graph6_bytes(s.encode())

# ---------- dissociation number, method 1: brute force ----------
def phi_brute(G):
    nodes = list(G); n = len(nodes); idx = {v: i for i, v in enumerate(nodes)}
    nb = [0] * n
    for u, v in G.edges():
        nb[idx[u]] |= 1 << idx[v]; nb[idx[v]] |= 1 << idx[u]
    best = 0
    for S in range(1 << n):
        c = bin(S).count("1")
        if c <= best: continue
        ok = True
        T = S
        while T:
            i = (T & -T).bit_length() - 1; T &= T - 1
            if bin(nb[i] & S).count("1") > 1: ok = False; break
        if ok: best = c
    return best

# ---------- dissociation number, method 2: tree DP ----------
NEG = -10**9
def tree_dp(T, root, forced0=frozenset(), excluded=frozenset()):
    """Max dissociation set of tree T. Vertices in `excluded` are not in S.
    Vertices in `forced0` must be in S with no S-neighbour in T."""
    parent = {root: None}; order = [root]
    for x in order:
        for y in T[x]:
            if y not in parent: parent[y] = x; order.append(y)
    # a: x not in S; b: x in S, no S-child; c: x in S, exactly one S-child
    A, B, C = {}, {}, {}
    for x in reversed(order):
        ch = [y for y in T[x] if parent.get(y) == x]
        # child y may be in S with x in S only if y is state b and y not forced0
        sa = sum(max(A[y], B[y], C[y]) for y in ch)
        sb = 1 + sum(A[y] for y in ch)
        best_c = NEG
        for y in ch:
            if y in forced0: continue
            val = 1 + B[y] + sum(A[z] for z in ch if z != y)
            best_c = max(best_c, val)
        a, b, c = sa, sb, best_c
        if x in excluded: b = c = NEG
        if x in forced0: a = NEG; c = NEG
        A[x], B[x], C[x] = a, b, c
    return max(A[root], B[root], C[root])

def phi_dp(G):
    assert nx.is_connected(G) and G.number_of_edges() == G.number_of_nodes()
    cyc = nx.find_cycle(G)
    u, v = cyc[0]
    T = G.copy(); T.remove_edge(u, v)
    assert nx.is_tree(T)
    r = u
    return max(tree_dp(T, r, excluded=frozenset([u])),
               tree_dp(T, r, excluded=frozenset([v])),
               tree_dp(T, r, forced0=frozenset([u, v])))

# ---------- spectral radius ----------
def charpoly(G):
    A = sp.Matrix(nx.to_numpy_array(G, nodelist=sorted(G), dtype=int).astype(int).tolist())
    x = sp.Symbol("x")
    return sp.Poly(A.charpoly(x).as_expr(), x)

def top_interval(P, eps):
    ivs = P.intervals(eps=eps)
    lo, hi = max((iv for iv, m in ivs), key=lambda t: t[1])
    return sp.Rational(lo), sp.Rational(hi)

def rho_mp(G):
    mp.mp.dps = 50
    M = mp.matrix(nx.to_numpy_array(G, nodelist=sorted(G)).tolist())
    ev = mp.eigsy(M, eigvals_only=True)
    return max(ev)

def check_pair(name, C, A, brute=True):
    n = C.number_of_nodes()
    assert A.number_of_nodes() == n, "orders differ"
    for G in (C, A):
        assert nx.is_connected(G) and G.number_of_edges() == n, "not connected unicyclic"
    assert not nx.is_isomorphic(C, A)
    pc, pa = phi_dp(C), phi_dp(A)
    if brute and n <= 20:
        assert phi_brute(C) == pc and phi_brute(A) == pa, "phi methods disagree"
    assert pc == pa, f"phi differs {pc} {pa}"
    PC, PA = charpoly(C), charpoly(A)
    loC, hiC = top_interval(PC, sp.Rational(1, 10**14))
    loA, hiA = top_interval(PA, sp.Rational(1, 10**14))
    assert hiA < loC, "intervals overlap"
    rc, ra = rho_mp(C), rho_mp(A)
    assert ra < rc and abs(ra - float(loA)) < 1e-12 and abs(rc - float(loC)) < 1e-12
    print(f"{name}: n={n} phi={pc} rho(claimed)={mp.nstr(rc, 15)} rho(competitor)={mp.nstr(ra, 15)} "
          f"gap={mp.nstr(rc - ra, 6)}  phi:{'brute+DP' if brute and n <= 20 else 'DP'}  OK")

if __name__ == "__main__":
    # phi DP sanity check against brute force on many random unicyclic graphs
    import random
    random.seed(1)
    for _ in range(300):
        m = random.randint(5, 15)
        T = nx.random_labeled_tree(m, seed=random.randint(0, 10**9)) if hasattr(nx, "random_labeled_tree") else nx.random_tree(m, seed=random.randint(0, 10**9))
        while True:
            u, v = random.sample(range(m), 2)
            if not T.has_edge(u, v): break
        T.add_edge(u, v)
        assert phi_dp(T) == phi_brute(T)
    print("phi DP agrees with brute force on 300 random unicyclic graphs")

    # ---- Conjecture 1 (and Theorem 3), phi even, r = 1 ----
    # n - k even, (n-3k)/2 = k*q + 1: conjectured G* has q+1 P3-paths at one original
    # vertex and q at the others (with r = 1 every placement is the same graph).
    # Competitor: q P3-paths at every original vertex plus two pendant vertices.
    cases = [(5, 0, (0, 2)), (6, 0, (0, 3)), (7, 0, (0, 4)),
             (5, 1, (1, 3)), (6, 1, (2, 5)), (7, 1, (1, 4)),
             (5, 2, (1, 4)), (6, 2, (1, 4)), (7, 2, (0, 3))]
    for k, q, sing in cases:
        Cg = S2C(k, [q + 1] + [q] * (k - 1))
        Ag = S2C(k, [q] * k, singles=sing)
        n = Cg.number_of_nodes(); phi = n - k
        assert (n - k) % 2 == 0 and ((n - 3 * k) // 2) % k == 1
        assert (2 * n) // 3 <= phi <= n - 5
        check_pair(f"Conj 1 k={k} q={q}", Cg, Ag)

    # n = 17 competitor is the unique exhaustive minimiser found by nauty search
    A17 = from_g6("P??????_B?I?a?B??o@E?CK?")
    assert nx.is_isomorphic(A17, S2C(5, [0] * 5, singles=(0, 2)))
    print("n=17 competitor = exhaustive-search minimiser (graph6 P??????_B?I?a?B??o@E?CK?)")

    # ---- Theorem 4 (phi = n-3, k = 3), n = 16: n-3 = 13 odd, floor(7/2)=3 = 0 mod 3, r = 0 ----
    # Claimed: S_2(C_3) . p_2(((n-10)/6)_1^[3]) = one P3-path at each original vertex + one pendant vertex.
    C16 = S2C(3, [1, 1, 1], singles=(0,))
    A16 = from_g6("O???C@?G?_@?@?w?AH?\\?")
    assert nx.cycle_basis(A16) and len(nx.cycle_basis(A16)[0]) == 3
    check_pair("Thm 4 n=16", C16, A16)

    # ---- Theorem 4 (phi = n-3, k = 3), n = 17 and 18 ----
    # n=17: n-3=14 even, floor(8/2)=4 = 1 mod 3, r=1: S_2(C_3) . p_2(((n-11)/6)^[2], ((n-5)/6)^[1]) = paths (1,1,2)
    check_pair("Thm 4 n=17", S2C(3, [1, 1, 2]), from_g6("P???C@?G?_@?@??_[??aOBg?"))
    # n=18: n-3=15 odd, floor(9/2)=4 = 1 mod 3, r=1: S_2(C_3) . p_2(((n-12)/6)_1^[2], ((n-6)/6)^[1]) = (1)_1,(1),(2)
    check_pair("Thm 4 n=18", S2C(3, [1, 1, 2], singles=(0,)), from_g6("Q????A?O@?A?A?@??OF??C[?MG?"))

    # ---- Theorem 2(ii) (phi = n-2), phi even: C_6 . p_2(floor((n-6)/4), ceil((n-6)/4)) at two vertices at distance 3 ----
    # S2C(2, ...) is C_6 with its "original" vertices at positions 0 and 3, i.e. at distance 3.
    check_pair("Thm 2(ii) n=12", S2C(2, [1, 2]), from_g6("K?AA@?OAEGFO"))
    check_pair("Thm 2(ii) n=16", S2C(2, [2, 3]), from_g6("O???C@?G?_@?@??_[G?|?"))
    print("ALL CONFIRMED")
