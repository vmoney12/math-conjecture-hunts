# Like skel.py, but each degree-4 skeleton node may be any of several Petersen 4-poles:
#   W  = Petersen minus two adjacent vertices (8 vertices)
#   D2 = Petersen with two edges at distance 2 cut (10 vertices)
#   D1 = Petersen with two edges at distance 1 cut (10 vertices)
#   AJ = Petersen with two adjacent edges cut (10 vertices)
# Every distinct way of attaching the 4 ports is tried. Reports skeleton + choice with no Petersen colouring.
import sys, pickle, itertools, time
import networkx as nx
from pysat.solvers import Cadical153
from pcol import PE, padj
from skel import parse
from build import build
TYPES = {'W': (8, pickle.load(open('RW.pkl', 'rb'))), 'D2': (10, pickle.load(open('R_dist2.pkl', 'rb'))),
         'D1': (10, pickle.load(open('R_dist1.pkl', 'rb'))), 'AJ': (10, pickle.load(open('R_adjacent.pkl', 'rb')))}
def mappings(R):
    seen = {}
    for sg in itertools.permutations(range(4)):
        Rs = frozenset(tuple(t[sg[k]] for k in range(4)) for t in R)
        seen.setdefault(Rs, sg)
    return list(seen.items())
OPTS = {k: (sz, mappings(R)) for k, (sz, R) in TYPES.items()}
def solve(n, E, m_nodes, types, maxn):
    inc = {v: [i for i, e in enumerate(E) if v in e] for v in range(n)}
    nv = [0]
    def new():
        nv[0] += 1; return nv[0]
    X = [[new() for c in range(15)] for _ in E]
    cl = []
    for i in range(len(E)):
        cl.append([X[i][c] for c in range(15)])
        for c, d in itertools.combinations(range(15), 2): cl.append([-X[i][c], -X[i][d]])
    cl.append([X[0][0]])
    for v in range(n):
        if v in m_nodes: continue
        for a, b in itertools.combinations(inc[v], 2):
            for c in range(15):
                for d in range(15):
                    if (c, d) not in padj: cl.append([-X[a][c], -X[b][d]])
    opts = {}
    for v in m_nodes:
        opts[v] = []
        for ty in types:
            sz, maps = OPTS[ty]
            for Rs, sg in maps:
                pi = new(); S = []
                for t in Rs:
                    s = new(); S.append(s)
                    for e, c in zip(inc[v], t): cl.append([-s, X[e][c]])
                cl.append([-pi] + S)
                opts[v].append((pi, sz, ty, sg))
    s = Cadical153(bootstrap_with=cl)
    t3 = n - len(m_nodes); bad = []; tried = 0
    for combo in itertools.product(*[opts[v] for v in m_nodes]):
        N = t3 + sum(o[1] for o in combo)
        if N > maxn: continue
        tried += 1
        if not s.solve(assumptions=[o[0] for o in combo]):
            G = build(n, E, m_nodes, {v: (o[2], o[3]) for v, o in zip(m_nodes, combo)})
            if not nx.has_bridges(G): bad.append((N, tuple((o[2], o[3]) for o in combo)))
    s.delete()
    return bad, tried
if __name__ == '__main__':
    m = int(sys.argv[1]); types = sys.argv[2].split(','); maxn = int(sys.argv[3])
    found = tot = 0
    for line in sys.stdin:
        line = line.strip()
        if not line: continue
        n, E = parse(line)
        deg = [0]*n
        for a, b in E: deg[a] += 1; deg[b] += 1
        mn = [v for v in range(n) if deg[v] == 4]
        if len(mn) != m: continue
        if nx.has_bridges(nx.Graph(E)): continue
        tot += 1
        bad, tried = solve(n, E, mn, types, maxn)
        if bad:
            found += 1
            print('NONCOL', line, 'Wnodes', mn, 'count', len(bad), 'of', tried, 'smallest', min(b[0] for b in bad), [b[:2] for b in sorted(bad)[:3]], flush=True)
    print('done skeletons', tot, 'with non-colourable choice', found, time.strftime('%H:%M'), flush=True)
