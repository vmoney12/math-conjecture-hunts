# Independent check: is 450 a sum of four elements of S = {p prime : p-1, p+1 practical}?
# practical by the definition (every m < n is a sum of distinct divisors), primes by trial division.
def isprime(n):
    if n<2: return False
    d=2
    while d*d<=n:
        if n%d==0: return False
        d+=1
    return True
def divisors(n): return [d for d in range(1,n+1) if n%d==0]
def practical(n):
    reach=1
    for d in divisors(n): reach|=reach<<d
    return (reach & ((1<<n)-1)) == (1<<n)-1   # every 0..n-1 reachable
LIM=3001
S=[p for p in range(2,LIM) if isprime(p) and practical(p-1) and practical(p+1)]
print("S below",LIM,":",S)
import itertools
reps=[c for c in itertools.combinations_with_replacement(S,4) if sum(c)==450]
print("representations of 450 as four elements of S:",reps)
bad=[m for m in range(12,3001,2) if not any(sum(c)==m for c in itertools.combinations_with_replacement([p for p in S if p<m],4))]
print("even m in [12,1000] not a sum of four:",bad)
# the pieces: 447 as three of S, 444 as two of S
print("447 as three:",[c for c in itertools.combinations_with_replacement(S,3) if sum(c)==447])
print("444 as two:",[c for c in itertools.combinations_with_replacement(S,2) if sum(c)==444])
print("S mod 12:",sorted(set(p%12 for p in S)))
