# Build the actual cubic graph from a skeleton and a choice of Petersen block + port mapping at each
# degree-4 node, then test it directly (independent of the skeleton SAT encoding).
import sys, pickle, itertools
import networkx as nx
from pcol import pcolourable, W
from skel import parse
P0 = nx.petersen_graph()
def block(ty):
    if ty == 'W':
        G, _ = W(); return G, [('a', 1), ('a', 2), ('c', 1), ('c', 2)], pickle.load(open('RW.pkl', 'rb'))
    cuts = {'AJ': ((0, 1), (0, 4), 'adjacent'), 'D1': ((0, 1), (2, 3), 'dist1'), 'D2': ((0, 1), (3, 8), 'dist2')}[ty]
    G = P0.copy(); G.remove_edge(*cuts[0]); G.remove_edge(*cuts[1])
    return G, [cuts[0][0], cuts[0][1], cuts[1][0], cuts[1][1]], pickle.load(open('R_%s.pkl' % cuts[2], 'rb'))
BL = {t: block(t) for t in ('W', 'AJ', 'D1', 'D2')}
def maps(ty):
    R = BL[ty][2]; seen = {}
    for sg in itertools.permutations(range(4)):
        Rs = frozenset(tuple(t[sg[k]] for k in range(4)) for t in R)
        seen.setdefault(Rs, sg)
    return list(seen.values())
MAPS = {t: maps(t) for t in BL}
def build(n, E, mnodes, choice):   # choice: {v: (ty, sigma)}
    inc = {v: [i for i, e in enumerate(E) if v in e] for v in range(n)}
    G = nx.Graph()
    for v, (ty, sg) in choice.items():
        B = BL[ty][0]
        G.add_edges_from(((('b', v, x), ('b', v, y)) for x, y in B.edges()))
    def end(v, i):
        if v in choice:
            ty, sg = choice[v]; k = inc[v].index(i)
            return ('b', v, BL[ty][1][sg[k]])
        return ('s', v)
    for i, (u, w) in enumerate(E):
        a, b = end(u, i), end(w, i)
        assert not G.has_edge(a, b), 'parallel edge'
        G.add_edge(a, b)
    return G
def checks(G):
    deg = set(d for _, d in G.degree())
    return {'n': G.number_of_nodes(), 'cubic': deg == {3}, 'connected': nx.is_connected(G),
            'bridgeless': not nx.has_bridges(G), 'girth': nx.girth(G), 'edge_conn': nx.edge_connectivity(G)}
if __name__ == '__main__':
    g6 = sys.argv[1]; types = sys.argv[2].split(','); maxn = int(sys.argv[3])
    n, E = parse(g6)
    deg = [0]*n
    for a, b in E: deg[a] += 1; deg[b] += 1
    mn = [v for v in range(n) if deg[v] == 4]
    opts = [(ty, sg) for ty in types for sg in MAPS[ty]]
    bad = []; tried = 0
    for combo in itertools.product(opts, repeat=len(mn)):
        N = (n - len(mn)) + sum(BL[ty][0].number_of_nodes() for ty, _ in combo)
        if N > maxn: continue
        tried += 1
        G = build(n, E, mn, dict(zip(mn, combo)))
        if not pcolourable(G):
            bad.append((combo, G))
    print('tried', tried, 'non-colourable', len(bad))
    for combo, G in bad[:5]:
        print([ (t, s) for t, s in combo], checks(G), nx.to_graph6_bytes(nx.convert_node_labels_to_integers(G), header=False).decode().strip())
    if bad:
        pickle.dump([(c, nx.convert_node_labels_to_integers(G)) for c, G in bad], open('bad_%s.pkl' % g6.replace('?', 'q'), 'wb'))
