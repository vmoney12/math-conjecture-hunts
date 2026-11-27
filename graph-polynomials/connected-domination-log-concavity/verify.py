"""Independent check: connected dominating set counts of the 10-vertex graphs listed in
nonlogconcave_connected_n10.txt, by brute force over all subsets with networkx.
Each sequence must fail log-concavity, d_k^2 < d_{k-1} d_{k+1} for some k."""
import itertools, networkx as nx, sys
rows=[l.split(' NONLC | ') for l in open('nonlogconcave_connected_n10.txt').read().splitlines() if l]
for g6, seq in rows:
    G=nx.from_graph6_bytes(g6.encode()); assert nx.is_connected(G); n=G.number_of_nodes()
    d=[0]*(n+1)
    for k in range(1,n+1):
        for S in itertools.combinations(range(n),k):
            if nx.is_dominating_set(G,S) and nx.is_connected(G.subgraph(S)): d[k]+=1
    assert d==list(map(int,seq.split())), (g6,d,seq)
    bad=[k for k in range(1,n) if d[k]*d[k] < d[k-1]*d[k+1]]
    assert bad
print('all %d graphs verified: connected, counts match, not log-concave'%len(rows))
G=nx.from_graph6_bytes(rows[0][0].encode())
print('example',rows[0][0],'edges',sorted(G.edges()),'degrees',sorted(d for _,d in G.degree()))
