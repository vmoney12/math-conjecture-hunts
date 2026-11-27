# Maximum eccentricity spectral radius of trees with given diameter

Checked Nov 26 2026. Nothing new: the slip below is already fixed in the current arXiv version. Not posted anywhere.

## Source

Xiaocong He, "On the largest and least eigenvalues of eccentricity matrix of trees", arXiv 2007.10600. The eccentricity matrix has entry $d(u,v)$ when $d(u,v) = \min\{e(u), e(v)\}$ and 0 otherwise. $D^{a,b}_{n,d}$ is the path $v_0 \cdots v_d$ with $a$ pendants on $v_1$ and $b$ on $v_{d-1}$, $a + b = n - d - 1$.

- v1 (read through a fetch agent) says that for odd $d$ the unique maximiser is the balanced tree $D^{\lfloor k/2\rfloor,\lceil k/2\rceil}_{n,d}$, $k = n-d-1$, with the step "it is easy to see that the maximum of $\Delta(a,b)$ is achieved" at the balanced split.
- The current version (fetched without a version label) states instead, for odd $d \ge 5$, that the maximiser is $D^{0,k}_{n,d}$ or the balanced tree, whichever is larger (Theorem 2.5), and keeps the balanced tree only for $d = 3$.

## What the checks show

- The v1 claim is false. At $n = 20$, $d = 17$: $\rho(D^{0,2}) \approx 71.005153$ is the largest root of $x^4 - 6035x^2 + 5007792$, while $\rho(D^{1,1}) = 17 + \sqrt{2873} \approx 70.600373$. Exact Sturm counts at $q = 354/5$ (`exact.py`). For $n = d + 3$ the closed forms are $\rho(D^{1,1}) = d + \sqrt{d^2 + 2\Gamma}$ and $\rho(D^{0,2})^2$ = largest root of $y^2 - (3d^2 + 4\Gamma)y + 3\Gamma^2$, with $\Gamma = d(d-1)(7d-5)/24$; they match the paper's formula for $\rho^2$ and were checked exactly for odd $d \le 41$. $D^{0,2}$ wins for every odd $d \ge 17$; $k = 3, 4, 5$ fail from $d = 19, 23, 27$ (`split.py`). As $d \to \infty$ with $k$ fixed, $\rho(D^{0,k})^2 \approx (k+1)\Gamma$ against about $(\lceil k/2\rceil + 1)\Gamma$ for the balanced tree.
- The revised Theorem 2.5 holds on every tree to 22 vertices (`ecc.cpp`, Eigen, all trees from nauty gentreeg; 71 odd-diameter cases with $5 \le d \le n-2$). $D^{0,k}$ is the maximiser only at $(n,d) = (20,17)$ and $(22,19)$ in that range.
- Even diameter (He's Problem 4.1, open in the paper): maximisers to 22 vertices are in `even_diameter_maximisers.txt`. For $d$ close to $n$ they are the pendant-at-both-ends trees; for smaller $d$ they put a deep branch at the centre $v_{d/2}$ with a few pendants near the ends. Data only, no conjecture.
