# A110408: N_j(n) = rev(n) written j times, then n (j >= 1).  x = 10^d, r = rev(n), c = x(r - n) + n:
#   (x - 1) N_j = r x^(j+1) - c ;  for q | x - 1:  N_j = r j + n (mod q).
# Search n (d digits, last digit 1,3,7,9, 3 does not divide n, not a palindrome) whose N_j are covered for all j.
import sys
from sympy import primerange, n_order
d = int(sys.argv[1]); L = int(sys.argv[2]); P = int(sys.argv[3])
x = 10**d
Q = []   # (q, order, dlog dict) for q not dividing x-1 with ord_q(x) | L
for q in primerange(7, P):
    if (x - 1) % q == 0 or q in (2, 5): continue
    o = n_order(x % q, q)
    if L % o: continue
    t, dl = 1, {}
    for k in range(o):
        dl[t] = k; t = t * x % q
    Q.append((q, o, dl))
QD = [q for q in primerange(3, 10**4) if (x - 1) % q == 0 and L % q == 0]
print('d', d, 'L', L, 'primes with ord | L:', len(Q), 'divisors of x-1 used:', QD, flush=True)
FULL = (1 << L) - 1
masks = {}
def mask(o, j0):
    key = (o, j0)
    if key not in masks:
        m = 0
        for j in range(j0, L, o): m |= 1 << j
        masks[key] = m
    return masks[key]
hits = 0
for n in range(10**(d - 1), x):
    if n % 10 not in (1, 3, 7, 9) or n % 3 == 0: continue
    s = str(n); r = int(s[::-1])
    if r == n: continue
    c = x * (r - n) + n
    cov = 0; used = []
    for q in QD:
        if r % q == 0: continue
        j0 = (-n * pow(r, -1, q)) % q
        cov |= mask(q, j0); used.append(q)
    for q, o, dl in Q:
        if r % q == 0:
            continue
        t = c * pow(r * x, -1, q) % q          # x^j = c / (r x)
        k = dl.get(t)
        if k is not None:
            mk = mask(o, k)
            if mk & ~cov:
                cov |= mk; used.append(q)
                if cov == FULL: break
    if cov == FULL:
        hits += 1
        print('HIT n =', n, 'rev', r, 'primes', used, flush=True)
        if hits >= 30: break
print('done d', d, 'hits', hits)
