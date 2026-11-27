# Second code path for A110408 (n = 119): build N_j as a decimal string ("911" j times, then "119") and test
# the divisors 11 (odd j) and 7 (even j) for j = 1..J; also confirm no probable prime for j <= 300.
import sys, gmpy2
sys.set_int_max_str_digits(0)
J = int(sys.argv[1])
for j in range(1, J + 1):
    N = int("911" * j + "119")
    assert N % (11 if j % 2 else 7) == 0 and N > 11, j
    if j <= 300: assert not gmpy2.is_prime(N, 25), j
print(f"n = 119: 11 divides N_j for odd j and 7 for even j, j = 1..{J}; no probable prime for j <= 300")
