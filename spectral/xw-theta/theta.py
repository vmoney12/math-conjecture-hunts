# Xi-Wang Conj 3.7 (arXiv 2105.10903): among strongly connected digraphs on n >= 5 vertices, for alpha in [0,1),
# C_n has the min A_alpha spectral radius, then theta(0,1,n-3), theta(1,1,n-4), theta(0,2,n-4) are 2nd, 3rd, 4th.
# Test: all theta(a,b,c) (a<=b, a+b+c+2=n) and infinity(k,l) (k+l+1=n) digraphs, alpha grid in (1/2,1).
import numpy as np, sys
def theta(a,b,c):
    n=a+b+c+2; u,v=0,1; A=np.zeros((n,n)); nxt=2
    for L in (a,b):
        prev=u
        for _ in range(L): A[prev,nxt]=1; prev=nxt; nxt+=1
        A[prev,v]=1
    prev=v
    for _ in range(c): A[prev,nxt]=1; prev=nxt; nxt+=1
    A[prev,u]=1
    return A
def infty(k,l):
    # two cycles of lengths k+1 and l+1 sharing vertex 0
    n=k+l+1; A=np.zeros((n,n)); nxt=1
    for L in (k,l):
        prev=0
        for _ in range(L): A[prev,nxt]=1; prev=nxt; nxt+=1
        A[prev,0]=1
    return A
def rho(A,al):
    d=A.sum(1); return max(np.linalg.eigvals(al*np.diag(d)+(1-al)*A).real)
bad=[]
for n in range(5,int(sys.argv[1])+1):
    fams={}
    for a in range(0,n):
        for b in range(a,n):
            c=n-2-a-b
            if c<0: continue
            if a==0 and b==0: continue   # theta(0,0,c) would need a double arc
            fams[f"theta({a},{b},{c})"]=theta(a,b,c)
    for k in range(1,n):
        l=n-1-k
        if l<k: continue
        fams[f"inf({k},{l})"]=infty(k,l)
    for al in np.concatenate([np.linspace(0.5,0.99,50),[0.995,0.999]]):
        r=sorted((rho(A,al),name) for name,A in fams.items())
        want=[f"theta(0,1,{n-3})",f"theta(1,1,{n-4})",f"theta(0,2,{n-4})"]
        got=[r[i][1] for i in range(3)]
        if got!=want:
            # allow exact ties
            if not all(abs(r[i][0]-dict((nm,v) for v,nm in r)[want[i]])<1e-12 for i in range(3)):
                bad.append((n,round(al,3),got,[round(r[i][0],12) for i in range(4)]))
print("violations:",len(bad))
for b in bad[:30]: print(b)
