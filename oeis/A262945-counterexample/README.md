# A262945 (Zhi-Wei Sun, 2015): a(n) = 1 also at 254702 and 283457

Status: Nov 27, 2026, 02:00 UTC. The OEIS page was read twice tonight (about 01:48 and 01:59 UTC); the second read found neither 254702 nor 283457 anywhere on the page, no comment beyond the original conjecture, and a b-file titled "Table of n, a(n) for n = 0..10000" (not opened). Nothing posted, nothing sent to the OEIS.

## The claim

$a(n)$ is the number of pairs $(x, y)$ with $x, y \ge 0$ such that $n - x^4 - 2y^2$ is a triangular number $k(k+1)/2$ or a pentagonal number $k(3k-1)/2$ ($k \ge 0$). The page's conjecture opens:

"Conjecture: a(n) > 0 for every n = 0,1,2,..., and a(n) = 1 only for the following 55 values of n:"

The list runs 0, 26, 27, 32, 41, ..., 30082, 35750 (all 55 copied into `t.c` and `v.py`). No range is attached.

## The counterexample (second part)

$$a(254702) = 1, \qquad a(283457) = 1,$$

and neither number is on the list. The single representations are

$$254702 = 21^4 + 2\cdot 28^2 + \tfrac{342\cdot 343}{2}, \qquad 283457 = 10^4 + 2\cdot 156^2 + \tfrac{670\cdot 671}{2}.$$

(Here $58653 = T(342)$ since $8\cdot 58653 + 1 = 685^2$, and $224785 = T(670)$ since $8\cdot 224785 + 1 = 1341^2$; neither is pentagonal.)

Up to $10^7$ these are the only two extra values: there are 57 values with $a(n) = 1$, the 55 listed and these two, and every listed value does have $a(n) = 1$. No $n \le 10^7$ has $a(n) = 0$, so the first part of the conjecture holds there. A run to $5\cdot 10^9$ (`r5e9.out`, finished 02:01 UTC) gives the same: no zeros, and exactly 57 values with $a(n) = 1$, the 55 listed plus 254702 and 283457.

## How it was checked

1. `t.c` (C, OpenMP): saturating counts of $2y^2 + t$ over the set of triangular and pentagonal numbers (duplicates removed, so each pair $(x, y)$ counts once, as in the page's Mathematica test), then shifts by $x^4$. Run `./t 10000000` (`r1e7.out`): reproduces a(0..40) from DATA and finds the two extra values.
2. `v.py` (Python): every triple $(x, y, t)$ counted directly to 400,000 (`v.out`): the same a(0..40), no zeros, 57 values with $a(n) = 1$, extra ones exactly 254702 and 283457.
3. `c.gp` (PARI/GP), the page's own test (8m+1 square, or 24m+1 = s^2 with s ≡ 5 mod 6), computed a(n) for every n in (35750, 300000] (`c.out`): $a(n) = 1$ exactly at 254702 and 283457.

The three programs share no code. The page's b-file stops at n = 10000, below both numbers.
