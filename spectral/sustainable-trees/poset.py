import sys
from collections import deque
def g6(s):
    n=ord(s[0])-63; bits=[]
    for ch in s[1:]:
        v=ord(ch)-63
        for k in range(5,-1,-1): bits.append((v>>k)&1)
    adj=[set() for _ in range(n)]; p=0
    for j in range(1,n):
        for i in range(j):
            if bits[p]: adj[i].add(j); adj[j].add(i)
            p+=1
    return adj
def centers(adj):
    n=len(adj); deg=[len(a) for a in adj]; leaves=[v for v in range(n) if deg[v]<=1]; rem=n; removed=[False]*n
    while rem>2:
        nl=[]
        for v in leaves:
            removed[v]=True; rem-=1
            for w in adj[v]:
                if not removed[w]:
                    deg[w]-=1
                    if deg[w]==1: nl.append(w)
        leaves=nl
    return [v for v in range(n) if not removed[v]]
def enc(adj,v,p):
    return '('+''.join(sorted(enc(adj,w,v) for w in adj[v] if w!=p))+')'
def canon(adj):
    c=centers(adj)
    if len(c)==1: return enc(adj,c[0],-1)
    a,b=c
    return min(enc(adj,a,-1), enc(adj,b,-1))  # rooted at either center; min is canonical
def path(adj,x,y):
    n=len(adj); par=[-1]*n; par[x]=x; dq=deque([x])
    while dq:
        v=dq.popleft()
        for w in adj[v]:
            if par[w]<0: par[w]=v; dq.append(w)
    P=[y]
    while P[-1]!=x: P.append(par[P[-1]])
    return P[::-1]
def gts_all(adj):
    n=len(adj); out=set()
    for x in range(n):
        for y in range(n):
            if x==y: continue
            P=path(adj,x,y)
            if any(len(adj[w])!=2 for w in P[1:-1]): continue
            z=P[-2]; moved=[w for w in adj[y] if w!=z]
            if not moved: continue
            new=[set(a) for a in adj]
            for w in moved:
                new[y].discard(w); new[w].discard(y); new[x].add(w); new[w].add(x)
            out.add(canon(new))
    return out
n=int(sys.argv[1])
flag={}; adjs={}
for line in open(f'flags{n}.txt'):
    s,f=line.split(); a=g6(s); c=canon(a); flag[c]=int(f); adjs[c]=(s,a)
assert len(flag)==sum(1 for _ in open(f'flags{n}.txt'))
succ={c:gts_all(adjs[c][1]) for c in flag}
for c in succ:
    for d in succ[c]: assert d in flag, 'unknown tree'
pathc=canon([set([i-1,i+1])&set(range(n)) for i in range(n)])
starc=canon([set(range(1,n))]+[{0} for _ in range(n-1)])
# sustainable: forward reachability from path within sustainable class
assert flag[pathc]==1 and flag[starc]==0
seen={pathc}; dq=deque([pathc])
while dq:
    c=dq.popleft()
    for d in succ[c]:
        if flag[d]==1 and d not in seen: seen.add(d); dq.append(d)
sus=[c for c in flag if flag[c]==1]; bad1=[adjs[c][0] for c in sus if c not in seen]
# non-sustainable: backward reachability to star within non-sustainable class
pred={c:set() for c in flag}
for c in succ:
    for d in succ[c]: pred[d].add(c)
seen2={starc}; dq=deque([starc])
while dq:
    c=dq.popleft()
    for d in pred[c]:
        if flag[d]==0 and d not in seen2: seen2.add(d); dq.append(d)
non=[c for c in flag if flag[c]==0]; bad2=[adjs[c][0] for c in non if c not in seen2]
# sanity: every non-sustainable tree reaches star in unrestricted order; every tree reachable from path
print(f"n={n} trees={len(flag)} sus={len(sus)} sus_unreached={len(bad1)} non={len(non)} non_cannot_reach_star={len(bad2)}")
if bad1: print("  sus examples:", bad1[:10])
if bad2: print("  non examples:", bad2[:10])
seen3={pathc}; dq=deque([pathc])
while dq:
    c=dq.popleft()
    for d in succ[c]:
        if d not in seen3: seen3.add(d); dq.append(d)
print(f"  sanity: reachable from path (unrestricted) = {len(seen3)} of {len(flag)}")
