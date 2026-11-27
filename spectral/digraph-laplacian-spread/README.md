# Laplacian spread of balanced digraphs (Barrett–Cameron–Evans–Hall–Kempton, arXiv 2206.15410): Conjectures 6.1 and 6.2 proved

Worked out Nov 26 2026, 20:18–20:30 UTC. Not posted anywhere. Literature check (below) found no earlier proof, but it was not exhaustive.

## The conjectures

W. Barrett, T. R. Cameron, E. Evans, H. T. Hall, M. Kempton, "On the Laplacian spread of digraphs", arXiv 2206.15410. Read through a fetch tool (text conversion). For a digraph $\Gamma$ on $n$ vertices, $L = D^+ - A$ with $D^+$ the out-degrees,
$$\alpha(\Gamma) = \min_{x \perp e,\ \|x\| = 1} x^{\mathsf T} L x,\qquad \beta(\Gamma) = \max_{x \perp e,\ \|x\| = 1} x^{\mathsf T} L x,\qquad \operatorname{sp}(\Gamma) = \beta - \alpha .$$
$\Gamma$ is balanced if $d^+(i) = d^-(i)$ for all $i$; $\overline\Gamma$ has exactly the arcs not in $\Gamma$.

- **Conjecture 6.1.** "There is no balanced digraph that satisfies $0 < sp(\Gamma) < 1$."
- **Conjecture 6.2.** "If $\Gamma$ is a balanced digraph with order $n \geq 3$ and $\operatorname{sp}(\Gamma) \in \{0,1\}$, then $\Gamma$ is a regular digraph." For sp = 0 the paper adds "$\Gamma$ is a regular tournament"; for sp = 1, "$n \geq 4$ is even and $\Gamma$ or $\overline{\Gamma}$ is a $\frac{n-2}{2}$-regular digraph."

The paper's evidence is computed data for balanced digraphs of orders 6 and 7.

## Result

**Theorem.** Let $\Gamma$ be a balanced digraph on $n \ge 2$ vertices. Then $\operatorname{sp}(\Gamma) \in \{0\} \cup [1, \infty)$. Moreover:
- $\operatorname{sp}(\Gamma) = 0$ iff $\Gamma$ is empty, complete (all $n(n-1)$ arcs), or a regular tournament;
- $\operatorname{sp}(\Gamma) = 1$ iff $n \ge 4$ is even and $\Gamma$ or $\overline\Gamma$ is a balanced orientation of the cocktail party graph $K_{2,2,\dots,2}$ (so it has out-degree $(n-2)/2$ at every vertex).

So Conjecture 6.1 is true, and Conjecture 6.2 is true; its sp = 0 description should also list the complete and the empty digraph (both are regular, so the main statement stands).

## Proof

**Reduction.** Let $M = A + A^{\mathsf T}$, a symmetric matrix with zero diagonal and entries $m_{uv} \in \{0,1,2\}$. Since $\Gamma$ is balanced, $L + L^{\mathsf T} = 2D^+ - M = L(M)$, the Laplacian of the multigraph $M$, whose degrees are $D_u = d^+(u) + d^-(u) = 2d^+(u)$. So $x^{\mathsf T} L x = \tfrac12 x^{\mathsf T} L(M) x$, and with $s(M) = \lambda_{\max} - \lambda_{\min}$ of $L(M)$ on $e^\perp$, $\operatorname{sp}(\Gamma) = s(M)/2$. For the complement, $M' = 2(J - I) - M$ and $L(M') = 2(nI - J) - L(M)$, so $s(M') = s(M)$.

It suffices to show: **if $s(M) \le 2$, then $M \in \{O,\ J - I,\ 2(J-I),\ C,\ 2(J-I) - C\}$**, where $C$ is the cocktail party graph on $n$ vertices ($n$ even). These have $s = 0, 0, 0, 2, 2$ (for $n \ge 4$; $L(C)$ has $e^\perp$-eigenvalues $n-2$ and $n$).

**Step 1 (regularity).** For $x = e_u - e/n \perp e$: $x^{\mathsf T} L(M) x = D_u$ and $\|x\|^2 = 1 - 1/n$, so every $nD_u/(n-1)$ lies in $[\lambda_{\min}, \lambda_{\max}]$ and $s(M) \ge n(D_{\max} - D_{\min})/(n-1)$. All $D_u$ are even, so unless $M$ is regular, $s(M) \ge 2n/(n-1) > 2$. Hence $M$ is $D$-regular with $D$ even.

**Step 2 (a row inequality).** Suppose the $e^\perp$-spectrum of the adjacency matrix $M$ lies in $[c, c+2]$ (equivalent to $s(M) \le 2$ for regular $M$). Put $t = -c-1$ and $S = M + tI - tJ$. Then $S$ has zero diagonal, $S_{uv} = m_{uv} - t$, $Se = \mu e$ with $\mu = D - t(n-1)$, and on $e^\perp$ it acts as $M + tI$, with spectrum in $[-1, 1]$. So $S^2 \preceq \frac{\mu^2}{n}J + I - \frac{1}{n}J$. The $(u,u)$ entry, multiplied by $n$, with $\sum_{v\ne u}(m_{uv}-t) = \mu$ and $n\sum s_v^2 - (\sum s_v)^2 = \sum_{v<w}(s_v - s_w)^2 + \sum s_v^2$ over the $n-1$ vertices $v \ne u$, gives
$$\sum_{\substack{v<w\\ v,w\ne u}} (m_{uv} - m_{uw})^2 \;+\; \sum_{v \ne u} (m_{uv} - t)^2 \;\le\; n - 1. \tag{$\star$}$$
Let $k_j = \#\{v \ne u : m_{uv} = j\}$, so $k_0 + k_1 + k_2 = n-1$ and the first sum is $k_0k_1 + k_1k_2 + 4k_0k_2$.
- (a) If $k_0, k_2 \ge 1$: $4k_0k_2 \ge k_0 + k_2 + 2$ (as $4ab - a - b - 2 = (a-1)(4b-1) + 3(b-1)$) and $k_1(k_0 + k_2) \ge k_1$, so the left side exceeds $n-1$. Impossible.
- (b) If $k_2 = 0$ and $k_0, k_1 \ge 1$: $k_0t^2 + k_1(1-t)^2 \ge k_0k_1/(n-1)$, so $k_0k_1 \cdot \frac{n}{n-1} \le n-1$, i.e. $k_0k_1 \le n - 2 + \frac1n$. But $(k_0-1)(k_1-1) \ge 0$ gives $k_0k_1 \ge n-2$, with equality iff $\min(k_0,k_1) = 1$. So $\min(k_0, k_1) = 1$.
- (c) If $k_0 = 0$ and $k_1, k_2 \ge 1$: the same with $m \mapsto 2 - m$, $t \mapsto 2 - t$: $\min(k_1, k_2) = 1$.

**Step 3 (assembly).** Let $s(M) \le 2$, so $M$ is $D$-regular and $(\star)$ holds at every vertex.
- If some vertex has a 0 in its row, then by (a) it has no 2, so $D = k_1 \le n-2$. A vertex with a 2 would have no 0, so $D = k_1 + 2k_2 = n - 1 + k_2 \ge n$; hence no entry is 2 and $M$ is a simple $D$-regular graph. By (b), at each vertex $k_1 = 0$ or $\min(k_0, k_1) = 1$, so $D \in \{0, 1, n-2\}$. $D$ is even, so $D = 0$ ($M = O$) or $D = n-2$ with $n$ even (each vertex has exactly one non-neighbour, $M = C$).
- If no entry is 0 but some entry is 2, apply this to $M' = 2(J-I) - M$ (regular, even degree $2(n-1) - D$, $s(M') = s(M)$): $M' \in \{O, C\}$, so $M \in \{2(J-I),\ 2(J-I) - C\}$.
- If every entry is 1, $M = J - I$: $\Gamma$ is a tournament, regular because balanced.

**Translation.** $M = O$: empty; $M = 2(J-I)$: complete; $M = J - I$: regular tournament. $M = C$: matched pairs carry no arc and every other pair exactly one, so $\Gamma$ is a balanced orientation of $K_{2,\dots,2}$; $M = 2(J-I) - C$: then $\overline\Gamma$ is. Every balanced orientation of $K_{2,\dots,2}$ ($n \ge 4$, all degrees $n-2$ even, so one exists) has $s = 2$, $\operatorname{sp} = 1$. ∎

Remark: without the parity of Step 1, the same argument shows that a regular multigraph with $s \le 2$ is, up to $M \mapsto 2(J-I) - M$, empty, a perfect matching, $K_{2,\dots,2}$, or $K_n$ (lemma.py checks this to 5 vertices).

## Checks

- `sp.cpp`: every balanced digraph to 8 vertices, enumerated as pairs (support graph $G$ from `nauty-geng`, even subgraph of $G$ carrying the single arcs; any even subgraph has an Eulerian orientation, and $L(M)$ depends only on this pair). Gray code over a cycle-space basis, Eigen eigenvalues. 19,605,678 patterns at $n = 8$ (`sp3to7.txt`, `sp8.txt`). At $n = 9$, 4,708,727,833 patterns for Conj 6.1/6.2, eigenvalues only where $D_{\max} - D_{\min} \le 1$ (`sp9_conj61_62.txt`).
  - No $\operatorname{sp} \in (0,1)$ at any $n \le 9$. Smallest positive sp: 1 ($n = 4, 6, 8$), $\sqrt5/2 \approx 1.1180$ ($n=5$), 1.5245 ($n=7$), 1.5 ($n=9$).
  - sp = 1 patterns: 4, 16, 106 at $n = 4, 6, 8$, which is exactly $1 + (n-1)!!$ as the theorem predicts (support $K_{2,\dots,2}$ with all single arcs, plus support $K_n$ with 2-cycles on one of $(n-1)!!$ perfect matchings); none at odd $n$. All satisfy Conj 6.2.
  - sp = 0 only for the empty digraph, the complete digraph and regular tournaments.
- `brute.py`, `brute_out.txt`: independent brute force over all labelled digraphs on 4 and 5 vertices, straight from $L = D^+ - A$ projected onto $e^\perp$ (no reduction): same smallest positive sp and no violation.
- `lemma.py`, `lemma_out.txt`: every regular multigraph with multiplicities 0, 1, 2 on 3 to 5 vertices: $s \le 2$ only for the list in the Remark.

## Conjectures 6.3 and 6.6 (held)

6.3: for balanced $\Gamma$, $x = \alpha(\Gamma)$, $y = \alpha(\overline\Gamma) = n - \beta(\Gamma)$, if $x, y \le 1$ then $xy(2 - xy) \ge n(1-x)(1-y)(n-2-x-y)$. 6.6: if $x, y \le 1$ and the inequality fails then $x = 0$ or $y = 0$. Both hold for every balanced digraph to 8 vertices (109,215 applicable patterns at $n = 8$; the minimum slack is 0, at $x = 0$, $y = 1$). The paper's data covered orders 6 and 7. Not proved here; Conjectures 6.4, 6.5 (polygonal digraphs) and 6.7 (vague linear bound) not tested.

## Literature check

Read: 2206.15410 (statements above); Borchen Li, arXiv 2411.02440 (corrigendum on the undirected Laplacian spread conjecture; gives $\operatorname{sp} \le n - 1/2$ for balanced digraphs, an upper bound, not these). Searches for later work on these conjectures found nothing else. Treat novelty as likely but unconfirmed.
