# Second code path: build the complete split graph explicitly and compute q1 with numpy
import numpy as np, sympy as sp
def q1(A):
    D=np.diag(A.sum(1)); return np.linalg.eigvalsh(D+A)[-1]
def split(n,k):  # K_k joined to empty graph on n-k vertices
    A=np.ones((n,n))-np.eye(n); A[k:,k:]=0; return A
for n,ks in [(600,[99,100]),(1800,[296,300]),(3000,[493,500])]:
    for k in ks:
        A=split(n,k); C=np.ones((n,n))-np.eye(n)-A
        v=q1(A)*q1(C)
        print(n,k,'q1(G)q1(Gc)=',round(v,6),'ratio',v/n**2)
# exact certificate with a rational alpha
a=sp.Rational(41,250)
f=lambda a: 2*(1-a)*(sp.Rational(1,2)+a+sp.sqrt(1+4*a-4*a**2)/2)
t=sp.Rational(5,18)*(4+sp.sqrt(14))
d=f(a)-t
print('f(41/250)=',sp.N(f(a),25),' paper=',sp.N(t,25),' diff=',sp.N(d,25))
# exact sign: d>0 iff ... use sympy to decide via minimal polynomial sign
print('sign check (sympy):', sp.sign(sp.nsimplify(d)), sp.N(d,60)>0)
x=sp.Rational(1,6); print('f\'(1/6) =',sp.nsimplify(sp.diff(f(sp.Symbol('a')),sp.Symbol('a')).subs(sp.Symbol('a'),x)), sp.N(sp.diff(f(sp.Symbol('a')),sp.Symbol('a')).subs(sp.Symbol('a'),x)))
