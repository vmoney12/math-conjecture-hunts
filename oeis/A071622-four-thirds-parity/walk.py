# A071622 via the exact recurrence 4^k = q*3^k + r (0 <= r < 3^k); stats for n <= N.
import sys, math, gmpy2
from gmpy2 import mpz
N = int(sys.argv[1])
q, r, p3 = mpz(1), mpz(1), mpz(3)
a = 0; nviol = 0; first = None; firstneg = None; mn = (10**9, 0)
for k in range(1, N + 1):
    if k > 1:
        m, e = gmpy2.f_divmod(4 * q, 3)
        s = e * p3 + 4 * r
        p3 = 3 * p3
        if s >= p3: q = m + 1; r = s - p3
        else: q = m; r = s
    a += 1 if (q & 1) else -1
    if k > 2300:
        if a <= math.log(k) ** 2:
            nviol += 1
            if first is None: first = (k, a)
        if a <= 0 and firstneg is None: firstneg = (k, a)
        if a < mn[0]: mn = (a, k)
assert q == 4**N // 3**N and r == 4**N % 3**N   # end-to-end check of the recurrence
print('N', N, 'a(N)', a, 'first violation', first, 'first a<=0', firstneg, 'min a', mn, 'n in (2300, N] with a(n) <= log(n)^2:', nviol)
