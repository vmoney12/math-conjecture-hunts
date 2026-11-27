import gmpy2, sys
N = int(sys.argv[1])
# primality of n^2 + s^2 for all n <= N; pi(n) by simple sieve
pi = [0]*(N+1); c = 0
for n in range(N+1):
    if n >= 2 and gmpy2.is_prime(n): c += 1
    pi[n] = c
worst_hi = (0, 0); worst_lo = (9, 0); exc = []
for n in range(2, N+1):
    n2 = n*n
    an = sum(1 for s in range(1, n) if gmpy2.is_prime(n2 + s*s))
    r = an/pi[n]
    if r > 1 or r < 0.2: exc.append((n, an, pi[n]))
    if n > 10 and r > worst_hi[0]: worst_hi = (r, n)
    if r < worst_lo[0]: worst_lo = (r, n)
print('n <=', N, 'violations', exc[:20], 'max ratio (n>10)', worst_hi, 'min ratio', worst_lo)
