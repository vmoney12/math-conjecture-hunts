# Exact certificate: Floyd-Warshall distances from an explicit edge list, integer eccentricity matrix,
# sympy charpoly, Sturm-based root counting at a rational point.
import sympy as sp, sys
def tree(n,d,a,b):
    E=[(i,i+1) for i in range(d)]; k=d+1
    for _ in range(a): E.append((1,k)); k+=1
    for _ in range(b): E.append((d-1,k)); k+=1
    assert k==n; return E
def eccmat(n,E):
    INF=10**9; D=[[0 if i==j else INF for j in range(n)] for i in range(n)]
    for u,v in E: D[u][v]=D[v][u]=1
    for k in range(n):
        for i in range(n):
            for j in range(n):
                if D[i][k]+D[k][j]<D[i][j]: D[i][j]=D[i][k]+D[k][j]
    e=[max(r) for r in D]
    return sp.Matrix(n,n,lambda i,j: D[i][j] if i!=j and D[i][j]==min(e[i],e[j]) else 0)
x=sp.symbols('x')
def count_above(p,q):
    return sp.Poly(p,x).count_roots(q,None) if False else len([r for r in sp.Poly(p,x).intervals() if r[0][0]>=q])
for (n,d) in [(20,17),(22,19)]:
    Mu=eccmat(n,tree(n,d,0,2)); Mb=eccmat(n,tree(n,d,1,1))
    pu=Mu.charpoly(x).as_expr(); pb=Mb.charpoly(x).as_expr()
    ru=max(sp.Poly(pu,x).nroots(n=30),key=lambda z: sp.re(z)); rb=max(sp.Poly(pb,x).nroots(n=30),key=lambda z: sp.re(z))
    q=sp.Rational(sp.floor((sp.re(ru)+sp.re(rb))/2*10**6),10**6)
    cu=sp.Poly(pu,x).count_roots(q,10**6); cb=sp.Poly(pb,x).count_roots(q,10**6)
    print(f"n={n} d={d}: rho(D^(0,2))={sp.re(ru):.9f} rho(D^(1,1))={sp.re(rb):.9f} q={q}: roots above q: unbalanced {cu}, balanced {cb}")
    print("  factor unbalanced:", sp.factor_list(pu)[1][-3:] if False else [f[0].as_expr().as_poly(x).degree() for f in sp.factor_list(pu)[1]])
