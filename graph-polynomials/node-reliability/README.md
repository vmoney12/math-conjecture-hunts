# Node reliability: three conjectures of Brown and Mol

**Source.** Brown and Mol, "The Shape of Node Reliability", arXiv:1703.10573. The conjectures there are unnumbered.

$\mathrm{nRel}(G;p)=\sum_{k\ge1}c_k\,p^k(1-p)^{n-k}$, where $c_k$ counts the connected induced subgraphs on $k$ vertices.

| Conjecture (location in paper) | Result here |
|---|---|
| (Sec. 4) Every graph with at least 2 cut vertices has exactly one fixed point $\mathrm{nRel}(G;p)=p$ in $(0,1)$. | **Held** for every connected graph on at most 10 vertices (all 11,716,571 on 10). Every tree on at most 25 vertices with at least 2 cut vertices also passes. |
| (Sec. 3) Every tree of order $\ge4$ has exactly one inflection point in $(0,1)$. | **Held** for every tree on 4 to 25 vertices (104,636,890 trees on 25). |
| (Sec. 5) For connected $G$, every interval of decrease has length $\le 1/2$. | **Held** for every connected graph on at most 10 vertices and every tree on at most 25. |

**Interval of decrease, in more detail.**
- For $n=6$ to $10$ the longest interval of decrease belongs to the path $P_n$:
  - $n=6$: 0.3713, which matches the paper's 0.2137 to 0.5851;
  - $n=7$: 0.4043;
  - $n=8$: 0.4240;
  - $n=9$: 0.4372;
  - $n=10$: 0.4466.
- For the path, the interval runs from about $1/n$ to about $1/2+2/(3n)$. Its length tends to $1/2$ from below: 0.4966 at $n=100$ (`path.py`).
- Lollipops ($K_m$ with a pendant path of length $L$) also stay below $1/2$ for $m\le40$, $L\le80$ (`lolli.py`).

**Method** (`nrel.c`).
- Graphs: $c_k$ comes from a subset DP. $S$ is connected iff some $v\in S$ has $S\setminus v$ connected and a neighbour in it.
- Trees: $c_k$ comes from a subtree-size DP on `gentreeg -p` parent arrays.
- Put $p=x/(1+x)$. Each question becomes a sign question about an integer polynomial on $(0,\infty)$:
  - fixed points: $H_j=c_{j+1}-\binom{n-1}{j}$;
  - $\mathrm{nRel}'$: $D_1(x)=N'(x)(1+x)-nN(x)$;
  - $\mathrm{nRel}''$: $D_2(x)=D_1'(x)(1+x)-(n-1)D_1(x)$.
- Descartes' rule settles almost every case.
  - For fixed points, every graph and tree with $\ge2$ cut vertices had exactly one sign change.
  - For inflection points, the 2,311 trees on 4 to 25 vertices that Descartes could not settle were counted exactly in `infl.py`, using Sturm sequences over $\mathbb Q$ and counting only roots of odd multiplicity. Every one has exactly one inflection point.
- Decrease intervals use a 1/400 grid plus bisection on $D_1$.

**Checks against the paper.**
- 37 of the 112 connected 6-vertex graphs and 383 of the 853 7-vertex graphs have an interval of decrease.
- Exactly 1 graph on 7 vertices and 84 graphs on 8 vertices have three inflection points.
- All four counts match the paper.
- All tree totals match OEIS A000055.
