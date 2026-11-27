# spread of K1 v (P_{N-j} u jK1), N=n-1; find best j for each n
import numpy as np, sys
from scipy.linalg import eigh_tridiagonal
def spread(n,j):
    N=n-1; L=N-j
    A=np.zeros((n,n)); A[0,1:]=1; A[1:,0]=1
    for i in range(1,L): A[i,i+1]=A[i+1,i]=1
    e=np.linalg.eigvalsh(A); return e[-1]-e[0]
for n in [int(x) for x in sys.argv[1:]]:
    vals=[(spread(n,j),j) for j in range(0, n-2)]
    best=max(vals); print(n,"best j",best[1],"spread",round(best[0],10),"path(j=0)",round(vals[0][0],10),"diff",round(best[0]-vals[0][0],10),flush=True)
