# A301534 (Zhi-Wei Sun, Apr 16 2018): counterexamples to its conjecture

Status: Nov 26, 2026 (20:22 UTC; search to $5\cdot 10^{10}$ finished at 20:16 UTC). A current copy of the page was read at about 20:15 UTC (footer "Last modified November 26 15:12 EST 2026"). It states the conjecture as open, verified for primes 7 < p < 8·10^9, with no comment reporting a counterexample.

## The claim

a(n) counts representations of the n-th prime $p \equiv 7 \pmod{12}$ as $p = x^2 + 3y^2 + 15\cdot 2^z$ with $x, y, z \ge 0$.

Conjecture (OEIS COMMENTS): a(n) > 0 for all n > 1, i.e. every prime $p > 7$ with $p \equiv 7 \pmod{12}$ has this form. Verified on the page for $7 < p < 8\cdot 10^9$.

## The counterexamples

| p | prime | p mod 12 | z values tried | representations |
|---|---|---|---|---|
| 28,662,666,283 | yes | 7 | 31 (all $15\cdot 2^z < p$) | 0 |
| 34,777,306,483 | yes | 7 | 32 | 0 |
| 43,394,007,823 | yes | 7 | 32 | 0 |
| 44,172,408,919 | yes | 7 | 32 | 0 |
| 46,796,931,343 | yes | 7 | 32 | 0 |

These five are the only failures among the 437,968,907 primes $p \equiv 7 \pmod{12}$ with $8\cdot 10^9 < p \le 5\cdot 10^{10}$. Nearby primes $\equiv 7 \pmod{12}$ all work, typically with 10 to 40 representations.

## How it was checked

1. `q.c` (C, OpenMP): bitset of odd $x^2 + 3y^2$, a segmented prime sieve, and for each prime the values $p - 15\cdot 2^z$ for $z \ge 1$; any prime with no hit is then checked at z = 0 by direct search. Run: `./q 8000000000 50000000000`. It reproduces the page's first 30 terms.
2. `v.py` (Python, sympy for primality): direct search over z and y with `isqrt`; reproduces the first 30 terms; 0 representations for all five primes (`v2.out` for the last three).
3. `c.gp` (PARI/GP): `isprime`, and each $p - 15\cdot 2^z$ tested with PARI's binary-form solver `qfbsolve(Qfb(1,0,3), m, 3)`; no z works for any of the five, while five nearby primes of each all work (`c2.gp`, `c2.out` for the last three).

Nothing posted, nothing sent to the OEIS.
