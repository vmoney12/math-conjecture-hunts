import sympy as sp, sys
from math import factorial
exec(open('lor.py').read().split("area=list(map")[0])
from functools import lru_cache
area=[0,1,1,2,1,1,2,1]; k=4; al=[3,2,1,0]
n,adj=graph(area); ST=stable_sets(n,adj); full=(1<<n)-1
bysize={}
for S in ST: bysize.setdefault(bin(S).count('1'),[]).append(S)
@lru_cache(None)
def cnt(U,beta):
    if not beta: return 1 if U==0 else 0
    tot=0
    for S in bysize.get(beta[0],[]):
        if S&~U==0: tot+=cnt(U&~S,beta[1:])
    return tot
H=sp.zeros(k,k)
for i in range(k):
    for j in range(k):
        g=al[:]; g[i]+=1; g[j]+=1
        H[i,j]=sp.prod([factorial(x) for x in g])*cnt(full,tuple(g))
print(H)
lam=sp.symbols('lam'); cp=sp.Poly((H-lam*sp.eye(k)).det(),lam)
print('charpoly',cp.as_expr())
print('exact positive eigenvalues:',cp.count_roots(0,sp.oo)-(1 if cp.eval(0)==0 else 0), 'zero eig:',cp.eval(0)==0)
