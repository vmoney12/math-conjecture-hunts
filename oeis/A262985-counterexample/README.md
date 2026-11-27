# A262985 (Zhi-Wei Sun, 2015): a counterexample to its conjecture

Status: Nov 26, 2026, 21:15 UTC. The page was read at about 21:13 UTC (revision stamp "#15 Jan 01 2023"; site footer "Last modified November 26 16:11 EST 2026"). It still says the conjecture is verified for n up to 1.3·10^8, and no line mentions a counterexample or the number 4,570,188,846. A web search for the number found nothing related. Nothing posted, nothing sent to the OEIS.

## The claim

a(n) is the number of ordered ways to write

$$n = 2^x + \varphi(y^2) + \frac{z(z+1)}{2}, \qquad x, y, z \ge 1,$$

where $\varphi$ is Euler's totient, so $\varphi(y^2) = y\,\varphi(y)$.

Conjecture (OEIS COMMENTS): a(n) > 0 for all n > 3. Verified on the page for n up to 1.3·10^8.

## The counterexample

$$n = 4{,}570{,}188{,}846 = 2\cdot 3\cdot 17\cdot 1399\cdot 32027 .$$

For every $x \ge 1$ with $2^x < n$ (x = 1..32) and every $y \ge 1$ with $2^x + y\varphi(y) < n$ (92,275 values of $y\varphi(y)$ below n), the remainder $t = n - 2^x - y\varphi(y)$ is not a triangular number ($8t + 1$ is never a square). So a(4570188846) = 0. It is the only n in 1.3·10^8..10^10 with no representation.

The neighbours have many: a(n − 3) = 39, a(n − 2) = 66, a(n − 1) = 52, a(n + 1) = 76, a(n + 2) = 80, a(n + 3) = 30.

The bound on y: $\varphi(y) \ge \sqrt{y/2}$ for every y, so $y\varphi(y) \ge n$ once $y \ge (\sqrt 2\, n)^{2/3}$, about 3.47·10^6. All checks below go past that bound.

## How it was checked

1. `v.c` (C, OpenMP): sieve of $\varphi$, bitset of all $y\varphi(y) + z(z+1)/2 \le N$, then for each n tests $n - 2^x$ for x = 1, 2, .... Reproduces the page's first 30 terms and its range (no zero up to 1.3·10^8). Runs: `v_13e7_1e9.out` (no zero), `v_1e9_1e10.out` (one zero, at 4,570,188,846; every other n needed at most 32 powers of 2).
2. `v.py` (Python): its own sieve of $\varphi$ (spot-checked against `sympy.totient`), then loops over x and y and tests $8t + 1$ with `math.isqrt`. Result: a(n) = 0 (`v.out`), with the neighbour counts above.
3. `c.gp` (PARI/GP): set of $y\cdot$`eulerphi`$(y)$ values, then loops over x and z and looks up $n - 2^x - z(z+1)/2$ in the set. Result: a(n) = 0, and it reproduces the page's first 30 terms (`c.out`).

The three methods share no code, and the Python and PARI checks loop over different pairs of variables.
