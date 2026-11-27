# A262999: two new $n$ with $a(n) = 1$, at $n = 7{,}872{,}413$ and $n = 75{,}179{,}236$

**Status as of Nov 26, 2026 (09:40 UTC):** counterexample to the second half of Sun's conjecture. Not posted anywhere.

$a(n)$ is the number of ordered pairs $(k, m)$ with $k, m > 0$ and $n = \pi\big(k(k+1)/2\big) + \pi(m^2)$. The page (re-read fresh Nov 26, both views) says:

> Conjecture: a(n) > 0 for all n > 1, and a(n) = 1 only for n = 3, 5, 7, 35, 37, 217, 7439, 10381.

It says this was verified for $n \le 120000$ (Zhi-Wei Sun, Oct 07 2015). Nothing on the page mentions 7872413 or any later check.

## The counterexample

$a(7872413) = 1$. The only pair is $k = 15015$, $m = 4749$:
$$\pi\Big(\tfrac{15015\cdot15016}{2}\Big) + \pi(4749^2) = \pi(112{,}732{,}620) + \pi(22{,}553{,}001) = 6{,}450{,}605 + 1{,}421{,}808 = 7{,}872{,}413 .$$

Every pair has $\pi(T_k) \le n$ and $\pi(m^2) \le n$, which means $k \le 16688$ and $m \le 11800$, so the search over those ranges is complete.

The search to $10^9$ found one more: $a(75179236) = 1$, with only $k = 53948$, $m = 6517$:
$$\pi(1{,}455{,}220{,}326) + \pi(42{,}471{,}289) = 72{,}604{,}691 + 2{,}574{,}545 = 75{,}179{,}236 .$$

For $n \le 10^9$ those are the only two values beyond the page's list (plus 590, below). The first half of the conjecture, $a(n) > 0$ for $n > 1$, holds for every $n \le 10^9$; near $10^9$ the smallest $a(n)$ is 4 and the mean about 26.

## Where this sits

Two 2026 sources refuted Sun's sister conjectures of the same kind: Tom Adamczewski (arXiv:2608.11941, Epoch AI's "OEIS Open" paper) found $a(51156) = 1$ for A263001, and Neal Patel (patel.codes, Oct 2026) found $a(241540) = 0$ for A262995 and $a(15293) = 1$ for A263100. `sg.c` reproduces all three. Neither source mentions A262999 (the arXiv text past its first part was read only as a summary). Epoch's per-run results list is robots-blocked, so I couldn't check whether one of its runs touched A262999.

## A smaller slip on the page

The page's own EXAMPLE section has "a(590) = 1 since 590 = 58 + 532 = pi(23*24/2) + pi(62^2)", but 590 is missing from the conjecture's list. Both programs here agree that $a(590) = 1$. That looks like a typo in the comment, not a new finding.

## Checks

- `sb.c` (libprimesieve, cache-blocked count of all pairs): every $n \le 5\cdot10^7$ (`sb_5e7.out`) and every $n \le 10^9$ (`sb_1e9.out`). The $n > 1$ with $a(n) = 1$ are exactly the page's eight, plus 590 and 7872413. No $n > 1$ has $a(n) = 0$. The mean of $a(n)$ is about 22 near $5\cdot10^7$.
- `v2.py` (separate code: its own odd-only sieve to $1.41\cdot10^8$, no primesieve or PARI): finds the same unique pair for 7872413, and also gives $a = 1$ for the page's eight values and 590 (`v2.out`).
- `v3.py` (the same separate sieve, to $1.53\cdot10^9$) finds the same unique pair for 75179236 (`v3_75179236.out`).
- PARI's `primepi` and sympy's `primepi` both give $\pi(112732620) = 6450605$, $\pi(22553001) = 1421808$, $\pi(1455220326) = 72604691$ and $\pi(42471289) = 2574545$ (`pari_check.out`).
- `bf.py` (sympy, brute force) reproduces the page's DATA and the exception list to $n = 12000$, and `s.c` (unblocked) agrees with `sb.c` to $2\cdot10^5$.
- Not checked in Lean.
