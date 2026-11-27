# A134003: n with n^2+(n+5)^2 prime. Layman (2007): then n(n+5) = a(a+5) + b(b+5) has no solution (in positive integers).
# Check: page DATA; brute force over positive a <= b for n <= 3000; identity used in the proof.
import math, sympy
seq=[n for n in range(1,50) if sympy.isprime(n*n+(n+5)**2)]
print('DATA', seq[:25])
assert seq[:25]==[1,2,3,4,6,7,8,9,12,14,17,18,19,21,22,26,27,28,29,32,34,39,41,43,44]
# identity: n^2+(n+5)^2 = ((2n+5)^2+25)/2 and 4a(a+5) = (2a+5)^2 - 25
for n in range(-50,50): assert 2*(n*n+(n+5)**2)==(2*n+5)**2+25
bad=[]; nontriv_when_composite=0; checked=0
for n in range(1,3001):
    T=n*(n+5); sols=[]
    for a in range(1,n+1):
        r=T-a*(a+5)
        if r<a*(a+5): break
        # b(b+5)=r, b>=a: b = (-5+sqrt(25+4r))/2
        d=25+4*r; s=math.isqrt(d)
        if s*s==d and (s-5)%2==0: sols.append((a,(s-5)//2))
    prime=sympy.isprime(n*n+(n+5)**2); checked+=1
    if prime and sols: bad.append((n,sols))
    if not prime and sols: nontriv_when_composite+=1
print('n<=3000 checked',checked,'primes with a positive solution:',bad[:5])
print('composite cases that do have a positive solution:',nontriv_when_composite)
# all integer solutions (a,b any integers) for prime cases n<=400: only trivial ones (one of a,b in {0,-5})
for n in [m for m in range(1,401) if sympy.isprime(m*m+(m+5)**2)]:
    N=2*n+5; q=(N*N+25)//2
    reps=[(A,B) for A in range(-N,N+1) for B in [math.isqrt(2*q-A*A)] if B*B==2*q-A*A and A%2 and B%2]
    assert sorted({(abs(A),abs(B)) for A,B in reps})==sorted({(N,5),(5,N)}), n
print('integer solutions for prime cases n<=400: only (2a+5,2b+5) = (+-N,+-5) up to order')
