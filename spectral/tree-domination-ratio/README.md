# Domination number vs. Laplacian eigenvalues in [0,1) for trees: scan to 25 vertices

Worked out Nov 27 2026, about 01:00–01:32 UTC. Not posted anywhere. Nothing new; the question is already answered in print.

The question (Cardoso–Jacobs–Trevisan): how large can $\gamma(T)/m_T[0,1)$ be for a tree $T$, where $\gamma$ is the domination number and $m_T[0,1)$ the number of Laplacian eigenvalues in $[0,1)$ (always $\le \gamma$ for any graph, Hedetniemi–Jacobs–Trevisan)? Rajendraprasad–Sankaranarayanan (arXiv 2510.20318, Theorem 2, read in an earlier session) prove $\gamma/m < 4/3$ for trees.

`tdom.cpp` reads `nauty-gentreeg -p` parent arrays, counts eigenvalues of $L$ below 1 exactly (Jacobs–Trevisan diagonalisation of $L - I$ on the tree, exact rationals), and computes $\gamma$ by tree DP. `chk.py` brute-force checks one case.

Maximum of $\gamma/m_T[0,1)$ over all trees on $n$ vertices: 1 for $n \le 10$; $5/4$ for $n = 11$–$19$; $9/7$ for $n = 20$–$25$ (all 104,636,890 trees on 25 vertices). Outputs `out_21.txt` to `out_25.txt` list examples and histograms. All consistent with the $< 4/3$ theorem.
