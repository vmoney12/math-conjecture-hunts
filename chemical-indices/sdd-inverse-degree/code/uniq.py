from fractions import Fraction as F
import sys
def distinct_parts(n, maxp=None):
    if maxp is None: maxp=n
    if n==0: yield (); return
    for p in range(min(n,maxp),0,-1):
        for rest in distinct_parts(n-p,p-1): yield (p,)+rest
def degs(S):
    s=set(S); N=max(S)+1
    return [sum(1 for x in S if x>p)+(p if p in s else 0) for p in range(N)]
for k in range(41,int(sys.argv[1])+1):
    res=[]
    for S in distinct_parts(k):
        d=degs(S); res.append((sum(x/(x+1) for x in d),S))
    res.sort(); c0=res[0][0]
    near=[S for c,S in res if c<c0+1e-9]
    ex=sorted((sum(F(x,x+1) for x in degs(S)),S) for S in near)
    ties=[S for c,S in ex if c==ex[0][0]]
    t=max(ex[0][1]); 
    print(k,"unique" if len(ties)==1 else "TIE "+str(ties), ex[0][1][:3],"... gap to next %.2e"%(res[1][0]-c0) if len(ties)==1 else "",flush=True)
