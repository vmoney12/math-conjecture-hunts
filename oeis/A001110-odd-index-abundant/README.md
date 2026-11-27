# A001110: Ianakiev's deficiency conjecture is false

**Status as of Nov 26, 2026 (01:58 UTC):** A001110 lists the square triangular numbers, $a(0) = 0$, $a(1) = 1$, $a(2) = 36$, $a(3) = 1225, \dots$ A comment by Ivan N. Ianakiev (Sep 30 2014) reads

> I conjecture that for $n = 2k+1$, $a(n)$ is deficient [true for $k$ up to 43 incl.].

A comment by Muniru A Asiru (Apr 13 2016) claims a proof. A comment by Scott M. Foltz (Nov 16 2026) says that argument does not cover all odd $n$, that $\sigma(a(n))/a(n) < 2$ holds for odd $n \le 121$, and that the conjecture "remains open beyond that range." (Ianakiev's other conjecture on the page, about $a(2^k)$, was already refuted by Clement Garrot on Aug 25 2026; that one is not part of this note.) No paper found mentions this conjecture.

## Counterexample

$$n = 51975 = 3^3\cdot 5^2\cdot 7\cdot 11 \quad (\text{odd, } k = 25987).$$

$a(51975)$ is an odd number with 79,578 digits, and

$$\frac{\sigma(a(51975))}{a(51975)} \;\ge\; 2.01561\ldots \;>\; 2,$$

so $a(51975)$ is abundant, not deficient. So is $a(n)$ for every odd multiple $n$ of 51975 (infinitely many counterexamples). Other odd indices that can be proved abundant the same way include 58905, 65835, 98175, 109725 and 135135.

## Proof

1. $a(n) = s_n^2$ with $s_n = $ A001109$(n)$: $s_0 = 0$, $s_1 = 1$, $s_{k+1} = 6s_k - s_{k-1}$. Also $s_n = P_{2n}/2$, where $P_k$ are the Pell numbers ($P_0 = 0$, $P_1 = 1$, $P_{k+1} = 2P_k + P_{k-1}$).
2. The Pell numbers form a strong divisibility sequence, so for an odd prime $p$, $p \mid s_n$ exactly when $r(p) \mid 2n$, where $r(p)$ is the least $k \ge 1$ with $p \mid P_k$. For example $r(5) = 3$, $r(7) = 6$, $r(13) = 7$, $r(29) = 5$, $r(41) = 10$, while $r(3) = 4$, so 3 never divides $s_n$ for odd $n$.
3. $\sigma(N)/N = \prod_{p^E \,\|\, N} (1 + p^{-1} + \dots + p^{-E})$, and every factor is $> 1$, so any partial product is a lower bound.
4. For $n = 51975$, the primes below $2\cdot 10^5$ dividing $s_n$ are 72 primes, starting $5^3, 7^2, 13^2, 23, 29, 31^2, 41, 53, 71, 109, 127, 149, 151, \dots$ (exponents in $s_n$; doubled in $a(n)$). Their partial product, computed exactly as a rational number, is $2.0156147641\ldots > 2$.
5. For an odd multiple $mn$: $P_{2n} \mid P_{2mn}$, so $s_n \mid s_{mn}$, the exponents of these primes do not drop, and the same bound holds.

The smallest odd index that is actually abundant may be below 51975, but this method can't show it: for every odd $n < 51975$ the bound from primes below $2\cdot 10^5$ is below 2 (largest: $n = 45045$, with $1.99214$, still $1.99214$ using all primes below $10^7$). Settling those would need the full factorization of $s_n$.

## Checks

- `verify.gp` (PARI/GP): checks the recurrence against the listed terms, computes $s_{51975}$ exactly by matrix power, takes the valuation of every prime below $2\cdot 10^5$, and multiplies the exact factors. Result: 72 primes, bound $2.01561476411964679\ldots$, greater than 2. It also checks the rank criterion of step 2 against direct division for every prime below 20000: 0 mismatches.
- `verify2.py` (Python + gmpy2, separate code): computes $s_n$ by its own matrix power, trial-divides by every prime below the given bound, and builds the bound with `Fraction`. `python3 verify2.py 51975 2e5` gives the same 72 primes and the same $2.0156147641\ldots$
- `rank.py` and `sieve.py` (the search): rank of apparition for every prime below $2\cdot 10^5$, then the bound for every odd $n \le 10^6$ by sieving.
- Not checked in Lean.

Run from this folder: `gp -q verify.gp` and `python3 verify2.py 51975 2e5`.
