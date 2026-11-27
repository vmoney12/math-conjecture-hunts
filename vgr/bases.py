# all connected cubic multigraphs (loops allowed, a loop adds 2 to degree) on N vertices, up to isomorphism
import itertools, sys
N=int(sys.argv[1]); semi=int(sys.argv[2]) if len(sys.argv)>2 else 0  # semi=1 allows semi-edges (degree 1)
pairs=list(itertools.combinations(range(N),2))
out=set(); res=[]
def canon(L,M,S):
    best=None
    for p in itertools.permutations(range(N)):
        key=(tuple(L[p.index(i)] for i in range(N)) if False else None)
        Lp=[0]*N; Sp=[0]*N
        for v in range(N): Lp[p[v]]=L[v]; Sp[p[v]]=S[v]
        Mp={}
        for (u,v),c in M.items():
            a,b=sorted((p[u],p[v])); Mp[(a,b)]=c
        key=(tuple(Lp),tuple(Sp),tuple(sorted(Mp.items())))
        if best is None or key<best: best=key
    return best
def connected(M):
    adj={v:set() for v in range(N)}
    for (u,v),c in M.items():
        if c: adj[u].add(v); adj[v].add(u)
    seen={0}; st=[0]
    while st:
        x=st.pop()
        for y in adj[x]:
            if y not in seen: seen.add(y); st.append(y)
    return len(seen)==N
for L in itertools.product(range(2),repeat=N):
  for S in itertools.product(range(4 if semi else 1),repeat=N):
    rem=[3-2*L[v]-S[v] for v in range(N)]
    if min(rem)<0: continue
    def rec(i,rem,M):
        if i==len(pairs):
            if all(r==0 for r in rem) and connected(M):
                c=canon(L,M,S)
                if c not in out: out.add(c); res.append(c)
            return
        u,v=pairs[i]
        for c in range(min(rem[u],rem[v])+1):
            rem[u]-=c; rem[v]-=c
            if c: M[(u,v)]=c
            # prune: vertex u is done after its last pair
            ok=True
            rec(i+1,rem,M)
            if c: del M[(u,v)]
            rem[u]+=c; rem[v]+=c
    rec(0,rem,{})
print(len(res),file=sys.stderr)
for Lp,Sp,Mp in res:
    edges=[]
    for v in range(N):
        if Lp[v]: edges.append((v,v,'L'))
        for _ in range(Sp[v]): edges.append((v,v,'S'))
    for (u,v),c in Mp:
        for _ in range(c): edges.append((u,v,'E'))
    print(len(edges),' '.join(f"{u},{v},{t}" for u,v,t in edges))
