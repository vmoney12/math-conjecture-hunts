from fractions import Fraction as F
def distinct_parts(n, maxp=None):
    if maxp is None: maxp=n
    if n==0: yield (); return
    for p in range(min(n,maxp),0,-1):
        for rest in distinct_parts(n-p,p-1): yield (p,)+rest
def degs(S):
    s=set(S); N=max(S)+1
    return [sum(1 for x in S if x>p)+(p if p in s else 0) for p in range(N)]
def c(k): return min(sum(F(x,x+1) for x in degs(S)) for S in distinct_parts(k))
def L(n,m):
    # min sum(1-1/d) over integers 2<=d<=n-1, sum = 2m: put as many as possible at n-1, rest at 2, one in between
    tot=2*m; best=None
    for a in range(0,n+1):          # a vertices at n-1
        rest=tot-a*(n-1); r=n-a
        if r<0: break
        if r==0:
            if rest==0: v=a*F(n-2,n-1); best=v if best is None or v<best else best
            continue
        # r vertices sum rest, each in [2,n-1]; extreme: r-1 at 2 and one at rest-2(r-1)
        x=rest-2*(r-1)
        if x<2 or x>n-1: continue
        v=a*F(n-2,n-1)+(r-1)*F(1,2)+F(x-1,x)
        best=v if best is None or v<best else best
    return best
todo=[]
import sys
K0,K1=(int(sys.argv[1]),int(sys.argv[2])) if __name__=="__main__" and len(sys.argv)>2 else (6,15)
if __name__!="__main__": K0,K1=0,-1
for k in range(K0,K1+1):
    ck=c(k)
    n=2
    while n*(n-1)//2 < n+k-1: n+=1
    nmin=n
    while F(n,2) < 1+ck+1:   # beyond this C>=n/2 > B(n)
        m=n+k-1
        B=1-F(1,n-1)+ck
        Lb=L(n,m)
        status = "ok(strict)" if Lb>B else ("EQUAL" if Lb==B else "NEEDS ENUMERATION")
        if Lb<=B: todo.append((k,n,m))
        print(k,n,m,"L-B=%.4f"%float(Lb-B),status)
        n+=1
print("to enumerate:",todo)
