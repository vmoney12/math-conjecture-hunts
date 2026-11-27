# Dossou-Olory–Andriantiana Conjecture 1: average size of 1-nearly independent vertex sets in trees

**Source.** arXiv:2510.23670, Conjecture 1. A vertex set $S$ is 1-nearly independent if $G[S]$ has exactly one edge; $\sigma_1$ counts them, $S_1$ sums their sizes, $av_1=S_1/\sigma_1$. Conjecture: over all $n$-vertex trees, the maximum of $av_1$ is attained by $R_n$, the star $K_{1,n-2}$ with one edge subdivided, where $av_1(R_n)=\frac{5n-13+(n+1)2^{n-4}}{2n-5+2^{n-3}}$.

**Result: HELD for all trees with $5\le n\le 24$** (39,299,897 trees at $n=24$). $R_n$ is the unique maximizer for $7\le n\le 24$; at $n=6$ there is a tie between two trees. The formula for $av_1(R_n)$ was rechecked by brute force for $5\le n\le 12$.

Method: `av1.c`, exact tree DP over nauty `gentreeg -p` parent arrays in the ring $\mathbb Z[y,\varepsilon]/(y^2,\varepsilon^2)$ ($y$ marks induced edges, $\varepsilon$ tracks size sums); exact comparison of fractions in 128-bit integers. `rn.py` checks the closed form. Checked Nov 26, 2026.
