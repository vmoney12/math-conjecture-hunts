# Davies–Kang degree-sequence occupancy bound (univariate), Conjecture A

**Source.** E. Davies and R. J. Kang, survey arXiv:2501.03379, Conjecture A (univariate form), restated in Davies–Sandhu–Seo–Tan arXiv:2605.05149. Proved for small fugacity only ($\lambda\le 3/(\Delta+1)^2$, arXiv:2505.13396; $\lambda<1/\Delta$, arXiv:2605.05149). The multivariate version is refuted on $K_{1,2}$ (public GitHub issue, the-omega-institute/trureturing #12413).

**Statement.** With $Z_G(\lambda)=\sum_{I}\lambda^{|I|}$ over independent sets (empty set included), for every graph $G$ and every $\lambda>0$,
$$\frac{\lambda Z_G'(\lambda)}{Z_G(\lambda)}\ \ge\ \sum_{u\in V(G)}\frac{\lambda}{1+(d_u+1)\lambda}.$$

**Result: HELD for every graph with at most 11 vertices** (all 1,006,700,565 connected graphs on 11 vertices; both sides are additive over components, so connected graphs suffice). In fact something stronger holds in that range: after clearing denominators,
$$N(\lambda)=\lambda Z'\prod_u\bigl(1+(d_u+1)\lambda\bigr)-Z\cdot\lambda\sum_u\prod_{w\ne u}\bigl(1+(d_w+1)\lambda\bigr)$$
has **no negative coefficient** for every graph with $n\le 11$ (exact 128-bit integers), so the inequality holds for all $\lambda>0$ by inspection. The coefficients of $\lambda^1$ and $\lambda^2$ always cancel (the bound is tight to second order at $\lambda\to0$), and $N\equiv0$ for cliques.

Files: `dk.c` (reads graph6, counts independent sets by size, builds $N$, flags any sign change or negative leading term; none flagged), `fchk.py` (floating-point cross-check on 300 random graphs), `n11_counts.txt` (per-chunk totals at $n=11$). Checked Nov 26, 2026.
