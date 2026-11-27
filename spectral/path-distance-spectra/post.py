import sys, networkx as nx
def target(name,n):
    if name=='P': return nx.path_graph(n)
    if name=='C': return nx.cycle_graph(n)
    if name=='Star': return nx.star_graph(n-1)
    if name=='Kn-e': G=nx.complete_graph(n); G.remove_edge(0,1); return G
    if name=='Wheel': return nx.wheel_graph(n)
    if name=='Fan':
        G=nx.path_graph(range(1,n)); G.add_edges_from((0,i) for i in range(1,n)); return G
    if name.startswith('K'):
        a,b=map(int,name[1:].split(',')); return nx.complete_bipartite_graph(a,b)
res={}
for fn in sys.argv[1:]:
    for line in open(fn):
        if not line.startswith('CAND'): continue
        _,mat,name,g6,md=line.split()
        G=nx.from_graph6_bytes(g6.encode()); n=G.number_of_nodes()
        T=target(name,n)
        key=(n,mat,name)
        res.setdefault(key,[])
        if not nx.is_isomorphic(G,T): res[key].append(g6)
for k in sorted(res):
    if res[k]: print(k, 'MATES:', res[k][:6], len(res[k]))
print('targets with no mate:', sum(1 for k in res if not res[k]), 'of', len(res))
