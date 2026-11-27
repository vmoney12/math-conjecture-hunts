# A071622: Cloitre's bound $a(n) > \log^2 n$ is false (first failure $n = 16954$)

**Status as of Nov 26, 2026 (03:16 UTC):** A071622 (Benoit Cloitre, 2002) is
$$a(n) = -\sum_{k=1}^{n} (-1)^{\lfloor (4/3)^k \rfloor},$$
a ±1 walk that steps up when $\lfloor (4/3)^k\rfloor$ is odd and down when it is even. Its only comment reads

> Conjecture: for n>2300, a(n) > log(n)^2.

The page and its internal version (read Nov 26, last edited Jul 27, 2025) list terms to $n = 91$ and have no other comment. Searches found nothing else on it.

## Counterexample

$$a(16954) = 94 < \log^2(16954) = 94.83\ldots$$

That is the first $n > 2300$ where the bound fails. The walk then keeps falling: $a(18966) = 0$, $a(20000) = 0$, $a(50000) = -228$, and the lowest value up to $10^6$ is $a(748770) = -712$. Of the $n$ in $(2300, 10^6]$, 861,057 (about 86%) have $a(n) \le \log^2 n$. Some values: $a(2300) = 72$, $a(10^5) = -488$, $a(10^6) = 656$.

This fits the walk behaving like a random one, which comes back down infinitely often, so no bound of the form $a(n) > f(n)$ with $f(n) \to \infty$ is likely to hold.

## Checks

The parity of $\lfloor 4^k/3^k \rfloor$ is computed exactly, three ways:
- `walk.py` (Python + gmpy2): the recurrence $4^k = q_k 3^k + r_k$ with $0 \le r_k < 3^k$, updated by $4q_k = 3m + e$, $s = e\cdot 3^k + 4r_k$, $q_{k+1} = m + [s \ge 3^{k+1}]$. It checks $q_N = \lfloor 4^N/3^N \rfloor$ and $r_N$ directly at the end ($N = 10^6$).
- `direct.py` (Python integers): $\lfloor 4^k/3^k\rfloor$ by direct division for each $k \le 21000$.
- `direct.gp` (PARI/GP): the same by direct division for $k \le 20000$.

All three match the page's 91 terms (e.g. $a(91) = 9$) and give the same first failure at 16954. Not checked in Lean (it is a finite computation; the certificate is the value $\lfloor 4^{k}/3^{k}\rfloor \bmod 2$ for $k \le 16954$).

Run from this folder: `python3 direct.py`, `gp -q direct.gp`, `python3 walk.py 1000000` (about a minute).
