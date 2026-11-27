# Equal-leg family T_L: A-B-C path, A and C carry two legs of length L, B carries two legs of length L (B has degree 4); n = 6L+3.
# Fit W(T_L) and W(L^2 T_L) as exact cubic polynomials in L, confirm on further L, then decide R2(T_L) < R2(P_n) for all L.
import sympy as sp, subprocess
exec(open('skel.py').read().split("tops={")[0])
sk=[('A','a1'),('A','a2'),('A','B'),('B','b1'),('B','b2'),('B','C'),('C','c1'),('C','c2')]
def vals(L):
    e,n=build(sk,[L,L,1,L,L,1,L,L]); w2,w=ev([(e,n)])[0]; return n,w,w2
x=sp.symbols('L')
data={L:vals(L) for L in range(1,13)}
pW=sp.interpolate([(L,data[L][1]) for L in range(2,8)],x)
pW2=sp.interpolate([(L,data[L][2]) for L in range(2,8)],x)
print('W(T_L) =',sp.expand(pW)); print('W(L2 T_L) =',sp.expand(pW2))
ok=all(pW.subs(x,L)==data[L][1] and pW2.subs(x,L)==data[L][2] for L in range(1,13))
for L in (20,37,50): n,w,w2=vals(L); ok=ok and pW.subs(x,L)==w and pW2.subs(x,L)==w2
print('polynomials match direct computation at L=1..12,20,37,50:',ok)
n=6*x+3
WP=(n-1)*n*(n+1)/6; WP2=(n-3)*(n-2)*(n-1)/6
D=sp.expand(WP2*pW - pW2*WP)   # >0  <=>  R2(T_L) < R2(P_n)
print('D(L) = W(P_{n-2})W(T) - W(L2 T)W(P_n) =',sp.factor(D))
print('real roots of D:',[sp.N(r) for r in sp.real_roots(sp.Poly(D,x))])
print('D at L=9,10,11:',[D.subs(x,L) for L in (9,10,11)])
