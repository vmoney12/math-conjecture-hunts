from pcol import *
import itertools, sys
from collections import Counter
def relation(H, dangs):
    Hn = nx.convert_node_labels_to_integers(H, label_attribute='orig')
    orig = nx.get_node_attributes(Hn, 'orig'); inv = {v: k for k, v in orig.items()}
    E = [tuple(sorted(e)) for e in Hn.edges()]
    dang = [E.index(tuple(sorted((inv[a], inv[b])))) for a, b in dangs]
    real = [v for v in Hn.nodes() if not (isinstance(orig[v], tuple) and orig[v][0] == 'd')]
    nb = {i: set() for i in range(len(E))}
    for v in real:
        inc = [i for i, e in enumerate(E) if v in e]
        for a in inc:
            for b in inc:
                if a != b: nb[a].add(b)
    order = sorted(range(len(E)), key=lambda i: -len(nb[i]))
    rel = set(); col = {}
    def bt(k):
        if k == len(order):
            rel.add(tuple(col[d] for d in dang)); return
        i = order[k]
        for c in range(15):
            if all((c, col[j]) in padj for j in nb[i] if j in col):
                col[i] = c; bt(k+1); del col[i]
    bt(0); return rel
P0 = nx.petersen_graph()
# 2-pole: cut edge (0,1)
H = P0.copy(); H.remove_edge(0, 1); H.add_edge(0, ('d', 0)); H.add_edge(1, ('d', 1))
r2 = relation(H, [(0, ('d', 0)), (1, ('d', 1))])
print('cut one edge: size', len(r2), Counter('=' if a == b else ('~' if set(PE[a]) & set(PE[b]) else '.') for a, b in r2))
# 4-poles: cut two edges, one per orbit of edge pairs
E0 = list(P0.edges())
seen = set()
for f in E0[1:]:
    e = E0[0]
    if set(e) & set(f): kind = 'adjacent'
    else:
        d = min(nx.shortest_path_length(P0, a, b) for a in e for b in f); kind = 'dist%d' % d
    if kind in seen: continue
    seen.add(kind)
    H = P0.copy(); H.remove_edge(*e); H.remove_edge(*f)
    ds = []
    for x in (e, f):
        for k, a in enumerate(x):
            H.add_edge(a, ('d', x, k)); ds.append((a, ('d', x, k)))
    r = relation(H, ds)
    print('cut', kind, e, f, 'size', len(r), 'of', 15**4, 'ports', [d[0] for d in ds], flush=True)
    import pickle; pickle.dump(sorted(r), open('R_%s.pkl' % kind, 'wb'))
