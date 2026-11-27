# Cha-Shan open problem (1), case q = t^2+1: a 14-class design that works for every integer t >= 4.
# Self-contained symbolic proof (sympy). Prints ALL CONFIRMED.
#
# eps(v) = deg(v) - (t^2+1) on V+, deg(v) - (t^2+t+1) on V-.
# The equation Q^2 1 - aQ1 + b1 = t*sigma with (a,b) = (2t^2+t+3, 2t^2+t+2) is equivalent to
#   sum of eps over the neighbours of v = -eps(v)(t^2+eps(v))    for v in V+,
#   sum of eps over the neighbours of v = -eps(v)(t^2+t+eps(v))  for v in V-.
import sympy as sp
t,u=sp.symbols('t u'); E=[-2,-1,0,1,2]
# (side, eps, number of neighbours in each eps-class -2,-1,0,1,2 of the other side)
T=[(-1,-1,[0,1,0,t**2+t-2,1]),(-1,-1,[0,2,0,t**2+t-5,3]),(-1,-2,[0,0,0,2,t**2+t-3]),(-1,0,[(t**2+t)/2,0,1,0,(t**2+t)/2]),
   (-1,1,[1,t**2+t,0,1,0]),(-1,1,[3,t**2+t-3,0,2,0]),(-1,2,[t**2+t+1,2,0,0,0]),
   (1,-1,[0,1,0,t**2-2,1]),(1,-2,[0,0,0,2,t**2-3]),(1,-2,[0,0,1,0,t**2-2]),(1,0,[0,0,t**2+1,0,0]),
   (1,1,[1,t**2,0,1,0]),(1,2,[t**2+1,2,0,0,0]),(1,2,[t**2+2,0,1,0,0])]
F1=4*t**7+25*t**5+39*t**4+35*t**3+18*t**2-100*t-60
F2=2*t**4-5*t**3-6*t**2-20*t-12
F3=4*t**8+8*t**7+13*t**6+15*t**5+7*t**4+12*t**3+24*t**2+16*t+24
F4=2*t**4+7*t**3+22*t**2+18*t+18
F5=4*t**8-19*t**6-23*t**5-13*t**4+28*t**3+56*t**2+16*t+24
F6=2*t**3+7*t**2+8*t+8
F7=4*t**7+8*t**6+9*t**5-3*t**4-37*t**3-46*t**2-44*t-12
F8=4*t**8+12*t**7+29*t**6+34*t**5+17*t**4+4*t**3+8*t**2+16*t+24
F9=4*t**7+12*t**6+t**5-24*t**4-73*t**3-78*t**2-16*t+12
H=2*t**2+t-2; K=t**2+1
N=[2*t**2*(t+1)*K*F1, 2*t**2*(t+1)*K*H*F2, t*(t+1)*K*F3, 2*K*H*F4, 2*t*(t+1)*K*F5, 2*t**3*(t+1)*K*H*F6, t**2*(t+1)*K*F7,
   2*t**2*(t+1)*K*F7, t*(t+1)*K*F8, t*(t+1)*K*H*F4, 2*H*F4, 2*t*(t+1)*K*F3, t**2*(t+1)*K*F9, t*(t+1)*K*H*F4]
# class sizes are N_i / (common denominator); the denominator is positive for t >= 4, so N_i are the relative sizes.
DEN=2*t*(t+1)*K*H*(12*t**6+16*t**5+37*t**4+24*t**3+10*t**2-18)
def positive_from4(P):
    # P(4+u) has non-negative coefficients, not all zero  =>  P > 0 for every real t >= 4
    c=sp.Poly(sp.expand(P.subs(t,u+4)),u).all_coeffs()
    return all(x>=0 for x in c) and any(x>0 for x in c)
ok=True
p=t**2+1; e=t**2+t+1
for side,eps,m in T:
    deg=sum(m); okd=sp.expand(deg-((p if side==1 else e)+eps))==0
    rhs=-eps*(t**2+eps) if side==1 else -eps*(t**2+t+eps)
    oke=sp.expand(sum(E[k]*m[k] for k in range(5))-rhs)==0
    okm=all(sp.expand(x)==0 or (sp.expand(x).is_number and x>0) or positive_from4(x) for x in m)
    oki=all(all(sp.expand(x).subs(t,k).is_integer for k in range(3)) for x in m)  # integer-valued quadratics
    ok&=okd and oke and okm and oki
    print(("V+" if side==1 else "V-"),"eps=%2d"%eps,"degree ok",okd,"equation ok",oke,"multiplicities >= 0",okm,"integer",oki)
for ep in E:
    for em in E:
        L=sum(n*m[E.index(em)] for (side,eps,m),n in zip(T,N) if side==1 and eps==ep)
        R=sum(n*m[E.index(ep)] for (side,eps,m),n in zip(T,N) if side==-1 and eps==em)
        if sp.expand(L-R)!=0: print("edge balance FAILS for class pair",ep,em); ok=False
print("edge balance between every pair of classes: ok" if ok else "")
for F in (F1,F2,F3,F4,F5,F6,F7,F8,F9,H,K,DEN): 
    r=positive_from4(F); ok&=r
    print("positive for t >= 4:",r,"  ",sp.factor(F) if F is not DEN else "common denominator")
print("ALL CONFIRMED" if ok else "FAILED")
