# Exact check of counterexamples to Chen-Guo-Li-Wang Conjecture 20 (EJC 32(4) 2025, P4.37):
#   for any graph G on n vertices and k <= 3n/4, mu_k(G) mu_k(Gbar) <= n(n-k),
# mu_1 >= ... >= mu_n = 0 the Laplacian eigenvalues.
# Construction S(N): vertex set A u B, |A| = |B| = m, A independent, B a clique,
# A-B edges given by the m x m 0/1 matrix N (row i = a_i, column j = b_j).
import sympy as sp, networkx as nx, mpmath as mp, itertools, sys
mp.mp.dps = 50
x = sp.symbols('x')

def build(N):
    m = len(N); G = nx.Graph(); G.add_nodes_from(range(2*m))
    for i in range(m):
        for j in range(m):
            if N[i][j]: G.add_edge(i, m+j)
    for i, j in itertools.combinations(range(m), 2): G.add_edge(m+i, m+j)
    return G

from sympy.polys.matrices import DomainMatrix
def lap_charpoly(G):
    n = G.number_of_nodes(); L = sp.Matrix(nx.laplacian_matrix(G, nodelist=range(n)).toarray().tolist())
    coeffs = DomainMatrix.from_Matrix(L).convert_to(sp.ZZ).charpoly()   # exact integer coefficients
    return sp.Poly([int(c) for c in coeffs], x)

def kth_largest_root(P, k):
    # exact: isolate real roots with multiplicity, return the k-th largest as a sympy root object
    rr = sp.Poly(P, x).real_roots()          # sorted ascending, with multiplicity, exact CRootOf/rationals
    assert len(rr) == P.degree()
    return rr[-k]

def check(name, G, k):
    n = G.number_of_nodes(); H = nx.complement(G)
    PG, PH = lap_charpoly(G), lap_charpoly(H)
    a, b = kth_largest_root(PG, k), kth_largest_root(PH, k)
    bound = n*(n-k)
    # exact comparison: a, b are algebraic numbers; compare with interval arithmetic at 50 digits
    av, bv = mp.mpf(sp.N(a, 60)), mp.mpf(sp.N(b, 60))
    pv = av*bv
    # independent numeric path: mpmath eigenvalues of the Laplacians
    LG = mp.matrix(nx.laplacian_matrix(G, nodelist=range(n)).toarray().tolist())
    LH = mp.matrix(nx.laplacian_matrix(H, nodelist=range(n)).toarray().tolist())
    eG = sorted(mp.eigsy(LG, eigvals_only=True), reverse=True); eH = sorted(mp.eigsy(LH, eigvals_only=True), reverse=True)
    pv2 = eG[k-1]*eH[k-1]
    ok = (pv > bound) and (pv2 > bound) and abs(pv - pv2) < mp.mpf('1e-40')
    print(f"{name}: n={n} k={k} e={G.number_of_edges()} connected G,Gbar={nx.is_connected(G)},{nx.is_connected(H)}")
    print(f"   char poly L(G)    = {sp.factor(PG.as_expr())}")
    print(f"   char poly L(Gbar) = {sp.factor(PH.as_expr())}")
    print(f"   mu_k(G) = {sp.N(a,20)}, mu_k(Gbar) = {sp.N(b,20)}, product = {mp.nstr(pv,25)} vs n(n-k) = {bound}  -> violation: {ok}")
    print(f"   graph6: {nx.to_graph6_bytes(G, header=False).decode().strip()}")
    return ok

allok = True
# 1. Fano plane: A = points, B = lines, a ~ b iff the point is NOT on the line (r = 4), n = 14, k = 6
lines = [(0,1,2),(0,3,4),(0,5,6),(1,3,5),(1,4,6),(2,3,6),(2,4,5)]
Nfano = [[0 if p in L else 1 for L in lines] for p in range(7)]
G = build(Nfano); allok &= check("Fano (non-incidence, r=4)", G, 6)
# exact closed form: mu_6(G) = (15+sqrt57)/2, mu_6(Gbar) = (13+sqrt57)/2, product = 63 + 7 sqrt57 > 112 since 57 > 49
s = sp.sqrt(57); print("   closed form check:", sp.simplify((15+s)/2*(13+s)/2 - (63+7*s)) == 0, " 63+7*sqrt57 - 112 =", sp.N(63+7*s-112, 15))
# 2. two-block family: m even, N = diag(J_{m/2}, J_{m/2}); product = 9m^2/4 at k = m-1, bound 2m(m+1); violated for m >= 10
for m in (10, 12):
    h = m//2; N = [[1 if (i < h) == (j < h) else 0 for j in range(m)] for i in range(m)]
    allok &= check(f"two-block m={m}", build(N), m-1)
# 3. m = 8 (n = 16, k = 7): equality mu_7(G) mu_7(Gbar) = 144 = n(n-k), but neither G nor Gbar has a universal vertex,
#    so neither is K_7 v H. This breaks the "only if" part of the equality claim at k < n/2.
h = 4; m = 8; N = [[1 if (i < h) == (j < h) else 0 for j in range(m)] for i in range(m)]
G = build(N); H = nx.complement(G); n = 16; k = 7
a = kth_largest_root(lap_charpoly(G), k); b = kth_largest_root(lap_charpoly(H), k)
eq = sp.simplify(a*b - n*(n-k)) == 0
nouni = max(d for _, d in G.degree()) < n-1 and max(d for _, d in H.degree()) < n-1
print(f"two-block m=8: n=16 k=7 mu_7(G) = {a}, mu_7(Gbar) = {b}, product = {a*b} = n(n-k) = {n*(n-k)}: {eq}; no universal vertex in G or Gbar: {nouni}")
print(f"   char poly L(G) = {sp.factor(lap_charpoly(G).as_expr())}; G isomorphic to Gbar: {nx.is_isomorphic(G, H)}")
allok &= eq and nouni
print("ALL CONFIRMED" if allok else "SOMETHING FAILED")
