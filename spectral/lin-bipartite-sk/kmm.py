# Exact check: K_{r,r} minus a perfect matching has S_2(D) = 2n-4 (n=2r); and the two equality graphs found are Q3 and K_{5,5}-M.
import networkx as nx, sympy as sp
from scipy.sparse.csgraph import shortest_path
def kmm(r):
    G=nx.complete_bipartite_graph(r,r); G.remove_edges_from([(i,r+i) for i in range(r)]); return G
print("G?zTb_ iso Q3:", nx.is_isomorphic(nx.from_graph6_bytes(b"G?zTb_"), nx.hypercube_graph(3)))
print("G?zTb_ iso K44-M:", nx.is_isomorphic(nx.from_graph6_bytes(b"G?zTb_"), kmm(4)))
print("I?BvUqw]? iso K55-M:", nx.is_isomorphic(nx.from_graph6_bytes(b"I?BvUqw]?"), kmm(5)))
x=sp.symbols('x')
for r in range(3,10):
    G=kmm(r); n=2*r
    D=sp.Matrix(shortest_path(nx.to_numpy_array(G),unweighted=True,directed=False).astype(int).tolist())
    cp=sp.factor_list(D.charpoly(x).as_expr())
    ev=sp.Matrix(D).eigenvals()
    evs=sorted([(sp.nsimplify(k),m) for k,m in ev.items()],key=lambda t:-float(t[0]))
    # top two eigenvalues with multiplicity
    lst=[]
    for k,m in evs: lst+= [k]*m
    S2=sp.simplify(lst[0]+lst[1])
    print("r=%d n=%d eig=%s  S2=%s  2n-4=%d  equal=%s"%(r,n,[(k,m) for k,m in evs],S2,2*n-4,sp.simplify(S2-(2*n-4))==0))
