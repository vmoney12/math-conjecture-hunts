# A232398 (Zhi-Wei Sun, 2013): a counterexample to its "no odd n" remark

Status: Nov 26, 2026, 23:26 UTC (odd cases to $10^9$ added 23:43 UTC). The page was read twice today, both times between 23:15 and 23:25 UTC; the second read found no mention of 39529 or 7,565,047. A web search for 39529 with this sequence found nothing related. Nothing posted, nothing sent to the OEIS.

## The claim

$a(n)$ counts the pairs $(k, m)$ with $0 < k \le m$ such that

$$n = p + (2^k - k) + (2^m - m), \qquad p \text{ prime}.$$

COMMENTS on the page:

- "Conjecture: a(n) > 0 for all n > 3." Verified to $2\cdot 10^8$; Qing-Hu Hou checked it to $10^{10}$ (Dec 08 2013).
- In the same unsigned paragraph as the $2\cdot 10^8$ check: "It seems that a(n) = 1 for no odd n." No range is attached to this sentence. Sun's b-file covers n = 1..10000.

The main conjecture is not touched here. The remark is what fails.

## The counterexample

$$a(39529) = 1.$$

There are 117 pairs $(k, m)$ with $(2^k - k) + (2^m - m) \le 39527$. Exactly one leaves a prime:

$$39529 = 37501 + 2\,(2^{10} - 10), \qquad 37501 \text{ prime}.$$

For the other 116 pairs, $39529 - (2^k - k) - (2^m - m)$ is composite (each with its least prime factor in `pairs.txt`). 39529 is odd, so the remark fails. It is the only odd $n \le 10^5$ with $a(n) = 1$.

The next one is $n = 7{,}565{,}047$: of its 252 pairs only $(k, m) = (8, 22)$ works, giving the prime $7{,}565{,}047 - (2^8 - 8) - (2^{22} - 22) = 3{,}370{,}517$. Up to $10^7$ these are the only two odd $n$ with $a(n) = 1$. Up to $10^9$ there are five:

| $n$ | the one pair $(k, m)$ | prime left |
|---|---|---|
| 39,529 | (10, 10) | 37,501 |
| 7,565,047 | (8, 22) | 3,370,517 |
| 16,705,597 | (12, 18) | 16,439,387 |
| 132,736,885 | (2, 12) | 132,732,799 |
| 326,308,483 | (15, 25) | 292,721,323 |

Found by `t.c` (`./t 1 4 1000000000 2`, `f1_1e9.out`: no $n > 3$ with $a(n) = 0$ either, so the main conjecture holds to $10^9$ here); each one rechecked from the definition in PARI (`v2.gp`, `v2.out`). (Even $n$ with $a(n) = 1$ are common, ten of them below 40,000, so the remark is about odd $n$ only.)

## How it was checked

1. `b.py` (Python): sieve of primes to 40,000, then adds every pair sum directly. Reproduces the page's first 40 terms; finds no $n > 3$ with $a(n) = 0$ and exactly one odd $n$ with $a(n) = 1$, namely 39529 (`b.out`).
2. `t.c` (C, OpenMP): segmented prime sieve per block of n, then pair sums in increasing order, with Miller-Rabin for anything outside the window. Run `./t 1 4 10000000 2` (`t_1e7.out`): odd $n$ with exactly one representation are 39529 and 7,565,047; no zeros.
3. `c.gp` (PARI/GP): $a(n)$ straight from the definition with `isprime`. Reproduces the first 40 terms, gives $a(39529) = a(7565047) = 1$, and lists 39529 as the only odd $n \le 100{,}001$ with $a(n) = 1$ (`c.out`).
4. `pairs.txt` (Python with sympy): every pair for both numbers, with the prime or the least factor.

The three counting methods share no code.

## Also run

`t.c` reproduces the page's second guess (n = p + (2^k + k) + (2^m + m), k, m ≥ 0, fails only at 1,361,802) up to 3·10^6. It also holds to $10^{10}$: 1,361,802 is the only zero (`f2_1e9.out`, then `f2_1e10.out` for $10^9 < n \le 10^{10}$, finished Nov 27 00:07 UTC).
