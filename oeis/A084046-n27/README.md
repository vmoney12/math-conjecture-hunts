# A084046: the zero conjecture is false ($n = 27$)

**Status as of Nov 26, 2026 (06:07 UTC):** A084046 (Amarnath Murthy and Meenakshi Srikanth, May 2003; more terms by Ray Chandler, Jun 2003) is "Smallest prime p such that p + n is an n-th power, or 0 if no such number exists. I.e., smallest prime of the form k^n - n." The page (read Nov 26) has 17 terms, zeros at $n = 4$ and $n = 16$, no b-file, and one comment, unsigned:

> a(4n^2) = 0. Conjecture: if a(k) = 0 then k is an even square.

The page has nothing on $n = 27$ or on factoring $x^n - n$. Epoch AI's "OEIS Open" benchmark lists this conjecture as unsolved. A web search found nothing else.

## Counterexample

$a(27) = 0$, and 27 is not a square.

### Proof

$$m^{27} - 27 = (m^9)^3 - 3^3 = (m^9 - 3)(m^{18} + 3m^9 + 9).$$
For $m \ge 2$ both factors are greater than 1 (the first is at least $2^9 - 3 = 509$), so $m^{27} - 27$ is composite. For $m \le 1$, $m^{27} - 27 \le -26$. So no prime $p$ has $p + 27$ a 27th power. $\square$

27 is the smallest counterexample: every $n \le 26$ other than 4 and 16 has a prime of the form $m^n - n$ (the page's terms for $n \le 17$, recomputed, and a direct search for $18 \le n \le 26$).

## More counterexamples

By Capelli's theorem, $x^n - n$ is reducible exactly when $n = b^p$ for a prime $p \mid n$ (the other case, $n = -4c^4$, can't happen for $n > 0$). Then $m^{n/p} - b$ divides $m^n - n$, and $m^{n/p} - b \ge 2^{b} - b \ge 2$ for $m \ge 2$, so $a(n) = 0$. With $p = 2$ this is the page's $a(4n^2) = 0$. With odd $p$ it gives zeros that are not even squares: $27, 216, 729, 1728, 3125, \dots$ ($n = b^p$, $p$ odd, $p \mid b$). Below 1000 the reducible cases are 4, 16, 27, 36, 64, 100, 144, 196, 216, 256, 324, 400, 484, 576, 676, 729, 784, 900, and the three that aren't even squares are 27, 216 and 729.

A corrected conjecture would be: $a(n) = 0$ iff $n$ is a $p$th power for some prime $p$ dividing $n$. The "if" part is proved above. The "only if" part (no zeros from covering congruences) is still open, and we didn't test it.

## Checks

- `verify.gp` (PARI/GP): recomputes the page's terms for $n \le 17$, factors $x^{27} - 27$, checks that $m^9 - 3$ is a proper divisor of $m^{27} - 27$ for $2 \le m \le 10^5$, finds the least prime for $18 \le n \le 30$ (none for $n = 27$, as expected), and lists the reducible $n \le 1000$.
- `check.py` (Python with sympy and gmpy2, separate code): factors $x^{27} - 27$ with sympy, checks the factorization and both factors $> 1$ by exact division for $2 \le m \le 10^4$, and recomputes the page's terms for $n \le 17$.
- Not checked in Lean (Lean isn't installed here). The proof is one line of algebra.

Run from this folder: `gp -q verify.gp` and `python3 check.py 10000`.
