# Covering search for one n (A110408 setup), L given; includes primes up to P and q | x-1 when q | L.
import sys
from sympy import primerange, n_order, divisors
n = int(sys.argv[1]); L = int(sys.argv[2]); P = int(sys.argv[3])
s = str(n); d = len(s); x = 10**d; r = int(s[::-1]); c = x * (r - n) + n
cov = {}
for q in primerange(3, P):
    if q == 5: continue
    if (x - 1) % q == 0:
        if L % q or r % q == 0: continue
        j0 = (-n * pow(r, -1, q)) % q
        for j in range(j0, L, q): cov.setdefault(j, q)
        continue
    o = n_order(x % q, q)
    if L % o: continue
    for k in range(o):
        if (r * pow(x, k + 1, q) - c) % q == 0:
            for j in range(k, L, o): cov.setdefault(j, q)
miss = [j for j in range(L) if j not in cov]
print(n, 'L', L, 'uncovered', len(miss), miss[:10], 'primes', sorted(set(cov.values()))[:25])
