# Lin's bound λ2(D) ≤ n/2 − 2 (arXiv 1805.09661, Problem 4): false

Worked out Nov 26 2026, 21:06–21:31 UTC. Not posted anywhere. Literature check (below) found no earlier disproof, but it was not exhaustive.

## The problem

H. Lin, "On the sum of k-th largest distance eigenvalues of graphs", arXiv 1805.09661 (Discrete Appl. Math., 2019). Read through a fetch tool.

> **Problem 4.** Let G be a connected graph with second largest distance eigenvalue λ2(D). Then λ2(D) ≤ n/2 − 2 and the equality holds if and only if G ≅ K_{n/2,n/2}.

Lin proves (Theorem 2) $\lambda_2(D) \le \frac{n(d-1)}{2} - d$ for diameter $d$, so the problem is settled for $d = 2$ and open for $d \ge 3$. The 2021 survey by Lin, Shu, Xue and Zhang (Adv. Math. (China) 50(1)) appears to list it as open (that part was read only in summary).

## Result

**Theorem.** For $p \ge 3$ and $m \ge 1$, let $G_{p,m}$ be the graph obtained from the subdivided complete bipartite graph $S(K_{p,p})$ by replacing each of its $2p$ branch vertices by an independent set of $m$ vertices, each joined to the same subdivision vertices. Then $n = 2pm + p^2$, the diameter is 4, and
$$\lambda_2(D(G_{p,m})) \ge 2m(p-1) - 2 .$$
This exceeds $n/2 - 2 = pm + p^2/2 - 2$ whenever $m(p-2) > p^2/2$. The smallest case is $p = 3$, $m = 5$: $n = 39$ and $\lambda_2 = 18 > 17.5$.

So Problem 4 is false. The gap is not a lower-order effect: with $p$ fixed and $m \to \infty$, $\lambda_2/n \to (p-1)/p$, and with $m = p^2$, $\lambda_2 \ge 2p^3 - 2p^2 - 2 = n - 3p^2 - 2$. So $\lambda_2(D)$ can be $(1 - o(1))\,n$, twice the conjectured bound.

**Smaller example (37 vertices).** Same construction with $p = 3$ and unequal classes: branch classes of sizes $5, 4, 5$ on each side, the 9 subdivision vertices single. Exact characteristic polynomial: $x^4(x+2)^{22}(x^2+18x+12)^2(x^3-264x-200)(x^4-80x^3-1220x^2+5000x+4464)$. $\lambda_2 \approx 16.6144$ is the largest root of $x^3 - 264x - 200$, and $n/2 - 2 = 16.5$; Sturm root count gives exactly 2 eigenvalues above 16.5 (`exact37.py`, `exact37_out.txt`).

## Proof of the theorem

Write $U_1,\dots,U_p$ and $V_1,\dots,V_p$ for the blown-up classes and $s_{ij}$ for the subdivision vertex joined to all of $U_i \cup V_j$. Distances: two vertices of one class are at distance 2 (common neighbour $s_{i1}$ or $s_{1j}$); $U_i$ to $V_j$ is 2; $U_i$ to $U_k$ ($k \ne i$) is 4; $s_{ij}$ to $U_i$ is 1 and to $U_k$ ($k \ne i$) is 3 ($s_{ij}, V_j, s_{kj}, U_k$); the same with $U$ and $V$ swapped.

Let $x = 1$ on every $U_i$, $-1$ on every $V_j$, $0$ on the $s_{ij}$. For $w \in U_i$,
$$(Dx)_w = \big[2(m-1) + 4m(p-1)\big] - 2pm = 2m(p-1) - 2,$$
by symmetry $(Dx)_w = -(2m(p-1)-2)$ for $w \in V_j$, and for $s_{ij}$ the sums over $U$ and over $V$ are both $m + 3m(p-1)$, so $(Dx)_{s_{ij}} = 0$. So $x$ is an eigenvector with eigenvalue $\mu = 2m(p-1) - 2$. The Perron eigenvalue is simple and at least the smallest row sum, which is far above $\mu$ (row sums are around $2pm$ and more), so $\mu \ne \lambda_1$ and $\lambda_2 \ge \mu$. ∎

## Why small graphs miss it

Every connected graph $G$ is a blow-up of its false-twin quotient $H$ (class sizes $n_i$, classes independent). Since within-class distances are 2, $D(G) + 2I = P(D_H + 2I)P^{\mathsf T}$ with $P$ the class-incidence matrix, so exactly
$$\lambda_2(D(G)) = \lambda_2\big((D_H + 2I)\,\mathrm{diag}(n_1,\dots,n_h)\big) - 2 .$$
Hence Problem 4 holds for all $n$ iff $c(H) = \sup_\alpha \lambda_2\big(\mathrm{diag}(\sqrt\alpha)(D_H+2I)\mathrm{diag}(\sqrt\alpha)\big) \le 1/2$ for every connected $H$ (weights $\alpha$ on the simplex).
- `blow.py`, `blowup_c_to7.txt`, `blowup_c_8.txt`: numerically $c(H) = 1/2$ for every connected $H$ on 2 to 8 vertices (995 graphs to 7, all 11,117 on 8), so any counterexample has a quotient on at least 9 vertices.
- Subdivisions: $c(S(K_{3,3})) = 2/3$ (15 vertices), $c(S(K_{2,4})) \approx 0.619$, $c(S(K_{2,3})) \approx 0.5806$. The 9 subdivision vertices carry almost no weight but still count towards $n$, which is why the first counterexample in this family needs 37 vertices.
- `l1_lemma_to7.txt`, `strong.py`: the stronger $\ell_1$ form ($z^{\mathsf T}(D_H+2I)z \le \tfrac12\|z\|_1^2$ for $\sum z = 0$) also holds on every $H$ to 7 vertices, and fails on $S(K_{3,3})$.

For diameter 2 the $\ell_1$ form is immediate ($-z^{\mathsf T}Az \le 2\,z^+(V)\,z^-(V)$), which is the blow-up form of Lin's $d = 2$ case.

## Checks

- `exact.py`, `exact_out.txt`: integer arithmetic on the full distance matrices of $G_{3,5}$ ($n = 39$), $G_{3,6}$ ($n = 45$), $G_{4,5}$ ($n = 56$): $Dx = \mu x$ exactly, and the smallest row sum exceeds $\mu$.
- `sk33.py`, `sk33_out.txt`: numpy eigenvalues of the same graphs (and $m = 4, 10$): $\lambda_2 = 14, 18, 22, 28, 38$ against $n/2 - 2 = 14.5, 17.5, 20.5, 26, 32.5$; at $m = 4$ the bound still holds.
- `exact37.py`, `exact37_out.txt`: the 37-vertex example, exact charpoly in sympy and root count; numpy agrees ($92.5878, 16.6144, 4.0096$).
- `fam.py`, `fam_out.txt`; `exh33.py`, `exh33_out.txt`: within $S(K_{p,q})$ blow-ups ($p, q \le 5$), the smallest counterexample has 37 vertices; for $S(K_{3,3})$ with single subdivision vertices, every split of 19 to 27 branch vertices was tried exhaustively and $n \le 36$ never works (best margin $-0.073$ at $n = 36$).
- Exhaustive runs (row 16 of the tally): all connected graphs to 11 vertices satisfy the bound (1,006,700,565 graphs at $n = 11$, largest $\lambda_2 - 3.5 = -0.068$), equality only at $K_{5,5}$. So the smallest counterexample has between 12 and 37 vertices.

## Literature check

Read: 1805.09661 (statement and Theorem 2); Liu–Xue–Guo 1504.04225 (lower bounds and spectral characterisations only); Wang–Geng–Guo 2606.11633 (adjacency matrix only); Lin–Shu–Xue–Zhang survey, Adv. Math. (China) 2021 (lists it as open, read in part, the rest in summary only); abstracts or introductions of 2307.00917, 2509.12640, 2602.11331, 2601.07895 (none treat this bound). The published DAM version was not read. Treat novelty as likely but unconfirmed.
