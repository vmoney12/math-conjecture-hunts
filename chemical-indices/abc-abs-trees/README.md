# ABC(T) = ABS(T) for trees: no solution with maximum degree ≤ 48 (partial answer, not a counterexample)

Nov 25, 2026 (about 7:55 PM ET). Computer-assisted, with an exact rational certificate. Nothing has been posted or submitted anywhere.

## The question

A. Ali, I. Gutman, I. Redžepović, J. P. Mazorodze, A. M. Albalahi, A. E. Hamza, "On the difference of atom-bond sum-connectivity and atom-bond-connectivity indices", *MATCH Commun. Math. Comput. Chem.* 91 (2024) 725–740; repeated as Problems 6 and 7 of the 2024 ABS review.

With
$$\Theta(G)=ABC(G)-ABS(G)=\sum_{uv\in E}\Big(\sqrt{\tfrac{d_u+d_v-2}{d_ud_v}}-\sqrt{\tfrac{d_u+d_v-2}{d_u+d_v}}\Big),$$
they found $\Theta\ne0$ for all trees with $3\le n\le15$ and asked to extend this to larger $n$ or to "discover a tree (or a graph with minimum degree 1) for which $\Theta=0$". Problem 7 asks whether $\lim t_n/T_n$ exists, where $t_n$ counts $n$-vertex trees with $\Theta<0$ and $T_n$ all $n$-vertex trees.

(For $\delta\ge2$ it is known that $ABS>ABC$ unless every edge is of type $(2,2)$, i.e. $G$ is a cycle.)

## Results

1. **Every connected graph with maximum degree $\le48$ and $\Theta=0$ is a cycle or a tree.**
2. **No tree with maximum degree $\le48$ has $\Theta=0$, at any order.** Together with 1: for connected graphs with $\Delta\le48$, $ABC=ABS$ holds only for cycles.
3. **All trees with $n\le26$** (about 451 million): $\Theta\ne0$; smallest $|\Theta|$ at $n=26$ is $4.96\times10^{-7}$.
4. The integer program also finds no tree with $\Delta\le64$ or $\Delta\le96$ (solver-certified only).

The method can't settle unbounded degree as it stands (see "Limits").

## How

Each edge term is a rational combination of square roots of squarefree integers, and these are linearly independent over $\mathbb Q$. So $\Theta=0$ holds exactly iff, for each squarefree $r$, the coefficients of $\sqrt r$ sum to 0. That is a linear system in the edge-type counts $m_{xy}$. Add the degree equations $\sum(\text{endpoints of degree }d)=d\,n_d$.

**Step 1: a linear bound (exact).** Over all nonnegative solutions with degrees $\le D$, minimise $n-m$ with the non-$(2,2)$ edges normalised to 1. `code/cert.py` solves this LP and then builds and checks a rational dual certificate exactly (Python `Fraction`, every one of the $\binom{D+1}{2}+D$ dual constraints verified):

- $D=24$: $n-m\ge\frac1{24}\,m'$, where $m'$ is the number of non-$(2,2)$ edges. Certificate `cert_D24.txt`.
- $D=48$: $n-m\ge0.0389011\,m'$, i.e. $m'\le25.706$. Certificate `cert_D48.txt`.

The type $(2,2)$ has $\Theta$-term exactly 0. So any graph with $\Theta=0$, $\Delta\le48$ and at least one non-$(2,2)$ edge has $n>m$. A connected graph has $n-m\le1$, so $n-m=1$: it is a tree (result 1). A tree has $n-m=1$, so $m'\le25$.

**Step 2: contract.** Contracting an edge between two degree-2 vertices of a tree keeps it a tree, keeps every other edge type, and removes one $(2,2)$ edge, so $\Theta$ is unchanged. A tree with $\Theta=0$ and $\Delta\le48$ therefore contracts to one with no $(2,2)$ edges and at most 25 edges, i.e. at most 26 vertices.

**Step 3: enumerate.** `code/th.c` reads every tree with $3\le n\le26$ from `nauty-gentreeg -p` and sums $\Theta$ in long double. None comes within $10^{-9}$ of 0 (the minimum, $4.96\times10^{-7}$, is far above rounding error). This proves result 2.

**Independent path:** `code/milp2.py`, an integer program on the same radicand system with a connectivity flow over degree classes and $n-m=1$, is infeasible for $\Delta\le16,24,32,48,64,96$ (HiGHS). With $m\ge n-1$, a leaf, and $(2,2)$ edges allowed, it is also infeasible for $\Delta\le24$ and $\Delta\le48$.

## Problem 7: $t_n/T_n$

Exhaustive counts (they match the paper's and an earlier double check up to $n=19$):

| n | 19 | 20 | 21 | 22 | 23 | 24 | 25 | 26 |
|---|---|---|---|---|---|---|---|---|
| $T_n$ | 317,955 | 823,065 | 2,144,505 | 5,623,756 | 14,828,074 | 39,299,897 | 104,636,890 | 279,793,450 |
| $t_n$ | 103,658 | 334,931 | 1,050,458 | 3,208,151 | 9,582,224 | 28,062,053 | 80,871,627 | 230,154,637 |
| $t_n/T_n$ | 0.326 | 0.407 | 0.490 | 0.570 | 0.646 | 0.714 | 0.773 | 0.823 |

The mean of $\Theta$ over all $n$-vertex trees falls by about $0.0203$ per vertex ($0.0986$ at $n=16$, $-0.0631$ at $n=24$), while its standard deviation grows like $\sqrt n$ ($0.084$ to $0.107$). So the sign of $\Theta$ is negative with probability tending to 1, which points to $\lim t_n/T_n=1$. This is numerical evidence, not a proof; a proof would need a law of large numbers for this local additive functional on uniform unlabelled trees.

## Limits

- At $D=64$ the LP bound drops to $n-m\ge0.0076\,m'$ (up to 131 non-$(2,2)$ edges), too many to enumerate, so result 2 stops at 48 here. The integer program covers 64 without a certificate.
- Nothing here proves the statement for unbounded maximum degree.

## Is it still open?

Per the 2024 ABS review (Problems 6 and 7) and the subagent check on Nov 25, 2026, yes. We did not find a later paper on it. Not read: papers citing MATCH 91 (2024) 725–740 one by one.
