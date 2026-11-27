"""Exact check of counterexamples to Yang-Wang Conjecture 2.10 (arXiv 2109.00409).

Class G_n^m: digraphs whose unique strong component of order m is G*, with directed trees hung at its vertices.
G'' (Def. 1.1(ii)): keep G*, delete all tree arcs, add arcs from v1 (max outdegree in G*) to all n-m tree vertices.
Conjecture 2.10: for every alpha in [0,1), rho_alpha(G) <= rho_alpha(G'') for all G in G_n^m.
A_alpha = alpha*D^+ + (1-alpha)*A (D^+ = outdegree diagonal).
"""
import sympy as sp, mpmath as mp, itertools
mp.mp.dps = 50

def digraph(Gstar_arcs, m, star_center, t):
    """G* on 0..m-1 plus an out-star of t leaves m..m+t-1 centred at star_center."""
    n = m + t
    A = sp.zeros(n, n)
    for (i, j) in Gstar_arcs: A[i, j] = 1
    for k in range(t): A[star_center, m + k] = 1
    return A

def reach(A):
    n = A.shape[0]
    R = [[i == j or A[i, j] == 1 for j in range(n)] for i in range(n)]
    for k in range(n):
        for i in range(n):
            if R[i][k]:
                for j in range(n):
                    if R[k][j]: R[i][j] = True
    return R

def strong_components(A):
    n = A.shape[0]; R = reach(A); seen = set(); comps = []
    for i in range(n):
        if i in seen: continue
        c = [j for j in range(n) if R[i][j] and R[j][i]]
        seen.update(c); comps.append(c)
    return comps

def Aalpha(A, al):
    n = A.shape[0]
    D = sp.diag(*[sum(A[i, j] for j in range(n)) for i in range(n)])
    return al * D + (1 - al) * A

def rho_exact(M):
    """largest real root of the exact charpoly (A_alpha is nonnegative, so rho is a real eigenvalue),
    returned as an isolating rational interval of width < 1e-30."""
    x = sp.symbols('x')
    p = sp.Poly(M.charpoly(x).as_expr(), x, domain='QQ')
    ivs = p.intervals(eps=sp.Rational(1, 10**30))
    lo, hi = max(ivs, key=lambda iv: iv[0][1])[0]
    return p, (lo, hi)

def rho_mp(M):
    Mm = mp.matrix([[mp.mpf(sp.Rational(M[i, j]).p) / sp.Rational(M[i, j]).q for j in range(M.shape[1])] for i in range(M.shape[0])])
    ev = mp.eig(Mm, left=False, right=False)
    return max(abs(e) for e in ev)

def check(name, arcs, m, w, t, alphas, expect_violation=True):
    G = digraph(arcs, m, w, t)
    Gs = sp.zeros(m, m)
    for (i, j) in arcs: Gs[i, j] = 1
    od = [sum(Gs[i, j] for j in range(m)) for i in range(m)]
    V1 = [i for i in range(m) if od[i] == max(od)]
    comps = strong_components(G)
    big = [c for c in comps if len(c) > 1]
    assert len(big) == 1 and sorted(big[0]) == list(range(m)), "G* must be the unique nontrivial strong component"
    assert all(len(c) == 1 for c in comps if c != big[0])
    assert w not in V1
    print(f"{name}: m={m}, n={m+t}, G* outdegrees {od}, v1 candidates {V1}, star of {t} leaves at w={w}")
    ok = True
    for al in alphas:
        pG, ivG = rho_exact(Aalpha(G, al))
        best = None
        for v1 in V1:
            Gpp = digraph(arcs, m, v1, t)
            pP, ivP = rho_exact(Aalpha(Gpp, al))
            mG, mP = rho_mp(Aalpha(G, al)), rho_mp(Aalpha(Gpp, al))
            viol_exact = ivG[0] > ivP[1]          # disjoint intervals, G strictly larger
            viol_mp = mG > mP
            print(f"  alpha={al}: rho(G) in [{float(ivG[0]):.15f}, {float(ivG[1]):.15f}]  rho(G''_v1={v1}) in [{float(ivP[0]):.15f}, {float(ivP[1]):.15f}]"
                  f"  mp gap {mp.nstr(mG - mP, 12)}  violation(exact)={viol_exact} violation(mp)={viol_mp}")
            if expect_violation and not (viol_exact and viol_mp): ok = False
            if not expect_violation and (viol_exact or viol_mp): ok = False
    return ok

all_ok = True
# Example 1 (smallest found): m=4, n=5.
ex1 = [(0,1),(0,2),(1,0),(1,2),(1,3),(2,0),(2,3),(3,0)]
all_ok &= check("Example 1", ex1, 4, 0, 1, [sp.Rational(1,10), sp.Rational(1,5), sp.Rational(1,4)])
# inside the proved range of Thm 2.9 (alpha >= 3/4 here) G'' must win: consistency check of the reading
all_ok &= check("Example 1, proved range", ex1, 4, 0, 1, [sp.Rational(3,4), sp.Rational(9,10)], expect_violation=False)
# Example 2: m=5, n=9 (4 leaves), larger gap.
ex2 = [(0,2),(0,3),(1,3),(1,4),(2,3),(3,0),(3,1),(4,0),(4,2),(4,3)]
all_ok &= check("Example 2", ex2, 5, 3, 4, [sp.Rational(6,25), sp.Rational(3,10)])
# Example 3: the first random find, m=7, n=10, alpha = 2/5.
R = [[0,1,0,1,1,1,0],[1,0,0,0,1,1,1],[1,1,0,1,0,1,1],[0,0,0,0,0,0,1],[1,0,1,0,0,1,1],[1,0,0,0,0,0,1],[1,0,0,1,0,1,0]]
ex3 = [(i,j) for i in range(7) for j in range(7) if R[i][j]]
all_ok &= check("Example 3", ex3, 7, 0, 3, [sp.Rational(2,5)])
print("ALL CONFIRMED" if all_ok else "SOMETHING FAILED")
