# Lin's bipartite $S_k(D) \ge 2n-2k$ question (arXiv 1805.09661, Problem 3) and Lu–Lu's theorem (DAM 314, 2022): inequality for all $n$, equality claim false at $k = 2$

Worked out Nov 26 2026, 21:31–21:42 UTC. Not posted anywhere. Literature check (below) found no correction of the published equality statement, but it was not exhaustive.

## The problem and the published answer

H. Lin, "On the sum of k-th largest distance eigenvalues of graphs", arXiv 1805.09661 (Discrete Appl. Math. 259, 2019), concluding remarks, read through a fetch tool:

> **Problem 3.** Let $G$ be a connected bipartite graph of order $n$. For an integer $k \ge 2$ and sufficiently large $n$ with respect to $k$, does there always hold $S_k(G) \ge 2n - 2k$, where the equality holds if and only if $G \cong K_{r,n-r}$ for $1 \le r \le n-1$?

Here $S_k$ is the sum of the $k$ largest eigenvalues of the distance matrix $D$. Lin proved the tree case.

J. Lu and L. Lu, "A short note on the sum of k largest distance eigenvalues of bipartite graphs", Discrete Appl. Math. 314 (2022) 249–251 (read through a fetch tool, PDF from the author's page), state:
- **Theorem 1.** $S_2(D(G)) \ge 2n - 4$ for every connected bipartite $G$, with equality iff $G = K_{r,n-r}$.
- **Theorem 2.** For $k \ge 2$ and $n$ sufficiently large with respect to $k$, $S_k(D(G)) \ge 2n - 2k$, with equality iff $G = K_{r,n-r}$.

Their proof applies Ky Fan to the two part indicators, and for the equality case asserts that a non-complete bipartite graph has two vertices of the same part at distance more than 2 (as the fetch tool reported it). That fails for $K_{r,r}$ minus a perfect matching.

## Results

Let $G$ be connected bipartite with parts $X, Y$, $|X| = a$, $|Y| = b$, $n = a + b$.

**Theorem A (inequality, every $n$).** For every $2 \le k \le n$, $S_k(D(G)) \ge 2n - 2k$. (Same proof for any connected $G$: $S_k(D) \ge 2n-2k$ for $\chi(G) \le k \le n$.)

**Theorem B ($3 \le k \le n-1$).** $S_k(D(G)) = 2n - 2k$ iff $G = K_{a,b}$. No largeness condition on $n$.

**Theorem C ($k = 2$, the equality claim is false).** $S_2(D(G)) = 2n - 4$ iff all three hold:
1. $G$ is biregular, with degrees $d_X$ on $X$ and $d_Y$ on $Y$;
2. any two vertices on the same side have a common neighbour;
3. $\sqrt{(a-b)^2 + (3b - 2d_X)(3a - 2d_Y)} \le n - 2\theta_2$, where $\theta_2$ is the second largest adjacency eigenvalue of $G$.

Complete bipartite graphs satisfy these, but so do many others:
- $K_{r,r}$ minus a perfect matching for every $r \ge 4$ ($n = 2r \ge 8$; $r = 4$ is the cube $Q_3$). Distance spectrum $3r,\ r-4,\ 0^{(r-1)},\ (-4)^{(r-1)}$, so $S_2 = 4r - 4 = 2n - 4$. ($r = 3$ is $C_6$, where $S_2 = 9 > 8$.)
- More generally $K_{a,a} - H$ for any $h$-regular bipartite $H$ with $a \ge 4h$.
- Odd order: $K_{5,10}$ minus five disjoint cherries (each vertex of the 5-side misses 2 vertices, each vertex of the 10-side misses 1), $n = 15$. Exact characteristic polynomial $(x+2)^5(x^2-26x+46)(x^2+4x-4)^4$, so $S_2 = 26 = 2n - 4$. The same kind of construction works at $n = 21, 25$ (`oddfam_out.txt`).
- For prime $n$ there is no non-complete connected biregular bipartite graph ($a(d_X + d_Y) = n d_Y$ forces $d_X + d_Y = n$), so there the equality claim is true.

So the equality part of Lin's Problem 3 and of Lu–Lu's Theorem 1 (and Theorem 2 at $k = 2$) is false for every even $n \ge 8$ and for some odd $n$; "sufficiently large $n$" does not rescue it. The inequality is true for all $n$, and for $k \ge 3$ the equality statement is true for all $n \ge k+1$ ($k = n$ is trivial: $S_n = \operatorname{tr} D = 0$).

## Proofs

**Ky Fan.** $S_k(D) = \max \operatorname{tr}(Q^{\mathsf T} D Q)$ over $n \times k$ matrices with $Q^{\mathsf T}Q = I$. If the maximum is attained at $Q$, then the column space of $Q$ is $D$-invariant: writing $w_i = \|Q^{\mathsf T}v_i\|^2 \in [0,1]$ for an orthonormal eigenbasis, $\sum w_i = k$ and $\operatorname{tr} = \sum \lambda_i w_i$, so equality forces $w_i = 1$ for $\lambda_i > \lambda_k$ and $w_i = 0$ for $\lambda_i < \lambda_k$, and the column space is a sum of eigenspace pieces.

**Theorem A.** Partition $V$ into nonempty sets $V_1, \dots, V_k$, each inside $X$ or inside $Y$ (possible for $2 \le k \le n$), and let $q_i = \mathbf 1_{V_i}/\sqrt{|V_i|}$. Two vertices on the same side are at even distance, so at least 2, and
$$\operatorname{tr}(Q^{\mathsf T}DQ) = \sum_i \frac{1}{|V_i|}\sum_{u \ne v \in V_i} d(u,v) \ge \sum_i 2(|V_i| - 1) = 2n - 2k. \;∎$$

**Theorem B.** Suppose $S_k = 2n-2k$ with $3 \le k \le n-1$. Then every admissible partition attains equality, so in each one all within-set distances are 2 and the span of the indicators is $D$-invariant. If $a = 1$ or $b = 1$, $G$ is a star. Otherwise fix $x_0 \in X$ and $y_1, y_2 \in Y$. The partition $\{x_0\}$, then $X \setminus \{x_0\}$ in $s$ sets ($1 \le s \le a-1$), then $Y$ in $t$ sets with $y_1, y_2$ together ($1 \le t \le b-1$) has $1 + s + t$ parts, which can be any number from 3 to $n-1$. Invariance applied to $q = e_{x_0}$ says column $x_0$ of $D$ is constant on each set, so $d(x_0, y_1) = d(x_0, y_2)$. Hence $d(x_0, \cdot)$ is constant on $Y$; $x_0$ has a neighbour there, so it is adjacent to all of $Y$. So $G$ is complete bipartite. Conversely $D(K_{a,b})$ has eigenvalue $-2$ with multiplicity $n-2$ and two others summing to $2n-4$, both at least $-2$, so $S_k = 2n - 2k$. ∎

**Theorem C.** For $k = 2$ the only admissible partition is $\{X, Y\}$, so equality holds iff all same-side distances are 2 (condition 2) and $W = \operatorname{span}\{\mathbf 1_X, \mathbf 1_Y\}$ is $D$-invariant and carries the top two eigenvalues. With condition 2 the diameter is at most 3: cross distances are 1 (adjacent) or 3. For $y \in Y$, $(D\mathbf 1_X)_y = \deg y + 3(a - \deg y) = 3a - 2\deg y$, so invariance is biregularity (condition 1), and on $W$, $D$ acts by
$$M = \begin{pmatrix} 2(a-1) & 3b - 2d_X \\ 3a - 2d_Y & 2(b-1)\end{pmatrix}, \qquad \mu_{1,2} = n - 2 \pm \sqrt{(a-b)^2 + (3b-2d_X)(3a-2d_Y)} .$$
On $W^\perp$ the block all-ones parts vanish, so $D = -2I - 2A$ there. $W$ is $A$-invariant and contains the eigenvectors of $\pm\sqrt{d_Xd_Y}$, so by the symmetry of a bipartite spectrum the largest eigenvalue of $D$ on $W^\perp$ is $2\theta_2 - 2$. The top two eigenvalues are $\mu_1, \mu_2$ (sum $2n-4$) iff $\mu_2 \ge 2\theta_2 - 2$, which is condition 3. ∎

For $K_{a,a} - H$ with $H$ $h$-regular: condition 2 holds since two vertices of one side share at least $a - 2h > 0$ neighbours; $3a - 2d = a + 2h$; and on $W^\perp$, $A_G = -A_H$, so $\theta_2 \le h$. Condition 3 becomes $a + 2h \le 2a - 2\theta_2$, implied by $a \ge 4h$.

## Checks

- `p3eq.py`, `p3eq_out.txt`: every connected bipartite graph on 4 to 11 vertices (25,598 at $n = 11$), every $2 \le k \le n$: no violation of $S_k \ge 2n-2k$. Non-complete equality cases occur only at $k = n$ (trivial) and at $k = 2$ for $n = 8$ ($Q_3$) and $n = 10$ ($K_{5,5}$ minus a matching).
- `k2eq.py`, `k2eq_out.txt`: connected bipartite graphs on 6 to 12 vertices (212,780 at $n = 12$): the characterization of Theorem C agrees with the direct eigenvalue sum on every graph (no mismatch, no non-biregular equality case). Non-complete equality at $k = 2$: exactly one graph each at $n = 8, 10, 12$, namely $K_{r,r}$ minus a perfect matching. None at $n = 7, 9, 11$.
- `kmm.py`, `kmm_out.txt`: exact sympy spectra of $K_{r,r}$ minus a perfect matching for $r = 3..9$; equality for $r \ge 4$; the graphs found at $n = 8, 10$ are isomorphic to $Q_3$ and $K_{5,5} - M$.
- `oddfam.py`, `oddfam_out.txt`: random biregular complements of $K_{a,b}$ for $n \le 25$; smallest odd example $n = 15$ with the exact characteristic polynomial above.
- `k2eq13_out.txt`: all 2,241,730 connected bipartite graphs on 13 vertices: no non-complete biregular graph and no non-complete equality case, by direct eigenvalues and by the characterization, as Theorem C predicts for prime $n$.

## Literature check

Read: Lin 1805.09661 (statement); Lu–Lu, DAM 314 (2022) 249–251, through a fetch tool (theorems as above; the paper does not mention $Q_3$ or $K_{r,r}$ minus a matching). A search for a corrigendum or a later counterexample found nothing. The inequality was already proved by Lu–Lu (for $k \ge 3$ only for large $n$); new here: the inequality and the $k \ge 3$ equality case for every $n$, and that the published $k = 2$ equality statement is false, with the full characterization.
