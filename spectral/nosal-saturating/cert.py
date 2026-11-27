# Exact certificates for G_t = I_t join (K_{d,d} u pK_2 u sK_1), d = t/4, 2p + s = 9t/2 - 1, p = largest with lambda^2 > m.
# lambda(G) = spectral radius of the equitable quotient Q (classes I, D1, D2, P, S). Certificate: positive rational x with
# min_i (Qx)_i / x_i = c and c^2 > m (Collatz-Wielandt), so lambda >= c > sqrt(m). Also prints (f - m/9)/sqrt(m).
from fractions import Fraction as F
from mpmath import mp, mpf, sqrt, matrix, eig
import numpy as np
mp.dps=60
def quot(t,d,p,s): return [[0,d,d,2*p,s],[t,0,d,0,0],[t,d,0,0,0],[t,0,0,1,0],[t,0,0,0,0]]
def perron(Q):
    E,V=eig(matrix(Q)); j=max(range(5),key=lambda i:E[i].real); v=[abs(V[i,j].real) for i in range(5)]
    return E[j].real, v
def cert(t,d,p,s):
    Q=quot(t,d,p,s); L,v=perron(Q)
    x=[F(int(mp.nint(vi*mpf(10)**40)),10**40) for vi in v]
    c=min(sum(F(Q[i][k])*x[k] for k in range(5))/x[i] for i in range(5))
    m=t*(2*d+2*p+s)+d*d+p
    return c*c>m, m, L
for t in [40,400,4000,40000,400000]:
    d=t//4; St=9*t//2-1
    lo,hi=0,St//2
    while lo<hi:
        mid=(lo+hi+1)//2
        ok,_,_=cert(t,d,mid,St-2*mid)
        if ok: lo=mid
        else: hi=mid-1
    p=lo; ok,m,L=cert(t,d,p,St-2*p); ok2,m2,_=cert(t,d,p+1,St-2*p-2)
    f=t*(t-1)//2+2*(d*(d-1)//2)
    c=(mpf(f)-mpf(m)/9)/sqrt(mpf(m))
    print('t=%d d=%d p=%d (p/t=%.5f) s=%d m=%d f=%d certified=%s  p+1 certified=%s  (f-m/9)/sqrt(m)=%s'%(t,d,p,p/t,St-2*p,m,f,ok,ok2,mp.nstr(c,8)))
print('limit -395/1377 =',mp.nstr(mpf(-395)/1377,8),' previous -23/81 =',mp.nstr(mpf(-23)/81,8))
