import sympy as sp, mpmath as mp
from gptm import indpoly
from gpind import indpoly as brute, gp_adj
x=sp.symbols('x')
print('Petersen GP(5,2):', indpoly(5,2), '(expected [1,10,30,30,5])')
print('Triangular prism GP(3,1):', brute(gp_adj(3,1)))
for n,k in [(9,2),(7,3),(20,4)]:
    a=indpoly(n,k); b=brute(gp_adj(n,k)); P=sp.Poly(list(reversed(a)),x)
    mp.mp.dps=60; r=mp.polyroots(list(reversed(a)),maxsteps=2000,extraprec=300)
    nr=[mp.nstr(z,10) for z in r if abs(mp.im(z))>mp.mpf(10)**-25]
    print('GP(%d,%d)'%(n,k),'TM==brute',a==b,'coeffs',a,'deg',P.degree(),'real (Sturm)',P.count_roots(),'non-real',nr)
