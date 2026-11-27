# Build explicit trees for given 4-Steiner-Wiener values by backtracking the DP, then recompute SW_4
# independently by brute force (Steiner tree of each 4-set found by pruning non-terminal leaves).
import sys, random, numpy as np
from math import comb
from itertools import combinations
sys.path.insert(0,'/home/user/ci/swinv')
from swdp import star
k=4
def dp_sets(n,X):
    base=star(n,k); pathv=(n-1)*comb(n,k)-2*comb(n,k+1); W=min(X-base,pathv-base)
    delta=[None]+[comb(n-1,k)-comb(a,k)-comb(n-a,k) for a in range(1,n)]
    L=W+1; N=1
    while N<2*L: N*=2
    F=[np.zeros(L,dtype=bool) for _ in range(n)]; F[0][0]=True; FT=[None]*n
    def ft(t):
        if FT[t] is None: FT[t]=np.fft.rfft(F[t].astype(np.float64),N)
        return FT[t]
    for s in range(1,n):
        acc=np.zeros(L,dtype=bool)
        for m in range(1,s+1):
            d=delta[m]
            if d>W: continue
            c=np.fft.irfft(ft(m-1)*ft(s-m),N)[:L-d]; acc[d:]|=(c>0.5)
        F[s]=acc
    return base,W,delta,F
def build(n,v,X):
    base,W,delta,F=dp_sets(n,X); t=v-base
    assert 0<=t<=W and F[n-1][t]
    par=[0]; # vertex 0 is root; par list of parents
    def forest(s,t,root):
        # attach to 'root' a forest with s vertices and delta-sum t
        while s>0:
            for m in range(1,s+1):
                d=delta[m]; r=t-d
                if r<0: continue
                a=F[m-1][:r+1]; b=F[s-m][:r+1][::-1]   # x in F[m-1], r-x in F[s-m]
                hit=np.nonzero(a&b)[0]
                if len(hit):
                    x=int(hit[0]); v_=len(par); par.append(root)
                    forest(m-1,x,v_); s-=m; t=r-x; break
            else: raise RuntimeError('no decomposition')
    forest(n-1,t,0)
    return par
def sw_brute(par):
    n=len(par); adj=[set() for _ in range(n)]
    for i in range(1,n): adj[i].add(par[i]); adj[par[i]].add(i)
    tot=0
    for S in combinations(range(n),4):
        S=set(S); alive=set(range(n)); deg={u:len(adj[u]) for u in range(n)}
        stack=[u for u in range(n) if deg[u]==1 and u not in S]
        while stack:
            u=stack.pop()
            if u not in alive: continue
            alive.discard(u)
            for w in adj[u]:
                if w in alive:
                    deg[w]-=1
                    if deg[w]==1 and w not in S: stack.append(w)
        tot+=len(alive)-1
    return tot
if __name__=='__main__':
    tot=np.load('k4_union_X1e6.npy'); X=len(tot)-1
    random.seed(int(sys.argv[1]) if len(sys.argv)>1 else 1)
    targets=[80164,80165,99999,121800,250001,500000,777777,999999]+random.sample(range(80164,X+1),6)
    for v in targets:
        assert tot[v]
        n=k
        while True:
            if star(n,k)<=v:
                base,W,delta,F=dp_sets(n,v)
                if v-base<=W and F[n-1][v-base]: break
            n+=1
        par=build(n,v,v)
        b=sw_brute(par)
        print(v,'n =',n,'brute force SW_4 =',b,'OK' if b==v else 'MISMATCH',flush=True)
