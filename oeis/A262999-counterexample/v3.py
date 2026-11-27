# Independent check of a(75179236) for A262999 (own odd-only sieve; no primesieve/PARI).
import math, sys
n=int(sys.argv[1]); X=int(sys.argv[2])
half=X//2; s=bytearray([1])*half; s[0]=0
for i in range(1,(math.isqrt(X)-1)//2+1):
    if s[i]:
        p=2*i+1; st=p*p//2; s[st::p]=bytes(len(range(st,half,p)))
def pis(points):
    out={}; c=0; idx=0
    for x in sorted(set(points)):
        if x<2: out[x]=0; continue
        j=(x-1)//2; c+=s[idx:j+1].count(1); idx=j+1; out[x]=c+1
    return out
K=int(math.isqrt(2*X))-1
while K*(K+1)//2>=X: K-=1
M=math.isqrt(X-1)
Ts=[k*(k+1)//2 for k in range(1,K+1)]; Ms=[m*m for m in range(1,M+1)]
pi=pis(Ts+Ms)
assert pi[Ts[-1]]>n and pi[Ms[-1]]>n, "X too small"
assert pi[10**6]==78498 and pi[10**8]==5761455
B={pi[m*m]:m for m in range(1,M+1)}
sols=[(k,B[n-pi[T]],T,pi[T]) for k,T in enumerate(Ts,1) if pi[T]<=n and (n-pi[T]) in B]
print("n =",n,"solutions (k, m, T_k, pi(T_k)):",sols)
for k,m,T,p in sols: print(f"pi({T}) + pi({m*m}) = {p} + {pi[m*m]} = {p+pi[m*m]}")
