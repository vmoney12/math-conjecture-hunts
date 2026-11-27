# Independent check of a mixed-gadget replacement: base cubic graph + per-vertex choice c in 0..5
# (c<3: H15 with z-attachment on base edge c; c>=3: H7 with its special attachment on base edge c-3).
# Verifies the result is cubic, simple, connected, and that no cycle of length 4, 8, 16, 32, 64 exists:
# gadget-internal cycles by brute force, and every cycle through an inter-gadget edge has length > 64.
import sys
from collections import deque
import networkx as nx
gfile, chfile = sys.argv[1], sys.argv[2]
L = open(gfile).read().split('\n'); N = int(L[0]); B = [list(map(int, L[1+i].split())) for i in range(N)]
ch = list(map(int, open(chfile).read().split())); assert len(ch) == N
for x in range(N):
    assert len(set(B[x])) == 3 and x not in B[x] and all(x in B[y] for y in B[x])
H7e = ['va','ab','bw','cv','wd','ac','cu','ud','db']
G15 = nx.Graph()
for s in 'AB':
    for e in H7e: G15.add_edge(e[0]+s, e[1]+s)
G15.add_edges_from([('vA','vB'),('wA','z'),('z','wB')])
G7 = nx.from_graph6_bytes(b'FCZTO')
def prep(G, special):
    nodes = sorted(G.nodes(), key=str); idx = {v: i for i, v in enumerate(nodes)}
    att = [v for v in nodes if G.degree(v) == 2]; assert len(att) == 3 and special in att
    others = [v for v in att if v != special]
    lens = sorted({len(c) for c in nx.simple_cycles(G)})
    return dict(n=len(nodes), E=[(idx[a], idx[b]) for a, b in G.edges()], sp=idx[special], ot=[idx[o] for o in others], lens=lens)
GD = [prep(G15, 'z'), prep(G7, 1)]
for g in GD:
    print("gadget size", g['n'], "internal cycle lengths", g['lens']); assert not set(g['lens']) & {4, 8, 16, 32, 64}
off = [0]*N; tot = 0
for x in range(N): off[x] = tot; tot += GD[ch[x] // 3]['n']
V = tot; adj = [[] for _ in range(V)]
def add(a, b): adj[a].append(b); adj[b].append(a)
for x in range(N):
    for a, b in GD[ch[x] // 3]['E']: add(off[x]+a, off[x]+b)
def attach(x, y):
    g = GD[ch[x] // 3]; j = B[x].index(y); s = ch[x] % 3
    if j == s: return off[x] + g['sp']
    k = [t for t in range(3) if t != s].index(j); return off[x] + g['ot'][k]
inter = []
for x in range(N):
    for y in B[x]:
        if x < y: p, q = attach(x, y), attach(y, x); add(p, q); inter.append((p, q))
for v in range(V): assert len(adj[v]) == 3 and len(set(adj[v])) == 3 and v not in adj[v]
seen = [False]*V; seen[0] = True; dq = deque([0])
while dq:
    u = dq.popleft()
    for w in adj[u]:
        if not seen[w]: seen[w] = True; dq.append(w)
assert all(seen)
print(f"expanded graph: {V} vertices, cubic, simple, connected; H15 x{sum(c<3 for c in ch)}, H7 x{sum(c>=3 for c in ch)}")
LIM = 64; best = 10**9; dist = [-1]*V
for (p, q) in inter:
    touched = [p]; dist[p] = 0; dq = deque([p]); found = None
    while dq and found is None:
        u = dq.popleft()
        if dist[u] >= LIM: break
        for w in adj[u]:
            if (u == p and w == q) or (u == q and w == p): continue
            if dist[w] < 0:
                dist[w] = dist[u] + 1; touched.append(w)
                if w == q: found = dist[w]; break
                dq.append(w)
    for t in touched: dist[t] = -1
    best = min(best, (found + 1) if found is not None else LIM + 2)
print("shortest cycle through an inter-gadget edge:", best if best <= LIM + 1 else f">= {LIM+2}")
ok = best > 64
print("RESULT:", f"{V}-vertex cubic graph with no cycle of length 4, 8, 16, 32, 64" if ok else "FAILS")
if ok and len(sys.argv) > 3:
    with open(sys.argv[3], 'w') as f:
        f.write(f"{V}\n"); [f.write(" ".join(map(str, adj[v])) + "\n") for v in range(V)]
