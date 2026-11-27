# Separate check (Python + gmpy2): tests each n^2 + s^2 with Miller-Rabin (50 rounds)
# and counts pi(n) with a plain sieve.  Usage: python3 verify2.py 512720 [more n]
import sys, gmpy2
def pi(n):
    s = bytearray([1]) * (n + 1); s[0] = s[1] = 0
    for p in range(2, int(n ** 0.5) + 1):
        if s[p]: s[p*p::p] = bytearray(len(range(p*p, n + 1, p)))
    return sum(s)
data = [0,1,1,1,2,2,1,3,1,4,2,1,4,3,3,3,4,3,4,6,2,4,5,3,7]
assert [sum(1 for s in range(1, n) if gmpy2.is_prime(n*n + s*s, 50)) for n in range(1, 26)] == data
for n in map(int, sys.argv[1:]):
    an = sum(1 for s in range(1, n) if gmpy2.is_prime(n*n + s*s, 50))
    pn = pi(n)
    print(f"n = {n}: a(n) = {an}, pi(n) = {pn}, a(n) > pi(n): {an > pn}")
