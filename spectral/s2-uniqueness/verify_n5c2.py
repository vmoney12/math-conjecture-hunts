"""Exact check: at n=5, c(G)=2 the conjectured graph G(1,2) = K1 v (K_{1,2} u K1) is NOT the maximiser of S2(Q).
The bowtie K1 v 2K2 (same n=5, e=6, connected) has strictly larger q1+q2."""
import sympy as sp, networkx as nx
x=sp.symbols('x')
def Q(G):
    n=G.number_of_nodes(); A=sp.zeros(n,n)
    for a,b in G.edges(): A[a,b]=A[b,a]=1
    return sp.diag(*[sum(A.row(i)) for i in range(n)])+A
bow=nx.Graph([(0,1),(0,2),(1,2),(0,3),(0,4),(3,4)])          # K1 v 2K2, hub 0
g12=nx.Graph([(0,1),(0,2),(0,3),(0,4),(1,2),(1,3)])          # hub 0, star centre 1 with leaves 2,3, vertex 4
assert not nx.is_isomorphic(bow,g12) and bow.number_of_edges()==g12.number_of_edges()==6
pb=sp.factor(Q(bow).charpoly(x).as_expr()); pg=sp.factor(Q(g12).charpoly(x).as_expr())
assert sp.expand(pb-(x-3)*(x-1)**2*(x**2-7*x+8))==0
f=x**3-9*x**2+20*x-8
assert sp.expand(pg-(x-2)*(x-1)*f)==0
# bowtie eigenvalues: 3,1,1,(7+-sqrt17)/2 ; top two (7+sqrt17)/2 and 3
S2b=(7+sp.sqrt(17))/2+3
# f has roots r3<r2<r1 with sign changes f(1/2)<0<f(1), f(2)>0>f(3), f(3)<0<f(7): r3 in (1/2,1), r2 in (2,3), r1 in (3,7)
vals={t:f.subs(x,t) for t in [0,sp.Rational(1,2),1,2,3,7]}
assert vals[sp.Rational(1,2)]<0<vals[1] and vals[2]>0>vals[3] and vals[7]>0
# other eigenvalues 2 and 1 lie below r2, so q1+q2 = r1+r2 = 9 - r3 (Vieta) < 9 - 1/2
assert S2b - sp.Rational(17,2) > 0     # (13+sqrt17)/2 > 17/2  <=>  sqrt17 > 4
print("S2(bowtie) =", S2b, "=", sp.N(S2b,20))
print("S2(G(1,2)) = 9 - r3 with r3 in (1/2,1), so < 17/2; numerically", sp.N(9-sorted(sp.Poly(f,x).real_roots(),key=float)[0],20))
print("CONFIRMED: G(1,2) is not a maximiser at n=5, c=2")
