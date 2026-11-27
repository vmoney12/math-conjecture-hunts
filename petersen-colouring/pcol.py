# Petersen colouring (P-colouring) test: map edges of a cubic graph G to edges of the Petersen graph
# so that adjacent edges go to adjacent (distinct) edges. Since Petersen has no triangles, pairwise
# adjacency at every vertex is exactly Jaeger's condition.
import networkx as nx, itertools
from pysat.solvers import Cadical153
P = nx.petersen_graph()
PE = [tuple(sorted(e)) for e in P.edges()]
padj = {(i, j) for i, e in enumerate(PE) for j, f in enumerate(PE) if i != j and set(e) & set(f)}
def pcolourable(G, return_col=False):
    G = nx.convert_node_labels_to_integers(G)
    E = [tuple(sorted(e)) for e in G.edges()]
    eid = {e: i for i, e in enumerate(E)}
    var = lambda e, c: e*15 + c + 1
    s = Cadical153()
    for i in range(len(E)):
        s.add_clause([var(i, c) for c in range(15)])
        for c, d in itertools.combinations(range(15), 2): s.add_clause([-var(i, c), -var(i, d)])
    # symmetry breaking: fix the colours around one vertex (Petersen is edge-transitive and the
    # stabiliser acts transitively on ordered pairs at a vertex... we only fix the first edge's colour)
    s.add_clause([var(0, 0)])
    for v in G.nodes():
        inc = [eid[tuple(sorted((v, w)))] for w in G[v]]
        for a, b in itertools.combinations(inc, 2):
            for c in range(15):
                for d in range(15):
                    if (c, d) not in padj: s.add_clause([-var(a, c), -var(b, d)])
    ok = s.solve()
    col = None
    if ok and return_col:
        m = set(x for x in s.get_model() if x > 0)
        col = {E[i]: PE[c] for i in range(len(E)) for c in range(15) if var(i, c) in m}
    s.delete()
    return (ok, col) if return_col else ok
def W():
    # Petersen minus adjacent u,v. Ports a1,a2 (nbrs of u), c1,c2 (nbrs of v); w_ij adj a_i, c_j; w11-w22, w12-w21
    G = nx.Graph()
    for i in (1, 2):
        for j in (1, 2):
            G.add_edge(('a', i), ('w', i, j)); G.add_edge(('c', j), ('w', i, j))
    G.add_edge(('w', 1, 1), ('w', 2, 2)); G.add_edge(('w', 1, 2), ('w', 2, 1))
    return G, {'i1': ('a', 1), 'i2': ('a', 2), 'o1': ('c', 1), 'o2': ('c', 2)}
def relabel(G, ports, tag):
    m = {v: (tag,) + (v if isinstance(v, tuple) else (v,)) for v in G.nodes()}
    return nx.relabel_nodes(G, m), {k: m[v] for k, v in ports.items()}
def F(tag):
    Wt, pt = relabel(*W(), tag + ('t',)); Wb, pb = relabel(*W(), tag + ('b',))
    G = nx.union(Wt, Wb)
    G.add_edge(pt['o2'], pb['i1'])
    s = tag + ('s',)
    G.add_edge(pt['o1'], s); G.add_edge(s, pb['i2'])
    return G, {'r1': pt['i1'], 'r2': pb['o2'], 'b1': pt['i2'], 'b2': pb['o1'], 'e': s}
def G52(switch=False):
    parts = [F((f'F{i}',)) for i in range(3)]
    G = nx.Graph()
    for g, _ in parts: G = nx.union(G, g)
    for i in range(3):
        pi = parts[i][1]; pn = parts[(i+1) % 3][1]
        if switch and i == 1:
            G.add_edge(pi['b1'], pn['r2']); G.add_edge(pi['b2'], pn['r1'])
        else:
            G.add_edge(pi['b1'], pn['r1']); G.add_edge(pi['b2'], pn['r2'])
        G.add_edge(pi['e'], ('z',))
    return G
if __name__ == '__main__':
    print('Petersen', pcolourable(nx.petersen_graph()))
    for sw in (False, True):
        G = G52(sw)
        degs = set(d for _, d in G.degree())
        print('52-graph switch', sw, 'n', G.number_of_nodes(), 'degrees', degs, 'bridgeless', nx.has_bridges(G) is False,
              'girth', min(len(c) for c in nx.minimum_cycle_basis(G)), 'P-colourable', pcolourable(G))
