from pcol import *
import itertools, pcol
from collections import Counter
# W with dangling edges: add a pendant vertex for each port; colour constraint only at real vertices
G, _ = W()
ports = [('a', 1), ('a', 2), ('c', 1), ('c', 2)]
H = G.copy()
for p in ports: H.add_edge(p, ('d',) + p)
Hn = nx.convert_node_labels_to_integers(H, label_attribute='orig')
orig = nx.get_node_attributes(Hn, 'orig')
inv = {v: k for k, v in orig.items()}
E = [tuple(sorted(e)) for e in Hn.edges()]
dang = [E.index(tuple(sorted((inv[p], inv[('d',) + p])))) for p in ports]
real = [v for v in Hn.nodes() if orig[v][0] != 'd']
# enumerate all colourings by backtracking over edges
nb = {i: set() for i in range(len(E))}
for v in real:
    inc = [i for i, e in enumerate(E) if v in e]
    for a in inc:
        for b in inc:
            if a != b: nb[a].add(b)
order = sorted(range(len(E)), key=lambda i: -len(nb[i]))
rel = set()
col = {}
def bt(k):
    if k == len(order):
        rel.add(tuple(col[d] for d in dang)); return
    i = order[k]
    for c in range(15):
        if all((c, col[j]) in padj for j in nb[i] if j in col):
            col[i] = c; bt(k+1); del col[i]
bt(0)
print('R_W size', len(rel), 'of', 15**4)
# classify boundary patterns: for a tuple (x1,x2,y1,y2) of Petersen edges record which are equal/adjacent
def pat(t):
    s = []
    for i, j in itertools.combinations(range(4), 2):
        e, f = PE[t[i]], PE[t[j]]
        s.append('=' if e == f else ('~' if set(e) & set(f) else '.'))
    return ''.join(s)
cnt = Counter(pat(t) for t in rel)
allcnt = Counter(pat(t) for t in itertools.product(range(15), repeat=4))
for k in sorted(allcnt): print(k, cnt.get(k, 0), '/', allcnt[k])
import pickle; pickle.dump(rel, open('RW.pkl', 'wb'))
