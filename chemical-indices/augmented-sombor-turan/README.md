# Augmented Sombor index: the Turán graph is the unique maximiser among k-partite graphs, checked for every n ≤ 10 (Xu–Das–Bera conjecture): HELD

Nov 25, 2026 (about 10:30 PM ET). No counterexample. Nothing has been posted or submitted anywhere.

## The conjecture

$ASO(G)=\sum_{uv\in E}\sqrt{\dfrac{d_u^2+d_v^2}{d_u+d_v-2}}$ (graphs with no $K_2$ component). Xu, Das, Bera (arXiv 2606.26509, 2026) prove that among bipartite graphs of order $n$ the maximum is $T_n(2)=K_{\lfloor n/2\rfloor,\lceil n/2\rceil}$ and conjecture the same for $k$-partite graphs with the Turán graph $T_n(k)$. (Statement as summarised in our earlier scan; the exact hypotheses on $n$ were not re-read.)

## What was checked

`code/asowl.c` reads every connected graph from `nauty-geng -cq n`, computes the chromatic number by backtracking (so $\chi\le k$ means $k$-partite) and ASO in long double, and keeps, for each $k$, all graphs within $10^{-12}$ of the maximum over graphs with $\chi\le k$. `code/turcheck.py` tests each maximiser for isomorphism with `networkx.turan_graph(n, k)`.

For every $3\le n\le10$ and every $2\le k\le n$ the maximiser is unique and is $T_n(k)$ (`results/out_3_8.txt`, `results/out_9_10.txt`; 11,716,571 graphs at $n=10$).

## Limits

- Connected graphs only, $n\le10$.
- Long-double sums with a $10^{-12}$ tie window, no exact arithmetic (the gaps to the runner-up were not recorded).
