# Independent brute force: every labelled digraph on n vertices, keep balanced ones,
# alpha/beta = min/max of x^T L x on e-perp (L = D_out - A), complement digraph directly.
import numpy as np, itertools, sys
n=int(sys.argv[1])
pairs=[(i,j) for i in range(n) for j in range(n) if i!=j]
P=np.eye(n)-np.ones((n,n))/n
# orthonormal basis of e-perp
U,_,_=np.linalg.svd(P); Q=U[:,:n-1]
def ab(A):
    L=np.diag(A.sum(1))-A
    S=Q.T@((L+L.T)/2)@Q
    w=np.linalg.eigvalsh(S); return w[0],w[-1]
minsp=9; sp1=0; v61=0; v63=0; v66=0; app=0; nb=0
for mask in range(1<<len(pairs)):
    A=np.zeros((n,n))
    for k,(i,j) in enumerate(pairs):
        if mask>>k&1: A[i,j]=1
    if not np.allclose(A.sum(0),A.sum(1)): continue
    nb+=1
    a,b=ab(A); sp=b-a
    if sp>1e-9: minsp=min(minsp,sp)
    if 1e-9<sp<1-1e-9: v61+=1
    if abs(sp-1)<1e-9: sp1+=1
    Ab=1-A-np.eye(n); x=a; y,_=ab(Ab)
    if x<=1+1e-12 and y<=1+1e-12:
        app+=1; s=x*y*(2-x*y)-n*(1-x)*(1-y)*(n-2-x-y)
        if s<-1e-9:
            v63+=1
            if x>1e-9 and y>1e-9: v66+=1
print(f"n={n} balanced labelled={nb} min positive sp={minsp:.12f} viol6.1={v61} sp=1 labelled={sp1} applicable6.3={app} viol6.3={v63} viol6.6={v66}")
