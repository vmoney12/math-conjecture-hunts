# Exact integer check of the counterexample G_{3,3,5}: blow up the 6 branch vertices of the
# subdivided K_{3,3} into independent sets of size 5 (n = 39).
import itertools
from fractions import Fraction
from collections import deque
def build(p,m):
    V=[];idx={}
    def add(v): idx[v]=len(V); V.append(v)
    for i in range(p):
        for t in range(m): add(('u',i,t))
    for j in range(p):
        for t in range(m): add(('v',j,t))
    for i in range(p):
        for j in range(p): add(('s',i,j))
    adj=[[] for _ in V]
    for i in range(p):
        for j in range(p):
            s=idx[('s',i,j)]
            for t in range(m):
                for w in (idx[('u',i,t)],idx[('v',j,t)]):
                    adj[s].append(w); adj[w].append(s)
    return V,adj
def dist(adj):
    n=len(adj); D=[]
    for s in range(n):
        d=[-1]*n; d[s]=0; q=deque([s])
        while q:
            x=q.popleft()
            for y in adj[x]:
                if d[y]<0: d[y]=d[x]+1; q.append(y)
        D.append(d)
    return D
for p,m in [(3,5),(3,6),(4,5)]:
    V,adj=build(p,m); n=len(V); D=dist(adj)
    assert all(min(r)>=0 for r in D)  # connected
    x=[1 if v[0]=='u' else (-1 if v[0]=='v' else 0) for v in V]
    Dx=[sum(D[a][b]*x[b] for b in range(n)) for a in range(n)]
    lam=2*m*(p-1)-2
    ok=all(Dx[a]==lam*x[a] for a in range(n))
    minrow=min(sum(r) for r in D)
    print(f"p={p} m={m} n={n}: Dx = {lam}x exactly: {ok}; min row sum {minrow} > {lam}: {minrow>lam}; "
          f"so lambda2 >= {lam} > n/2-2 = {Fraction(n,2)-2}: {lam>Fraction(n,2)-2}")
