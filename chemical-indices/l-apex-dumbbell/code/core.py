# Core K_m (m=3,4) with an arm at each corner: arm = path of L new vertices, its last vertex (or the corner) in a clique K_q.
# Apex (with G-A connected): remove the m-2 cheapest whole branches (corner+arm) plus t=q-2 vertices from every other clique.
import itertools, sys
from collections import deque
def build(m,arms):
    adj={}
    def add(u,v): adj.setdefault(u,set()).add(v); adj.setdefault(v,set()).add(u)
    nv=m
    for i in range(m):
        for j in range(i+1,m): add(i,j)
    for i,(L,q) in enumerate(arms):
        last=i
        for _ in range(L): add(last,nv); last=nv; nv+=1
        if q>=2:
            cl=[last]+list(range(nv,nv+q-1)); nv+=q-1
            for a,b in itertools.combinations(cl,2): add(a,b)
    for v in range(nv): adj.setdefault(v,set())
    return nv,adj
def W(nv,adj):
    tot=0
    for s in range(nv):
        d=[-1]*nv; d[s]=0; dq=deque([s])
        while dq:
            v=dq.popleft()
            for u in adj[v]:
                if d[u]<0: d[u]=d[v]+1; dq.append(u)
        tot+=sum(d)
    return tot//2
def apex(m,arms):
    t=[max(q-2,0) for L,q in arms]
    rem=sorted((1+L+(q-1 if q>=2 else 0))-ti for (L,q),ti in zip(arms,t))
    return sum(t)+sum(rem[:m-2])
if __name__=='__main__':
    n0,n1=int(sys.argv[1]),int(sys.argv[2])
    QS=[1,3,4,5,6,7]
    for n in range(n0,n1+1):
        best={}
        for m in (3,4):
            opts=[(L,q) for q in QS for L in range(0,n)]
            for arms in itertools.combinations_with_replacement(opts,m):
                size=m+sum(L+(q-1 if q>=2 else 0) for L,q in arms)
                if size!=n: continue
                l=apex(m,arms)
                if l<3: continue
                nv,adj=build(m,arms); w=W(nv,adj)
                if l not in best or w>best[l][0]: best[l]=(w,m,arms)
        for l in sorted(best): print(n,l,best[l],flush=True)
