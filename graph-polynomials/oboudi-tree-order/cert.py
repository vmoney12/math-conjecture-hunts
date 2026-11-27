# Exact failure certificates for Oboudi's order.  G >= H iff I(H) >= I(G) on [xi(G),0].
# fail_cert(G,H): rational t with I(G) having no root in [t,0] (so t in [xi(G),0]) and I(H)(t) < I(G)(t).
from fractions import Fraction as F
from sympy import Poly, symbols, QQ, Rational
x=symbols('x')
def ev(c,t):
    s=F(0)
    for a in reversed(c): s=s*t+a
    return s
def fail_cert(G,H,grid=2000):
    pG=Poly(list(G)[::-1],x,domain=QQ)
    L=max(len(G),len(H)); g=list(G)+[0]*(L-len(G)); h=list(H)+[0]*(L-len(H))
    D=[b-a for a,b in zip(g,h)]   # I(H)-I(G)
    cands=[]
    for i in range(1,grid):
        t=F(-i,4*grid)   # scan (-1/4, 0) first, then wider
        cands.append(t)
    for i in range(1,grid):
        t=F(-1,4)-F(i,4*grid); cands.append(t)
    for t in cands:
        if ev(D,t)<0:
            if pG.count_roots(Rational(t.numerator,t.denominator),0)==0:
                return t
    return None
