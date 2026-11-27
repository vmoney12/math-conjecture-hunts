# Faheem–Ahmad–Gutman open problem: minimum Sombor and elliptic Sombor index of unicyclic graphs with ℓ pendant vertices, solved for $n\ge 2\ell$

Nov 26 2026, about 4:45 AM ET. Proof by LP duality with exact certificates, checked against every unicyclic graph with $n\le 19$ vertices. Not posted anywhere.

## The problem

M. Faheem, A. Ahmad, I. Gutman, MATCH Commun. Math. Comput. Chem. 96(3) (2026) 1015–1052. For the Sombor index $\mathrm{SO}(G)=\sum_{uv\in E}\sqrt{d_u^2+d_v^2}$ and the elliptic Sombor index $\mathrm{ESO}(G)=\sum_{uv\in E}(d_u+d_v)\sqrt{d_u^2+d_v^2}$, the paper's Table 4 lists the extremal graphs in $\mathcal U_{n,\ell}$ (connected unicyclic graphs with $n$ vertices and $\ell$ pendant vertices, $1\le\ell\le n-3$) and says: "We leave question marks in Table 4 to indicate that the precise minimizers in $\mathcal U_{n,\ell}$ remain open."

## Result

Write $\mathcal U_{n,\ell}$ for the class above. All bounds below hold for **every** graph in $\mathcal U_{n,\ell}$, for every $n$ and $\ell\ge1$; each is attained exactly in the range stated.

**Theorem 1 (ESO).** For $G\in\mathcal U_{n,\ell}$,
$$\mathrm{ESO}(G)\ \ge\ \max\{A,B\},\qquad A=4\ell\sqrt{10}+10\ell\sqrt{13}+8\sqrt2\,(n-3\ell),\qquad B=4\ell\sqrt{10}+10(n-2\ell)\sqrt{13}+18\sqrt2\,(3\ell-n).$$
Since $A-B=(n-3\ell)(26\sqrt2-10\sqrt{13})$, the maximum is $A$ for $n\ge3\ell$ and $B$ for $n\le3\ell$.

- $n\ge3\ell$: $\min\mathrm{ESO}=A$, and $G$ attains it iff every edge has degree pair $(2,2)$, $(1,3)$ or $(2,3)$. Equivalently: $\Delta\le3$, every pendant vertex hangs on a degree-3 vertex, and no two degree-3 vertices are adjacent. Example: $C_{n-\ell}$ with one pendant vertex at each of $\ell$ pairwise non-adjacent cycle vertices.
- $2\ell\le n\le3\ell$: $\min\mathrm{ESO}=B$, and $G$ attains it iff every edge has degree pair $(1,3)$, $(2,3)$ or $(3,3)$. Equivalently: $\Delta\le3$, every pendant vertex hangs on a degree-3 vertex, and no two degree-2 vertices are adjacent. Example ($\ell\ge3$): $C_\ell$ with a pendant vertex at every cycle vertex, then $n-2\ell$ cycle edges subdivided once each. ($\ell=2$, $n=5$: a triangle with pendant vertices at two corners.)

**Theorem 2 (SO).**

(a) $\ell\ge3$. For $G\in\mathcal U_{n,\ell}$,
$$\mathrm{SO}(G)\ \ge\ \max\{A',B'\},\qquad A'=\ell(\sqrt5+\sqrt{13}+3\sqrt2)+2\sqrt2\,(n-3\ell),\qquad B'=(n-2\ell)(\sqrt5+\sqrt{13})+(3\ell-n)\sqrt{10}+3\sqrt2\,\ell,$$
with $A'-B'=(n-3\ell)(2\sqrt2+\sqrt{10}-\sqrt5-\sqrt{13})$.

The extremal graphs are built from a "core" $H$: a connected unicyclic graph on $\ell$ vertices with $\Delta(H)\le3$. At each core vertex $v$, attach $3-\deg_H(v)$ pendant paths. This gives exactly $\ell$ pendant paths, and every core vertex has degree 3 in $G$.

- $n\ge3\ell$: $\min\mathrm{SO}=A'$, attained exactly by these graphs with every pendant path of length $\ge2$.
- $2\ell\le n\le3\ell$: $\min\mathrm{SO}=B'$, attained exactly by these graphs with every pendant path of length 1 or 2. Exactly $n-2\ell$ of the paths have length 2.

(b) $\ell=1$, $n\ge5$: $\min\mathrm{SO}=\sqrt5+3\sqrt{13}+2\sqrt2\,(n-4)$. It is attained exactly by a cycle with one pendant path of length $\ge2$. ($n=4$: the only graph is a triangle with one pendant vertex.)

(c) $\ell=2$, $n\ge7$: $\min\mathrm{SO}=2\sqrt5+4\sqrt{13}+3\sqrt2+2\sqrt2\,(n-7)$. It is attained exactly by graphs whose two degree-3 vertices are adjacent, with both pendant paths of length $\ge2$. (For $n=5,6$ this bound is valid but not attained. The minima are $17.77830$, from a triangle with pendant vertices at two corners, and $20.45764$, from a triangle with a pendant path of length 2 at one corner and a pendant vertex at another.)

**Corollary.** For $n>2\ell$ the SO-minimal and ESO-minimal graphs never coincide. An ESO minimizer has no edge of type $(1,2)$. An SO minimizer with $n>2\ell$ always has one, because some pendant path has length $\ge 2$. At $n=2\ell$ the two sets are equal.

Sanity check against the literature: the $\ell=1$ value $\sqrt5+3\sqrt{13}+(n-4)\sqrt8$ equals the minimum SO of unicyclic graphs with diameter $D\ge3$ in Alidadi–Parsian–Arianpoor (MATCH 88(3) (2022) 561–572, Theorem 1). Their extremal graph is a cycle with one pendant path.

## Proof

Let $m_{ij}$ ($1\le i\le j$) be the number of edges whose end degrees are $i$ and $j$. Every unicyclic graph satisfies three identities:
$$\sum m_{ij}=n,\qquad \sum m_{ij}\Big(\tfrac1i+\tfrac1j\Big)=n,\qquad \sum m_{ij}\big([i=1]+[j=1]\big)=\ell .$$
The second holds because each vertex $v$ contributes $d_v\cdot\frac1{d_v}=1$. Two valid inequalities are used:

- **(P)**, for $\ell\ge1$: $m_{12}+m_{22}\le n_2$. The vertices of degree $\le2$ induce a disjoint union of paths. A cycle component would be all of $G$, and then $\ell=0$. No path component contains two pendant vertices, since otherwise $G$ would be a path. So the number of components is at least $n_1$, and the number of edges is at most $n_1+n_2-n_1=n_2$. Here $n_2=\frac12\sum m_{ij}([i=2]+[j=2])$, which is linear in $m$.
- **(C)**, for $\ell\le2$: the number of edges with both ends of degree $\ge3$ is at most $\ell-1$. Since $\sum_v(d_v-2)=0$, we have $\sum_{d_v\ge3}(d_v-2)=\ell$. So $\ell=1$ allows one vertex of degree 3, and $\ell=2$ allows one of degree 4 or two of degree 3.

For an index $\sum f(d_u,d_v)$, suppose there are numbers $a,b,g$ and $z\le0$ such that, for every pair of integers $1\le x\le y$ with $(x,y)\ne(1,1)$,
$$f(x,y)\ \ge\ a+b\Big(\tfrac1x+\tfrac1y\Big)+g\big([x=1]+[y=1]\big)+z\,R(x,y),$$
where $\sum m_{ij}R(i,j)\le r$ is one of the inequalities above. Summing over the edges gives index $\ge (a+b)n+g\ell+zr$. Equality holds iff only pairs with equality ("tight types") occur and, when $z<0$, the inequality is tight. The certificates, in exact radicals:

| | $a$ | $b$ | $g$ | $z$ (row) | tight types |
|---|---|---|---|---|---|
| ESO, $A$ | $30\sqrt{13}-40\sqrt2$ | $48\sqrt2-30\sqrt{13}$ | $4\sqrt{10}+10\sqrt{13}-24\sqrt2$ | $0$ | (2,2) (1,3) (2,3) |
| ESO, $B$ | $90\sqrt2-20\sqrt{13}$ | $30\sqrt{13}-108\sqrt2$ | $4\sqrt{10}+54\sqrt2-20\sqrt{13}$ | $0$ | (1,3) (2,3) (3,3) |
| SO, $A'$ | $5\sqrt2$ | $-3\sqrt2$ | $\sqrt5+\sqrt{13}-3\sqrt2$ | $5\sqrt2-2\sqrt{13}$ (P) | (1,2) (2,2) (2,3) (3,3) |
| SO, $B'$ | $9\sqrt2-2(\sqrt5+\sqrt{13}-\sqrt{10})$ | $3(\sqrt5+\sqrt{13}-\sqrt{10})-9\sqrt2$ | $3\sqrt{10}+3\sqrt2-2\sqrt5-2\sqrt{13}$ | $\approx-0.2891$ (P) | (1,2) (1,3) (2,3) (3,3) |
| SO, $\ell\le2$ | $6\sqrt{13}-10\sqrt2$ | $12\sqrt2-6\sqrt{13}$ | $\sqrt5+3\sqrt{13}-8\sqrt2$ | $5\sqrt2-2\sqrt{13}$ (C) | (1,2) (2,2) (2,3) (3,3) |

For the $B'$ row, $z=2\big(a+\tfrac56b-\sqrt{13}\big)$, which makes $(2,3)$ tight.

The inequality is checked exactly (sympy) for all $y\le14$; the smallest slack on a non-tight type is $0.714$ for ESO and $0.149$ for SO. For $y\ge15$ the left side is at least $240$ (ESO) or $15$ (SO). Since $b<0$, the right side is at most $a+\max(g,0)+|z|$, which is below $73$ (ESO) and $10$ (SO).

**Equality classes.**
- **ESO.** Using only the tight types forces $\Delta\le3$, and then $n_1=n_3=\ell$. Solving the three identities gives:
  - for $A$: $m_{13}=\ell$, $m_{23}=2\ell$, $m_{22}=n-3\ell$, which needs $n\ge3\ell$;
  - for $B$: $m_{13}=\ell$, $m_{23}=2n-4\ell$, $m_{33}=3\ell-n$, which needs $2\ell\le n\le3\ell$.
- **SO, $\ell\ge3$.** Tightness of (P) means every component of $G[V_{\le2}]$ contains a pendant vertex. So every degree-2 vertex lies on a pendant path, and the cycle lies inside $V_3$. The tight types exclude $(1,3)$ in case $A'$ (paths of length $\ge2$) and $(2,2)$ in case $B'$ (paths of length $\le2$).
- **SO, $\ell\le2$.** Tightness of (C) for $\ell=2$ means the two degree-3 vertices are adjacent. Excluding $(1,3)$ forces pendant paths of length $\ge2$, which needs $n\ge5$ for $\ell=1$ and $n\ge7$ for $\ell=2$.

## What is still open

$n<2\ell$ (more than half the vertices pendant). There the same LP is not always tight, and the minimizers must have a vertex of degree $\ge4$ (with $\Delta\le3$ one has $n_1=n_3$, so $n\ge2\ell$). In the data the SO and ESO minimizers have maximum degree from 4 up to 7. The exact minima for $n\le19$ are in the data files.

## Checks

- `code/certs.py`: every certificate in exact sympy arithmetic. It checks $z\le0$, finds the tight types exactly, checks a positive slack everywhere else for $y\le14$, and checks the tail. Output: `results/certs_out.txt`.
- `code/eu.c`: exhaustive. For each $(n,\ell)$ it gives the min and max of SO and ESO over all connected unicyclic graphs (`nauty-geng -cq n n:n | ./eu`), with the number of extremal graphs and a graph6 example. Data: `results/uni_5_13.txt`, `results/uni_14_16.txt`, `results/uni_17_19.txt` (every unicyclic graph with $5\le n\le19$).
- `code/vsdata.py`: the formulas against the exhaustive minima. All 86 pairs with $n\ge2\ell$ match, except SO with $\ell=2$ and $n=5,6$, which are excluded above. No bound is ever above the true minimum, including for $n<2\ell$. Output: `results/formulas_vs_exhaustive.txt`.
- `code/eqclass.py`: a second code path. It has its own graph6 parser and recomputes SO and ESO from scratch. For every unicyclic graph with $7\le n\le17$ it checks that "value equals the formula" holds iff "only tight types (and the used inequality is tight)". There were 0 mismatches. Output: `results/eqclass_out.txt`.
- `code/lp.py`, `code/lp2.py`, `code/dual.py`, `code/small_l.py`: the floating-point LPs and their duals, from which the exact certificates were read off.

## Same paper, Theorem 5 (maximum), also checked

The paper's Theorem 5 gives the maximum ESO and SO over $\mathcal U_{n,\ell}$. Its values and its counts of extremal graphs are right for every pair with $5\le n\le19$, 135 pairs in all (`code/thm5.py`, `results/thm5_max_check.txt`). The only slip is a subscript mismatch between Table 4 and the statement of Theorem 5 ($I_{n-\ell-3}$ vs $I_{n-\ell-1}$).

## Literature check (Nov 26)

The 2026 paper itself calls the minimum open. Related papers found:

- J. Das, Y. Prajapaty, arXiv 2212.07732 (2022): maximum SO over unicyclic graphs with $k$ pendant vertices only.
- A. Ali et al., Mathematics 12(23) (2024) 3658, Section 4. Theorem 5 is an upper bound for SO and several other indices. Theorem 6 is a lower bound only for the harmonic, SC and Randić indices, whose extremal graph is the same as the maximizer's.
- Alidadi–Parsian–Arianpoor, MATCH 88(3) (2022) 561–572: minimum SO by diameter, not by pendant vertices.
- Sombor index of trees and unicyclic graphs with a given matching number (arXiv 2103.04645) or a given maximum degree (arXiv 2103.07947): other parameters, not pendant vertices.

None of these gives the minimum SO or ESO with a given number of pendant vertices. One paper, "Extremal unicyclic graphs of Sombor index" (Appl. Math. Comput., 2023), could not be loaded. Its title does not mention pendant vertices, but it was not read.
