# Second path: compute a(n) = s_n^2 exactly (s_n = A001109(n), s_{k+1} = 6 s_k - s_{k-1}), trial-divide s_n by all primes
# below B, and get an exact rational lower bound for sigma(a(n))/a(n).
import sys, gmpy2
from fractions import Fraction
from sympy import primerange
n = int(sys.argv[1]); B = int(float(sys.argv[2]))
def s(n):
    # [[6,-1],[1,0]]^n applied to (s1, s0) = (1, 0): s_n = M^(n-1)[0][0]
    def mm(A, C):
        return ((A[0]*C[0] + A[1]*C[2], A[0]*C[1] + A[1]*C[3], A[2]*C[0] + A[3]*C[2], A[2]*C[1] + A[3]*C[3]))
    R = (gmpy2.mpz(1), gmpy2.mpz(0), gmpy2.mpz(0), gmpy2.mpz(1)); M = (gmpy2.mpz(6), gmpy2.mpz(-1), gmpy2.mpz(1), gmpy2.mpz(0))
    k = n - 1
    while k:
        if k & 1: R = mm(R, M)
        M = mm(M, M); k >>= 1
    return R[0]
assert [s(k)**2 for k in range(1, 6)] == [1, 36, 1225, 41616, 1413721]
sn = s(n); a = sn * sn
print('n', n, 'a(n) digits', len(str(a)) if n < 20000 else gmpy2.num_digits(a, 10), 'a(n) odd:', a % 2 == 1)
lb = Fraction(1); fac = []
for p in primerange(2, B):
    if sn % p == 0:
        e = 0; t = sn
        while t % p == 0: t //= p; e += 1
        E = 2 * e  # exponent in a(n) = s_n^2
        lb *= Fraction(p**(E + 1) - 1, (p - 1) * p**E)
        fac.append((p, E))
print('primes below', B, 'dividing a(n) (prime, exponent in a(n)):', fac)
print('exact lower bound sigma(a)/a >=', float(lb), ' > 2:', lb > 2)
