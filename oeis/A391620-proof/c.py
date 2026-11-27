# A391620 check: brute force vs conjecture (least part < 4)
import sys
from sympy.utilities.iterables import multiset_permutations
from functools import lru_cache
page=[1,2,3,4,6,10,14,20,28,39,53,72,96,128,168,220,285,369,472,603,765,968,1216,1525,1901,2366,2929,3618,4450,5464,6681,8154,9918,12041,14572,17606,21210,25510,30602,36650,43792,52246,62194,73927,87700]
def parts(n,m=None):
    if m is None: m=n
    if n==0: yield (); return
    for k in range(min(n,m),0,-1):
        for r in parts(n-k,k): yield (k,)+r
def is_first_sums(y):
    # exists composition c with all parts >1 and (c1+c2,...)=y, y in given order
    for b in range(2, y[0]):
        c=b; ok=True
        for v in y:
            c=v-c
            if c<2: ok=False; break
        if ok: return True
    return False
N=int(sys.argv[1]); M=int(sys.argv[2])
@lru_cache(None)
def pmin(n,m):  # partitions of n into parts >= m
    if n==0: return 1
    return sum(pmin(n-k,k) for k in range(m,n+1))
bad=0
for n in range(1,N+1):
    brute=0; anyord=0; least=0
    for y in parts(n):
        f=is_first_sums(y)
        if not f: brute+=1
        if y[-1]<4: least+=1
        if (not f)!=(y[-1]<4): bad+=1; print("MISMATCH",n,y)
        if n<=M:
            g=any(is_first_sums(z) for z in multiset_permutations(list(y)))
            if g!=f: bad+=1; print("ORDER MATTERS",n,y)
    formula=pmin(n,1)-pmin(n,4)
    pg=page[n-1] if n<=len(page) else None
    if brute!=formula or (pg is not None and pg!=brute): bad+=1; print("COUNT",n,brute,formula,pg)
print("DONE N=%d (orderings to %d) mismatches=%d"%(N,M,bad))
print("formula n=1..45 matches page:", all(pmin(n,1)-pmin(n,4)==page[n-1] for n in range(1,46)))
