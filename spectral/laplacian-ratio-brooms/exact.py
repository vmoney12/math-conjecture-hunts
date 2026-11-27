# Exact certificate: R_L(B_19^7) > R_L(B_19^8) using isolating intervals of the Laplacian char. polynomials.
import networkx as nx, sympy as sp
from fractions import Fraction as F
x=sp.symbols('x')
def broom(n,t):
    L=n-t-1; G=nx.path_graph(L); c=L; G.add_edge(L-1,c)
    for i in range(t): G.add_edge(c,c+1+i)
    return G
def bounds(n,t,eps=F(1,10**30)):
    G=broom(n,t); M=sp.Matrix(nx.laplacian_matrix(G).toarray().tolist())
    p=sp.Poly(M.charpoly(x).as_expr(),x); p=sp.Poly(sp.cancel(p.as_expr()/x),x)  # drop the zero eigenvalue
    sqf=sp.Poly(sp.sqf_part(p.as_expr()),x)
    iv=sqf.intervals(eps=sp.Rational(1,10**30))
    lo=[(F(int(sp.fraction(a)[0]),int(sp.fraction(a)[1])),F(int(sp.fraction(b)[0]),int(sp.fraction(b)[1]))) for (a,b),m in iv]
    lo.sort()
    a=lo[0]; mu=lo[-1]   # smallest nonzero eigenvalue (algebraic connectivity) and largest
    return mu[0]/a[1], mu[1]/a[0], a, mu, sp.degree(p)
for n,(t1,t2) in [(19,(7,8)),(21,(8,9))]:
    l1,u1,a1,m1,d1=bounds(n,t1); l2,u2,a2,m2,d2=bounds(n,t2)
    print(f"n={n}: R(B^{t1}) in [{float(l1):.12f},{float(u1):.12f}], R(B^{t2}) in [{float(l2):.12f},{float(u2):.12f}], certified {t1}>{t2}: {l1>u2}")
