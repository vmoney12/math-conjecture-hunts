"""Exact check: Jia-Song Conjecture 3.8 (J. Inequal. Appl. 2018:69) fails.
Claim checked: for G = K1 v (K_a u K_b) (two cliques K_{a+1}, K_{b+1} sharing one vertex),
rho(G) + d2(G) < n/(n-1) + ((n-1) - sqrt((n-1)^2+8))/2, where rho = max transmission/(n-1),
d2 = second largest distance eigenvalue.
Path 1 (sympy): distances by BFS (networkx), exact integer characteristic polynomial, real roots isolated
in rational intervals; d2 taken as an upper end of the 2nd root's interval; RHS bounded below exactly.
Path 2 (mpmath, 50 digits): distances by Floyd-Warshall (own code), eigenvalues of the matrix.
"""
import sys, networkx as nx, sympy as sp, mpmath as mp
from fractions import Fraction as Fr

def build(a,b):
    G=nx.Graph(); G.add_node(0); v=1
    for s in (a,b):
        nodes=list(range(v,v+s)); v+=s
        for i in nodes:
            G.add_edge(0,i)
            for j in nodes:
                if i<j: G.add_edge(i,j)
    return G

def path1(G):
    n=G.number_of_nodes(); d=dict(nx.all_pairs_shortest_path_length(G))
    D=sp.Matrix(n,n,lambda i,j:d[i][j])
    rho=Fr(max(sum(d[i].values()) for i in range(n)), n-1)
    x=sp.symbols('x'); p=sp.Poly(D.charpoly(x).as_expr(),x)
    roots=sorted(sp.Poly(p,x).intervals(eps=sp.Rational(1,10**12)), key=lambda t:t[0][0], reverse=True)
    # expand multiplicities into list of intervals, largest first
    ivs=[]
    for (lo,hi),m in roots: ivs += [(Fr(int(sp.numer(lo)),int(sp.denom(lo))),Fr(int(sp.numer(hi)),int(sp.denom(hi))))]*m
    assert len(ivs)==n
    d2_hi=ivs[1][1]
    # RHS lower bound: sqrt((n-1)^2+8) <= s_up with s_up rational, s_up^2 >= (n-1)^2+8
    t=(n-1)**2+8; s_up=Fr(sp.Rational(sp.sqrt(t).evalf(40)).limit_denominator(10**15)) + Fr(1,10**13)
    assert s_up*s_up>=t
    rhs_lo=Fr(n,n-1)+Fr((n-1),2)-s_up/2
    return rho, d2_hi, rhs_lo, rho+d2_hi < rhs_lo

def path2(G):
    mp.mp.dps=50; n=G.number_of_nodes(); A=nx.to_numpy_array(G,nodelist=range(n))
    INF=10**9; D=[[0 if i==j else (1 if A[i][j] else INF) for j in range(n)] for i in range(n)]
    for k in range(n):
        for i in range(n):
            for j in range(n):
                if D[i][k]+D[k][j]<D[i][j]: D[i][j]=D[i][k]+D[k][j]
    ev=sorted(mp.eigsy(mp.matrix(D),eigvals_only=True),reverse=True)
    rho=mp.mpf(max(sum(r) for r in D))/(n-1)
    rhs=mp.mpf(n)/(n-1)+((n-1)-mp.sqrt((n-1)**2+8))/2
    return rho+ev[1]-rhs

ok=True
cases=[(a,a) for a in range(2,16)]+[(a,a+1) for a in range(4,15)]
for a,b in cases:
    G=build(a,b); n=G.number_of_nodes(); m=G.number_of_edges()
    assert nx.is_connected(G) and m < n*(n-1)//2 - 1   # not K_n, not K_n - e
    rho,d2hi,rlo,good=path1(G); diff2=path2(G)
    good = good and diff2 < 0
    ok &= good
    print(f"K1 v (K{a} u K{b}): n={n} rho={rho} d2<={float(d2hi):.12f} lhs<={float(rho+d2hi):.12f} rhs>={float(rlo):.12f} mpmath margin={mp.nstr(diff2,15)} {'OK' if good else 'FAIL'}")
print("ALL CONFIRMED" if ok else "SOMETHING FAILED")
