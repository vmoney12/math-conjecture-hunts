# A262995: $241{,}540$ is not $\pi(k(k+1)/2) + \pi(1 + m(m+1)/2)$

**Status as of Nov 26, 2026 (18:48 UTC):** counterexample to Zhi-Wei Sun's conjecture. Not posted anywhere.

The page (re-read fresh Nov 26, about 18:45 UTC) defines $a(n)$ as the number of ordered pairs $(k, m)$, $k, m > 0$, with
$$n = \pi\!\left(\tfrac{k(k+1)}{2}\right) + \pi\!\left(1 + \tfrac{m(m+1)}{2}\right),$$
and says: "Conjecture: a(n) > 0 for all n > 0." It was verified for $n \le 10^5$. No comment on the page says it was refuted.

## The counterexamples

$a(241{,}540) = 0$ and $a(350{,}366) = 0$. These are the only zeros for $n \le 10^9$.

Both terms only grow with $k$ and $m$, and both exceed $n = 241{,}540$ once $k, m \ge 2596$ ($\pi(2595 \cdot 2596/2) = 241{,}424$, $\pi(2596 \cdot 2597/2) = 241{,}602$), so trying every $k, m \le 2596$ is complete.

It misses by one on both sides. For example $k = 98$, $m = 2592$ give
$$\pi(4851) + \pi(3{,}360{,}529) = 650 + 240{,}889 = 241{,}539,$$
and $k = 157$, $m = 2587$ give $1480 + 240{,}061 = 241{,}541$. The neighbours $241{,}539$ and $241{,}541$ have 29 and 37 representations. For $350{,}366$ the neighbours have 17 and 10 (e.g. $k = 453$, $m = 3123$ give $9841 + 340{,}524 = 350{,}365$).

Up to $10^9$, $a(n) = 1$ for 15 values $n \ge 2$, the largest being $857{,}562{,}629$ (`tq1e9.out`).

## Checks

- `sg.c` (libprimesieve, cache-blocked count of all ordered pairs, `./sg T Q 1 1000000000`): every $n \le 10^9$, 3 min 55 s. Its first 30 terms match the page.
- `vt2.py` (separate code: plain Python sieve, no primesieve or PARI): 0 for both $n$, 29 and 37 for the neighbours of $241{,}540$; reproduces all 99 DATA terms on the page, and lists the zeros up to $4 \cdot 10^5$ as exactly $241{,}540$ and $350{,}366$.
- `c.gp` (PARI `primepi`): 0 for both $n$, 29 for $241{,}539$.
- Not checked in Lean.
