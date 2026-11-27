# Explicit graph check of G = I_a join (K_{d,d} u pK_2 u sK_1):
# (1) build adjacency, (2) K4-free by brute force over edges, (3) count f by brute force,
# (4) lambda > sqrt(m) by an exact Collatz-Wielandt certificate on the equitable quotient (Fractions),
# (5) numeric lambda of the full adjacency as a cross-check.
import sys, numpy as np
from fractions import Fraction as F
from math import isqrt
a,d,p,s=map(int,sys.argv[1:5])
n=a+2*d+2*p+s
A=np.zeros((n,n),dtype=np.int8)
I=list(range(a)); D1=list(range(a,a+d)); D2=list(range(a+d,a+2*d))
P=list(range(a+2*d,a+2*d+2*p)); S=list(range(a+2*d+2*p,n))
for u in I:
    for v in D1+D2+P+S: A[u,v]=A[v,u]=1
for u in D1:
    for v in D2: A[u,v]=A[v,u]=1
for i in range(p): u,v=P[2*i],P[2*i+1]; A[u,v]=A[v,u]=1
m=int(A.sum())//2
Ai=A.astype(np.int64)
# common-neighbourhood edge counts: E[u,v] = #edges inside N(u) ∩ N(v)
C=[set(np.nonzero(A[u])[0]) for u in range(n)]
k4=False; f=0
for u in range(n):
    for v in range(u+1,n):
        com=list(C[u]&C[v])
        has=False
        if com:
            sub=A[np.ix_(com,com)]
            has=sub.any()
        if A[u,v] and has: k4=True
        if (not A[u,v]) and has: f+=1
fform=a*(a-1)//2+2*(d*(d-1)//2)
mform=a*(2*d+2*p+s)+d*d+p
print('n',n,'m',m,'(formula %d)'%mform,'f',f,'(formula %d)'%fform,'K4-free',not k4)
# exact certificate: quotient Q on classes I,D1,D2,P,S
Q=[[0,d,d,2*p,s],[a,0,d,0,0],[a,d,0,0,0],[a,0,0,1,0],[a,0,0,0,0]]
ev,vec=np.linalg.eig(np.array(Q,dtype=float)); j=np.argmax(ev.real); x=np.abs(vec[:,j].real)
xr=[F(int(round(t*10**15)),10**15) for t in x]
Qx=[sum(F(Q[i][k])*xr[k] for k in range(5)) for i in range(5)]
c=min(Qx[i]/xr[i] for i in range(5))
print('Collatz-Wielandt lower bound c = %.12f, c^2 - m = %.6e, certified lambda>sqrt(m): %s'%(float(c),float(c*c-m),c*c>m))
lam=np.linalg.eigvalsh(A.astype(float))[-1]
print('numeric lambda of full adjacency %.10f, lambda^2-m = %.6f'%(lam,lam*lam-m))
print('(f-m/9)/sqrt(m) = %.6f'%((f-m/9)/np.sqrt(m)))
