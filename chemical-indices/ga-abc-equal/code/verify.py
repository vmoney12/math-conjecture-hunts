import sys, networkx as nx, sympy as sp, mpmath as mp
from collections import Counter
G=nx.read_graph6(sys.argv[1])
assert nx.is_connected(G) and nx.number_of_selfloops(G)==0
d=dict(G.degree())
types=Counter(tuple(sorted((d[u],d[v]))) for u,v in G.edges())
print('n',G.number_of_nodes(),'m',G.number_of_edges(),'degree counts',sorted(Counter(d.values()).items()))
print('edge types',sorted(types.items()))
# path 1: sympy exact, per edge type
ga=sum(k*2*sp.sqrt(x*y)/(x+y) for (x,y),k in types.items())
abc=sum(k*sp.sqrt(sp.Rational(x+y-2,x*y)) for (x,y),k in types.items())
diff=sp.nsimplify(sp.radsimp(ga-abc))
print('sympy GA =',sp.simplify(ga),' ABC =',sp.simplify(abc))
print('sympy GA-ABC simplified:',sp.simplify(ga-abc), '| exact zero:', sp.simplify(ga-abc)==0)
# path 2: mpmath 120 digits, summing over every edge separately
mp.mp.dps=120
GA=mp.fsum(2*mp.sqrt(d[u]*d[v])/(d[u]+d[v]) for u,v in G.edges())
ABC=mp.fsum(mp.sqrt(mp.mpf(d[u]+d[v]-2)/(d[u]*d[v])) for u,v in G.edges())
print('mpmath GA  =',mp.nstr(GA,40)); print('mpmath ABC =',mp.nstr(ABC,40)); print('|GA-ABC| =',mp.nstr(abs(GA-ABC),5))
# path 3: networkx-free recount from adjacency lists
adj={v:set(G[v]) for v in G}
cnt=Counter()
for u in adj:
    for v in adj[u]:
        if u<v: cnt[tuple(sorted((len(adj[u]),len(adj[v]))))]+=1
assert cnt==types
