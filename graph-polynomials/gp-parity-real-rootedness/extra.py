import sympy as sp
from gptm import indpoly
x=sp.symbols('x')
bad=[]
for n in range(31,61):
    c=indpoly(n,2); P=sp.Poly(list(reversed(c)),x)
    if P.count_roots()==P.degree(): bad.append(n)
print('k=2, 31<=n<=60: real-rooted at', bad if bad else 'none')
nlc=[]; nu=[]
for k in range(1,5):
    for n in range(2*k+1,31):
        c=indpoly(n,k)
        if any(c[i]*c[i]<c[i-1]*c[i+1] for i in range(1,len(c)-1)): nlc.append((n,k))
print('not log-concave (k<=4, n<=30):', nlc if nlc else 'none')
