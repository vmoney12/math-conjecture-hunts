# A340881 and A370092: periodicity conjectures proved (A370092 for odd moduli)

**Status as of Nov 26, 2026 (09:10 UTC):** proofs, not counterexamples. Held for the morning update. Both pages were read earlier tonight and give no proof.

## A340881: purely periodic mod p, with period dividing 2(p − 1)

The page (offset 1) gives $a(n) = \sum_{k=0}^{n-1} 2^{k(k+1)/2}\prod_{j=k+1}^{n-1}(2^j - 1)$ and two unsigned conjectures:

1. For a prime $p$, $a(n) \bmod p$ is purely periodic, with minimal period dividing $2(p-1)$.
2. For composite $m$, $a(n) \bmod m$ is eventually periodic.

**Recurrence.** Peeling off the $k = n$ term gives
$$a(n+1) = (2^n - 1)\,a(n) + 2^{T(n)}, \qquad T(n) = n(n+1)/2 .$$
Setting $a(0) = 0$ makes this hold from $n = 0$. Because $2^0 - 1 = 0$, it gives $a(1) = 1$ whatever $a(0)$ is.

**Proof of 1.** For $p = 2$, every term is odd, since $a(n+1) \equiv a(n) \pmod 2$ for $n \ge 1$. So let $p$ be odd, $d = \operatorname{ord}_p 2$ and $L = 2(p-1)$. Write $c(i) = 2^i - 1$ and $e(i) = 2^{T(i)}$.

- $c(i + L) \equiv c(i)$, since $d \mid p - 1 \mid L$.
- $e(i + L) \equiv e(i)$, since $T(i + L) - T(i) = Li + L(L+1)/2 = (p-1)(2i + 2p - 1)$ is a multiple of $p - 1$.
- $c(i) \equiv 0 \pmod p$ exactly when $d \mid i$. At such an $i$, the recurrence gives $a(i+1) \equiv e(i)$, whatever $a(i)$ is.

Take $m \ge 1$ and let $i_0$ be the largest multiple of $d$ below $m$; it exists because $0$ is a multiple of $d$. Then $a(m)$ mod $p$ is obtained by starting from $a(i_0 + 1) \equiv e(i_0)$ and applying the recurrence with coefficients $c(i), e(i)$ for $i_0 < i < m$. Now $i_0 + L$ is the largest multiple of $d$ below $m + L$, and the coefficients repeat with period $L$. So the same steps give $a(m + L) \equiv a(m)$, for every $m \ge 1$. $\square$

**Proof of 2.** Take $m = q^e$ with $q$ an odd prime, and let $L'$ be the lcm of $\operatorname{ord}_{q^e} 2$ and $q^{e-1}(q-1)$. Then $c$ and $e$ are $L'$-periodic mod $q^e$; for $e$, $T(i + 2L') - T(i)$ is a multiple of $q^{e-1}(q-1)$, so use $2L'$. Any $e$ consecutive multiples of $d$ give a product of $c$ values divisible by $q^e$. So after a fixed number of steps the value forgets its start, and the same argument gives eventual periodicity. Mod $2^e$: for $n \ge e$, $c(n) \equiv -1$, and $e(n) \equiv 0$ once $T(n) \ge e$. So $a$ is eventually $\pm$ a constant with period 2. The Chinese remainder theorem finishes the proof. $\square$

**Check.** `a340881_check.py`: for every odd prime $p < 6000$, $a(n + 2(p-1)) \equiv a(n) \pmod p$ for $1 \le n < 8(p-1) + 10$; output `a340881_check.out`. The sequence mod 5 starts 1, 3, 2, 3, 4, 2, 3, 2, 1, 3, …, period 8.

## A370092: eventually periodic mod k, with period dividing φ(k)

The page defines $a(0) = 1$ and $a(n) = (-1)^n + \tfrac12\sum_{j=1}^n (1 - (-1)^j - (-2)^j)\binom nj a(n-j)$, with e.g.f. $2e^x/(1 + e^x + e^{2x} - e^{3x})$. Peter Bala (Feb 16, 2024): for $k > 2$, $a(n) \bmod k$ is eventually periodic with period dividing $\varphi(k)$.

**Proof for odd k.** Put $u = e^x - 1$. Then the e.g.f. is $f(u) = \dfrac{2(1+u)}{2 - 2u^2 - u^3} = \dfrac{1+u}{1 - u^2 - u^3/2} = \sum_j b_j u^j$. Each $b_j$ is a rational whose denominator is a power of 2 (at most $2^{\lfloor j/3\rfloor}$). Since $u^j = \sum_n j!\,S(n,j)\,x^n/n!$,
$$a(n) = \sum_{j} b_j\, j!\, S(n,j) = \sum_j b_j \sum_{i=0}^{j} (-1)^{j-i}\binom ji\, i^n .$$
For odd $k$, every $b_j$ is a $k$-adic integer. Also $b_j\, j!\, S(n,j) \equiv 0 \pmod k$ once $k \mid j!$, so mod $k$ only $j < J$ matters, for some fixed $J$. Each $i^n \bmod k$ is eventually periodic, with period dividing the Carmichael function $\lambda(k)$, and $\lambda(k) \mid \varphi(k)$. So $a(n) \bmod k$ is eventually periodic with period dividing $\varphi(k)$. $\square$

**Even k: checked, not proved.** `a370092_check.c` (exact recurrence mod k, Pascal rows mod k): for every $3 \le k \le 600$, $a(n + \varphi(k)) \equiv a(n)$ for all $1500 \le n \le 3000 - \varphi(k)$; output `a370092_check.out`. The minimal period mod 10 is 4, as on the page. The odd-$k$ argument breaks for even $k$, because the $b_j$ have 2-power denominators.

**Other checks.** The expansion reproduces the page's 12 data terms, and $b_j\, j!$ is an integer for $j \le 40$. Not checked in Lean.
