# Permanental energy: is $K_n$ the unique maximiser? (Pant–Singh, arXiv 2604.24165): held

Worked out Nov 27 2026, about 03:00–03:05 UTC. Not posted anywhere. No counterexample; this is a "held" item.

## The statements

P. Pant, R. Singh, "Permanental Energy of Graphs" (arXiv 2604.24165, PDF dated February 27, 2026; read in full through a fetch tool). With $\pi(G,x) = \operatorname{per}(xI - A(G))$ and roots $\mu_1, \dots, \mu_n$ (complex), $\mathcal E_{\mathrm{per}}(G) = \sum_i |\mu_i|$.

Remark 4.11 (stated as an observation from exhaustive enumeration of all graphs with $n \le 10$, not as a theorem):
1. $K_n$ is the unique maximiser of $\mathcal E_{\mathrm{per}}$ among $n$-vertex graphs;
2. for $3 \le n \le 8$ the best non-complete graph is $K_n - e$;
3. in the dense regime $m = \binom n2 - k$ the maximiser "appears to be" $K_n$ minus a matching of size $k$.

Their Theorem 4.10: if $\rho(G) \le D_n^{1/n}$ ($D_n$ the derangement number) then $\mathcal E_{\mathrm{per}}(G) \le \mathcal E_{\mathrm{per}}(K_n)$, so a challenger to (1) must be fairly dense.

## Method

`perpoly.c` computes $\operatorname{per}(xI - A)$ exactly (Ryser's formula over a Gray code, polynomial row sums, `__int128`; checked on $K_3$: $x^3 + 3x - 2$, and $K_4$: constant term $D_4 = 9$). Roots by `numpy.roots`, $\mathcal E_{\mathrm{per}}$ as the sum of moduli.

## Results

- All graphs on 4 to 9 vertices (`all_4_8.txt`, `all_9.txt`, 274,668 graphs at $n = 9$): $K_n$ first and $K_n - e$ second (at $n = 9$: 35.658765 and 34.647768, then $K_9$ minus a 2-matching, 33.687442).
- Dense regime (`dense_9_14.txt`, `dense_15_16.txt`): for every $n$ from 9 to 16 and every $k \le \lfloor n/2 \rfloor$, all graphs with $\binom n2 - k$ edges (complements of all graphs with $k$ edges; 497 of them at $n = 16$, $k = 8$). The maximiser is always $K_n$ minus a $k$-matching, unique, with a gap to the second-best of 0.047 to 0.12; and $\mathcal E_{\mathrm{per}}$ drops by about 0.9 per deleted edge, so $K_n$ beats everything in this range.
- Structured medium-density families, $n = 9$ to 18 (`families_9_18.txt`): $K_n$ minus a clique, balanced complete multipartite graphs, $K_n$ minus a star. None comes near $K_n$; the best is always $K_n - e$, with $\mathcal E_{\mathrm{per}}(K_n) - \mathcal E_{\mathrm{per}}(K_n - e)$ decreasing slowly from 1.011 ($n = 9$) to 0.903 ($n = 18$).

So statements 1 and 3 hold everywhere tested beyond the paper's range. Statement 2 also holds at $n = 9$ over all graphs (the paper states it only for $n \le 8$), and within the tested classes for $n = 10$ to 18. Exhaustive checks at $n \ge 10$ were not run here (12 million graphs at $n = 10$, about $10^9$ at $n = 11$).

## Literature check

Only the paper itself was read. No later work on these observations was looked for.
