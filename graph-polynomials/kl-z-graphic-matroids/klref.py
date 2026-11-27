# Independent reference: KL and Z polynomials from the lattice of flats built from edge-set closures.
import sys
from functools import lru_cache
def g6(s):
    s=s.strip(); n=ord(s[0])-63; bits=[]
    for ch in s[1:]:
        v=ord(ch)-63
        for b in range(5,-1,-1): bits.append((v>>b)&1)
    E=[]; k=0
    for j in range(1,n):
        for i in range(j):
            if bits[k]: E.append((i,j))
            k+=1
    return n,E
def rank(n,E,S):
    p=list(range(n))
    def f(x):
        while p[x]!=x: p[x]=p[p[x]]; x=p[x]
        return x
    r=0
    for e in S:
        a,b=f(E[e][0]),f(E[e][1])
        if a!=b: p[a]=b; r+=1
    return r
def closure(n,E,S):
    r=rank(n,E,S)
    return frozenset(e for e in range(len(E)) if e in S or rank(n,E,list(S)+[e])==r)
def pmul(a,b):
    c=[0]*(len(a)+len(b)-1)
    for i,x in enumerate(a):
        for j,y in enumerate(b): c[i+j]+=x*y
    return c
def padd(a,b):
    m=max(len(a),len(b)); return [(a[i] if i<len(a) else 0)+(b[i] if i<len(b) else 0) for i in range(m)]
def run(s):
    n,E=g6(s)
    flats={frozenset()}; layer={frozenset()}; rk={frozenset():0}
    for r in range(1,n):
        new=set()
        for F in layer:
            for e in range(len(E)):
                if e not in F:
                    G=closure(n,E,list(F)+[e])
                    if G not in rk: rk[G]=r; new.add(G)
        flats|=new; layer=new
    L=sorted(flats,key=lambda F:rk[F]); idx={F:i for i,F in enumerate(L)}; N=len(L)
    up=[[j for j in range(N) if L[i]<=L[j]] for i in range(N)]
    # Mobius mu(i,j)
    mu={}
    for i in range(N):
        for j in sorted(up[i],key=lambda j:rk[L[j]]):
            if j==i: mu[i,j]=1
            else: mu[i,j]=-sum(mu[i,h] for h in up[i] if h!=j and L[h]<=L[j])
    def chi(i,j):
        d=rk[L[j]]-rk[L[i]]; c=[0]*(d+1)
        for h in up[i]:
            if L[h]<=L[j]: c[d-(rk[L[h]]-rk[L[i]])]+=mu[i,h]
        return c
    top=N-1
    P={}
    for i in sorted(range(N),key=lambda i:-rk[L[i]]):
        d=rk[L[top]]-rk[L[i]]
        if d==0: P[i]=[1]; continue
        Rr=[0]
        for j in up[i]:
            if j!=i: Rr=padd(Rr,pmul(chi(i,j),P[j]))
        P[i]=[-Rr[k] if k<len(Rr) else 0 for k in range((d+1)//2)]
        while len(P[i])>1 and P[i][-1]==0: P[i].pop()
    bot=idx[frozenset()]
    Z=[0]
    for j in range(N):
        Z=padd(Z,[0]*rk[L[j]]+P[j])
    return P[bot],Z
for line in sys.stdin:
    if line.strip():
        p,z=run(line); print(line.strip(),'P',*p,'Z',*z)
