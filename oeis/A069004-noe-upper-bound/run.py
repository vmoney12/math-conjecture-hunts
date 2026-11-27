import numpy as np, gmpy2
from sympy import primepi
s = np.load('cand.npy')
out = open('run.out', 'w')
for n in map(int, s):
    n2 = n*n
    an = sum(1 for t in range(1, n) if gmpy2.is_prime(n2 + t*t))
    pn = int(primepi(n))
    out.write(f'{n} {an} {pn} {an/pn:.5f}{"  EXCEEDS" if an > pn else ""}\n'); out.flush()
