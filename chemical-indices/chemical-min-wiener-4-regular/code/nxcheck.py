# Independent check of the annealed 4-regular graphs: networkx parses graph6, checks connected and 4-regular,
# and recomputes the Wiener index; compares with the Moore-type lower bound and the non-regular lower bound.
import networkx as nx, sys
from lb2 import bounds
for fn in sys.argv[1:]:
    for line in open(fn):
        p = line.split('|'); n = int(p[0].split()[1]); w = int(p[0].split()[3]); g6 = p[2].strip()
        G = nx.from_graph6_bytes(g6.encode()); b = bounds(n); nr = min(v for k, v in b.items() if k[0] == '[')
        ok = nx.is_connected(G) and set(dict(G.degree()).values()) == {4} and G.number_of_nodes() == n
        W = int(nx.wiener_index(G))
        print(n, '4-regular connected' if ok else 'BAD', 'W', W, 'claimed', w, 'Moore', b['4reg'], 'nonregLB', nr,
              'PROVED' if ok and W == w and W < nr else 'not settled', 'girth', nx.girth(G), 'diam', nx.diameter(G))
