# Merino–Welsh for simple graphs: data only

**Conjecture.** For every connected, loopless, bridgeless graph $G$,
$$\max\big(T_G(2,0),T_G(0,2)\big)\ge T_G(1,1).$$
Two stronger forms are $T(2,0)+T(0,2)\ge 2T(1,1)$ and $T(2,0)\,T(0,2)\ge T(1,1)^2$.

It is false for matroids (Beke–Csáji–Csikvári–Pituk, arXiv:2311.01932) but open for graphs. Váli (arXiv:2611.15008) proves the original form when $m\le1.64(n-1)$ or $m\ge2.55(n-1)$.

**Result: all three forms hold for every simple connected bridgeless graph on at most 9 vertices.** The margin grows with $n$. The smallest ratio per order is below.

| $n$ | bridgeless graphs | min $\max/T_{11}$ | min $(T_{20}+T_{02})/2T_{11}$ | min $T_{20}T_{02}/T_{11}^2$ |
|---|---|---|---|---|
| 5 | 11 | 1.733 | 1.650 | 1.778 |
| 6 | 60 | 1.969 | 1.813 | 1.996 |
| 7 | 502 | 2.250 | 2.008 | 2.128 |
| 8 | 7,403 | 2.380 | 2.278 | 2.345 |
| 9 | 197,442 | 2.637 | 2.521 | 2.666 |

A slice of 1/40 of the 10-vertex graphs gave minimum ratios near 3. The tight cases of the conjecture are multigraphs, such as two vertices joined by $k$ parallel edges, so simple graphs this small are far from extremal. The search was not extended.

**Method.** `mw.c` computes three counts:
- $T(2,0)$, the number of acyclic orientations, by the independent-set recursion over vertex subsets;
- $T(0,2)$, the number of totally cyclic orientations, which for a connected graph are the strongly connected ones, by source-component inclusion–exclusion over vertex subsets;
- $T(1,1)$, the number of spanning trees, by exact Bareiss elimination on the Laplacian.

All three agree with `networkx.tutte_polynomial` on $K_4$, $K_5$, $K_{3,3}$ and the Petersen graph.
