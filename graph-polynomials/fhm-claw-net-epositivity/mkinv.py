import sys, itertools
from fractions import Fraction
from functools import lru_cache
def partitions(n, maxp=None):
    if maxp is None: maxp=n
    if n==0: yield (); return
    for k in range(min(n,maxp),0,-1):
        for r in partitions(n-k,k): yield (k,)+r
def count01(rows, cols):
    rows=tuple(rows)
    @lru_cache(None)
    def rec(i, cs):
        if i==len(rows): return 1 if all(c==0 for c in cs) else 0
        tot=0
        idx=[j for j in range(len(cs)) if cs[j]>0]
        for comb in itertools.combinations(idx, rows[i]):
            nc=list(cs)
            for j in comb: nc[j]-=1
            tot+=rec(i+1, tuple(sorted(nc,reverse=True)))
        return tot
    return rec(0, tuple(cols))
n=int(sys.argv[1]); P=list(partitions(n)); N=len(P)
M=[[Fraction(count01(l,m)) for m in P] for l in P]
# invert
A=[row[:]+[Fraction(int(i==j)) for j in range(N)] for i,row in enumerate(M)]
for c in range(N):
    p=next(r for r in range(c,N) if A[r][c]!=0); A[c],A[p]=A[p],A[c]
    pv=A[c][c]; A[c]=[x/pv for x in A[c]]
    for r in range(N):
        if r!=c and A[r][c]!=0:
            f=A[r][c]; A[r]=[x-f*y for x,y in zip(A[r],A[c])]
Inv=[[A[i][N+j] for j in range(N)] for i in range(N)]
assert all(x.denominator==1 for row in Inv for x in row)
mx=max(abs(int(x)) for row in Inv for x in row)
with open(f'inv{n}.txt','w') as f:
    f.write(f"{n} {N}\n")
    for l in P: f.write(' '.join(map(str,l))+'\n')
    for row in Inv: f.write(' '.join(str(int(x)) for x in row)+'\n')
print(n,N,'max|inv|',mx)
