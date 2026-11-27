# Example 1: exact alpha where rho_alpha(G) = rho_alpha(G''), via resultant of the two charpolys (A11 blocks).
import sympy as sp, numpy as np
x,a=sp.symbols('x a')
ex1=[(0,1),(0,2),(1,0),(1,2),(1,3),(2,0),(2,3),(3,0)]
def A11(center):
    A=sp.zeros(4,4)
    for i,j in ex1: A[i,j]=1
    d=[sum(A[i,j] for j in range(4))+(1 if i==center else 0) for i in range(4)]
    return a*sp.diag(*d)+(1-a)*A
p=sp.factor(A11(0).charpoly(x).as_expr()); q=sp.factor(A11(1).charpoly(x).as_expr())
print("p (leaf at w=0):",p); print("q (leaf at v1=1):",q)
r=sp.factor(sp.resultant(sp.expand(p),sp.expand(q),x)); print("resultant:",r)
# numeric scan of the gap
def rho(M): return max(abs(np.linalg.eigvals(np.array(M,dtype=float))))
f0=sp.lambdify(a,A11(0)); f1=sp.lambdify(a,A11(1))
sgn=None
for al in np.linspace(0.001,0.999,999):
    g=rho(f0(al))-rho(f1(al))
    s=g>0
    if sgn is not None and s!=sgn: print("sign change near alpha=%.4f"%al)
    sgn=s
rr=[c for c in sp.Poly(r,a).real_roots() if 0<c.evalf()<1]
print("resultant roots in (0,1):",[sp.N(c,20) for c in rr])
for c in rr:
    al=float(sp.N(c,30)); print(" at",al,"rho gap",rho(f0(al))-rho(f1(al)))
