# Hu–Han Problem 6.1: equality in the signed square-energy bounds

Worked out Nov 26 2026. Proof below, plus a computer check of every connected signed graph to 8 vertices. Not formalised in Lean. Not posted anywhere.

**Status: answered, by a direct adaptation of the unsigned proof of Hu–Liu–Wang (arXiv 2608.17329).** A web search on Nov 26 found no paper that answers the signed problem, but the same group (Fu-Tao Hu is an author of both papers) solved the unsigned case with the same method, so they may well have this already. Treat it as an answer to a fresh open problem that is likely to be routine for its authors.

## The problem

F.-T. Hu and X. Han, "From the Square-Energy Conjecture to Signed Graphs: Sharp Bounds for Positive Square Energy", arXiv 2608.18492.

For a signed graph Σ = (G, σ) with adjacency matrix A, let s⁺(Σ) and s⁻(Σ) be the sums of squares of the positive and of the negative eigenvalues of A. They prove that every connected signed graph of order n and size m satisfies

$$n-1 \le s^+(\Sigma) \le 2m-n+1 .$$

**Problem 6.1.** Characterise, up to switching and isomorphism, the connected signed graphs attaining either bound.

The paper notes that signed trees attain both bounds, balanced complete graphs attain the upper one and antibalanced complete graphs attain the lower one.

## Answer

Let Σ be connected with n ≥ 2. Then

1. $s^+(\Sigma) = 2m-n+1$ if and only if G is a tree or Σ is switching equivalent to $+K_n$ (balanced complete);
2. $s^+(\Sigma) = n-1$ if and only if G is a tree or Σ is switching equivalent to $-K_n$ (antibalanced complete).

So the examples in the paper are the only ones.

## Proof

Write $q = 2m-n+1$. Part 2 follows from part 1 applied to $-\Sigma$, because $s^+(\Sigma)+s^+(-\Sigma) = s^+(\Sigma)+s^-(\Sigma) = \operatorname{tr}A^2 = 2m$. The "if" parts are in the paper: a tree is bipartite, so $s^+ = s^- = m = n-1 = q$, and $+K_n$ has spectrum $n-1, (-1)^{n-1}$, so $s^+ = (n-1)^2 = q$.

For "only if" in part 1, let $X = A^+$ (the positive spectral part, PSD, $AX = XA = X^2$) and $M = X\circ X$, which is doubly nonnegative. Hu–Han's proof of the upper bound is the chain

$$ (s^+)^2 \le \Big(2\sum_{uv\in E}\sigma_{uv}X_{uv}\Big)^2 \le 4S(G,M)^2 \le q\,T(M) = q\,s^+, $$

with $S(G,M) = \sum_{uv\in E}\sqrt{M_{uv}}$ and $T(M) = \mathbf 1^{\top}M\mathbf 1$; the last step is the Liu–Tang–Zhang inequality for doubly nonnegative matrices. If $s^+ = q > 0$, every step is tight:

- **(E1)** $\sigma_{uv}X_{uv} = |X_{uv}|$ on every edge;
- **(E2)** $4S(G,M)^2 = q\,T(M)$ with $T(M) = q$.

**Step A (equality in the DNN inequality).** This step uses only M, so the signs play no role, and it is the same as in the unsigned paper (Hu–Liu–Wang, Lemmas 3.1, 3.3 and Prop. 4.3; I re-derived each piece from the Liu–Tang–Zhang induction). Tightness of (E2) with T > 0 forces:

- every block of G is complete (a 2-connected block that is not complete leaves the strictly negative residual $\frac{q-(n-1)^2}{n(n-2)}\operatorname{tr}M$ in the averaged estimate);
- the matrix $M^c$, obtained from M by folding the non-edge entries onto the diagonal, is $M^c = \sum_B a_B\mathbf 1_B\mathbf 1_B^{\top}$, with $a_B = \big(\tfrac{k_B-1}{k_B}\big)^2$ for a block B with $k_B$ vertices.

Write $c_B = (k_B-1)/k_B$. Consequences:

- **(F1)** With (E1), $X_{uv} = \sigma_{uv}c_B$ for every edge uv of a block B.
- **(F2)** For every vertex x, $X_{xx}^2 + \sum_{y\not\sim x,\,y\ne x}X_{xy}^2 = \sum_{B\ni x}c_B^2$ (the diagonal of $M^c$).
- **(F3)** If h sums to zero on every block, then $h^{\top}M^c h = 0$, which forces $M_{uv}(h_u-h_v)^2 = 0$ for each non-edge uv. So $X_{uv} = 0$ whenever u, v are non-adjacent and some such h has $h_u\ne h_v$.

**Step B (one block).** If G = K_n then M = c²J with c = (n−1)/n. The diagonal of X is nonnegative, so with (F1), $X = c(I+A)$. From $AX = X^2$, every eigenvalue λ of A satisfies $(1+\lambda)\big(\lambda(1-c)-c\big) = 0$, so λ ∈ {−1, n−1}. Since tr A = 0, n − 1 occurs exactly once. Then A + I is PSD of rank 1 with unit diagonal and ±1 entries, so $A+I = ss^{\top}$ with $s\in\{\pm1\}^n$, and Σ is switching equivalent to $+K_n$.

**Step C (two or more blocks).** In the block-cut tree, if G is not a tree, then either some leaf block has at least 3 vertices, or some bridge shares a vertex with a block of at least 3 vertices. To see this, walk from a block of size at least 3 to a leaf block. If that leaf block has size 2, the first bridge on the walk comes right after a larger block.

*(C1) Leaf block L with k ≥ 3 vertices.* Let v be its cut vertex, U = L − v and W = V − L ≠ ∅, and c = c_L. A vertex u ∈ U has non-neighbours exactly W, so by (F2), $X_{uu}^2 + \sum_{w\in W}X_{uw}^2 = c^2$, and in particular $X_{uu}\le c$. For u ≠ u′ in U, $c^2 = X_{uu'}^2 \le X_{uu}X_{u'u'} \le c^2$. So $X_{uu} = c$, $X_{uw} = 0$ for w ∈ W, and, writing $X = Y^{\top}Y$, $y_u = \sigma_{uu'}y_{u'}$.

For z ∈ U − u this gives $X_{zv} = \sigma_{zu}X_{uv}$, so by (F1) every triangle u z v is balanced. Comparing $(AX)_{uv} = \sigma_{uv}(X_{vv}+(k-2)c)$ with $(X^2)_{uv} = \sigma_{uv}(c^2+cX_{vv}+(k-2)c^2)$ gives $X_{vv}(1-c) = (k-1)c^2-(k-2)c$, so $X_{vv} = c$. Now $|y_u|^2 = |y_v|^2 = c$ and $\langle y_u,y_v\rangle = \sigma_{uv}c$, so $y_v = \sigma_{uv}y_u$ and $X_{vw} = \sigma_{uv}X_{uw} = 0$ for all w ∈ W. But v has a neighbour w ∈ W, and by (F1) $|X_{vw}| > 0$. This is a contradiction.

*(C2) Bridge uv, and a block K with t ≥ 3 vertices containing v.* Pick w ∈ K − v.

- For z ∈ N(u) − v, the vertices z and w are non-adjacent, since otherwise uv lies on a cycle. Set h = 1 at w and −1 at another vertex of K − v. Then balance each further block outward along the block-cut tree, away from K, with one ±1 per block. This h is zero on z's side, so (F3) gives $X_{zw} = 0$.
- Likewise, $X_{uz} = 0$ for z ∈ N(w) − v. For this take h = 1 at u, −1 at v and +1 at a vertex of K − v other than z, again balanced outward.

Then, by (F1),

$$(AX)_{uw} = \sigma_{uv}X_{vw} = \sigma_{uv}\sigma_{vw}\tfrac{t-1}{t}, \qquad (XA)_{uw} = X_{uv}\sigma_{vw} = \sigma_{uv}\sigma_{vw}\tfrac12 .$$

AX = XA forces t = 2, a contradiction. The signs cancel identically, which is why the unsigned argument carries over.

So G is a tree or K_n, and Step B finishes part 1. ∎

## Computer check

`sp.cpp` reads every connected graph from `nauty-geng -c n`. It fixes + on a BFS spanning tree and tries every signing of the remaining edges, which gives one representative per switching class. For each it computes $s^+$ with Eigen and prints the cases with $s^+ = n-1$ (part 2; part 1 is the same set negated). `sp2.cpp` also reports the smallest nonzero value of $s^+-(n-1)$.

| n | connected graphs | signings | equality cases | trees | smallest gap above n − 1 |
|---|---|---|---|---|---|
| 3 | 2 | 3 | 2 | 1 | 2.0 |
| 4 | 6 | 18 | 3 | 2 | 0.194 |
| 5 | 21 | 193 | 4 | 3 | 0.0968 |
| 6 | 112 | 4,316 | 7 | 6 | 0.0732 |
| 7 | 853 | 192,817 | 12 | 11 | 0.0603 |
| 8 | 11,117 | 19,402,921 | 24 | 23 | 0.0519 |

At each n the equality cases are exactly the trees plus one complete graph, whose sign mask is all ones (switching equivalent to $-K_n$). The gaps are far above the float tolerance (1e-7). Output: `equality_cases_n3-8.txt`, one line per case with graph6, sign mask and the number of non-tree edges.

## Caveats

- I read Hu–Han and Hu–Liu–Wang through a fetch tool, as text summaries and reconstructions rather than the PDFs themselves, so Step A rests on my re-derivation of their lemmas. The pieces I re-derived are the no-cut-vertex residual, the constant matrix on one complete block, and $p_0 = 0$ with $T_i = q_i$ at a cut vertex. I did not check their printed proofs line by line.
- The proof has not been checked by anyone else.
