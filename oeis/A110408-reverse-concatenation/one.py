# least j in [1, J] with N_j(n) a probable prime; prefilter by gcd with the product of primes < 2e5
import sys, gmpy2
from sympy import primerange
sys.set_int_max_str_digits(0)
n = int(sys.argv[1]); J = int(sys.argv[2]); s = str(n); r = s[::-1]
PR = gmpy2.mpz(1)
for p in primerange(3, 200000): PR *= p
tested = 0
for j in range(1, J + 1):
    N = gmpy2.mpz(r * j + s)
    if gmpy2.gcd(N, PR) != 1: continue
    tested += 1
    if gmpy2.is_prime(N, 10):
        print(n, 'probable prime at j =', j, flush=True); break
    if j % 100 == 0: print(n, 'passed j =', j, 'tested', tested, flush=True)
else:
    print(n, 'none for j <=', J, '(tested', tested, 'survivors)', flush=True)
