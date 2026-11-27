# Check each witness family of A268597 by direct computation, and compare with brute force for small n.
from sympy import totient, isprime, factorint
def wit(n):
    if n == 0: return 1
    if n % 2 == 0:
        if isprime(n+1): return (n+1)**2
        E = n+2
        for p in range(3, E//2):
            if isprime(p) and isprime(E-p) and (p-2)*(E-p-2) > 1: return p*(E-p)
        return None
    m = n+1; b = 0
    while m % 2 == 0: m //= 2; b += 1
    if m == 1: return 2**(b+1)
    f = factorint(m)
    if len(f) == 1:
        (p, j), = f.items(); return 2**b * p**(j+1)
    E = m+1
    for p in range(5, E//2):
        if isprime(p) and isprime(E-p) and p < E-p: return 2**b * p * (E-p)
    return None
bad = 0
for n in range(0, 20001):
    x = wit(n)
    if x is None or (x-1) % totient(x) != n: bad += 1; print("witness fails", n, x)
print("witness checks n <= 20000, failures:", bad)
# brute force smallest x for n < 40 against the page's data
data = [1, 4, 9, 8, 25, 18, 15, 16, 21, 50, 35, 36, 33, 98, 39, 32, 65, 54, 51, 100, 45, 70, 95, 72, 69, 338, 63, 196, 161, 110]
bf = []
for n in range(30):
    x = 1
    while (x-1) % totient(x) != n: x += 1
    bf.append(x)
print("brute force matches data:", bf == data)
