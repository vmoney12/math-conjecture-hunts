# Agol–Krushkal golden flow inequality: holds for every cubic graph up to 22 vertices

## The conjecture

Agol–Krushkal (arXiv 1512.07339, Conj. 5.1; restated in arXiv 1801.00502, Conj. 1.1), for the flow polynomial $F_G$ of a cubic graph $G$ with $E$ edges. Write $\varphi=\tfrac{1+\sqrt5}{2}$, $q_1=3-\varphi=\tfrac{5-\sqrt5}{2}$ and $q_2=2-\varphi=\tfrac{3-\sqrt5}{2}$. The conjecture is

$$(-\varphi)^{E}\,F_G(q_1)\;\ge\;F_G(q_2)^2,$$

with equality if and only if $G$ is planar. For planar graphs, equality is the flow form of Tutte's golden identity.

## Result

There is no violation, and equality holds exactly for the planar graphs. This covers every connected cubic graph at each even order from 4 to 22: 7,876,000 graphs, 7,319,447 of them at 22.

| $n$ | graphs | with a bridge ($F=0$) | equality (all planar) | strict | smallest relative gap |
|---|---|---|---|---|---|
| 14 | 509 | 29 | 114 | 366 | 0.0193 |
| 16 | 4,060 | 186 | 583 | 3,291 | 0.0124 |
| 18 | 41,301 | 1,435 | 3,310 | 36,556 | 0.00785 |
| 20 | 510,489 | 12,671 | 21,168 | 476,650 | 0.00492 |
| 22 | 7,319,447 | 131,820 | 144,622 | 7,043,005 | 0.00306 |

The relative gap is $(L-R)/L$, with $L=(-\varphi)^E F(q_1)$ and $R=F(q_2)^2$, taken over non-planar bridgeless graphs. Every graph with $F=0$ has a bridge, and no bridgeless graph had both sides zero.

The smallest gap falls by a factor close to $1/\varphi\approx0.618$ for each two added vertices; the successive ratios are 0.64, 0.63, 0.63 and 0.62. This suggests a family of near-planar graphs whose gap decays like $\varphi^{-n/2}$. So the inequality is strict but has no uniform margin. That is not a counterexample, but the minimisers (graph6 strings in `summary.txt`) are the place to look at larger $n$.

## How it was checked

- `flowgold.c` computes $F_G(q)$ exactly in $\mathbb Z[\varphi]$ with a frontier connectivity-partition DP over the edges. Deleting an edge multiplies by $-1$. Keeping it multiplies by $q$ when both ends are already in the same block, and otherwise merges their blocks.
- Run with integer arguments, `flowgold.c` instead evaluates at integers. It matched the known values for $K_4$, $K_{3,3}$, the Petersen graph and the cube at $q=4,\dots,7$.
- `judge.py` compares $L$ and $R$ exactly. For $a+b\varphi$, set $s=2a+b$ and $t=b$; the sign then follows from $s$, $t$ and a comparison of $s^2$ with $5t^2$.
- `judge.py` also checks planarity and bridges with networkx, for every equality case and every case with $F=0$.
- `planarcheck.py` confirmed the identity on all planar bridgeless cubic graphs at 14 vertices.
- Graphs came from `nauty-geng -c -d3 -D3`. The 22-vertex run was split into 256 res/mod slices with `run22.sh`, and the graph counts match the known totals.
