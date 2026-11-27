# Minimum hyperbolic Sombor index of trees with k pendant vertices

Nov 26 2026, about 5:15 AM ET. Proof by an exact LP dual certificate; computer checks. Not posted anywhere.

$\mathrm{HSO}(G)=\sum_{uv\in E}\frac{\sqrt{d_u^2+d_v^2}}{\min(d_u,d_v)}$ (Barman–Das; Das–Ahmad, MATCH 96(2) (2026) 513–544; Mondal–Raza, MATCH 96(2) (2026) 545–585).

**The question.** Mondal–Raza's concluding remarks list "extremal graphs for a fixed number of pendant vertices" as an open direction. The only tree result in print is the minimum over all trees ($P_n$). Das–Ahmad's Problem 1 asks the maximum version for general graphs. No paper found gives the minimum over trees with $k$ leaves.

## Theorem (proved here)

Let $T$ be a tree of order $n$ with $k\ge3$ pendant vertices. Then
$$\mathrm{HSO}(T)\ \ge\ \sqrt2\,(n-1)+k\Big(\sqrt5+\frac{\sqrt{13}}2-2\sqrt2\Big)\approx 1.41421\,(n-1)+1.21042\,k .$$
Equality holds iff $\Delta(T)=3$, the $k-2$ vertices of degree 3 induce a subtree, and every pendant path has length at least 2. Such trees exist iff $n\ge 3k-2$, so this is the exact minimum for $n\ge 3k-2$, and the bound is strict for $n<3k-2$.

**Proof.** Let $m_{ij}$ be the number of edges joining degrees $i\le j$. For a tree with $k\ge3$ leaves:

- $\sum m_{ij}=n-1$
- $\sum m_{ij}(1/i+1/j)=n$
- $\sum_j m_{1j}=k$
- (P) $m_{12}\le\sum_{j\ge3}m_{2j}$. The vertices of degree $\le2$ induce paths. Each one holding a leaf ends in an edge to a vertex of degree $\ge3$ (the tree is not a path).

With $a=\sqrt2$, $b=0$, $g=\sqrt5+\frac{\sqrt{13}}2-2\sqrt2$ and $z=\frac{\sqrt{13}}2-\sqrt2>0$, every edge type satisfies
$$f(i,j)\ge a+b\Big(\frac1i+\frac1j\Big)+g[i=1]+z\,c_P(i,j),$$
where $f(i,j)=\sqrt{1+(j/i)^2}$, $c_P(1,2)=-1$, $c_P(2,j)=1$ for $j\ge3$, and $c_P=0$ otherwise. Summing over edges gives the bound.

- Tight types: $(1,2)$, $(2,3)$ and $(i,i)$ for every $i\ge2$.
- Other slacks are at least $0.4333$ for $(2,j\ge4)$ and $0.5376$ for $(1,j\ge3)$. They grow with $j$, since $f$ increases.

**Equality.**

- Every edge must be tight and (P) must hold with equality.
- A vertex of degree $\ge4$ could only have neighbours of its own degree, which is impossible in a finite tree with leaves. So $\Delta=3$.
- No leaf sits next to a degree-3 vertex.
- Equality in (P) rules out degree-2 paths between two degree-3 vertices, so the degree-3 vertices induce a subtree.

## Below $3k-2$: maximum degree 3 is not optimal

For $2k-2\le n<3k-2$, the best tree with $\Delta\le3$ has
$$F_2(n,k)=(k-3)\sqrt2+s\Big(\frac{\sqrt{13}}2+\sqrt5\Big)+(k-s)\sqrt{10},\qquad s=n-2k+2.$$
The shape: a degree-3 subtree with $s$ pendant paths of length 2 and $k-s$ of length 1. The degree-3 LP matches $F_2$ for every such pair with $n<200$. $F_2$ is also the true minimum over all trees with $n\le22$ (exhaustive).

**But $F_2$ is not the minimum in general.** Take $t$ vertices of degree 4 on a path, each brought up to degree 4 with degree-3 children, and give every degree-3 child two pendant paths, $L$ of them of length 2. Then
$$\mathrm{HSO}-F_2=\Big(\frac{10}3-2\sqrt2\Big)-t\Big(3\sqrt2+\sqrt{10}-\frac{10}3-\frac{\sqrt{13}}2-\sqrt5\Big)\approx0.50490-0.03274\,t,$$
which is negative for $t\ge16$.

- Smallest case in this family: $n=134$, $k=68$ ($t=16$, $L=16$). Here $\mathrm{HSO}-F_2=\frac{170}3+8\sqrt{13}+16\sqrt5-50\sqrt2-16\sqrt{10}\approx-0.018956$ (interval arithmetic, 50 digits).
- Also $n=170$, $k=84$: $-0.14992$; $n=276$, $k=124$: $-0.47734$.

So for $n<3k-2$ the minimum stays open. Degree-4 vertices help once $n$ is large, as with the Euler–Sombor version of this problem.

## Checks

- `code/certs.py`: every slack in exact sympy arithmetic, for all types with degrees up to 60 (tails monotone). Output `results/certificate_check.txt`.
- `code/hk.c`: minimum HSO for each $k$ over all trees $n=6..22$ (nauty gentreeg). Output `results/min_hso_trees_by_leaves_n6_22.txt`.
  - The theorem's value matches every pair with $n\ge3k-2$.
  - $F_2$ matches every pair with $2k-2\le n<3k-2$: 98 pairs in all, no mismatch.
  - The bound is never violated and is strict for every $n<3k-2$.
- `code/eqclass.py`: a second code path (networkx). For all 12,204 trees with $n\le17$, $k\ge3$, $n\ge3k-2$, a tree attains the bound exactly when it has the stated structure. No exceptions.
- `code/lp.py`: the edge-type LPs (scipy/HiGHS).
- `code/build4.py`, `code/spine_exact.py`: the degree-4 trees, built in networkx, checked as trees, compared with $F_2$ exactly. Output `results/spine_trees_exact.txt`.

## Literature check

- Read: Das–Ahmad (arXiv 2510.23460 = MATCH 96(2) 513–544), Albalahi–Das–Ali–Barman–Hamza (arXiv 2510.24809), Mondal–Raza (MATCH 96(2) 545–585) and Kırgız (MATCH 97(1) 121–134).
  - The trees results are the minimum over all trees ($P_n$) and the maximum (star).
  - Das–Ahmad's proof contains the weaker bound $(n-1)\sqrt2+k(\sqrt5-\sqrt2)$, sharp only for $k=2$.
- One paper could not be loaded: "Extremal results for the hyperbolic Sombor index of molecular trees" (ScienceDirect S2307410826001380; molecular trees have $\Delta\le4$). Its contents are unknown.
