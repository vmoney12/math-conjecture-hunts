# Exact det W for random symmetric 0/1 X (with diagonal) and random 0/1 zeta; test p^2 | det for all primes p < B.
import random, sys
from sympy import Matrix, primerange
n=int(sys.argv[1]); S=int(sys.argv[2]); random.seed(int(sys.argv[3])); B=int(sys.argv[4])
P=list(primerange(2,B)); sq=[p*p for p in P]
ok=0; zero=0; small={2:0,3:0,5:0,7:0}
for s in range(S):
    X=[[0]*n for _ in range(n)]
    for i in range(n):
        for j in range(i,n):
            b=random.getrandbits(1); X[i][j]=X[j][i]=b
    w=[random.getrandbits(1) for _ in range(n)]; cols=[]
    for k in range(n):
        cols.append(w); w=[sum(X[i][j]*w[j] for j in range(n)) for i in range(n)]
    d=abs(int(Matrix(n,n,lambda i,k: cols[k][i]).det(method='bareiss')))
    if d==0: zero+=1; continue
    good=True
    for p,q in zip(P,sq):
        if d%q==0:
            good=False; break
    if good: ok+=1
    for p in small:
        if d%(p*p): small[p]+=1
c=1.0
for p in P:
    a=1-p**-2-p**-3+p**-4
    for k in range(1,40): a*=1-p**(-2.0*k)
    c*=a
se=(ok/S*(1-ok/S)/S)**0.5
print("n=%d S=%d det=0: %d  P(no p^2 | det, p<%d)=%.4f +-%.4f  conjectured prod_{p<%d} c_p=%.4f  singles:"%(n,S,zero,B,ok/S,se,B,c), {p:round(v/S,4) for p,v in small.items()}, flush=True)
