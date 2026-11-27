# Is P_n determined by its distance spectra? (Hogben–Reinhart survey, arXiv 2103.00647, Question 7.4): held to n = 11

Checked Nov 26 2026, about 20:05–20:33 UTC. Not posted anywhere.

## The question

L. Hogben and C. Reinhart, "Spectra of variants of distance matrices of graphs and digraphs: a survey" (arXiv 2103.00647), read through a fetch tool (text conversion). Question 7.4 asks whether the path $P_n$ is determined by its normalized distance Laplacian spectrum ($D^{\mathcal L} = I - T^{-1/2} D T^{-1/2}$, $T$ the diagonal of transmissions). The survey says this was known for $n \le 10$.

## Result

**$P_{11}$ has no cospectral mate among connected 11-vertex graphs for any of $D$, $D^L = T - D$, $D^Q = T + D$ or $D^{\mathcal L}$.** So the answer to Question 7.4 stays yes through $n = 11$, and the same holds for the other three distance matrices.

To $n = 10$ the search also took $C_n$, the star, $K_n - e$, every $K_{a,n-a}$, the wheel and the fan $K_1 \vee P_{n-1}$ as targets (208 target and matrix pairs over $n = 5..10$). The only mate found anywhere: the 7-vertex wheel has a $D^L$-cospectral mate, graph6 `FCR~o` (`post_out.txt`).

## Method

- `ds.cpp` (all targets, $n \le 10$) and `dsP.cpp` ($P_n$ only, $n = 11$): read every connected graph from `nauty-geng -c`, compute all distances by BFS, compare cheap invariants with the target first (trace of $D^2$, sum and sum of squares of transmissions, $\operatorname{tr}(D^{\mathcal L})^2$, third moments), and only then compute full spectra with Eigen and compare within $10^{-7}$.
- `post.py`: checks every candidate for isomorphism with its target (networkx), so a candidate counts as a mate only if it is a different graph.
- $n = 11$ ran in two shards (`geng -c 11 0/2`, `1/2`): 486,517,226 + 520,183,339 = 1,006,700,565 connected graphs (the full count), 4 full spectral checks, all at $P_{11}$ itself (`o11_0.txt`, `o11_1.txt`, `e11_0.txt`, `e11_1.txt`). $n = 9, 10$: `e9.txt`, `e10.txt`; candidates `o5.txt`–`o10.txt`.

## Limits

Floating-point spectra with a $10^{-7}$ tolerance; a mate would have shown as a candidate first, and none did. Disconnected graphs were not compared (the distance matrices need connected graphs). Larger $n$ and the other targets at $n = 11$ were not run.
