# Liu–Miao conjecture on book-free non-bipartite graphs: small counterexamples

Worked out Nov 26 2026. Exact check plus exhaustive computer search. Not formalised in Lean. Not posted anywhere.

**Status: the conjecture as stated is false for r = 1 at m = 6, 7, 8 (strictly) and m = 9 (the equality case).** It is almost certainly meant for large m, and for r = 1 it is proved for m ≥ 240² = 57,600 (Zhai–Li–Lou), so this only says where the literal statement breaks. For r ≥ 2 the literal statement was already known to fail for large m (see below).

## The conjecture

B_{r+1} is r + 1 triangles sharing one edge, so a graph is B_{r+1}-free exactly when every edge has at most r common neighbours. $S^+_{m,s}$ is $K_{s,(m-1)/s}$ with one edge added inside the part of size $(m-1)/s$; its book number is s, and its spectral radius $\rho_0$ satisfies $\rho_0^2 = m-1+\frac{2s}{\rho_0-1}$.

R. Liu and L. Miao, "Spectral Turán problem of non-bipartite graphs: forbidden books", European J. Combin. 126 (2025) 104136, arXiv 2506.04884. As quoted by Zhai–Li–Lou (arXiv 2601.10163, Conjecture 1.2), verbatim:

> Let G be a non-bipartite $B_{r+1}$-free graph with m edges. Then $\rho(G) \le \rho(S_{m,1}^+)$, with equality if and only if $G \cong S_{m,1}^+$.

No condition on m or r. A fetch of the Liu–Miao paper itself was truncated before its Section 4; the summary of that part also showed no condition on m.

## What was known

Zhai–Li–Lou (arXiv 2601.10163, Thm 1.4): for $m \ge (240r)^2$, every non-bipartite $B_{r+1}$-free graph has $\rho^2 < m-1+\frac{2}{\rho-1}$ unless $G \cong S^+_{m,s}$ for some $s \le r$. They describe this as resolving the conjecture "in the following form". Consequences:

- r = 1: the conjecture holds for $m \ge 57{,}600$.
- r ≥ 2: the literal statement fails for large m whenever some $2 \le s \le r$ divides $m-1$, because $\rho(S^+_{m,s}) > \rho(S^+_{m,1})$ and $S^+_{m,s}$ is $B_{r+1}$-free.

The Yu–Zhang–Zhang survey (arXiv 2512.19395, Dec 2025, Problem 6 and the text before Conj 3.8) already points out that the conjecture is false for r ≥ 2 when m ≥ r² and m ≡ 1 mod r, because $S^+_{r,(m-1)/r}$ beats $S^+_{m,1}$; it then asks for the extremal graphs with no condition on m (Problem 6) and conjectures the bound for large m (Conj 3.8, which Zhai–Li–Lou's theorem covers for m ≥ (240r)²). Wang–Lou–Shu (arXiv 2608.05947) work on the related booksize question. None of the three mentions a failure for r = 1, or any graph with fewer than about 57,600 edges. The tables below also answer the survey's Problem 6 for m ≤ 17 and r ≤ 4.

## New: r = 1, small m

Let $B_k$ be the bowtie (two triangles sharing a vertex) with k pendant edges added at the shared vertex, so $m = 6+k$. It is non-bipartite, and every edge has at most one common neighbour, so it is $B_2$-free.

**Claim.** $\rho(B_k) > \rho(S^+_{m,1})$ for k = 0, 1, 2; $\rho(B_3) = \rho(S^+_{9,1}) = 3$; and $\rho(B_k) < \rho(S^+_{m,1})$ for k ≥ 4.

**Proof.** By symmetry the Perron vector is constant on the four triangle vertices (value y), on the pendants (value p) and c at the centre: $\lambda y = c + y$, $\lambda p = c$, $\lambda c = 4y + kp$. So ρ(B_k) is the largest root of

$$f_B(x) = x^3 - x^2 - (4+k)x + k .$$

The same computation for $S^+_{m,1}$ (centre, the two adjacent leaves, the $m-3$ other leaves) gives the largest root of

$$f_S(x) = x^3 - x^2 - (m-1)x + (m-3) = x^3 - x^2 - (5+k)x + (3+k).$$

Then $f_S(x) - f_B(x) = 3 - x$, so $f_S(\rho(B_k)) = 3 - \rho(B_k)$. Now $f_S(1) = -2$ and $f_B(1) = -4$, so each cubic has exactly one root above 1, namely its largest root, and is negative on $(1,\rho)$ and positive beyond it. Since $\rho(B_k) > 1$, $\rho(B_k) > \rho(S^+_{m,1})$ iff $f_S(\rho(B_k)) > 0$ iff $\rho(B_k) < 3$, with equality of the two radii iff $\rho(B_k) = 3$. Finally $f_B(3) = 6 - 2k$, so $\rho(B_k) < 3$ iff k < 3, and $\rho(B_3) = 3$. ∎

So:

| m | counterexample | ρ | ρ(S⁺_{m,1}) |
|---|---|---|---|
| 6 | bowtie (graph6 `DQ{`) | $(1+\sqrt{17})/2 \approx 2.561553$ | 2.514137 |
| 7 | bowtie + 1 pendant (`ECRw`) | 2.709275 | 2.681331 |
| 8 | bowtie + 2 pendants (`F?`Fw`) | 2.855773 | 2.843404 |
| 9 | equality, three other graphs | 3 | 3 |

At m = 9 the graphs with ρ = 3 are $S^+_{9,1}$ itself (`H???CB~`), the triangular prism (`EUxo`), the friendship graph $F_3$ (`FCOfw`) and $B_3$ (`G?AAF{`), so "equality iff $G \cong S^+_{9,1}$" fails.

Disconnected graphs change nothing: the best component has at most m − 1 edges, and a bipartite component with m′ edges has ρ ≤ √m′.

## Computer check

`bk.cpp` reads every connected graph with m edges from `nauty-geng -cq n m:m` for n = 4, …, m, skips bipartite ones, computes the book number (largest common-neighbour count over edges) and ρ with Eigen, and reports, for r = 1, …, 4, the largest ρ among graphs with book number ≤ r. `splus.py m` prints $\rho(S^+_{m,s})$ for admissible s.

- r = 1: the maximum is $S^+_{m,1}$, uniquely, for m = 5 and m = 10, …, 17. The only exceptions in 5 ≤ m ≤ 17 are m = 6, 7, 8, 9 above.
- r ≥ 2: the literal statement fails at every m from 5 to 17, mostly through dense graphs: $K_4$ at m = 6 (ρ = 3), the octahedron $K_{2,2,2}$ at m = 12 (ρ = 4), and others. These are below the Zhai–Li–Lou threshold $(240r)^2$ and are not the $S^+_{m,s}$ family.

`exact.py` is a second code path (networkx graph6 decoder, sympy exact characteristic polynomials, exact comparison of the largest real roots). It confirms each row of the table and the four ties at m = 9. Output: `exact_m6-9.txt`. Full search output: `res_m5_14.txt` and `res_m15_17.txt`.

## Caveats

- The conjecture's exact wording comes from Zhai–Li–Lou's quotation, read through a fetch tool; the Liu–Miao paper's Section 4 was only seen as a summary. If Liu–Miao's own statement says "m sufficiently large", this is only a remark on the small cases.
- The failures are tiny graphs, so the authors may know them. No paper I found mentions them.
