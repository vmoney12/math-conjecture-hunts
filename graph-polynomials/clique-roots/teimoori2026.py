# Checks of arXiv 2602.18771 and 2602.24151 (Teimoori Faal, 2026), exact arithmetic.
import itertools, sys, networkx as nx, sympy as sp
x,y,t=sp.symbols('x y t')
def CB(G,B):
    B=set(B); p=sp.Integer(1)
    for K in nx.enumerate_all_cliques(G):
        p+=x**len(K)*y**len(B.intersection(K))
    return sp.expand(p)
def CBuni(G,B):  # paper 1: cliques inside B, variable x
    return sp.expand(CB(G.subgraph(B),B).subs(y,1))
def nreal(p):
    P=sp.Poly(p,t); return len(sp.real_roots(P)), P.degree()
I=sp.I
# 1. Example 4.5 polynomial at (i,i)
ex=1+2*x+2*x*y+3*x**2*y+x**2*y**2+x**3*y**2
G=nx.Graph([(1,2),(2,3),(3,4),(2,4)])
print("Ex4.5 matches C_B:", sp.expand(CB(G,{2,3})-ex)==0, " value at (i,i):", sp.expand(ex.subs({x:I,y:I})))
# 2. K_1 with B=V
K1=nx.Graph(); K1.add_node(0)
p=CB(K1,{0}); print("K1:",p," at (i,i):",p.subs({x:I,y:I}))
# 3. Paper 1 Lemma 2.3 on K_2, B={v}, edge uv
K2=nx.Graph([(0,1)]); lhs=CBuni(K2,{1}); rhs=CBuni(nx.empty_graph(2),{1})+x**2*1
print("P1 Lemma2.3: lhs",lhs," formula",sp.expand(rhs))
# 4. Paper 2 Prop 3.5: alpha_B <= -1/zeta(B;1); two isolated vertices, B=V
E2=nx.empty_graph(2); q=sp.Poly(CB(E2,{0,1}).subs(y,1),x); z=max(r for r in sp.real_roots(q) if r<0)
print("Prop3.5: C=",sp.factor(q.as_expr())," zeta",z," bound -1/zeta",-1/z," alpha_B 2")
# 5. Theorem 5.6 on K_2, B=V, y=1: zeta >= -1/D
q=sp.Poly(CB(K2,{0,1}).subs(y,1),x); z=max(r for r in sp.real_roots(q) if r<0)
print("Thm5.6: C=",sp.factor(q.as_expr())," zeta",z," claimed >=",sp.Rational(-1,q.degree()))
# 6. Prop 6.1: K_1, weights 1 vs 2, y=2, x=-1
print("Prop6.1:", (1+x*y).subs({x:-1,y:2}), "<=", (1+x*y**2).subs({x:-1,y:2}), "?")
# 7. Thm 6.4: two isolated vertices onto K_1, weights 1 (G) and 2 (H), x=1,y=3: C_H <= C_G ?
print("Thm6.4:", (1+x*y**2).subs({x:1,y:3}), "<=", (1+2*x*y).subs({x:1,y:3}), "?")
