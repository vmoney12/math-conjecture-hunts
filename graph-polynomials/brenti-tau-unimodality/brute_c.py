import sys, itertools, random
sys.path.insert(0,'/home/user/gp/src/tau')
from math import comb, factorial
def ao(vs,adj):
    vs=list(vs); m=len(vs)
    edges=[(a,b) for i,a in enumerate(vs) for b in vs[i+1:] if b in adj[a]]
    cnt=0
    for perm_bits in range(1<<len(edges)):
        # check acyclic via topological sort
        out={v:[] for v in vs}; indeg={v:0 for v in vs}
        for i,(a,b) in enumerate(edges):
            if perm_bits>>i&1: out[a].append(b); indeg[b]+=1
            else: out[b].append(a); indeg[a]+=1
        st=[v for v in vs if indeg[v]==0]; seen=0
        while st:
            v=st.pop(); seen+=1
            for w in out[v]:
                indeg[w]-=1
                if indeg[w]==0: st.append(w)
        cnt+= seen==m
    return cnt
def setparts(lst):
    if not lst: yield []; return
    first,rest=lst[0],lst[1:]
    for p in setparts(rest):
        for i in range(len(p)): yield p[:i]+[[first]+p[i]]+p[i+1:]
        yield [[first]]+p
def cvec(n,E):
    adj={v:set() for v in range(n)}
    for a,b in E: adj[a].add(b); adj[b].add(a)
    c=[0]*(n+1)
    for p in setparts(list(range(n))):
        prod=1
        for blk in p: prod*=ao(blk,adj)
        c[len(p)]+=prod
    return c[1:]
random.seed(1)
import subprocess
from tau import lah
for trial in range(25):
    n=random.randint(3,7); E=[(a,b) for a in range(n) for b in range(a+1,n) if random.random()<0.5]
    # chromatic partition counts via brute
    def indep(S): return all(not(b in S and (a,b) in E or (b,a) in E and b in S) for a in S for b in S if a<b and ((a,b) in E))
    a=[0]*(n+1)
    for p in setparts(list(range(n))):
        if all(all((x,y) not in E and (y,x) not in E for x in blk for y in blk if x<y) for blk in p): a[len(p)]+=1
    c=[sum((-1)**(n-k)*a[k]*lah(k,j) for k in range(j,n+1)) for j in range(1,n+1)]
    cb=cvec(n,E)
    if c!=cb: print('MISMATCH',n,E,c,cb); break
else: print('25 random graphs: Lah conversion matches the partition/acyclic-orientation definition')
