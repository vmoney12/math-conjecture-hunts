from pcol import *
import itertools
P0 = nx.petersen_graph(); v0 = 0; nbrs = sorted(P0[v0])
H = P0.copy(); H.remove_node(v0)
for p in nbrs: H.add_edge(p, ('d', p))
Hn = nx.convert_node_labels_to_integers(H, label_attribute='orig')
orig = nx.get_node_attributes(Hn, 'orig'); inv = {v: k for k, v in orig.items()}
E = [tuple(sorted(e)) for e in Hn.edges()]
dang = [E.index(tuple(sorted((inv[p], inv[('d', p)])))) for p in nbrs]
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
bt(0)
star = sum(1 for t in rel if len(set(PE[t[0]]) & set(PE[t[1]]) & set(PE[t[2]])) == 1 and len(set(t)) == 3)
print('R_V size', len(rel), 'stars', star)
from collections import Counter
def pat(t):
    return ''.join('=' if PE[t[i]] == PE[t[j]] else ('~' if set(PE[t[i]]) & set(PE[t[j]]) else '.') for i, j in itertools.combinations(range(3), 2))
print(Counter(pat(t) for t in rel))
