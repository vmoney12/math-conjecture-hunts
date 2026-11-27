# Least j >= 1 with N_j(n) = rev(n) written j times then n a probable prime, for the n the conjecture says are nonzero.
import sys, gmpy2
sys.set_int_max_str_digits(0)
J = int(sys.argv[1])
# check the page's terms first
page = {13: 3131313131313131313113, 17: 71717117, 19: 9191919191919119, 23: 32323223, 29: 9292929292929292929229, 31: 13131331}
for n, v in page.items():
    r = str(n)[::-1]
    j = next(j for j in range(1, 200) if gmpy2.is_prime(int(r * j + str(n)), 25))
    assert int(r * j + str(n)) == v, n
print('page terms for n = 13..31 reproduced')
for n in range(1, 119):
    s = str(n)
    if n % 10 not in (1, 3, 7, 9) or n % 3 == 0 or s == s[::-1]: continue
    r = s[::-1]
    j = next((j for j in range(1, J + 1) if gmpy2.is_prime(int(r * j + s), 15)), None)
    print(n, j, flush=True)
