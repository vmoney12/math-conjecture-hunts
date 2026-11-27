# A284852: Kimberling's bound is true, with sharp constants

**Status as of Nov 26, 2026 (04:19 UTC):** A284852 is "Positions of 0 in A284851", where A284851 is the fixed point of the substitution $\sigma: 0 \mapsto 01,\ 1 \mapsto 0100$. The page (read Nov 26) has the unsigned comment

> Conjecture: $-2 < nr - a(n) < 2$ for $n \ge 1$, where $r = (3+\sqrt3)/3$.

and nothing on whether it holds. It is one of the 492 conjectures in Epoch AI's "OEIS Open" benchmark (entry for A284852); the paper's table of solved problems lists only the 100 costliest solves, so a model may have settled it there too, but nothing on the OEIS page says so.

## Result

For every $n \ge 1$,
$$-1.2440169358562924\ldots \;<\; nr - a(n) \;<\; 1.9106836025229591\ldots$$
and both constants are best possible (approached arbitrarily closely). So the conjecture holds.

## Proof

Let $u = \sigma^\infty(0)$, $M = \begin{pmatrix}1&3\\1&1\end{pmatrix}$ its incidence matrix (column $b$ counts the 0s and 1s of $\sigma(b)$). The eigenvalues are $\lambda_1 = 1+\sqrt3$ and $\lambda_2 = 1-\sqrt3 \approx -0.732$, so $\sigma$ is Pisot. The frequency of 0 is $f_0 = 1/r$.

For a word $w$ let $\delta(w) = |w|_0 - f_0|w| = (1-f_0)|w|_0 - f_0|w|_1$. The row vector $(1-f_0,\,-f_0)$ is a left eigenvector of $M$ for $\lambda_2$ (it kills the Perron vector), so $\delta(\sigma^j(w)) = \lambda_2^j\,\delta(w)$.

If $a(n) = N$, the prefix $P = u_1\cdots u_{N-1}$ is followed by a 0, and $n = |P|_0 + 1$, so
$$nr - a(n) = r\bigl(\delta(P) + 1 - f_0\bigr).$$
By the Dumont–Thomas decomposition, every such $P$ is $\sigma^{J-1}(p_{J-1})\cdots\sigma(p_1)\,p_0$, where for some letters $b_J = 0, b_{J-1}, \dots, b_0 = 0$ each $\sigma(b_{j+1}) = p_j\, b_j\, s_j$; conversely each such chain gives a 0 of $u$. Hence
$$\delta(P) = \sum_{j=0}^{J-1} \lambda_2^j\, \delta(p_j),\qquad p_j \in \{\varepsilon,\ 0,\ 01,\ 010\},$$
with $\delta(0) = 1-f_0$, $\delta(01) = 1-2f_0$, $\delta(010) = 2-3f_0$, and the choices constrained by the chain of letters. The supremum and infimum of this sum over all admissible chains are computed exactly by dynamic programming over the two letters (`sup.py`, 40-digit arithmetic, 150 levels; the tail beyond level $j$ is below $|\lambda_2|^j/(1-|\lambda_2|)$, which is $<10^{-19}$ at $j=150$). That gives the two constants above.

## Checks

- `d.c` (C, separate code): builds the first $10^9$ letters of $u$ directly and finds $\max(nr - a(n)) = 1.908078869514$ at $n = 619790337$ and $\min = -1.240458804357$ at $n = 226859007$. These match the dynamic programming truncated at depth 20 (where $\sigma^{20}(0)$ has about $10^9$ letters) to 10 digits, and the first terms match the page.
- Not checked in Lean.

Run: `python3 sup.py` and `gcc -O2 d.c -o d -lm && ./d 1000000000`.
