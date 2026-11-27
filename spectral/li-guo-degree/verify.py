# Exact checks for Li-Guo (Filomat 39:13 (2025) 4551-4564) Conjectures 1.2 and 2.22.
# Path 1: sympy exact characteristic polynomial, roots isolated in rational intervals.
# Path 2: closed form for odd cycles (Dirichlet kernel), compared with mpmath 50 digits.
import sympy as sp, mpmath as mp, networkx as nx
mp.mp.dps = 50
def lhs_upper_lower(M, thresh=2):
    """return (lo, hi) bounds for sum over eigenvalues x>=thresh of (x-2)^2, exactly bracketed"""
    x = sp.symbols('x'); p = sp.Poly(M.charpoly(x).as_expr(), x)
    lo = sp.Integer(0); hi = sp.Integer(0)
    for (a, b), mult in p.intervals(eps=sp.Rational(1, 10**12)):
        a = sp.Rational(a); b = sp.Rational(b)
        if a == b and a == 2: continue           # exact root at 2 contributes 0
        if b < 2: continue
        assert a >= 2 or a == b, "root interval straddles 2"
        lo += mult * (a - 2)**2; hi += mult * (b - 2)**2
    return lo, hi
def rhs(G):
    d = [deg for _, deg in G.degree()]; d1 = max(d)
    return (1 - sp.Rational(1, d1)) * sum(di * (di - 1) for di in d)
ok = True
# Conjecture 2.22 (signless Laplacian) on C_n, n = 4k+3
for n in [3, 7, 11, 15, 19, 23]:
    G = nx.cycle_graph(n); A = sp.Matrix(nx.to_numpy_array(G, dtype=int)); D = sp.diag(*[2]*n)
    lo, hi = lhs_upper_lower(D + A); R = rhs(G)
    closed = (n - 1) + 1 / mp.cos(mp.pi / n)       # sum_{q_i>=2}(q_i-2)^2 for C_{4k+3}
    num = sum((2*mp.cos(2*mp.pi*j/n))**2 for j in range(n) if mp.cos(2*mp.pi*j/n) >= 0)
    good = lo > R and abs(num - closed) < mp.mpf(10)**-40
    ok &= good
    print(f"C{n}: Q-side in [{float(lo):.8f},{float(hi):.8f}], closed form {mp.nstr(closed,12)}, mpmath {mp.nstr(num,12)}, RHS {R}: {'VIOLATED' if good else 'CHECK FAILED'}")
# Conjecture 1.2 (Laplacian, k = 2) on C_5: S_2 = 5 + sqrt5 > 4 + sqrt10
S2 = 5 + sp.sqrt(5); R2 = 4 + sp.sqrt(2 * rhs(nx.cycle_graph(5)))
x = sp.symbols('x'); G = nx.cycle_graph(5); A = sp.Matrix(nx.to_numpy_array(G, dtype=int)); L = sp.diag(*[2]*5) - A
eig = sorted([sp.nsimplify(r) for r in sp.Poly(L.charpoly(x).as_expr(), x).all_roots()], key=lambda r: -float(r))
s2 = sp.simplify(eig[0] + eig[1])
good = sp.simplify(s2 - S2) == 0 and (s2 - R2).is_positive
ok &= bool(good)
print(f"C5, Conj 1.2 at k=2: S_2 = {s2} = {float(s2):.8f} vs RHS 4+sqrt(10) = {float(R2):.8f}: {'VIOLATED' if good else 'CHECK FAILED'}")
print("ALL CONFIRMED" if ok else "SOMETHING FAILED")
