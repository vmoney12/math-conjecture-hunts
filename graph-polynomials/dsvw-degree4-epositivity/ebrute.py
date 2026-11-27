import sys, subprocess, itertools
from collections import Counter, defaultdict
from math import factorial
from functools import lru_cache
def parts(n, mx=None):
    if mx is None: mx=n
    if n==0: yield (); return
    for k in range(min(n,mx),0,-1):
        for r in parts(n-k,k): yield (k,)+r
@lru_cache(None)
def p_in_e(s):
    d={}
    for nu in parts(s):
        l=len(nu); m=Counter(nu); den=1
        for v in m.values(): den*=factorial(v)
        c=s*factorial(l-1)//den
        assert c*den==s*factorial(l-1)
        d[nu]=(-1)**(s-l)*c
    return d
def mul(a,b):
    r=defaultdict(int)
    for x,cx in a.items():
        for y,cy in b.items():
            r[tuple(sorted(x+y,reverse=True))]+=cx*cy
    return r
@lru_cache(None)
def plam_in_e(lam):
    r={():1}
    for k in lam: r=mul(r,p_in_e(k))
    return dict(r)
def X_e(n,par):
    edges=[(v,par[v]) for v in range(1,n)]
    cnt=Counter()
    for mask in range(1<<(n-1)):
        uf=list(range(n))
        def f(x):
            while uf[x]!=x: uf[x]=uf[uf[x]]; x=uf[x]
            return x
        k=0
        for i,(a,b) in enumerate(edges):
            if mask>>i&1: uf[f(a)]=f(b); k+=1
        sz=Counter(f(x) for x in range(n))
        lam=tuple(sorted(sz.values(),reverse=True))
        cnt[lam]+=(-1)**k
    X=defaultdict(int)
    for lam,c in cnt.items():
        if c:
            for mu,a in plam_in_e(lam).items(): X[mu]+=c*a
    return {m:c for m,c in X.items() if c}
def inclass(n,par):
    deg=[0]*n
    for v in range(1,n): deg[v]+=1; deg[par[v]]+=1
    adj=[[] for _ in range(n)]
    for v in range(1,n): adj[v].append(par[v]); adj[par[v]].append(v)
    d4=[v for v in range(n) if deg[v]==4]
    if max(deg)!=4: return False
    return all(any(deg[w]==1 for w in adj[v]) for v in d4)
if __name__=='__main__':
    lo,hi=int(sys.argv[1]),int(sys.argv[2])
    for n in range(lo,hi+1):
        out=subprocess.run(['nauty-gentreeg','-q','-p','-D4',str(n)],capture_output=True,text=True).stdout.split('\n')
        tot=0; epos=0; negs=Counter(); allD4pos=0
        for line in out:
            if not line.strip(): continue
            a=list(map(int,line.split()))
            # parent array: first value may be n? handle
            if len(a)==n+1: a=a[1:]
            par=[0]+[x-1 for x in a[1:]] if a[0]==0 else None
            if par is None: raise SystemExit('format '+line)
            X=X_e(n,par)
            isclass=inclass(n,par); pos=all(c>0 for c in X.values())
            if isclass:
                tot+=1
                if pos: epos+=1; print('EPOS class tree',n,line)
                for m,c in X.items():
                    if c<0: negs[m]+=1
            deg=[0]*n
            for v in range(1,n): deg[v]+=1; deg[par[v]]+=1
            if max(deg)==4 and pos: allD4pos+=1
        print(f'n={n} classTrees={tot} ePositive={epos} anyDeg4ePos={allD4pos} topNegCoeffs={negs.most_common(6)}',flush=True)
