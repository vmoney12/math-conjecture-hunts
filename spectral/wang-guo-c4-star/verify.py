"""Wang-Guo Conjecture 4.1 (arXiv 2208.13139) vs the loopless Erdos-Renyi polarity graph ER_q.
ER_q: points of PG(2,q) (q prime), x ~ y iff x.y = 0 mod q, x != y.
Checks: C4-free (A^2 off-diagonal <= 1), max degree q+1, the equitable partition
{absolute, external, internal} for odd q with quotient [[0,q,0],[2,(q-1)/2,(q-1)/2],[0,(q+1)/2,(q+1)/2]],
rho from the matrix vs largest root of p(x) = x^3 - q x^2 - 2q x + q^2 + q,
and exact (sympy) sign of p(B_s) for s = 2, 3, where B_s = (1 + sqrt(4(n-s)+1))/2.
"""
import numpy as np, sympy as sp, sys
from scipy.sparse import csr_matrix
from scipy.sparse.linalg import eigsh

def points(p):
    P = []
    for a in range(p):
        for b in range(p):
            P.append((1, a, b))
    for b in range(p):
        P.append((0, 1, b))
    P.append((0, 0, 1))
    return np.array(P, dtype=np.int64)

def er(p):
    P = points(p)
    G = (P @ P.T) % p == 0
    absol = np.diag(G).copy()
    np.fill_diagonal(G, False)
    return P, G, absol

x = sp.symbols('x')
for q in [3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37, 41, 43, 47, 53]:
    P, G, absol = er(q)
    n = len(P)
    assert n == q*q + q + 1
    A = G.astype(np.int64)
    deg = A.sum(1)
    A2off = None
    # C4-free: no two distinct vertices with >= 2 common neighbours
    if n <= 1500:
        M = A @ A
        np.fill_diagonal(M, 0)
        c4free = M.max() <= 1
    else:
        S = csr_matrix(A)
        M = (S @ S).tocoo()
        mask = M.row != M.col
        c4free = M.data[mask].max() <= 1
    # equitable partition
    nabs = A[:, absol].sum(1)
    cls = np.where(absol, 0, np.where(nabs == 2, 1, 2))
    assert set(np.unique(nabs[~absol])) <= {0, 2}
    Q = np.zeros((3, 3), dtype=int)
    eq = True
    for c in range(3):
        rows = A[cls == c]
        cnt = np.stack([rows[:, cls == d].sum(1) for d in range(3)], 1)
        if (cnt != cnt[0]).any():
            eq = False
        Q[c] = cnt[0]
    a, b = (q - 1)//2, (q + 1)//2
    Qexp = np.array([[0, q, 0], [2, a, a], [0, b, b]])
    if n <= 1500:
        rho = np.linalg.eigvalsh(A.astype(float))[-1]
    else:
        rho = eigsh(csr_matrix(A.astype(float)), k=1, which='LA', tol=1e-14)[0][0]
    pq = x**3 - q*x**2 - 2*q*x + q*q + q
    root = max(sp.Poly(pq, x).nroots(n=40), key=lambda r: sp.re(r))
    signs = {}
    for s in (2, 3):
        Bs = (1 + sp.sqrt(4*(n - s) + 1)) / 2
        val = sp.nsimplify(sp.expand(pq.subs(x, Bs)))
        signs[s] = (sp.sign(sp.N(val, 50)), float(sp.re(root) - sp.N(Bs, 40)))
    print(f"q={q} n={n} C4free={c4free} maxdeg={deg.max()} sizes={[int((cls==c).sum()) for c in range(3)]} "
          f"equitable={eq} quotient_ok={(Q==Qexp).all()} rho={rho:.12f} root={float(sp.re(root)):.12f} "
          f"p(B2) sign {signs[2][0]} rho-B2={signs[2][1]:+.3e}  p(B3) sign {signs[3][0]} rho-B3={signs[3][1]:+.3e}")
    sys.stdout.flush()
