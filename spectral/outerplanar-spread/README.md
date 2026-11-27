# Gotshall–O'Brien–Tait outerplanar max-spread conjecture: already disproved in print

Checked Nov 27 2026, about 00:42–00:53 UTC. Not posted anywhere. Already solved, so no further work.

## The conjecture

Gotshall, O'Brien, Tait, "On the spread of outerplanar graphs", Special Matrices 10 (2022) (arXiv 2111.11820): for sufficiently large $n$, the $n$-vertex outerplanar graph with maximum spread $\lambda_1 - \lambda_n$ is the fan $K_1 \vee P_{n-1}$. They prove the maximiser is $K_1 \vee F$ for a linear forest $F$ with $\Omega(n)$ edges.

## Already settled

Z. Li, W. Linz, L. Lu, Z. Wang, "On the maximum spread of planar and outerplanar graphs", Electron. J. Combin. 31(3) (2024) #P3.25 (arXiv 2209.13776; abstract and Theorem 2 read through a fetch tool): the conjecture is false; for sufficiently large $n$ the unique maximiser is $K_1 \vee (P_{\lceil (2n-1)/3\rceil} \cup \lfloor (n-2)/3 \rfloor K_1)$.

## What we saw before finding the paper (consistent with it)

- Exhaustive over all connected outerplanar graphs (`lspread.cpp` on the `op_n.g6` lists): the fan is the maximiser only at $n = 6$. At $n = 7, 8$ the maximisers have no dominating vertex; at $n = 9$–$12$ they are $K_1 \vee (P_{n-1-j} \cup jK_1)$ with $j = 2, 2, 2, 3$.
- Family $K_1 \vee (P_{N-j} \cup jK_1)$, $N = n-1$ (`fanj.py`): the best $j$ beats the fan for every $n$ from 9 to 300, by about $1/(3\sqrt n)$ (0.0189 at $n = 300$). Secular-equation heuristic: spread $\approx 2\sqrt N + (b/N - \tfrac34 (a/N)^2)/\sqrt N$ with $a = 2e(F)$, $b = \sum \deg^2$; a path on $xN$ vertices gives $4x - 3x^2$, maximised at $x = 2/3$ (value $4/3$ against 1 for the fan), matching the paper.
- Within that family the best $j$ equals the paper's $\lfloor (n-2)/3 \rfloor$ for every $n$ from 18 to 120, and differs at $n = 6, 8, 11, 14, 17$ (`fanj2.py`). The paper only claims large $n$. Minor.
