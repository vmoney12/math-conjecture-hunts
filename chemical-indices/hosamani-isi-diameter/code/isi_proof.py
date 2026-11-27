# Exact symbolic check: moving one pendant vertex of T*_{n,d} from u2 to u3 raises ISI, for every n >= d+3.
# D = deg(u2) in T* = n-d+1 >= 4.  For d >= 4 the change depends only on D; d = 3 is separate.
import sympy as sp
D=sp.symbols('D',positive=True)
f=lambda x,y: sp.S(x)*y/(sp.S(x)+y)   # exact rationals
# d>=4: T* edges at u2,u3: (D-1) pendant-type (1,D) [u1 + r pendants], (D,2) u2u3, (2,2) u3u4 ; rest unchanged
#       A': u2 has D-1, u3 has 3: (D-2)(1,D-1), (D-1,3), (1,3) new pendant, (3,2) u3u4
g4=sp.together((D-2)*f(1,D-1)+f(D-1,3)+f(1,3)+f(3,2) - ((D-1)*f(1,D)+f(D,2)+f(2,2)))
# d=3: path u1u2u3u4, u4 leaf: T*: (D-1)(1,D), (D,2), (2,1) ; A': (D-2)(1,D-1), (D-1,3), 2*(1,3)
g3=sp.together((D-2)*f(1,D-1)+f(D-1,3)+2*f(1,3) - ((D-1)*f(1,D)+f(D,2)+f(2,1)))
for name,g in (('d>=4',g4),('d=3',g3)):
    num,den=sp.fraction(sp.factor(g))
    print(name,'gain =',sp.factor(g))
    P=sp.Poly(sp.expand(num.subs(D,D+4)),D)   # D>=4  <=>  D+4 with D>=0
    print('  numerator at D=E+4 has coefficients',P.all_coeffs(),' (all >=0 and not all 0 => positive for every D>=4)')
    print('  limit as D->oo:',sp.limit(g,D,sp.oo), ' values D=4..8:',[g.subs(D,k) for k in range(4,9)])

# Unicyclic, diameter 3: C*_n = triangle abc, n-4 pendants at a, 1 at b. Move one pendant from a to c (n >= 6, D = n-2 >= 4).
gu3=sp.together((D-3)*f(1,D-1)+2*f(D-1,3)+f(3,3)+2*f(1,3) - ((D-2)*f(1,D)+f(D,3)+f(D,2)+f(3,2)+f(1,3)))
# Unicyclic, diameter d >= 4, n >= d+3: U_{n,d}, D = deg(v2) = n-d+1 >= 4. Move one pendant from v2 to v3.
gu4=sp.together((D-3)*f(1,D-1)+f(D-1,3)+f(D-1,2)+f(3,3)+f(1,3) - ((D-2)*f(1,D)+2*f(D,2)+f(2,3)))
for name,g in (('unicyclic d=3',gu3),('unicyclic d>=4, n>=d+3',gu4)):
    num,den=sp.fraction(sp.factor(g))
    P=sp.Poly(sp.expand(num.subs(D,D+4)),D)
    print(name,'gain =',sp.factor(g)); print('  numerator at D=E+4 coefficients',P.all_coeffs(),'; limit',sp.limit(g,D,sp.oo),'; D=4..8:',[g.subs(D,k) for k in range(4,9)])
# second code path: build the graphs in networkx and evaluate in exact fractions
from fractions import Fraction as Fr
import networkx as nx
F=lambda x,y: Fr(x*y,x+y)
isi=lambda G: sum(F(G.degree(u),G.degree(v)) for u,v in G.edges())
def U(n,d,move):
    G=nx.path_graph(d+1); w=d+1; G.add_edges_from([(1,w),(3,w)]); c=d+2
    for k in range(n-d-2): G.add_edge(2 if (move and k==0) else 1, c); c+=1
    return G
def T(n,d,move):
    G=nx.path_graph(d+1); c=d+1
    for k in range(n-d-1): G.add_edge(2 if (move and k==0) else 1, c); c+=1
    return G
def C3(n,move):
    G=nx.cycle_graph(3); c=3
    for k in range(n-4): G.add_edge(2 if (move and k==0) else 0, c); c+=1
    G.add_edge(1,c); return G
cnt=0
for d in range(3,16):
    for n in range(d+3,d+60):
        A,B=T(n,d,0),T(n,d,1); assert nx.is_tree(B) and nx.diameter(A)==nx.diameter(B)==d and isi(B)>isi(A); cnt+=1
        if d>=4:
            A,B=U(n,d,0),U(n,d,1); assert A.number_of_edges()==B.number_of_edges()==n and nx.diameter(A)==nx.diameter(B)==d and isi(B)>isi(A); cnt+=1
for n in range(6,200):
    A,B=C3(n,0),C3(n,1); assert nx.diameter(A)==nx.diameter(B)==3 and isi(B)>isi(A); cnt+=1
# n = d+2, d >= 5: triangle with two pendant paths beats U_{d+2,d} by exactly 13/60
for d in range(5,60):
    A=U(d+2,d,0); G=nx.cycle_graph(3); 
    # path of length s at vertex 0 and length d-1-s at vertex 1, s=2
    prev=0; c=3
    for _ in range(2): G.add_edge(prev,c); prev=c; c+=1
    prev=1
    for _ in range(d-3): G.add_edge(prev,c); prev=c; c+=1
    assert G.number_of_nodes()==d+2 and G.number_of_edges()==d+2 and nx.diameter(G)==d and isi(G)-isi(A)==Fr(13,60); cnt+=1
print('networkx/fractions cross-check: moved graph has larger ISI in all',cnt,'cases built')
