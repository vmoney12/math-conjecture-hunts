import networkx as nx, sympy as sp, itertools
x=sp.symbols('x')
def cliquepoly(G):
    c={}
    for K in nx.enumerate_all_cliques(G): c[len(K)]=c.get(len(K),0)+1
    return sp.Poly(1+sum(v*x**k for k,v in c.items()),x)
def flat(G):
    return all(len(set(G[u])&set(G[v]))<=2 for u,v in G.edges())
def info(name,G):
    P=cliquepoly(G); nreal=len(sp.real_roots(P))
    print(name,'n',G.number_of_nodes(),'m',G.number_of_edges(),'C=',P.as_expr(),'deg',P.degree(),'real roots',nreal,
          'disc',sp.discriminant(P),'flat',flat(G),'omega',max(len(K) for K in nx.find_cliques(G)),
          '2conn',nx.is_biconnected(G),'C(-1)',P.eval(-1))
O=nx.complete_multipartite_graph(2,2,2)
info('octahedron',O)
O1=O.copy(); O1.add_edge(0,'p'); info('octahedron+pendant',O1)
print('g6',nx.to_graph6_bytes(nx.convert_node_labels_to_integers(O1),header=False))
info('C4',nx.cycle_graph(4))
# ring of four K4s, consecutive ones share one vertex
R=nx.Graph(); shared=['s0','s1','s2','s3']
for i in range(4):
    V=[shared[i],shared[(i+1)%4],f'a{i}',f'b{i}']
    R.add_edges_from(itertools.combinations(V,2))
info('ring of 4 K4',R)
# triangles per edge in ring
print('max triangles on an edge', max(len(set(R[u])&set(R[v])) for u,v in R.edges()))
