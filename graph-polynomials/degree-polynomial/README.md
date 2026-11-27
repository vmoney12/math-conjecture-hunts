# Degree polynomial root bound (Brown–George, Conjecture 4.1): held up to 16 vertices

**Conjecture** (Brown and George, "The Degree Polynomial", arXiv 2505.04882, Conjecture 4.1). For a simple graph $G$ of order $n$, let $D(G;x)=\sum_{v}x^{\deg v}$. If $z\neq 0$ is a root, then
$$|z|\le (n-1)^{|\arg z|/\pi}.$$
The authors checked graphs with $n\le 9$ and trees with $n\le 18$.

**What we did.** $D$ depends only on the degree sequence, so `degroots.c` enumerates every graphical degree sequence of order $n$, isolated vertices included, using the Erdős–Gallai test. It finds the roots of $D/x^{\delta}$ by Aberth iteration in double precision and compares $\log|z|$ with $(|\arg z|/\pi)\log(n-1)$, flagging anything over the bound by more than $10^{-9}$ (or $10^{-5}$ where the iteration converged slowly, usually at repeated roots).

The number of sequences checked at each order matches OEIS A004251:

| order | graphical degree sequences | over the bound |
|---|---|---|
| 12 | 222,117 | 0 |
| 13 | 836,315 | 0 |
| 14 | 3,166,852 | 0 |
| 15 | 12,042,620 | 0 |
| 16 | 45,967,479 | 0 |

Orders 4 to 11 were also checked, with none over the bound.

**Where the bound is tight.** Equality holds for every graph with one vertex of degree $\Delta$ and $n-1$ vertices of degree $\delta$, for example the star. In that case $D/x^\delta=x^{\Delta-\delta}+(n-1)$, and the root with argument $\pi/(\Delta-\delta)$ lies exactly on the curve. The closest case that is not an equality is the star plus a matching (or the star $K_{1,n-2}$ plus an isolated vertex), with $D/x^{\delta}=x^{n-2}+(n-2)x+1$. Its ratio $|z|/(n-1)^{|\arg z|/\pi}$ approaches 1 from below: $0.99829$ at $n=10$, $0.9999977$ at $n=50$, and $1-6.7\times10^{-11}$ at $n=800$ (`fam.py`). So the bound looks sharp but true.
