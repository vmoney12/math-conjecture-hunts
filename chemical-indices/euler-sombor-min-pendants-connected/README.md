# Minimum Euler–Sombor index of connected graphs with $k$ pendant vertices (Das–Bera, open item (b)): reduced to trees, so solved wherever the tree problem is

Nov 26 2026, about 3:30 PM ET. Not posted anywhere. Literature check not exhaustive.

## The problem

$EU(G)=\sum_{uv\in E}f(d_u,d_v)$ with $f(a,b)=\sqrt{a^2+ab+b^2}$.

Das and Bera (MATCH 95(3) (2026) 901–918) settle the maximum of $EU$ over connected graphs of order $n$ with $k$ pendant vertices. In their closing section they list the **minimum** as open. The tree version is Problem 3.1.1 of the 2026 Euler–Sombor survey, which is worked out in the folder `euler-sombor-trees-pendants`.

## Result

For connected graphs of order $n$ with exactly $k$ pendant vertices:

- **$k=0$:** the minimum is $2\sqrt3\,n$, reached only by $C_n$. Every edge has $f\ge f(2,2)=2\sqrt3$ and $m\ge n$, with equality only for a connected 2-regular graph.
- **$k=1$, $n\ge5$:** the minimum is $\sqrt7+3\sqrt{19}+2\sqrt3\,(n-4)$, reached exactly by the $n-4$ graphs $C_{n,g}$ ($3\le g\le n-2$), where $C_{n,g}$ is $C_g$ with a pendant path to $n$ vertices.
  - Such a $G$ is not a tree, and $C_n$ has no pendant vertex, so the girth is $g\le n-1$.
  - Das–Bera's girth theorem gives $EU\ge 2\sqrt3(n-3)+2\sqrt{19}+\sqrt{13}$ for $g=n-1$. That is larger, since $\sqrt{13}+2\sqrt3-\sqrt{19}-\sqrt7\approx0.065>0$.
  - For $g\le n-2$ the same theorem gives the stated value, with equality only for $C_{n,g}$, which has exactly one pendant vertex.
  - For $n=4$ the only graph is the paw.
- **$k\ge2$:** the minimum is reached **only by trees**, so it equals the minimum over trees with $k$ leaves. By Su–Deng and the tree folder, that minimum is the balanced formula $B(n,k)$, with the extremal trees characterised, for every $k<(13n+2)/14$. The balanced answer fails at $n=269$, $k=251$.

## Lemma (trees win)

Let $\varphi(a,b)>0$ be strictly increasing in each argument (for example $f$ above, or the Sombor or Zagreb edge weights). If $G$ is connected, has $k\ge2$ pendant vertices and is not a tree, then there is a tree $T$ with the same vertex set and the same pendant vertices with $\sum_{E(T)}\varphi<\sum_{E(G)}\varphi$.

*Proof.* We cut one cycle edge at a time, keeping the graph connected and keeping the pendant set unchanged. Every edge that stays sees its endpoint degrees weakly drop, so it suffices that each step removes an edge and makes any added edge cheaper than the one it replaces.

Take a cycle $C$. It has a vertex $b$ with $d_b\ge3$, or else $C=G$ and $k=0$. Let $w$ be a neighbour of $b$ on $C$.

- **$d_w\ge3$:** delete $bw$. Both ends keep degree at least 2.
- **$d_w=2$:** from a pendant vertex $\ell=x_0$, follow degree-2 vertices $x_1,\dots,x_{k'-1}$ to the first vertex $x_{k'}$ of degree at least 3.
  - Since $k\ge2$, choose $\ell$ with $x_{k'}\ne b$. If every pendant path ends at $b$, then $d_b\ge4$.
  - Replace the edges $bw$ and $x_{k'-1}x_{k'}$ by $x_{k'-1}w$. This is a new edge, because $x_{k'-1}$ lies on no cycle. The graph stays connected.
  - Degrees: $b$ and $x_{k'}$ drop but stay at least 2, $w$ stays 2, and $x_{k'-1}$ is unchanged, so the pendant set is the same.
  - Cost: the new edge costs $\varphi(d_{x_{k'-1}},2)<\varphi(d_{x_{k'-1}},d_{x_{k'}})$, and $bw$ is gone.

Each step lowers the cyclomatic number by one. $\blacksquare$

## Checks

- **Lemma.** `code/op_check.py` (networkx) applies the operation to 2,000 random connected non-trees with at least 2 pendant vertices, 10,699 steps in all. Every step keeps the graph connected, keeps the pendant set and strictly lowers $EU$, and every run ends at a tree (`results/operation_check.txt`).
- **Every connected graph, $n\le10$.** For each $k\ge2$ at which both classes exist, the minimum over non-trees is strictly above the minimum over trees (`code/nt.c`, `results/tree_vs_nontree_min_n4_10.txt`).
- **$k=1$.** Exactly $n-4$ graphs reach $\sqrt7+3\sqrt{19}+2\sqrt3(n-4)$ and none goes below it, for every $5\le n\le10$; that is 1,653,431 one-pendant graphs at $n=10$ (`code/p1.c`, `results/one_pendant_minimisers_n5_10.txt`).

## Files

- `code/op_check.py`, `code/nt.c`, `code/p1.c`
- `results/operation_check.txt`, `results/tree_vs_nontree_min_n4_10.txt`, `results/one_pendant_minimisers_n5_10.txt`
