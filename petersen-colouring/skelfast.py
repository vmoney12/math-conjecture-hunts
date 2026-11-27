import time
# Search cubic graphs made of m copies of the 4-pole W (Petersen minus two adjacent vertices) and t
# ordinary vertices, glued along a skeleton graph, for ones with no Petersen colouring.
# Each W node needs a choice of which two skeleton edges go to the a-side ports (3 choices per node).
import sys, pickle, itertools
from pysat.solvers import Cadical153
from pcol import PE, padj
RW = pickle.load(open('RW.pkl', 'rb'))   # tuples (a1, a2, c1, c2)
def parse(s):
    n = ord(s[0])-63; bits = []
    for ch in s[1:]:
        v = ord(ch)-63; bits += [(v >> k) & 1 for k in range(5, -1, -1)]
    E = []; idx = 0
    for j in range(1, n):
        for i in range(j):
            if bits[idx]: E.append((i, j))
            idx += 1
    return n, E
stars = []  # ordered triples of colours at an ordinary vertex: pairwise adjacent distinct
for a in range(15):
    for b in range(15):
        if (a, b) in padj:
            for c in range(15):
                if (a, c) in padj and (b, c) in padj: stars.append((a, b, c))
def solve_skeleton(n, E, m_nodes):
    inc = {v: [i for i, e in enumerate(E) if v in e] for v in range(n)}
    nv = [0]
    def new():
        nv[0] += 1; return nv[0]
    X = [[new() for c in range(15)] for _ in E]
    cl = []
    for i in range(len(E)):
        cl.append([X[i][c] for c in range(15)])
        for c, d in itertools.combinations(range(15), 2): cl.append([-X[i][c], -X[i][d]])
    cl.append([X[0][0]])  # Petersen is edge-transitive
    for v in range(n):
        if v in m_nodes: continue
        for a, b in itertools.combinations(inc[v], 2):
            for c in range(15):
                for d in range(15):
                    if (c, d) not in padj: cl.append([-X[a][c], -X[b][d]])
    sel = {}
    for v in m_nodes:
        e0, e1, e2, e3 = inc[v]
        for k, (p, q) in enumerate([((e0, e1), (e2, e3)), ((e0, e2), (e1, e3)), ((e0, e3), (e1, e2))]):
            pi = new(); sel[(v, k)] = pi
            S = []
            for t in RW:
                s = new(); S.append(s)
                for e, c in zip(p + q, t): cl.append([-s, X[e][c]])
            cl.append([-pi] + S)
    s = Cadical153(bootstrap_with=cl)
    bad = []
    pairs = {v: [((inc[v][0], inc[v][1]), (inc[v][2], inc[v][3])), ((inc[v][0], inc[v][2]), (inc[v][1], inc[v][3])), ((inc[v][0], inc[v][3]), (inc[v][1], inc[v][2]))] for v in m_nodes}
    RWs = set(RW)
    found = []   # for each colouring found: per W node, the set of pairings it fits
    for choice in itertools.product(range(3), repeat=len(m_nodes)):
        if any(all(k in f[i] for i, k in enumerate(choice)) for f in found): continue
        assum = [sel[(v, k)] for v, k in zip(m_nodes, choice)]
        if not s.solve(assumptions=assum): bad.append(choice); continue
        mod = set(x for x in s.get_model() if x > 0)
        col = [next(c for c in range(15) if X[i][c] in mod) for i in range(len(E))]
        f = []
        for v in m_nodes:
            ok = set()
            for k, (p, q) in enumerate(pairs[v]):
                if tuple(col[e] for e in p + q) in RWs: ok.add(k)
            f.append(ok)
        found.append(f)
    s.delete()
    return bad
if __name__ == '__main__':
    m = int(sys.argv[1]); found = 0; tot = 0
    for line in sys.stdin:
        line = line.strip()
        if not line: continue
        n, E = parse(line)
        deg = [0]*n
        for a, b in E: deg[a] += 1; deg[b] += 1
        mn = [v for v in range(n) if deg[v] == 4]
        if len(mn) != m: continue
        import networkx as nx
        if nx.has_bridges(nx.Graph(E)): continue
        tot += 1
        if tot % 500 == 0: print('progress', tot, found, time.strftime('%H:%M'), flush=True)
        bad = solve_skeleton(n, E, mn)
        if bad:
            found += 1
            print('NONCOL', line, 'Wnodes', mn, 'choices', bad[:5], 'count', len(bad), flush=True)
    print('done skeletons', tot, 'with non-colourable choice', found, flush=True)
