import sympy as sp, mpmath as mp
mp.mp.dps=60
edges=[(0,1),(0,2),(1,4),(1,6),(2,3),(4,5)]; n=7
import networkx as nx
T=nx.Graph(edges); d=dict(nx.all_pairs_shortest_path_length(T))
g={1:2,2:1,3:1,4:1,5:0}
A=sp.Matrix(n,n,lambda i,j: 0 if i==j else g[d[i][j]])
def cond(M,sgn):
    for i in range(n):
        for j,k in edges+[(b,a) for a,b in edges]:
            if len({i,j,k})==3 and d[i][j]>d[i][k] and sgn*(M[i,j]-M[i,k])>0: return False
    return True
print('A = g(distance), g(1..5) =',[g[k] for k in range(1,6)],' Conj 1 hypothesis:',cond(A,1))
L=sp.diag(*[sum(A[i,:]) for i in range(n)])-A
x=sp.symbols('x'); cp=sp.factor(L.charpoly(x).as_expr()); print('charpoly',cp)
Ln=mp.matrix([[float(L[i,j]) for j in range(n)] for i in range(n)])
E,Q=mp.eigsy(Ln); order=sorted(range(n),key=lambda k:E[k]); ev=[E[k] for k in order]
print('eigenvalues',[mp.nstr(e,12) for e in ev])
f=[Q[i,order[1]] for i in range(n)]; m=max(abs(c) for c in f); f=[c/m for c in f]
r=mp.norm(Ln*mp.matrix(f)-ev[1]*mp.matrix(f)); gap=min(ev[2]-ev[1],ev[1]-ev[0])
print('lambda2',mp.nstr(ev[1],30),'simple, gap',mp.nstr(gap,6),'residual',mp.nstr(r,5))
print('f',[mp.nstr(c,12) for c in f])
print('f(1) - f(6) =',mp.nstr(f[1]-f[6],20),' (f(0)<0<f(1): edge 0-1 is the only sign change; path 1->6 must increase)')
# exact confirmation: eigenvector from adjugate column as polynomials in x evaluated at the exact root
lam=[r_ for r_ in sp.Poly(L.charpoly(x).as_expr(),x).all_roots()]; lam=sorted(lam,key=lambda t: float(t)); l2=lam[1]
M=L-x*sp.eye(n); col=[sp.expand((-1)**(i+0)*M.minor_submatrix(0,i).det()) for i in range(n)]  # cofactors along row 0
vals=[sp.N(c.subs(x,l2),40) for c in col]
print('exact-root cofactor vector (unnormalised):',[sp.N(v,12) for v in vals])
print('sign check: f1-f6 and f1 have same sign ->', sp.N((vals[1]-vals[6])*vals[1],30))
