import sys
from functools import lru_cache
import sympy as sp
x=sp.symbols('x')
def gp_adj(n,k):
    V=2*n; adj=[0]*V
    def e(a,b):
        adj[a]|=1<<b; adj[b]|=1<<a
    for i in range(n):
        e(i,(i+1)%n); e(i,n+i); e(n+i, n+(i+k)%n)
    return adj
def indpoly(adj):
    @lru_cache(maxsize=None)
    def I(mask):
        if mask==0: return (1,)
        # pick vertex of max degree in mask
        best=-1;bd=-1;m=mask
        while m:
            v=(m&-m).bit_length()-1; m&=m-1
            d=bin(adj[v]&mask).count('1')
            if d>bd: bd=d;best=v
        v=best
        if bd==0:
            c=bin(mask).count('1'); from math import comb
            return tuple(comb(c,j) for j in range(c+1))
        a=I(mask&~(1<<v)); b=I(mask&~(1<<v)&~adj[v])
        L=max(len(a),len(b)+1); r=[0]*L
        for i,c in enumerate(a): r[i]+=c
        for i,c in enumerate(b): r[i+1]+=c
        return tuple(r)
    return list(I((1<<len(adj))-1))
def realrooted(c):
    P=sp.Poly(list(reversed(c)),x)
    nreal=P.count_roots()  # real roots counted with multiplicity
    return nreal, P.degree()
if __name__=='__main__':
    N=int(sys.argv[1])
    for n in range(5,N+1):
        for k in range(1,(n-1)//2+1):
            c=indpoly(gp_adj(n,k))
            nr,d=realrooted(c)
            print(n,k,'k even' if k%2==0 else 'k odd', 'REAL-ROOTED' if nr==d else 'NOT real-rooted (%d of %d real)'%(nr,d), flush=True)
