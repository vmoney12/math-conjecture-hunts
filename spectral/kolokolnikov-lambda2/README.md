# Kolokolnikov's algebraic connectivity conjectures (arXiv 1412.6147): cubic Conj 4.5 settled, Bethe tree Conj 4.2 checked further

Worked out Nov 26 2026, 20:05–20:18 UTC. Not posted anywhere.

T. Kolokolnikov, "Maximizing algebraic connectivity for certain families of graphs", arXiv 1412.6147 (read in full through a fetch tool). $\lambda_2$ is the Laplacian algebraic connectivity. Conjecture 1.5 (graphs with $2(n-2)$ edges) is already proved by others (tally row 79).

## Conjecture 4.5 (cubic graphs)

> (a) "Any cubic graph of diameter D has algebraic connectivity at most $3-2^{3/2}\cos(\pi/D)$."
> (b) "Any cubic graph of order $n=2^{K+1}-2$ has algebraic connectivity at most $3-2^{3/2}\cos(\pi/K)$."

The paper checked (b) on cubic graphs to 14 vertices and on the 27,169 girth-9 cubic graphs on 62 vertices; its table leaves K = 5 open ("not attained") and K = 7 as "????".

**(a) is false as printed, from 8 vertices on.** The 3-cube $Q_3$ has diameter 3 and $\lambda_2 = 2 > 3 - \sqrt2 \approx 1.5858$. Other examples: the Möbius–Kantor graph (16 vertices, D = 4, $\lambda_2 = 3-\sqrt3 \approx 1.2679 > 1$), the Pappus graph (18, D = 4, same value), the Desargues graph (20, D = 5, $\lambda_2 = 1 > 0.7118$) and the dodecahedron (20, D = 5, $\lambda_2 = 3-\sqrt5 \approx 0.7639 > 0.7118$). `cub.cpp` over every connected cubic graph to 20 vertices (geng `-d3 -D3`; `cub_out.txt`) counts the violators: 1 at n = 8, 8 at 14, 13 at 16, 40 at 18, 1,187 at 20, all with D = 3, 4 or 5. Every violator has fewer than $2^{D+1}-2$ vertices, so (a) is probably a slip for "order at least $2^{D+1}-2$", which (b) covers. Counted as a misprint-level failure, not a real counterexample.

**(b) is true for every K, and follows from a published theorem.** Cioabă, Koolen, Nozaki, Vermette (SIAM J. Discrete Math. 2016, arXiv 1503.06286), Theorem 2.3 / Corollary 2.5: a connected k-regular graph with at least $M(k,t,c) = 1 + \sum_{i=0}^{t-3}k(k-1)^i + k(k-1)^{t-2}/c$ vertices has second largest adjacency eigenvalue at least $\lambda_2(T(k,t,c))$, where $T$ is the tridiagonal intersection matrix with $c_{t-1} = c$. With $k = 3$, $t = K+1$, $c = 3$: $M = 2^{K+1}-2$, and $\lambda_2(T) = 2\sqrt2\cos(\pi/K)$ (`quotient.py`, `quotient_out.txt`, checked for K = 2..12; it is the second eigenvalue of the generalized K-gon incidence graph's quotient, whether or not that graph exists). Since the Laplacian $\lambda_2$ of a cubic graph is $3 - \mu_2$, (b) follows, for every order $n \ge 2^{K+1}-2$ in fact. Equality needs a distance-regular graph with that quotient, i.e. a generalized K-gon of order 2, which exists only for K = 2, 3, 4, 6; so the bound is strict for K = 5 and every K ≥ 7, which answers the paper's "????" (K = 7: maximum strictly below 0.451675). An independent check: the linear-programming bound for cubic graphs (`lp.py`, `lp_out.txt`, non-backtracking polynomial basis) gives $v < 2^{K+1}-2$ whenever every nontrivial eigenvalue is below $2\sqrt2\cos(\pi/K) - 10^{-6}$, for K = 2..8.

Not new: it is a direct consequence of the 2016 theorem, though neither paper connects the two.

## Conjecture 4.2 (Bethe trees)

> For $n = (d(d-1)^K - 2)/(d-2)$, every tree on n vertices with maximum degree d has $\lambda_2$ below that of the Bethe tree (root and all internal vertices of degree d, depth K).

The paper checked d = 3 at n = 10 and 22. `tl2.cpp` reads every tree of maximum degree ≤ d (gentreeg `-D`) and counts Laplacian eigenvalues below a threshold with the Jacobs–Trevisan tree diagonalization (O(n) per tree), so it tests $\lambda_2(T) \ge \lambda_2(B) - 10^{-9}$ exactly as an inertia count; near-maximal trees get $\lambda_2$ by bisection (spot-checked against numpy).

- d = 3, n = 10 and 22: the Bethe tree is the unique tree at or above its value (repeats the paper; `tl2_d3.txt`). Runner-up at n = 22: 0.093286 against 0.096788.
- d = 4, n = 17: unique, holds (`tl2_d4_17.txt`, 24,894 trees).
- d = 5, n = 26: unique, holds (`tl2_d5_26.txt`, 195,667,533 trees of maximum degree ≤ 5; the only tree at or above 0.171573 is the Bethe tree itself, checked by isomorphism; runner-up 0.154889).

The next cases (d = 3, n = 46; d = 4, n = 53; d = 6, n = 37) are out of exhaustive reach.

## Not tested

Open Questions 1.1, 1.3, 4.4 ask for characterisations; Conjecture 4.1 is asymptotic.
