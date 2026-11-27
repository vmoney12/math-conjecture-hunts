from zpy import zz, spider
import sympy as sp
D=[None]*400
for n in range(8,400): D[n]=zz(spider([2,2,n-5]))[1]-zz(spider([3,3,n-7]))[1]
# recurrence check: D(n+4)=2D(n+3)+D(n+2)-2D(n+1)-D(n)
bad=[n for n in range(8,396) if D[n+4]!=2*D[n+3]+D[n+2]-2*D[n+1]-D[n]]
print("recurrence fails at", bad[:10], "checked n=8..395")
n=sp.symbols('n',integer=True); a,b,c,d=sp.symbols('a b c d')
phi=(1+sp.sqrt(5))/2; psi=(1-sp.sqrt(5))/2
expr=(a*n+b)*phi**n+(c*n+d)*psi**n
sol=sp.solve([sp.expand(expr.subs(n,k))-D[k] for k in (10,11,12,13)],[a,b,c,d],dict=True)[0]
sol={k:sp.nsimplify(sp.radsimp(v)) for k,v in sol.items()}
print({k:sp.simplify(v) for k,v in sol.items()}, {k:float(v) for k,v in sol.items()})
f=sp.lambdify(n,expr.subs(sol))
print("fit check", all(abs(float(sp.N(expr.subs(sol).subs(n,k),50))-D[k])<1e-6*max(1,abs(D[k])) for k in range(8,120)))
print("first n with D>0:", min(k for k in range(8,400) if D[k]>0), "all positive after:", all(D[k]>0 for k in range(21,400)), "D(20),D(21)=",D[20],D[21])
