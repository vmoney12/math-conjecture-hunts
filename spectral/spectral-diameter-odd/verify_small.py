# Second code path: explicit adjacency matrices, networkx checks, direct eigvalsh, mpmath bound
import numpy as np, networkx as nx, sys
from mpmath import mp, mpf, sqrt as msqrt, findroot, diff
mp.dps=40
def bound(n):
    k=(n-1)//2; a,b=k+1,k
    h=lambda t: -2*t+2*msqrt((k-1)*(n*t/2-t*t))
    t0=findroot(lambda t: diff(h,t), mpf(n)/4); return 2*msqrt(a*b)+h(t0)
def adj(B):
    p,q=B.shape; A=np.zeros((p+q,p+q)); A[:p,p:]=B; A[p:,:p]=B.T; return A
def chain(x1,x2,y1,y2):
    n=x1+x2+y1+y2; A=np.zeros((n,n)); X1=range(x1); X2=range(x1,x1+x2); Y1=range(x1+x2,x1+x2+y1); Y2=range(x1+x2+y1,n)
    for i in X1:
        for j in list(Y1)+list(Y2): A[i,j]=A[j,i]=1
    for i in X2:
        for j in Y1: A[i,j]=A[j,i]=1
    return A
for f,H in [(sys.argv[1],tuple(map(int,sys.argv[2].split(','))))]:
    B=np.load(f); AG=adj(B); AH=chain(*H); n=len(AG); assert len(AH)==n
    G=nx.from_numpy_array(AG); Hg=nx.from_numpy_array(AH)
    print(f,'n',n,'G connected',nx.is_connected(G),'bipartite',nx.is_bipartite(G),'| H connected',nx.is_connected(Hg),'bipartite',nx.is_bipartite(Hg))
    eg=np.sort(np.linalg.eigvalsh(AG))[::-1]; eh=np.sort(np.linalg.eigvalsh(AH))[::-1]
    s=np.abs(eg-eh).sum(); bd=bound(n)
    print('  sigma(G,H)=%.8f  bound on secc(K_{%d,%d})=%s  margin=%.6f'%(s,(n+1)//2,(n-1)//2,mp.nstr(bd,15),s-float(bd)))
    print('  G: point degrees',sorted(set(B.sum(1).astype(int))),'block degrees',sorted(set(B.sum(0).astype(int))))
