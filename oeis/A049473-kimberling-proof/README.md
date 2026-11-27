# A049473: Kimberling's conjecture is true (proof)

**Status as of Nov 26, 2026 (07:05 UTC):** A049473 is $a(n) = \operatorname{round}(n/\sqrt2)$, offset 0. Clark Kimberling (Oct 5, 2014) wrote:

> Let s(n) = zeta(3) - Sum_{k=1..n} 1/k^3. Conjecture: for n >= 1, s(a(n)) < 1/n^2 < s(a(n)-1), and the difference sequence of A049473 consists solely of 0's and 1's, in positions given by the nonhomogeneous Beatty sequences A001954 and A001953, respectively.

The page (re-read fresh Nov 26) gives no proof or search bound. (Epoch's summary of this conjecture names the golden ratio instead of these Beatty sequences; that's a slip in the summary, not on the page.) Both parts are proved below. This is a proof, not a counterexample.

Write $s(M) = \sum_{k > M} k^{-3}$ and $R = a(n)$, $x = n/\sqrt2$. Since $x$ is irrational, $R - \tfrac12 < x < R + \tfrac12$.

## Part 1: $s(R) < 1/n^2 < s(R-1)$

**Two telescoping bounds.** For a function $G$ with $G(x) \to 0$, $\sum_{k > M} [G(k - \tfrac12) - G(k + \tfrac12)] = G(M + \tfrac12)$.

- With $G_0(x) = \dfrac{1}{2x^2}$: $G_0(k-\tfrac12) - G_0(k+\tfrac12) = \dfrac{k}{(k^2 - \frac14)^2} > k^{-3}$ for $k \ge 1$. Hence $s(M) < \dfrac{1}{2(M+\frac12)^2}$ for $M \ge 0$.
- With $G(x) = \dfrac{1}{2x^2} - \dfrac{1}{8x^4} + \dfrac{1}{24x^6}$: $k^{-3} - [G(k-\tfrac12) - G(k+\tfrac12)] = \dfrac{3}{16k^7} - \dfrac{5}{24k^9} + \cdots$, and this rational function is positive for all $k > 1.587$ (its numerator's largest real root). Hence $s(M) > G(M + \tfrac12)$ for $M \ge 1$.

**Left inequality.** $s(R) < \dfrac{1}{2(R+\frac12)^2} < \dfrac{1}{2x^2} = \dfrac{1}{n^2}$, because $x < R + \tfrac12$.

**Right inequality.** Let $m = 2R - 1$ (odd) and $h = R - \tfrac12 = m/2$, so $x = h + \varepsilon$ with $0 < \varepsilon < 1$. Then
$$j := 2n^2 - m^2 = (n\sqrt2 - m)(n\sqrt2 + m) = 2\varepsilon\,(n\sqrt2 + m) > 0 .$$
As $m$ is odd, $m^2 \equiv 1$ and $2n^2 \equiv 0$ or $2 \pmod 8$, so $j \equiv 1$ or $7 \pmod 8$: either $j = 1$ or $j \ge 7$. For $n \ge 3$ we have $R \ge 2$, so $M = R - 1 \ge 1$ and $s(R-1) > G(h)$.

- *$j = 1$ (the Pell case, $m^2 - 2n^2 = -1$: $n = 1, 5, 29, 169, 985, \dots$).* Here $1/n^2 = 2/(m^2+1)$ and $G(m/2) - \dfrac{2}{m^2+1} = \dfrac{2}{3m^6} + \dfrac{2}{m^8} + \cdots$, a rational function with no real root for $m \ge 3$, so it is positive. Hence $s(R-1) > G(h) > 1/n^2$.
- *$j \ge 7$.* Since $n\sqrt2 = m + 2\varepsilon < m + 2$, we get $n\sqrt2 + m < 4h + 2$ and $\varepsilon = \dfrac{j}{2(n\sqrt2+m)} > \dfrac{7}{8h+4}$. The rational function $G(h) - \dfrac{1}{2(h + 7/(8h+4))^2}$ has no real root for $h \ge \tfrac32$ and is positive there. So $s(R-1) > G(h) > \dfrac{1}{2(h+\varepsilon)^2} = \dfrac{1}{n^2}$.

For $n = 1, 2$: $R = 1$, $s(0) = \zeta(3) > 1$ and $s(1) = \zeta(3) - 1 = 0.202\ldots < \tfrac14$. $\square$

The Pell case is genuinely tight: there $s(R-1) - 1/n^2 \sim 1/(3n^6)$, while the first-order terms cancel. That's why the bound $G$ needs the $1/(24x^6)$ term; with only $\tfrac{1}{2x^2} - \tfrac{1}{8x^4}$ the argument fails.

## Part 2: the 0s and 1s of the difference sequence

Let $d(j) = a(j+1) - a(j)$, $j \ge 0$. As $1/\sqrt2 < 1$, $d(j) \in \{0, 1\}$, and $d(j) = 1$ iff some integer $k$ has $\tfrac{j}{\sqrt2} + \tfrac12 < k \le \tfrac{j+1}{\sqrt2} + \tfrac12$, i.e. $j < (k - \tfrac12)\sqrt2 < j + 1$, i.e. $j = \lfloor (k' + \tfrac12)\sqrt2 \rfloor$ with $k' = k - 1 \ge 0$. That is exactly A001953.

The 0s are the complement, which is A001954 $= \lfloor (n+\tfrac12)(2+\sqrt2)\rfloor$: with $\alpha = \sqrt2$, $\beta = 2 + \sqrt2$ ($1/\alpha + 1/\beta = 1$), the number of terms of both sequences that are $\le N$ is $\lceil \tfrac{N+1}{\alpha} - \tfrac12 \rceil + \lceil \tfrac{N+1}{\beta} - \tfrac12 \rceil = N + 1$, because the two arguments are irrational and add up to the integer $N$. Both sequences increase strictly, so each integer $N \ge 0$ is hit exactly once. $\square$

## Checks

- `proof_check.py` (sympy): the four rational-function facts used above (each sign is decided from exact real roots and one evaluation).
- `check.gp` (PARI/GP, Hurwitz zeta at 60 digits, separate code): part 1 for $n \le 20000$, part 2 for $j \le 20000$, and the Pell-case margins $(s(R-1) - 1/n^2)\,n^6 \to 1/3$ for the first 14 Pell $n$.
- `pell.py` (mpmath, separate code): the first 12 Pell $n$, up to $n = 225{,}058{,}681$.
- Not checked in Lean.
