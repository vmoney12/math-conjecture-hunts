# Oboudi Conj 1 (trees comparable) and Conj 2 (chains in (T_n, >=) have at most n-2 elements).
import sys, subprocess
from fractions import Fraction as Fr
from sympy import Poly, symbols, QQ, Rational, sqf_list
from cert import fail_cert
from indtree_lib import parse_g6, indpoly
x=symbols('x')
def P(c): return Poly(list(c)[::-1],x,domain=QQ)
def holds(G,H):
    """Exact: G >= H, i.e. I(H)-I(G) >= 0 on [xi(G),0]."""
    pG=P(G); D=P(H)-P(G)
    if D.is_zero: return True
    c=D.all_coeffs()[::-1]; lo=next(i for i,v in enumerate(c) if v!=0)
    if c[lo]*(-1)**lo<0: return False       # sign just left of 0
    (a,b),_=max(pG.intervals(),key=lambda t:(t[0][0],t[0][1]))
    a,b=Rational(a),Rational(b)
    _,fs=sqf_list(D.as_expr())
    for f,m in fs:
        f=Poly(f,x,domain=QQ)
        if m%2==0 or f.eval(0)==0: continue
        g=f.gcd(pG)
        shares = g.degree()>0 and g.count_roots(a,b)>0
        # shrink [a,b] until f has no root in it, unless xi itself is a root of f
        it=0
        while f.count_roots(a,b)>(1 if shares else 0):
            a,b=pG.refine_root(a,b,eps=(b-a)/8); it+=1
            if it>200: raise RuntimeError('refine')
        if not shares and f.count_roots(a,b)>0: return False
        if f.count_roots(b,0)>0: return False      # odd root of D in (xi,0)
        # if shares, the only root of f in [a,b] is xi itself: fine
        # but a root of f in (xi,b] other than xi?  excluded by count==1
    return True
