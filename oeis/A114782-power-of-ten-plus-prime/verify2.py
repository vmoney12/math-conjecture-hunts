# Check 2 (Python): build 10^k + 48247 as a decimal string ("1", zeros, then the digits of p), k >= 5, and test it.
import gmpy2, sys
p = 48247; s = str(p); Q = [7, 11, 13, 37]
K = int(sys.argv[1]) if len(sys.argv) > 1 else 3000
bad = [k for k in range(len(s), K + 1) if not any(gmpy2.mpz('1' + '0' * (k - len(s)) + s) % q == 0 for q in Q)]
# also confirm by a probable-prime test that none of the first 400 is prime
prp = [k for k in range(len(s), 401) if gmpy2.is_prime(10**k + p)]
print('k =', len(s), '..', K, 'without a divisor in', Q, ':', bad, '; probable primes for k <= 400:', prp)
