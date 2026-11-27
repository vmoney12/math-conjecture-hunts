# Second code path for A087403: build N_j as a decimal string (n written j times, then the digit 1),
# and find an explicit proper factor by the argument in README.md, for j = 1..J.
# Usage: python3 verify2.py J
import sys, gmpy2
from math import gcd
sys.set_int_max_str_digits(0)
J = int(sys.argv[1])
for j in range(1, J + 1):
    N = int("360" * j + "1")
    f = 13 if j % 2 else gcd(60 * 10**(3 * (j // 2)) - 51, N)
    assert N % f == 0 and 1 < f < N, ("360", j)
    N = int("1010" * j + "1")
    f = (10**(2 * j + 1) - 1) // 9
    assert N % f == 0 and 1 < f < N, ("1010", j)
    N = int("104040" * j + "1")
    f = gcd(1020 * 10**(3 * j) - 201, N)
    assert 1 < f < N, ("104040", j)
for j in range(1, 301):
    assert not gmpy2.is_prime(int("360" * j + "1"), 25)
print(f"n = 360, 1010, 104040: every N_j for j = 1..{J} has a proper factor; for n = 360 no probable prime with j <= 300")
