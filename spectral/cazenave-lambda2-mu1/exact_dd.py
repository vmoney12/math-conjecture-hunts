# Independent exact check: two diamonds (K4 minus an edge) joined by a path of L edges between degree-2 vertices.
import sympy as sp
x=sp.symbols('x')
def build(L):
    E=[]
    for p in ('a','b'):
        E += [(p+'0',p+'1'),(p+'0',p+'2'),(p+'0',p+'3'),(p+'1',p+'3'),(p+'2',p+'3')]   # missing edge p1-p2
    path=['a1']+[f'p{i}' for i in range(L-1)]+['b1']
    E += list(zip(path,path[1:]))
    V=sorted({v for e in E for v in e}); ix={v:i for i,v in enumerate(V)}; n=len(V)
    A=sp.zeros(n,n)
    for u,v in E: A[ix[u],ix[v]]=A[ix[v],ix[u]]=1
    D=sp.diag(*[sum(A.row(i)) for i in range(n)])
    return n,len(E),A,D-A
for L in [3,4,5,6]:
    n,m,A,Lap=build(L)
    pA=sp.Poly(A.charpoly(x).as_expr(),x); pL=sp.Poly(Lap.charpoly(x).as_expr(),x)
    # rigorous: find rational q with #roots(pA > q) >= 2 and #roots(pL > q+2) == 0
    lam=sorted([sp.N(r,30) for r in pA.all_roots()],reverse=True); mu=sorted([sp.N(r,30) for r in pL.all_roots()],reverse=True)
    q=sp.Rational(int((lam[1]-sp.Rational(1,10**6))*10**6),10**6)
    cA=pA.count_roots(q,sp.oo); cL=pL.count_roots(q+2,sp.oo)
    verdict = "VIOLATES lambda2 <= mu1-2 (certified)" if (cA>=2 and cL==0) else "no certified violation"
    print(f"L={L} n={n} m={m} lambda2={lam[1]:.12f} mu1={mu[0]:.12f} mu1-2-lambda2={mu[0]-2-lam[1]:+.12f} q={q} #A-roots>q={cA} #L-roots>q+2={cL} -> {verdict}")
    if L==4: print("   charpoly A:",sp.factor(pA.as_expr())); print("   charpoly L:",sp.factor(pL.as_expr()))
