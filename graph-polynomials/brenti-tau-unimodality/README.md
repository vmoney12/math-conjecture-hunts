# Brenti's $\tau$-polynomial: unimodality (open), real roots and log-concavity

**Source.**
- M. Zhang and F. Dong, "Non-log-concave $\tau$-polynomials of regular graphs", arXiv:2611.11056 (Nov 2026).
- Write $P(G,x)=\sum_j (-1)^{n-j}c_j(G)\,x^{\langle j\rangle}$ in the rising-factorial basis. Then $\tau(G,x)=\sum_j c_j x^j$ and $\bar\tau(G,x)=\sum_j j!\,c_j x^j$.
- Brenti asked whether $\tau$ is always real-rooted (Problem 1) and whether $\bar\tau$ is always log-concave (Problem 2). He also asked whether his $w$-polynomial ($P(G,x)=\sum_i w_i\binom{x+n-i}{n}$) is log-concave, which he checked for $n\le 7$.
- Zhang–Dong prove $c_2^2<c_1c_3$ for $d$-regular graphs ($d\ge4$) of girth at least some $h_d$. This answers Problems 1 and 2 in the negative, but non-constructively: $h_d$ is not computed. It also disproves Brenti's $w$ question.
- They leave open whether the coefficients of $\tau(G,x)$ are always **unimodal**.

**Result: HELD for small graphs.** In the following graphs, every $\tau$ is unimodal, log-concave and real-rooted, every $\bar\tau$ and $w$ is log-concave, and every $c_j>0$:
- all connected graphs on up to 9 vertices (261,080 at $n=9$)
- all connected triangle-free graphs on 10 and 11 vertices (9,832 and 90,842)
- all connected cubic graphs on 12 and 14 vertices
- all connected 4-regular graphs on 11 and 12 vertices
- all connected 5-regular graphs on 12 vertices

The $j=2$ ratio $c_2^2/(c_1c_3)$ is still about 3.4 or more in every family tested, and it barely moves with $n$. For example, the 4-regular minimum is 3.49, 3.43, 3.42 and 3.45 at $n = 8, 10, 12, 14$. So the Zhang–Dong counterexamples must be far larger than exhaustive search can reach. No explicit counterexample was found.

**Method.**
- `chrompart14.c` counts partitions of $V$ into $k$ independent sets, which gives $P=\sum_k a_k x^{\underline k}$.
- The coefficients follow from the Lah-number conversion $c_j=\sum_k(-1)^{n-k}a_k\,\binom{k-1}{j-1}\frac{k!}{j!}$.
- `brute_c.py` checks this against the paper's definition, $c_j=\sum_{\pi,\ |\pi|=j}\prod_{B\in\pi}\mathrm{ao}(G[B])$, by brute-forcing set partitions and acyclic orientations on 25 random graphs. All 25 matched.
- For the empty graph the coefficients are the Stirling numbers, as the paper states.
- Real-rootedness uses numpy root finding with a relative imaginary-part tolerance of $10^{-6}$ (`tau.py`); no root came near that threshold.

This is an open question, not a conjecture, and nothing failed, so it is logged in the tally only.
