# Enumerate n (not a power of 10) with 10n = s^k and c = 10n - 10^d + 1 = t^k, for k = 2, 3, 5, d digits of n.
# Then (10^d - 1) N_j = 10n * 10^(dj) - c = (s * 10^(dj/k))^k - t^k whenever k | dj.
import sys
from sympy import integer_nthroot
D = int(sys.argv[1])
for k in (2, 3, 5, 7):
    for d in range(1, D + 1):
        lo = integer_nthroot(10**d, k)[0]
        s = (lo // 10) * 10
        while s**k < 10**(d + 1):
            if s and s**k >= 10**d:
                c = s**k - 10**d + 1
                t, ex = integer_nthroot(c, k)
                if ex:
                    n = s**k // 10
                    pw = (n == 10**(d - 1))
                    print(f"k={k} d={d} n={n} s={s} t={t}{' (power of 10)' if pw else ''}")
            s += 10
