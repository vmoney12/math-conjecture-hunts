# Check R*alpha = p*sqrt(pq) for the n=12 (2,6)-biregular graph, two ways.
import sys, networkx as nx, sympy as sp, mpmath as mp, itertools, math
G=nx.read_graph6(sys.argv[1] if len(sys.argv)>1 else 'g12.g6'); n=G.number_of_nodes()
d=dict(G.degree())
# path 1: sympy exact R, alpha via cliques of the complement
R=sp.nsimplify(sum(1/sp.sqrt(d[u]*d[v]) for u,v in G.edges()))
al=max(len(c) for c in nx.find_cliques(nx.complement(G)))
p=math.ceil((3*n-2)/4); q=(n+2)//4
print('n',n,'connected',nx.is_connected(G),'bipartite',nx.is_bipartite(G),'iso K_pq',nx.is_isomorphic(G,nx.complete_bipartite_graph(p,q)))
print('R =',sp.simplify(R),'alpha =',al,'R*alpha =',sp.simplify(R*al),'p sqrt(pq) =',sp.simplify(p*sp.sqrt(p*q)),'equal:',sp.simplify(R*al-p*sp.sqrt(p*q))==0)
# path 2: brute-force alpha over all 2^n subsets, R in 60-digit mpmath
mp.mp.dps=60
adj=[0]*n
for u,v in G.edges(): adj[u]|=1<<v; adj[v]|=1<<u
best=0
for S in range(1<<n):
    if all(not (adj[v]&S) for v in range(n) if S>>v&1): best=max(best,bin(S).count('1'))
Rm=mp.fsum(1/mp.sqrt(d[u]*d[v]) for u,v in G.edges())
print('brute alpha',best,'mp R*alpha - bound =',mp.nstr(Rm*best-p*mp.sqrt(p*q),5))
# other bracket reading: p=floor, q=ceil -> K_{9,3} itself exceeds it
p2=(3*n-2)//4; q2=-(-(n+2)//4)
print('other reading p,q',p2,q2,'bound',mp.nstr(p2*mp.sqrt(p2*q2),12),'K_{9,3} value',mp.nstr(9*mp.sqrt(27),12))
