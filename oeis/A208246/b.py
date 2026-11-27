# A208246 independent: practical by subset sums of divisors (definition), primes by sympy
import sys
from sympy import isprime, divisors
M=int(sys.argv[1]); LP=2*M+10
def practical(n):
    if n<1: return False
    reach=1  # bitset of subset sums
    for d in divisors(n): reach|=reach<<d
    full=(1<<(n+1))-1
    return reach&full==full
P=[False]*(LP+1)
for i in range(1,LP+1): P[i]=practical(i)
S=[False]*(M+1)
for i in range(1,M+1): S[i]=P[i] or isprime(i)
def cnt(n,d): return sum(1 for q in range(d+1,n) if P[q-d] and P[q] and P[q+d] and S[n-q])
print("a(1..40):",*[cnt(n,4) for n in range(1,41)])
print("main zeros:",[n for n in range(1,M+1) if cnt(n,4)==0])
print("(2) zeros:",[n for n in range(1,M+1) if cnt(n,8)==0])
print("(1) zeros:",[n for n in range(1,M+1) if not any(P[q] and P[q+2] and S[n-q] for q in range(1,n))])
tri=[k*(k+1)//2 for k in range(0,200)]
print("(3) fails:",[n for n in range(1,M+1) if not any(P[n+t] for t in tri if t<n)])
def prac_big(m):
    from sympy import factorint
    f=sorted(factorint(m).items()); s=1
    if m==1: return True
    for p,e in f:
        if p>s+1: return False
        s*=(p**(e+1)-1)//(p-1)
    return True
print("(4) fails:",[n for n in range(2,M+1) if not any(P[2*x] and prac_big(2*x*(n-x*x)) for x in range(1,n) if x*x<n)])
