# Exact distance characteristic polynomial of trees via D^{-1} = -L/2 + u u^T/(2(n-1)), u = 2 - deg.
# det(D - xI) = det(D) * det(I - x D^{-1}) = det(D) * [det M - (y/(n-1)) u^T adj(M) u],  M = I + yL, y = x/2.
# For the path: adj(M)_{1n} = y^{n-1}. Polynomials in y as Python int lists.
import sys, math
from math import ceil, sqrt, floor
def pmul(a,b):
    r=[0]*(len(a)+len(b)-1)
    for i,x in enumerate(a):
        if x:
            for j,y in enumerate(b): r[i+j]+=x*y
    return r
def padd(a,b):
    r=[0]*max(len(a),len(b))
    for i,x in enumerate(a): r[i]+=x
    for i,x in enumerate(b): r[i]+=x
    return r
def path_poly(n):
    # M tridiagonal: diag 1 + y*deg_i, offdiag -y. Continuant from top: f_k = det of leading k x k.
    deg=[1]+[2]*(n-2)+[1]
    def cont(degs):
        fm1=[1]; f=[1,degs[0]]
        for i in range(1,len(degs)):
            # f_new = (1 + deg_i y) f - y^2 f_prev
            new=padd(pmul([1,degs[i]],f), [0,0]+[-c for c in fm1])
            fm1,f=f,new
        return f
    detM=cont(deg)
    # adj11 = det with first row/col removed: degs[1:], but note diag entries keep original degrees
    adj11=cont(deg[1:]); adjnn=cont(deg[:-1])
    s=padd(padd(adj11,adjnn),[0]*(n-1)+[2])   # + 2 y^{n-1}
    q=padd([c*(n-1) for c in detM], [0]+[-c for c in s])   # (n-1)*[detM - y/(n-1) * s]
    # det(D - xI) = det(D)/(n-1) * q(y), det(D) = (-1)^{n-1}(n-1)2^{n-2}  -> = (-1)^{n-1} 2^{n-2} q(x/2)
    # coefficient of x^k: (-1)^{n-1} 2^{n-2} q_k / 2^k
    return q
def peak(n):
    q=path_poly(n)
    # d_k = |delta_k| / 2^{n-k-2} = 2^{n-2} |q_k| / 2^k / 2^{n-k-2} = |q_k|
    d=[abs(q[k]) for k in range(n-1)]
    m=max(d); ps=[k for k in range(n-1) if d[k]==m]
    return ps, d
# sanity vs numeric for small n
import numpy as np
for n in range(3,12):
    D=np.array([[abs(i-j) for j in range(n)] for i in range(n)],float); ev=np.linalg.eigvalsh(D); c=np.poly(ev)[::-1]
    dn=[abs(c[k])/2**(n-k-2) for k in range(n-1)]
    ps,d=peak(n); assert all(abs(dn[k]-d[k])<=1e-6*max(1,d[k]) for k in range(n-1)), (n,dn,d)
print("formula matches numpy for n=3..11")
N=int(sys.argv[1]); viol=[]
for n in range(3,N+1):
    ps,d=peak(n); lo=n//2; hi=ceil((1-1/sqrt(5))*n)
    if min(ps)<lo or max(ps)>hi: viol.append((n,ps,lo,hi))
print("paths checked to",N,"violations:",viol[:20], len(viol))
for n in [50,100,200,400,800]:
    if n<=N: ps,d=peak(n); print(n, ps, "ratio", ps[0]/n, "hi", ceil((1-1/sqrt(5))*n))
