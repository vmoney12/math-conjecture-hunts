# A263001: $a(51{,}156) = 1$, so "a(n) = 1 only for n = 1, 4, 6" fails

**Status as of Nov 26, 2026 (18:48 UTC):** counterexample to the second part of Zhi-Wei Sun's conjecture. Not posted anywhere.

The page (re-read fresh Nov 26, about 18:45 UTC) defines $a(n)$ as the number of ordered pairs $(k, m)$, $k, m > 0$, with
$$n = \pi(k(k+1)) + \pi\!\left(\tfrac{m(m+1)}{2}\right),$$
and says: "Conjecture: a(n) > 0 for all n > 2, and a(n) = 1 only for n = 1, 4, 6." It says this was verified for $n$ up to $10^5$. No comment on the page says it was refuted.

## The counterexample

$51{,}156$ has exactly one representation:
$$\pi(16 \cdot 17) + \pi(1119 \cdot 1120/2) = \pi(272) + \pi(626{,}640) = 58 + 51{,}098 = 51{,}156.$$
Its neighbours $51{,}155$ and $51{,}157$ have 12 and 16. This is inside the range the page says was checked, so the page's verification seems to have missed it.

Up to $10^9$ the other $n > 6$ with $a(n) = 1$ are $502{,}078$, $889{,}506$, $1{,}648{,}167$ and $217{,}073{,}438$ (`ot1e9.out`).

The first part, $a(n) > 0$ for $n > 2$, held for every $n \le 10^9$: the only zero is $n = 2$.

## Checks

- `sg.c` (libprimesieve, cache-blocked count of all ordered pairs, `./sg O T 1 1000000000`): every $n \le 10^9$, 2 min 57 s. Its first 30 terms match the page.
- `vt2.py` (separate code: plain Python sieve, no primesieve or PARI): exactly 1 for $51{,}156$, $502{,}078$, $889{,}506$, $1{,}648{,}167$; reproduces all 100 DATA terms on the page, and lists the $n \le 4 \cdot 10^5$ with $a(n) = 1$ as exactly $1, 4, 6, 51{,}156$.
- `c.gp` (PARI `primepi`): $a(51{,}156) = 1$, $a(502{,}078) = 1$; $\pi(272) = 58$, $\pi(626{,}640) = 51{,}098$.
- Not checked in Lean.
