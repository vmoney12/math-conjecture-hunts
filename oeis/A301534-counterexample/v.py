# Independent check for A301534: is prime p == 7 (mod 12) of the form x^2 + 3y^2 + 15*2^z (x,y,z >= 0)?
# Direct search: for each z, loop y and test whether p - 15*2^z - 3y^2 is a perfect square.
import sys
from math import isqrt
from sympy import isprime, nextprime
def count(p):
    c = 0; t = 15
    while t < p:
        m = p - t; y = 0
        while 3*y*y <= m:
            r = m - 3*y*y; x = isqrt(r)
            if x*x == r: c += 1
            y += 1
        t *= 2
    return c
first = []; p = 7
while len(first) < 30:
    if isprime(p): first.append(count(p))
    p += 12
print("first30:", first)
for p in map(int, sys.argv[1:]):
    # the nearest primes == 7 mod 12 on each side, for comparison
    lo = p - 12
    while not isprime(lo): lo -= 12
    hi = p + 12
    while not isprime(hi): hi += 12
    print(p, "prime:", isprime(p), " p mod 12:", p % 12, " reps:", count(p), " neighbours", lo, count(lo), hi, count(hi), flush=True)
