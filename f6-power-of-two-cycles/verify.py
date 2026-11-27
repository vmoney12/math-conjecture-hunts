# Independent check: build the H15-replacement of a cubic base graph with a given
# orientation and verify it has no cycle of length 4, 8, 16, 32 or 64.
import sys, itertools
from collections import deque
gfile, ofile = sys.argv[1], sys.argv[2]
L = open(gfile).read().split('\n'); N = int(L[0]); B = [list(map(int, L[1+i].split())) for i in range(N)]
o = list(map(int, open(ofile).read().split())) if ofile != 'uniform0' else [0]*N
assert len(o) == N
# base sanity: cubic, simple, symmetric
for x in range(N):
    assert len(set(B[x])) == 3 and x not in B[x]
    for y in B[x]: assert x in B[y]
# H15: H7 = v a b w c d u with edges va ab bw cv wd ac cu ud db; H15 = H7_A + H7_B + z
H7 = ['va','ab','bw','cv','wd','ac','cu','ud','db']
names = [s+'A' for s in 'vabwcdu'] + [s+'B' for s in 'vabwcdu'] + ['z']
gid = {nm: i for i, nm in enumerate(names)}
E15 = [(gid[e[0]+s], gid[e[1]+s]) for s in 'AB' for e in H7] + [(gid['vA'], gid['vB']), (gid['wA'], gid['z']), (gid['z'], gid['wB'])]
assert len(E15) == 21
deg = [0]*15
for a, b in E15: deg[a] += 1; deg[b] += 1
att = [i for i in range(15) if deg[i] == 2]
assert sorted(names[i] for i in att) == ['uA', 'uB', 'z'], [names[i] for i in att]
# gadget cycle lengths, by brute force over simple cycles
gadj = [[] for _ in range(15)]
for a, b in E15: gadj[a].append(b); gadj[b].append(a)
lens = set()
def dfs(start, v, visited, length):
    for w in gadj[v]:
        if w == start and length >= 3: lens.add(length)
        elif w > start and w not in visited:
            visited.add(w); dfs(start, w, visited, length+1); visited.remove(w)
for s in range(15): dfs(s, s, {s}, 1)
print("gadget cycle lengths:", sorted(lens))
pow2 = {4, 8, 16, 32, 64}
assert not (lens & pow2)
# expanded graph
V = 15*N
adj = [[] for _ in range(V)]
def add(a, b): adj[a].append(b); adj[b].append(a)
for x in range(N):
    for a, b in E15: add(15*x+a, 15*x+b)
def attach(x, y):
    j = B[x].index(y)
    if j == o[x]: return 15*x + gid['z']
    others = [k for k in range(3) if k != o[x]]
    return 15*x + (gid['uA'] if j == others[0] else gid['uB'])
inter = []
for x in range(N):
    for y in B[x]:
        if x < y:
            p, q = attach(x, y), attach(y, x); add(p, q); inter.append((p, q))
for v in range(V): assert len(adj[v]) == 3 and len(set(adj[v])) == 3 and v not in adj[v]
assert len(inter) == 3*N//2
# connectivity
seen = [False]*V; seen[0] = True; dq = deque([0])
while dq:
    u = dq.popleft()
    for w in adj[u]:
        if not seen[w]: seen[w] = True; dq.append(w)
assert all(seen)
print(f"expanded graph: {V} vertices, cubic, simple, connected, {len(inter)} inter-gadget edges")
# shortest cycle through each inter-gadget edge e=(p,q) is dist_{G-e}(p,q)+1
LIM = 64
best = 10**9
dist = [-1]*V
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
    c = (found + 1) if found is not None else LIM + 2
    best = min(best, c)
print("shortest cycle through an inter-gadget edge:", best if best <= LIM+1 else f">= {LIM+2}")
ok = best > 64
print("RESULT:", "no cycle of length 4, 8, 16, 32, 64" if ok else "FAILS")
if ok and len(sys.argv) > 3:
    with open(sys.argv[3], 'w') as f:
        f.write(f"{V}\n")
        for v in range(V): f.write(" ".join(map(str, adj[v])) + "\n")
