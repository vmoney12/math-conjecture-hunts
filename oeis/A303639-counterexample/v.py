# Independent check for A303639: n = a^2 + b^2 + C(2c+1,c) + C(2d+1,d), a <= b, c <= d, all >= 0.
# m is a sum of two squares iff every prime p == 3 (mod 4) divides m to an even power (sympy factorint).
import sys
from math import comb, isqrt
from sympy import factorint
def s2(m):
    if m < 0: return False
    if m == 0: return True
    return all(e % 2 == 0 for p, e in factorint(m).items() if p % 4 == 3)
def r2count(m):  # number of (a,b), 0 <= a <= b, a^2+b^2 = m  (brute force, small m only)
    c = 0
    for a in range(isqrt(m // 2) + 1):
        r = m - a*a; b = isqrt(r)
        if b*b == r and a <= b: c += 1
    return c
T = []
c = 0
while comb(2*c+1, c) <= 10**11:
    T.append(comb(2*c+1, c)); c += 1
def count(n):
    tot = 0
    for i in range(len(T)):
        for j in range(i, len(T)):
            m = n - T[i] - T[j]
            if m < 0: continue
            tot += r2count(m) if m < 10**6 else (1 if s2(m) else 0)
    return tot
def exists(n):
    hits = 0; tried = 0
    for i in range(len(T)):
        for j in range(i, len(T)):
            m = n - T[i] - T[j]
            if m < 0: continue
            tried += 1
            if s2(m): hits += 1
    return hits, tried
print("first30:", [count(n) for n in range(1, 31)])
for n in map(int, sys.argv[1:]):
    h, t = exists(n)
    print(n, "pairs tried:", t, " pairs with n - s a sum of two squares:", h, flush=True)
    for d in (-1, 1, -2, 2, 4):
        h2, t2 = exists(n + d)
        print("   neighbour", n + d, "pairs that work:", h2)
