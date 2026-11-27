import sys, sympy as sp
from gptm import indpoly
x=sp.symbols('x')
kmax=int(sys.argv[1]); nmax=int(sys.argv[2])
for k in range(1,kmax+1):
    res=[]
    for n in range(2*k+1,nmax+1):
        c=indpoly(n,k); P=sp.Poly(list(reversed(c)),x)
        nr=P.count_roots(); d=P.degree()
        res.append((n, nr==d, nr, d))
    print('k=%d real-rooted n:'%k, [n for n,ok,_,_ in res if ok], flush=True)
    print('k=%d NOT real-rooted n:'%k, [n for n,ok,_,_ in res if not ok], flush=True)
