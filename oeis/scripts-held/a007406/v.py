# A007406 checks with exact fractions (independent of w.c and kids.py).
from fractions import Fraction
from sympy import isprime, primerange, factorint
from math import gcd
def val(x, q):
    if x == 0: return 99
    c = 0; num, den = x.numerator, x.denominator
    while num % q == 0: num //= q; c += 1
    while den % q == 0: den //= q; c -= 1
    return c
N = 3000
H = [Fraction(0)]
for k in range(1, N+1): H.append(H[-1] + Fraction(1, k*k))
# (1) the conjecture directly: gcd(n, a(n-1)) = n for prime n > 3, 1 for composite n > 3
bad = [n for n in range(4, N+1) if gcd(n, H[n-1].numerator) != (n if isprime(n) else 1)]
print("(1) n <= %d failing the conjecture:" % N, bad)
# (2) 2 and 3 never divide a numerator
print("(2) some numerator divisible by 2 or 3:", any(H[m].numerator % 2 == 0 or H[m].numerator % 3 == 0 for m in range(1, N+1)))
# (3) the reduction: for prime q >= 5 and n = q(M+1), q | a(n-1) iff v_q(H_M) >= 3
mism = 0
for q in primerange(5, 60):
    for M in range(0, N//q):
        n = q*(M+1)
        if (H[n-1].numerator % q == 0) != (val(H[M], q) >= 3): mism += 1
print("(3) mismatches of the reduction:", mism)
# (4) nodes M0 < q with q^2 | H_M0, for q < 300, to compare with w.c
nodes = [(q, M) for q in primerange(5, 300) for M in range(1, q) if val(H[M], q) >= 2]
print("(4) nodes for q < 300:", nodes)
