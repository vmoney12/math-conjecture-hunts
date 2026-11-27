# Zhen–Wong–Xu girth bound for Laplacian eigenvalues: holds on every triangle-free graph to 13 vertices

Checked Nov 26 2026. Not posted anywhere.

Source: W. Zhen, D. Wong, S. Xu, "Laplacian eigenvalue distribution and girth of graphs", arXiv 2504.15772 (read through a fetch tool). For a connected graph G of order n and girth g > 3 that is not a cycle, Theorem 3.1 says $m_G(n-g+3, n] \le n-g$, and Theorem 3.2 says equality holds only for $K_{2,3}$ and $U_1$ (a cycle with one pendant vertex). The paper poses no conjecture; this is a check of the theorems.

`lg.cpp` reads graph6 from `nauty-geng -cqt n` (connected, triangle-free), computes the girth and the Laplacian spectrum (Eigen), skips cycles and trees, and counts eigenvalues in the half-open interval. Every graph for n = 4 to 13 was checked (about 25.7 million graphs at n ≤ 13; counts per run in `counts.txt`): no violation, and the only equality cases are $K_{2,3}$ and $C_{n-1}$ plus a pendant. One graph at n = 6 (graph6 `EEj_`, girth 4) has an eigenvalue exactly at the open end 5, so the half-open convention matters there.
