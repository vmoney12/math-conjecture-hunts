# Necessary condition for a provable zero: the class j = 0 (mod L) can never be covered by congruences
# (N_j = 1 mod every prime p not dividing x-1 there, and N_j = 10nj+1 = 1 mod p | x-1 when p | j),
# so it needs a binomial factorization of 10n*Y^k - c, i.e. 10n/c must be a k-th power in Q (k >= 2).
import sys
from fractions import Fraction
from sympy import integer_nthroot
N0 = int(sys.argv[1])
def is_kth(q, k):
    a, b = q.numerator, q.denominator
    return integer_nthroot(a, k)[1] and integer_nthroot(b, k)[1]
for n in range(1, N0):
    d = len(str(n)); c = 10*n - 10**d + 1
    q = Fraction(10*n, c)
    ks = [k for k in (2, 3, 5, 7, 11, 13) if is_kth(q, k)]
    if ks: print(n, 'c =', c, '10n/c =', q, 'k =', ks)
