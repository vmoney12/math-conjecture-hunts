# Independent check of a(7872413) for A262999: own odd-only bytearray sieve, no primesieve, no PARI.
import math, bisect
n=7872413
X=141_000_000
half=X//2
s=bytearray([1])*half; s[0]=0  # s[i] <-> 2i+1
for i in range(1,(math.isqrt(X)-1)//2+1):
    if s[i]:
        p=2*i+1; st=p*p//2
        s[st::p]=bytes(len(range(st,half,p)))
def make_pi(points):
    # pi(x) for sorted x list, counting 2 plus odd primes <= x
    pts=sorted(set(points)); out={}; c=0; idx=0  # idx: next odd index to count
    for x in pts:
        if x<2: out[x]=0; continue
        j=(x-1)//2  # odd numbers 1,3,...,2j+1 <= x
        c+=s[idx:j+1].count(1); idx=j+1
        out[x]=c+1
    return out
Ts=[k*(k+1)//2 for k in range(1,16751)]; Ms=[m*m for m in range(1,11850)]
assert max(Ts)<X and max(Ms)<X
pi=make_pi(Ts+Ms)
assert pi[100]==25 if 100 in pi else True
assert pi[10**6]==78498 if 10**6 in pi else True
assert pi[11800**2]<=n<pi[11801**2] and pi[Ts[-1]]>n
B={pi[m*m]:m for m in range(1,11850) if pi[m*m]<=n}
sols=[(k,B[n-pi[T]],T,pi[T]) for k,T in enumerate(Ts,1) if pi[T]<=n and (n-pi[T]) in B]
print("largest k with pi(T_k)<=n:",max(k for k,T in enumerate(Ts,1) if pi[T]<=n),"(T list goes to k=16750)")
print("solutions (k, m, T_k, pi(T_k)):",sols)
for k,m,T,p in sols: print(f"pi({T}) + pi({m*m}) = {p} + {pi[m*m]} = {p+pi[m*m]}")
# also recheck the page's listed exceptions and 590 with this code
def a(N): return sum(1 for k,T in enumerate(Ts,1) if pi[T]<=N and (N-pi[T]) in Bfull)
Bfull={pi[m*m]:m for m in range(1,11850)}
print({N:a(N) for N in [2,3,5,7,35,37,217,590,7439,10381,7872413]})
