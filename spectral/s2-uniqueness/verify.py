"""Check: Zhou-Du-He (arXiv 2504.04389) Conjecture 1 fails at c(G)=3.
G1(n) = K_1 v (K_{1,3} u (n-5)K_1)   (the graph G(n-5,3) of the Laplacian equality class)
T(n)  = K_1 v (K_3   u (n-4)K_1)
Both connected, n vertices, n+2 edges, cyclomatic number 3.
CHECK A (exact, sympy): signless Laplacian characteristic polynomials are identical -> same q1+q2.
CHECK B (exact, sympy): Laplacian mu1+mu2 = e+3 for G1 but e+2 for T, so T is not in the class G(s,n-2-s)
          (the paper's Theorem 1.1: equality iff G is G(s,n-2-s)); also G1 and T are not isomorphic.
CHECK C (independent numerics, mpmath 40 digits): q1+q2 of both, and their difference.
"""
import sympy as sp, networkx as nx, mpmath as mp
mp.mp.dps=40
x=sp.symbols('x')
def G1(n):
    G=nx.Graph(); G.add_nodes_from(range(n))
    G.add_edges_from((0,v) for v in range(1,n)); G.add_edges_from([(1,2),(1,3),(1,4)]); return G
def T(n):
    G=nx.Graph(); G.add_nodes_from(range(n))
    G.add_edges_from((0,v) for v in range(1,n)); G.add_edges_from([(1,2),(2,3),(1,3)]); return G
def mats(G):
    n=G.number_of_nodes(); A=sp.zeros(n,n)
    for a,b in G.edges(): A[a,b]=A[b,a]=1
    Dg=sp.diag(*[sum(A.row(i)) for i in range(n)])
    return Dg+A, Dg-A
ok=True
for n in range(5,16):
    g,t=G1(n),T(n)
    assert nx.is_connected(g) and nx.is_connected(t) and g.number_of_edges()==t.number_of_edges()==n+2
    noniso = not nx.is_isomorphic(g,t)
    Qg,Lg=mats(g); Qt,Lt=mats(t)
    pq_g=Qg.charpoly(x).as_expr(); pq_t=Qt.charpoly(x).as_expr()
    same=sp.expand(pq_g-pq_t)==0
    # Laplacian: exact eigenvalues (factor over Q)
    def mu12(L):
        ev=sp.roots(sp.Poly(L.charpoly(x).as_expr(),x))
        lst=sorted([r for r,m in ev.items() for _ in range(m)],key=lambda r: float(sp.N(r)),reverse=True)
        return sp.nsimplify(sp.simplify(lst[0]+lst[1]))
    e=n+2; mg,mt=mu12(Lg),mu12(Lt)
    # mpmath numerics
    def q12(G):
        n=G.number_of_nodes(); M=mp.zeros(n,n)
        for a,b in G.edges(): M[a,b]=M[b,a]=1
        for i in range(n): M[i,i]=sum(M[i,j] for j in range(n) if j!=i)
        ev=sorted(mp.eigsy(M)[0],reverse=True); return ev[0]+ev[1]
    qa,qb=q12(g),q12(t)
    line=f"n={n}: noniso={noniso} Qcharpoly_equal={same} mu1+mu2 (G1)={mg} =e+3:{mg==e+3}  (T)={mt} =e+2:{mt==e+2}  q1+q2 G1={mp.nstr(qa,20)} T={mp.nstr(qb,20)} diff={mp.nstr(qa-qb,5)}"
    print(line)
    ok &= noniso and same and mg==e+3 and mt==e+2 and abs(qa-qb)<mp.mpf('1e-30')
print("ALL CONFIRMED" if ok else "FAILED")
