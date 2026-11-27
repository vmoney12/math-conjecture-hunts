# Conj 30 is a_{N-2} = e_2(eigenvalues) = ((tr M)^2 - sum_{a,b} M_ab^2)/2, N=2n-3.
# Every entry depends only on d = (left index difference):  e_i,e_j: |d|+1;  f_i,f_j: |d|+2;
# e_i,f_j (d=i-j): max(d+1,2)-min(d,0).  Pair counts with difference d: (n-1-|d|), (n-2-|d|), and #{(i,j): 1<=i<=n-1, 1<=j<=n-2, i-j=d}.
import sympy as sp
n,d=sp.symbols('n d',integer=True)
def S_ee(): return sp.summation((n-1)*1, (d,0,0)) + 2*sp.summation((n-1-d)*(d+1)**2,(d,1,n-2))
def S_ff(): return (n-2)*4 + 2*sp.summation((n-2-d)*(d+2)**2,(d,1,n-3))
# e_i f_j, i in 1..n-1, j in 1..n-2, d=i-j in [-(n-3), n-2]
# count(d): for d>=1: j from 1..n-1-d (and j<=n-2) -> n-1-d ; for d<=0: j from 1-d .. n-2 -> n-2+d
g_pos = lambda dd: (dd+1)            # d>=1: max(d+1,2)=d+1, min=0
g0 = 2                               # d=0: max(1,2)-0 = 2
g_neg = lambda dd: 2-dd              # d<=-1: max(d+1,2)=2, min(d,0)=d -> 2-d
S_ef = sp.summation((n-1-d)*g_pos(d)**2,(d,1,n-2)) + (n-2)*g0**2 + sp.summation((n-2-d)*g_neg(-d)**2,(d,1,n-3))
S = sp.expand(S_ee()+S_ff()+2*S_ef)
tr = 3*n-5
a = sp.expand((tr**2 - S)/2)
target = sp.expand(-sp.Rational(1,6)*(n-1)*(n-2)*(2*n**2+6*n-15))
print("a_{2n-5} =", sp.factor(a)); print("conj30  =", sp.factor(target)); print("equal:", sp.simplify(a-target)==0)
# numeric cross-check against the brute matrix for n=4..12
from lib import mat
for m in range(4,13):
    M,B=mat(m); N=len(B); s=sum(int(M[i,j])**2 for i in range(N) for j in range(N)); assert s==S.subs(n,m), (m,s,S.subs(n,m))
print("sum-of-squares formula matches the matrices for n=4..12")
