# For odd d with 10n = s^2 and c = t^2, even j factor as a difference of squares.
# Look for a covering of the odd j: primes p not dividing 10(x-1), ord_p(x) | L, with p | N_r for residues r.
import sys
from sympy import primerange, n_order
n = int(sys.argv[1]); L = int(sys.argv[2]); P = int(sys.argv[3])
d = len(str(n)); x = 10**d; c = 10*n - x + 1
cov = {}
for p in primerange(3, P):
    if p == 5 or (x - 1) % p == 0: continue
    o = n_order(x % p, p)
    if L % o: continue
    inv = pow(x - 1, -1, p)
    for r in range(o):
        if (10*n*pow(x, r, p) - c) * inv % p == 0:
            for j in range(r, L, o):
                cov.setdefault(j, p)
odd = [j for j in range(1, L, 2)]
miss = [j for j in odd if j not in cov]
print(n, 'L =', L, 'odd residues uncovered:', len(miss), miss[:10])
print('primes used:', sorted(set(cov[j] for j in odd if j in cov)))
