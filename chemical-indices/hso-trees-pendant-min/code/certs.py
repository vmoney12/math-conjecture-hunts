# Exact check of the regime-1 dual certificate: for every edge type (i,j), 1<=i<=j, (i,j)!=(1,1),
# slack(i,j) = f(j/i) - a - b(1/i+1/j) - g[i=1] - z*coef_P(i,j) >= 0, with a=sqrt2, b=0, g=sqrt5+sqrt13/2-2sqrt2, z=sqrt13/2-sqrt2.
# coef_P = -1 for (1,2), +1 for (2,j>=3), 0 otherwise. f(x)=sqrt(1+x^2).
import sympy as sp
r2,r5,r13=sp.sqrt(2),sp.sqrt(5),sp.sqrt(13)
a,b,g,z=r2,0,r5+r13/2-2*r2,r13/2-r2
def f(i,j): i,j=min(i,j),max(i,j); return sp.sqrt(1+sp.Rational(j,i)**2)
tight=[];D=60;neg=[]
for i in range(1,D+1):
    for j in range(i,D+1):
        if i==1 and j==1: continue
        coef=-1 if (i,j)==(1,2) else (1 if (i==2 and j>=3) else 0)
        s=sp.nsimplify(f(i,j)-a-b*(sp.Rational(1,i)+sp.Rational(1,j))-(g if i==1 else 0)-z*coef)
        v=sp.N(s,40)
        if v< -sp.Float('1e-35'): neg.append((i,j,v))
        elif abs(v)<sp.Float('1e-35'): tight.append((i,j)); assert sp.simplify(s)==0
print("negative slacks:",neg)
print("tight types:",tight[:8],"... total",len(tight),"(the (i,i) types and (1,2),(2,3))")
print("z =",sp.N(z,12),"> 0;  g =",sp.N(g,15))
# tails: for j > D, f(j/i) is increasing in j, so slack(1,j) >= slack(1,D), slack(2,j) >= slack(2,D), slack(i,j) >= 0 for i>=3.
print("min slack (1,j), j>=3:",sp.N(f(1,3)-a-g,12)," min slack (2,j), j>=4:",sp.N(f(2,4)-a-z,12))
