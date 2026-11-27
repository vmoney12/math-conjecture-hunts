# A114782: Murthy's conjecture is false

**Status as of Nov 26, 2026 (01:07 UTC):** A114782 is "Smallest prime of the form $10^k + \mathrm{prime}(n)$, $k \ge d$, the number of digits in prime(n). 0 if no such primes exist." Its only comment (entry by Amarnath Murthy, Nov 2005; terms by Joshua Zucker, May 2006, $n \le 62$) reads:

> Conjecture $a(n) = 0$ iff $\mathrm{prime}(n) + 1 \equiv 0 \pmod 3$.

The "if" half is clear: $10^k + p \equiv 1 + p \equiv 0 \pmod 3$. The page (read Nov 26) has no comment saying the "only if" half is proved or refuted, and it does not mention the number below.

## Counterexample

$p = 48247 = \mathrm{prime}(4966)$ has $p \equiv 1 \pmod 3$, so $p + 1 \not\equiv 0 \pmod 3$, but $10^k + p$ is composite for every $k \ge 0$. So $a(4966) = 0$.

## Proof (covering with period 6)

$48247 \equiv 1 \pmod{11}$, $\equiv -1 \pmod{37}$, $\equiv 4 \pmod{13}$ and $\equiv 3 \pmod 7$.

- $k$ odd: $10^k \equiv -1 \pmod{11}$, so $11 \mid 10^k + p$.
- $k \equiv 0 \pmod 3$: $10^k \equiv 1 \pmod{37}$, so $37 \mid 10^k + p$.
- $k \equiv 2 \pmod 6$: $10^k \equiv 100 \equiv 9 \pmod{13}$, so $13 \mid 10^k + p$.
- $k \equiv 4 \pmod 6$: $10^k \equiv 4 \pmod 7$, so $7 \mid 10^k + p$.

These cover every $k$, and $10^k + p > 37$, so each $10^k + p$ has a proper divisor.

The same four primes cover every $p$ in one residue class mod $3\cdot 7\cdot 11\cdot 13\cdot 37 = 111111$ (and in a few other classes from other choices), so by Dirichlet there are infinitely many such primes. The next primes $p \equiv 1 \pmod 3$ with a covering (not always by these four primes) are 56473, 135937, 149269 and 358159. 48247 is the smallest prime $p \equiv 1 \pmod 3$ below $2\cdot 10^7$ covered this way by primes with $\mathrm{ord}_{10}$ dividing 720.

## Related, and why this is easy

The covering is the base-10 Sierpiński one: since $k \mapsto -k$ permutes residues mod 6, the $j$ with $10^k + j$ always divisible by one of 7, 11, 13, 37 are exactly the $j$ with $j\cdot 10^k + 1$ always divisible by one of them, which is A243969 (it lists 48247 as a term). Nobody seems to have connected that to A114782's conjecture.

## Checks

- `verify.gp` (PARI/GP): $p$ is prime, $p \equiv 1 \pmod 3$, index 4966; each order divides 6; every class $k \bmod 6$ has a divisor; and every actual $10^k + p$ for $0 \le k \le 3000$ has one of the four divisors.
- `verify2.py` (Python + gmpy2): builds each number as a decimal string (1, zeros, then 48247) for $5 \le k \le 3000$ and tests it; also a probable-prime test finds no prime for $k \le 400$.
- Not checked in Lean.

Run from this folder: `gp -q verify.gp` and `python3 verify2.py 3000`.
