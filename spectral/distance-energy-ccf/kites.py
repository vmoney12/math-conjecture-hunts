import numpy as np
from math import comb
def kiteD(c,s,l):
    # clique 0..c-1, v=c adjacent to 0..s-1, tail c+1..c+l
    n=c+1+l; INF=10**9
    D=np.full((n,n),INF); 
    adj=[[] for _ in range(n)]
    def e(a,b): adj[a].append(b); adj[b].append(a)
    for a in range(c):
        for b in range(a+1,c): e(a,b)
    for a in range(s): e(a,c)
    prev=c
    for t in range(c+1,c+1+l): e(prev,t); prev=t
    from collections import deque
    for src in range(n):
        d=[-1]*n; d[src]=0; q=deque([src])
        while q:
            u=q.popleft()
            for w in adj[u]:
                if d[w]<0: d[w]=d[u]+1; q.append(w)
        D[src]=d
    return D.astype(float)
worst={}
for n in range(5,61):
    for c in range(2,n):
        l=n-1-c
        for s in range(1,c+1):
            m=comb(c,2)+s+l
            if 2*m<(n-2)*(n-3) or 2*m>n*(n-3): continue
            ed=np.abs(np.linalg.eigvalsh(kiteD(c,s,l))).sum()
            b5=4*n*(n*n-2*m-n)/(n*n-2*m)
            sl=b5-ed
            if n not in worst or sl<worst[n][0]: worst[n]=(sl,c,s,l,m)
for n in sorted(worst): print(n,worst[n])
