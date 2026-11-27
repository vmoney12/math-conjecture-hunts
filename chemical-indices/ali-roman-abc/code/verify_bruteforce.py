# second code path: Roman domination by brute force over {0,1,2}^n, ABC in sympy exact radicals
import sys, itertools, networkx as nx, sympy as sp
def roman_bf(G):
    V=list(G); n=len(V); best=2*n
    for vals in itertools.product((0,1,2),repeat=n):
        w=sum(vals)
        if w>=best: continue
        d=dict(zip(V,vals))
        if all(d[v]!=0 or any(d[u]==2 for u in G[v]) for v in V): best=w
    return best
def abc_exact(G):
    return sum(sp.sqrt(sp.Rational(G.degree(u)+G.degree(v)-2, G.degree(u)*G.degree(v))) for u,v in G.edges())
for g6 in sys.argv[1:]:
    G=nx.from_graph6_bytes(g6.encode()); n=G.number_of_nodes(); g=roman_bf(G); a=sp.nsimplify(abc_exact(G))
    lo=(n-1)/sp.sqrt(2)+sp.ceiling(sp.Rational(2*n,3))*(sp.Rational(3,4)-1/sp.sqrt(2))+g*(1/sp.sqrt(2)-sp.Rational(3,4))
    print(g6, "n",n,"tree",nx.is_tree(G),"degrees",sorted((d for _,d in G.degree()),reverse=True),"Roman",g)
    print("  ABC =",sp.simplify(a),"=",sp.N(a,20)); print("  bound =",sp.simplify(lo),"=",sp.N(lo,20)); print("  ABC - bound =",sp.N(a-lo,20))
    print("  edges",sorted(G.edges()))
