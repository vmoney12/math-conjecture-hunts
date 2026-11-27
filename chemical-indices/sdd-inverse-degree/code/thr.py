# For each k, threshold graphs H with k edges <-> sets S of distinct positive parts summing to k.
# cost(H) = sum_v d/(d+1) (exact rational). Report minimisers and the next best.
from fractions import Fraction as F
import sys
def distinct_parts(n, maxp=None):
    if maxp is None: maxp=n
    if n==0: yield []; return
    for p in range(min(n,maxp),0,-1):
        for rest in distinct_parts(n-p,p-1): yield [p]+rest
def degs(S):
    S=set(S); N=max(S)+1
    return [sum(1 for s in S if s>p)+(p if p in S else 0) for p in range(N)]
K=int(sys.argv[1])
for k in range(1,K+1):
    res=[]
    for S in distinct_parts(k):
        d=degs(S); assert sum(d)==2*k
        c=sum(F(x,x+1) for x in d)
        res.append((c,S,d))
    res.sort()
    best=res[0][0]
    ties=[r for r in res if r[0]==best]
    print(k, "min cost", float(best), "ties", len(ties), [r[1] for r in ties], "next gap", float(res[1][0]-best) if len(res)>1 else None)
