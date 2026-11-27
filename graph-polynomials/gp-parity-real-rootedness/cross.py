import sys, time, mpmath as mp, sympy as sp
from gptm import indpoly
from gpind import indpoly as brute, gp_adj
x=sp.symbols('x')
for n,k in [(20,2),(25,2)]:
    t=time.time(); a=indpoly(n,k)
    b=brute(gp_adj(n,k)); print(n,k,'brute==TM:',a==b,'%.1fs'%(time.time()-t), 'I(1)=',sum(a), flush=True)
    P=sp.Poly(list(reversed(a)),x)
    print('  degree',P.degree(),'real roots (exact Sturm count):',P.count_roots())
    mp.mp.dps=80
    r=mp.polyroots(list(reversed(a)),maxsteps=2000,extraprec=400)
    nr=[z for z in r if abs(mp.im(z))>mp.mpf(10)**-30]
    for z in nr: print('   non-real root', mp.nstr(z,12))
