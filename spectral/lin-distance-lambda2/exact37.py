# Exact check of the 37-vertex counterexample: subdivided K_{3,3} (connectors s_ij single vertices),
# branch vertices u0,u1,u2,v0,v1,v2 blown up into independent sets of sizes 5,4,5,5,4,5.
import sympy as sp, networkx as nx, time
sizes={'u':[5,4,5],'v':[5,4,5]}
G=nx.Graph()
for i in range(3):
    for j in range(3):
        s=('s',i,j)
        for t in range(sizes['u'][i]): G.add_edge(s,('u',i,t))
        for t in range(sizes['v'][j]): G.add_edge(s,('v',j,t))
nodes=sorted(G.nodes(),key=str); n=len(nodes)
dist=dict(nx.all_pairs_shortest_path_length(G))
assert nx.is_connected(G)
D=sp.Matrix(n,n,lambda a,b: dist[nodes[a]][nodes[b]])
t=time.time(); x=sp.symbols('x'); cp=D.charpoly(x).as_expr(); 
P=sp.Poly(cp,x)
print("n =",n,"diameter",nx.diameter(G),"charpoly degree",P.degree(),"time %.1fs"%(time.time()-t))
print("factorization:",sp.factor_list(cp))
half=sp.Rational(n,2)-2
cnt=P.count_roots(half,10**6)
print("number of eigenvalues >= n/2-2 =",half,":",cnt, "(root exactly at n/2-2?", P.eval(half)==0,")")
import numpy as np
print("numeric eigenvalues (numpy):", np.round(sorted(np.linalg.eigvalsh(np.array(D.tolist(),dtype=float)))[::-1][:3],6))
