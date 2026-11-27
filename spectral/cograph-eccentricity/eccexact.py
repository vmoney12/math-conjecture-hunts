# Exact checks for Open Problem 14.3 families.
import sympy as sp, numpy as np
from fractions import Fraction as F
x=sp.symbols('x')
def Gm(m):
    n=2*m+2; A=sp.zeros(n,n)
    for v in range(1,n): A[0,v]=A[v,0]=1          # centre 0, isolated z=1, pairs (2i,2i+1)
    for i in range(m): a,b=2+2*i,3+2*i; A[a,b]=A[b,a]=1
    return A
def KtG(t,p):  # K_t join (K1 + pK2)
    n=t+1+2*p; A=sp.zeros(n,n)
    for u in range(n):
        for v in range(n):
            if u!=v and (u<t or v<t): A[u,v]=1
    for i in range(p): a,b=t+1+2*i,t+2+2*i; A[a,b]=A[b,a]=1
    return A
def ecc(A,mode):
    n=A.shape[0]; D=sp.zeros(n,n)
    for u in range(n):
        for v in range(n):
            if u!=v: D[u,v]=1 if A[u,v] else 2      # cographs here have diameter 2
    e=[max(D[u,v] for v in range(n)) for u in range(n)]
    E=sp.zeros(n,n)
    for u in range(n):
        for v in range(n):
            if u!=v:
                tgt=min(e[u],e[v]) if mode=='min' else max(e[u],e[v])
                if D[u,v]==tgt: E[u,v]=D[u,v]
    return E
print("1. G_m, standard (min) definition: charpoly = x^m (x+4)^(m-1) c_m(x)")
for m in range(1,8):
    cp=sp.factor((x*sp.eye(2*m+2)-ecc(Gm(m),'min')).det())
    c=x**3-(4*m-4)*x**2-(10*m+1)*x-(4*m+4)
    ok=sp.expand(cp - x**m*(x+4)**(m-1)*c)==0
    print(f"  m={m}: {cp}   matches={ok}")
def cval(m,L): return L**3-(4*m-4)*L**2-(10*m+1)*L-(4*m+4)
bad=[m for m in range(3,501) if not (cval(m,F(-2)-F(1,m))>0 and cval(m,F(-2)-F(2,m))<0)]
print("  root in (-2-2/m,-2-1/m) for m=3..500, exceptions:",bad)
R=-1-np.sqrt(2)
for m in [1,2,3,4,10,100]:
    r=[z for z in np.roots([1,-(4*m-4),-(10*m+1),-(4*m+4)]) if abs(z.imag)<1e-9 and z.real<-2]
    print(f"  m={m}: root below -2 = {r[0].real:.10f}  inside (-1-sqrt2,-2): {R<r[0].real<-2}")
print("2. K_t v (K1 + pK2), survey (max) definition: charpoly = (x-t+1)(x+1)^(t-1) x^p (x+4)^(p-1) (x^2-(4p-4)x-8p)")
for t in range(1,4):
    for p in range(1,6):
        cp=(x*sp.eye(t+1+2*p)-ecc(KtG(t,p),'max')).det()
        tgt=(x-t+1)*(x+1)**(t-1)*x**p*(x+4)**(p-1)*(x**2-(4*p-4)*x-8*p)
        print(f"  t={t} p={p}: matches={sp.expand(cp-tgt)==0}")
for p in [1,2,3,4,10,100,1000]:
    mu=2*(p-1)-2*np.sqrt(p*p+1); print(f"  p={p}: 2(p-1)-2sqrt(p^2+1) = {mu:.10f}  inside: {R<mu<-2}")
