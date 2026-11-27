# Collins–Shor peak conjecture (distance characteristic polynomial of trees)

**Source:** Aalipour, Abiad, Berikkyzy, Hogben, Kenter, Lin and Tait, arXiv 1507.02341, Conjecture 1.2. Collins (1989) attributes it to Shor.

**Statement.** Write $\det(D(T)-xI)=\sum_k\delta_k x^k$ and $d_k=(-1)^{n-1}\delta_k/2^{n-k-2}$ for $0\le k\le n-2$. The paper proves these are unimodal. The conjecture says their peak lies between $\lfloor n/2\rfloor$ and $\lceil n-n/\sqrt5\rceil$. The paper checked every tree with at most 20 vertices.

**Status Nov 26:** held.
- Every tree with at most 25 vertices passes, exhaustively and exactly. That is 104,636,890 trees at 25, 39,299,897 at 24 and 14,828,074 at 23.
- Every tree in the families tested (paths, 3-leg spiders, spiders with legs of length 1 to 3, double stars, brooms, paths with one or two extra leaves, equal-leg spiders) passes for $25\le n\le 56$.
- The spiders that come closest to the lower bound pass up to 1050 vertices.

**Method (exact).** Graham–Lovász give $-2D^{-1}=L-\tau\tau^T/(n-1)$ with $\tau=2-\deg$. From this, $d_k=|r_{n-k}|$ where
$$r(z)=(n-1)\det(zI+L)-\tau^T\operatorname{adj}(zI+L)\,\tau .$$
For a tree, $\operatorname{adj}(zI+L)_{ij}$ is the determinant of $zI+L$ with the $i$–$j$ path deleted. So $r$ comes from a two-pass tree DP over polynomials: bottom-up subtree determinants, then top-down complement determinants.
- `dpeak.c` is the exact 128-bit version. It checks $r_n=n-1$, $r_1=0$ and $r_0=-4$ on every tree.
- `brute.py` matches it against sympy characteristic polynomials on all trees with at most 9 vertices.
- `dpeak_chk.c` adds overflow checks and margins.
- `dpeakf.c` and `dpeakf2.c` use long double for large trees. They agree with the exact version on all trees with at most 20 vertices.

**Findings.**
- **Upper bound.** No tree up to 24 vertices peaks later than the path. The path reaches $\lceil n-n/\sqrt5\rceil$ exactly at $n=27,36,45,47,54,56$ and never exceeds it. Other trees tie the path there but never exceed it.
- **Lower bound.** Stars and double stars sit exactly at $\lfloor n/2\rfloor$. For even $n$, the closest trees are spiders with about $0.24n$ legs of length 1 and $0.37n$ legs of length 2. Their ratio $d_{n/2-1}/d_{n/2}$ climbs toward 1: 0.98740 at 62, 0.99948 at 400, 0.99991 at 1000. The gap behaves like about $90/n^2$, so it does not look like it ever crosses 1.
- **Heuristic.** The $d_k$ are the elementary symmetric functions of the eigenvalues of $L-\tau\tau^T/(n-1)$. So the peak is near $n-\operatorname{tr}(I+L)^{-1}$, which gives $n(1-1/\sqrt5)$ for paths and $n/2$ for stars. Legs of length 1 or 2 each contribute exactly 1/2 per vertex, which is why these spiders hug the bound.
- At $n=13$ one tree has two equal maximal coefficients.
- Spiders that also carry forks (a center vertex with 2 to 4 leaves) do no better. For n = 40, 62 and 80, the best tree among all 1,602, 7,599 and 19,366 such compositions is again the spider with legs of length 1 and 2.
