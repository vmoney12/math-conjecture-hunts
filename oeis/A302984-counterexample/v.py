# Independent check for A302984: is n = x^2 + 2y^2 + 2^z + 5*2^w (x,y,z,w >= 0) possible?
# Method: x^2 + 2y^2 represents m >= 0 iff every prime p == 5 or 7 (mod 8) divides m to an even power
# (the form has discriminant -8 and class number 1). Factorization by sympy.
import sys
from sympy import factorint
from math import isqrt
def rep2(m):
    if m == 0: return True
    return all(e % 2 == 0 for p, e in factorint(m).items() if p % 8 in (5, 7))
def brute2(m):  # direct search, used only on small m to sanity-check rep2
    return any(isqrt(m - 2*y*y)**2 == m - 2*y*y for y in range(isqrt(m // 2) + 1))
def hits(n):
    h = 0; a = 1
    while a + 5 <= n:
        b = 5
        while a + b <= n:
            if rep2(n - a - b): h += 1
            b *= 2
        a *= 2
    return h
assert all(rep2(m) == brute2(m) for m in range(0, 5000)), "criterion check failed"
print("criterion agrees with direct search for m < 5000")
for n in map(int, sys.argv[1:]):
    print(n, "power pairs that work for n-1, n, n+1:", [hits(k) for k in (n - 1, n, n + 1)], flush=True)
