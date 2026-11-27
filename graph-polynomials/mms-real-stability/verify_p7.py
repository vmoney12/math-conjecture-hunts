import itertools, sympy as sp
t=sp.symbols('t')
n=7; edges=[(i,i+1) for i in range(n-1)]   # path P7 = G(d) for h=(1,2,3,4,5,6,6)
a=[736543,-673440,-63103]
x=[sp.Integer(ai)+t for ai in a]
f=0
for col in itertools.product(range(3),repeat=n):
    if all(col[i]!=col[j] for i,j in edges):
        f+=sp.prod([x[c] for c in col])
f=sp.Poly(sp.expand(f),t)
print('degree',f.degree(),'leading',f.LC(),'(chi_P7(3)=3*2^6=192)')
print('real roots (exact count):',len(sp.real_roots(f)))
print('all roots numeric:',[sp.N(r,12) for r in sp.Poly(f,t).nroots(n=30)])
