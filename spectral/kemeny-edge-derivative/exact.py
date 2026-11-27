# Exact rational dK (via K = sum_{i<j} d_i d_j R_ij / (2m) and dL^+ = -L^+ b b^T L^+),
# plus an independent check: central finite difference of the spectral K = sum 1/lambda(normalized L) in mpmath, 60 digits.
import sympy as sp, mpmath as mp, itertools
mp.mp.dps=60
def lollipop(r,n):
    E=[(i,j) for i in range(r) for j in range(i+1,r)]; prev=r-1
    for v in range(r,n): E.append((prev,v)); prev=v
    return n,E
def path(n): return n,[(i,i+1) for i in range(n-1)]
def barbell(r1,r2,s):
    n=r1+r2+s; E=[(i,j) for i in range(r1) for j in range(i+1,r1)]+[(i,j) for i in range(r1+s,n) for j in range(i+1,n)]
    ch=[r1-1]+list(range(r1,r1+s))+[r1+s]; E+=list(zip(ch,ch[1:])); return n,E
def exact_dK(n,E,x,y):
    W=sp.zeros(n,n)
    for a,b in E: W[a,b]=W[b,a]=1
    d=[sum(W[i,j] for j in range(n)) for i in range(n)]; m=sum(d)/2
    Lc=sp.diag(*d)-W; J=sp.ones(n,n)/n; Lp=(Lc+J).inv()-J   # Moore-Penrose pseudoinverse
    R=lambda i,j: Lp[i,i]+Lp[j,j]-2*Lp[i,j]
    b=sp.zeros(n,1); b[x]=1; b[y]=-1; u=Lp*b
    S=sum(d[i]*d[j]*R(i,j) for i in range(n) for j in range(i+1,n))
    dd=[1 if i in (x,y) else 0 for i in range(n)]
    dS=sum((dd[i]*d[j]+d[i]*dd[j])*R(i,j) - d[i]*d[j]*(u[i]-u[j])**2 for i in range(n) for j in range(i+1,n))
    K=S/(2*m); dK=sp.nsimplify(dS/(2*m) - S*2/(2*m)**2)   # d(2m)/dt = 2
    return sp.simplify(K), sp.simplify(dK)
def spectral_K(n,E,x,y,t):
    W=mp.zeros(n,n)
    for a,b in E: W[a,b]=W[b,a]=mp.mpf(1)
    W[x,y]+=t; W[y,x]+=t
    d=[sum(W[i,j] for j in range(n)) for i in range(n)]
    L=mp.matrix(n,n)
    for i in range(n):
        for j in range(n): L[i,j]=(1 if i==j else 0)-W[i,j]/mp.sqrt(d[i]*d[j])
    ev=mp.eigsy(L,eigvals_only=True)
    return sum(1/e for e in ev if e>mp.mpf('1e-30'))
def fd(n,E,x,y):
    h=mp.mpf('1e-20'); return (spectral_K(n,E,x,y,h)-spectral_K(n,E,x,y,-h))/(2*h) if (x,y) in E or (y,x) in E else None
def fd1(n,E,x,y):
    h=mp.mpf('1e-25'); return (spectral_K(n,E,x,y,h)-spectral_K(n,E,x,y,0))/h
cases=[('Conj 3.4, n=8: L_{3,5} far edge',lollipop(3,8),(6,7)),('Conj 3.4, n=8: L_{4,4} far edge',lollipop(4,8),(6,7)),
       ('Conj 3.4, n=4: L_{3,1} (paw) far edge',lollipop(3,4),(2,3)),('Conj 3.4, n=4: P_4 pendant edge',path(4),(2,3)),
       ('Conj 3.5, n=11: P_11 end non-edge',path(11),(0,10)),('Conj 3.5, n=11: barbell K3-5-K3 non-edge (0,9)',barbell(3,3,5),(0,9))]
for name,(n,E),(x,y) in cases:
    K,dK=exact_dK(n,E,x,y); f=fd(n,E,x,y); f1=fd1(n,E,x,y)
    print(f"{name}: K = {K} = {float(K):.9f}; dK = {dK} = {float(dK):.9f}; spectral FD = {mp.nstr(f if f is not None else f1,15)}")
