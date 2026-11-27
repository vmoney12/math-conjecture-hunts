# Minimum generalized distance spectral radius with given chromatic number (Cui–Tian–Zheng, arXiv 1901.07695): the Problem answered for every α

Worked out Nov 26 2026, 20:52–20:58 UTC. Not posted anywhere. Literature check (below) found no earlier answer for the undirected problem, but it was not exhaustive, and the digraph analogue was already done for all α.

## The problem

S.-Y. Cui, G.-X. Tian, L. Zheng, "On the generalized distance spectral radius of graphs", arXiv 1901.07695 (read through a fetch tool). $D_\alpha(G) = \alpha\,\mathrm{Tr}(G) + (1-\alpha)D(G)$, with $D$ the distance matrix and $\mathrm{Tr}$ the diagonal matrix of transmissions; $\rho_\alpha(G)$ is its spectral radius.

- **Theorem 2.4 (theirs).** For connected $G$ of order $n$ with chromatic number $r$, $3 \le r \le n-1$, and $0 \le \alpha \le 1 - \frac1r$: $\rho_\alpha(G) \ge \rho_\alpha(T_{n,r})$, equality iff $G \cong T_{n,r}$ (Turán graph).
- **Problem (theirs, end of Section 2).** "Characterize the graphs with minimum generalized distance spectral radius among all connected graphs of order n with fixed chromatic number r ≥ 3 for 1 > α > 1/r." The proof of Theorem 2.4 uses $\alpha \le 1 - 1/r$ twice, so the part left open is $1 - 1/r < \alpha < 1$. The question goes back to Cui–He–Tian (LAA 563, 2019) for $r$-partite graphs.

## Result

**Theorem.** For every $0 \le \alpha < 1$, every $n$ and every $2 \le r \le n$, among connected graphs of order $n$ with chromatic number $r$ the Turán graph $T_{n,r}$ is the unique minimizer of $\rho_\alpha$. At $\alpha = 1$ it is still a minimizer ($\rho_1 = $ maximum transmission), but not unique when $r \nmid n$.

So the answer to the Problem is the Turán graph, for the whole range.

## Proof

**Step 1 (reduce to complete multipartite graphs).** Let $G$ have colour classes $V_1, \dots, V_r$ (all nonempty) and let $K = K_{n_1,\dots,n_r}$ be the complete $r$-partite graph on these classes. $G$ is a spanning subgraph of $K$, so $d_G(u,v) \ge d_K(u,v)$ for all $u, v$ and hence $D_\alpha(G) \ge D_\alpha(K)$ entrywise. If $G \ne K$, some pair in different classes has $d_G \ge 2 > 1 = d_K$, so for $\alpha < 1$ the off-diagonal entry is strictly larger. Both matrices are nonnegative and irreducible, so by Perron–Frobenius $\rho_\alpha(G) > \rho_\alpha(K)$. It remains to compare complete $r$-partite graphs.

**Step 2 (secular equation).** In $K$ a vertex of part $i$ has transmission $(n - n_i) + 2(n_i - 1) = n + n_i - 2$. The Perron vector is constant on each part (the part's symmetric group fixes it); call the values $x_i > 0$ and put $S = \sum_j n_j x_j$. The eigen-equation at a vertex of part $i$ is
$$\rho x_i = \alpha(n + n_i - 2)x_i + (1-\alpha)\big[2(n_i - 1)x_i + S - n_i x_i\big] = (\alpha n + n_i - 2)\,x_i + (1-\alpha)S .$$
With $\mu = \rho - \alpha n + 2$ this gives $x_i = (1-\alpha)S/(\mu - n_i)$; positivity forces $\mu > \max_i n_i$, and multiplying by $n_i$ and summing,
$$F_{\mathbf n}(\mu) := \sum_{i=1}^r \frac{n_i}{\mu - n_i} = \frac{1}{1-\alpha}.$$
On $\mu > \max n_i$, $F_{\mathbf n}$ falls strictly from $+\infty$ to $0$, so $\mu$ is its unique root there and $\rho_\alpha(K) = \alpha n - 2 + \mu_{\mathbf n}$.

**Step 3 (convexity).** For fixed $\mu$, $g(t) = t/(\mu - t) = -1 + \mu/(\mu - t)$ is strictly convex on $t < \mu$. The balanced vector $\mathbf b$ (parts $\lceil n/r \rceil$ and $\lfloor n/r \rfloor$) is majorized by every integer vector $\mathbf n$ with $r$ positive parts summing to $n$, so by Karamata $F_{\mathbf b}(\mu) \le F_{\mathbf n}(\mu)$ for every $\mu > \max n_i$, strictly unless $\mathbf n$ is a rearrangement of $\mathbf b$. Evaluate at $\mu = \mu_{\mathbf n}$ (which exceeds $\max n_i \ge \max b_i$): $F_{\mathbf b}(\mu_{\mathbf n}) < F_{\mathbf n}(\mu_{\mathbf n}) = \frac{1}{1-\alpha} = F_{\mathbf b}(\mu_{\mathbf b})$, and $F_{\mathbf b}$ is decreasing, so $\mu_{\mathbf n} > \mu_{\mathbf b}$. Hence $\rho_\alpha(K_{\mathbf n}) > \rho_\alpha(T_{n,r})$ for every unbalanced $\mathbf n$. ∎

At $\alpha = 1$, $\rho_1 = \max_v \mathrm{Tr}(v)$; Step 1 holds weakly and $\max \mathrm{Tr}(K_{\mathbf n}) = n + \max n_i - 2$ is minimized by $\mathbf b$. If $r \nmid n$, deleting an edge of $T_{n,r}$ between two vertices of smaller parts raises their transmission to $n + \lceil n/r \rceil - 2$, the same maximum, so uniqueness fails there.

**Remark on Theorem 2.4's closed form.** $\rho_\alpha(T_{n,r}) = \big(n + 2d + \alpha n - 3 + \sqrt{(n(1-\alpha)-1)^2 + 4s(1-\alpha)(d+1)}\big)/2$ with $n = rd + s$ is correct for every $\alpha < 1$ when $s > 0$ (the root is always the larger one, since the quadratic is negative at $\mu = d+1$). When $s = 0$ the true value is $n + d - 2$ for every $\alpha$, and the formula gives that only for $\alpha \le 1 - 1/n$ (`closed.py`).

## Checks

- `allg.py`, `allg_out.txt`: every connected graph on 4–8 vertices (11,117 at $n = 8$), chromatic number by backtracking, $\rho_\alpha$ from the matrix at 11 values of $\alpha$ from 0 to 0.999 and every $3 \le r \le n-1$: $T_{n,r}$ is the unique minimizer in all 165 cases. `allg9.py`, `allg9_out.txt`: the same at $n = 9$ (261,080 connected graphs, 66 cases), no exception.
- `partitions.py`, `partitions_out.txt`: every partition of $n \le 40$ into $3 \le r < n$ parts, 10 values of $\alpha$ up to 0.999 (7,030 $(n, r, \alpha)$ cases): the balanced partition is the unique minimizer. The secular-equation root matches the matrix spectral radius to $8 \times 10^{-14}$ relative for $n \le 24$.
- `closed.py`, `closed_out.txt`: the closed form above against the matrix for $n \le 30$, 61 values of $\alpha$.

## Literature check

Read: 1901.07695 (statements above); Xu–Xi, arXiv 2402.03404 (cites the paper, says Cui et al. "characterized the unique graph" with no α range, no further result); Xi–So–Wang, arXiv 1811.08322 (digraph analogue for dichromatic number, all $0 \le \alpha < 1$, with transitive tournaments inside the parts, so the undirected case is not literally a special case, though the method is close); Rather, arXiv 2604.10785 (distance Laplacian only); Wu–Lu–Kang, EJC 33(2) P2.48 (the adjacency-based $A_\alpha$, not $D_\alpha$). No paper found that states the undirected answer for $\alpha > 1 - 1/r$. Since the argument is short and the digraph twin is known, treat novelty as uncertain.
