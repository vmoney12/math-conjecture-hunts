import sympy as sp, networkx as nx, mpmath as mp
mp.mp.dps=40
a=sp.symbols('a')
def b_formula(n,k,al):
    r=sp.sqrt((k-2*n)**2+16*(k-n+1))
    return k*sp.Integer(n-2)**al+(n-k-2)*sp.Integer(n-3)**al+(n-2+sp.Rational(k,2)+r/2)**al+(n-2+sp.Rational(k,2)-r/2)**al
def ext(n,k):
    H=nx.complete_graph(n); 
    # K_k join (K_1 u K_{n-k-1}): vertex v=k (the K_1) adjacent only to 0..k-1
    for j in range(k+1,n): H.remove_edge(k,j)
    return H
def S_exact(G,al):
    A=sp.Matrix(nx.to_numpy_array(G).astype(int)); Q=sp.diag(*[sum(A.row(i)) for i in range(A.rows)])+A
    ev=Q.eigenvals()
    return sum(m*sp.nsimplify(v)**al for v,m in ev.items() if sp.N(v)>1e-12)
G=nx.complete_bipartite_graph(2,3)
print('K23 kappa',nx.node_connectivity(G),'bip',nx.is_bipartite(G),'conn',nx.is_connected(G))
E=ext(5,2); print('ext kappa',nx.node_connectivity(E), sorted(d for _,d in E.degree()))
for al in [sp.Rational(-1,10),sp.Rational(-1,2),-1,-2,-5,-20]:
    s1=S_exact(G,al); s2=S_exact(E,al); s3=b_formula(5,2,al)
    print(al, mp.mpf(sp.N(s1,40)), mp.mpf(sp.N(s2,40)), mp.mpf(sp.N(s3,40)), 'diff', sp.N(s3-s1,20))
print('S_-1(K23)=',sp.nsimplify(S_exact(G,-1)),' b_-1(5,2)=',sp.nsimplify(sp.radsimp(b_formula(5,2,-1))))
G=nx.complete_bipartite_graph(4,4); E=ext(8,4)
print('K44', S_exact(G,sp.Rational(-1,2)).evalf(30), b_formula(8,4,sp.Rational(-1,2)).evalf(30), S_exact(E,sp.Rational(-1,2)).evalf(30))
