# Jovanović–Stanić spectral-diameter conjecture for bipartite graphs fails at odd orders too

Worked out Nov 26 2026. Numerical certificate with a proved upper bound. Not posted anywhere.

## The conjecture

For graphs $G, H$ of order $n$ with adjacency eigenvalues in decreasing order, the spectral distance is $\sigma(G,H) = \sum_i |\lambda_i(G) - \lambda_i(H)|$. For a family $\mathcal G$, $\mathrm{secc}(G) = \max_{H \in \mathcal G} \sigma(G,H)$ and $\mathrm{sdiam}(\mathcal G) = \max_{G} \mathrm{secc}(G)$.

Conjecture 2 of Jovanović–Stanić ("Spectral distances of graphs", LAA 436 (2012)), as stated in Jovanović–Sedlar–Škrekovski, "Resolutions of two conjectures on the spectral diameter", arXiv 2609.29632 (Sep 2026): if $\mathcal B_n$ is the set of connected bipartite graphs of order $n$, then

$$\mathrm{sdiam}(\mathcal B_n) = \mathrm{secc}(K_{\lceil n/2\rceil, \lfloor n/2\rfloor}).$$

That paper disproves it for even orders (Theorem 15, $n = 8u^2$ with $u \ge 4$, using the incidence graph of a Menon design and a chain graph; a computer counterexample at $n = 72$; exhaustive search shows it holds to $n = 12$). Its Section 3 treats even $n$ only, and its last section lists odd orders as still to be considered. So for odd $n$ the conjecture was open.

## Result

**For n = 129 and n = 513 the conjecture fails.**

$n = 129$: $G$ is the incidence graph of the symmetric $(64, 28, 12)$ Menon design from the bent function $x_1x_2 + x_3x_4 + x_5x_6$ on $\mathbb F_2^6$ (points $\mathbb F_2^6$, blocks $D + g$, $D$ = support of the bent function), plus one pendant vertex attached to a point. $H$ is the chain graph with parts $X = X_1 \cup X_2$, $Y = Y_1 \cup Y_2$, $|X_1| = 43$, $|X_2| = 21$, $|Y_1| = 43$, $|Y_2| = 22$, where $X_1$ is joined to all of $Y$ and $X_2$ to $Y_1$. Both are connected, bipartite, of order 129. Then

$$\sigma(G,H) = 580.70668\ldots > 580.49612\ldots \ge \mathrm{secc}(K_{65,64}).$$

$n = 513$: the same with the $(256, 120, 56)$ design from the bent function on $\mathbb F_2^8$ plus a pendant vertex, and the chain graph with $(|X_1|, |X_2|, |Y_1|, |Y_2|) = (171, 85, 171, 86)$: $\sigma(G,H) = 4400.2356 > 4360.4990 \ge \mathrm{secc}(K_{257,256})$, a margin of 39.7.

## Why $\mathrm{secc}(K_{a,b})$ is at most that

Let $n = 2k+1$, $a = k+1$, $b = k$, and $H$ connected bipartite of order $n$ with $m$ edges. Its spectrum is symmetric and $\lambda_1(H) \le \sqrt m \le \sqrt{ab}$, so

$$\sigma(K_{a,b}, H) = 2\sqrt{ab} + E(H) - 4\lambda_1(H),$$

where $E$ is the energy. $H$ has at most $k$ positive eigenvalues and their squares sum to $m$, so by Cauchy–Schwarz $E(H) \le 2x + 2\sqrt{(k-1)(m - x^2)}$ with $x = \lambda_1(H)$. Also $m \le nx/2$ (the spectral radius is at least the average degree). Hence

$$\mathrm{secc}(K_{a,b}) \le 2\sqrt{ab} + \max_{x > 0}\Big(-2x + 2\sqrt{(k-1)(nx/2 - x^2)}\Big),$$

which is 580.496124 for $n = 129$ (maximum at $x = 28.21875$) and 4360.499025 for $n = 513$, evaluated with mpmath at 40 digits.

## Checks

- `odd.py`: builds $G$, searches all two-level chain graphs $H$ of the given order through their closed-form nonzero eigenvalues (the biadjacency matrix has rank 2), and evaluates the bound.
- `verify129.py`, `verify513.py`: second code path. Build both graphs explicitly (networkx for 129, numpy for 513), check the design equations $BB^{\mathsf T} = (r-\lambda)I + \lambda J$, check connectivity and bipartiteness (129), compute both spectra with `eigvalsh` and sum the differences directly, and recompute the bound with mpmath. Same numbers. With a backward-stable symmetric eigensolver each eigenvalue is off by under about $10^{-12}$, so the total error is far below the margins 0.21 and 39.7.
- As a sanity check, $\sigma(K_{65,64}, G) = 577.238$, below the bound as it must be.
- `more.py`: the same idea at $n = 73$ (Latin square graph $L_3(6)$ as a $(36,15,6)$ design plus a pendant vertex) does not work: best margin −2.19 against the bound. So 129 is only the smallest odd order the pendant construction reaches; deleting vertices does better (see the update).


## Update (10:48 UTC): larger and smaller odd orders

**Infinitely many odd orders, it appears.** The same construction from the bent-function Menon designs on $\mathbb F_2^{10}$ and $\mathbb F_2^{12}$ gives

| n | design | best chain graph H | σ(G,H) | bound on secc(K) | margin |
|---|---|---|---|---|---|
| 129 | (64, 28, 12) | 43, 21, 43, 22 | 580.7067 | 580.4961 | 0.21 |
| 513 | (256, 120, 56) | 171, 85, 171, 86 | 4400.2356 | 4360.4990 | 39.74 |
| 2049 | (1024, 496, 240) | 683, 341, 683, 342 | 34045.9186 | 33808.4998 | 237.42 |
| 8193 | (4096, 2016, 992) | 2731, 1365, 2731, 1366 | 267380.4302 | 266272.4999 | 1107.93 |

(`big.py`, which reads G's spectrum off the singular values of its biadjacency matrix and checks the design equation; it reproduces the 129 and 513 rows exactly.) A first-order expansion explains the growth. With $v = 4u^2$, $k = 2u^2 - u$, $k - \lambda = u^2$, $n = 8u^2 + 1$, and H at proportions $(1/3, 1/6, 1/3, 1/6)$, whose two singular values add to $n/\sqrt3$:

$$\sigma(G,H) = 8u^3 + \big(\tfrac{16}{\sqrt3} - 4\big)u^2 + O(u), \qquad \text{bound} = 8u^3 + 4u^2 + O(u),$$

so the margin is $\big(\tfrac{16}{\sqrt3} - 8\big)u^2 + O(u) \approx 1.2376u^2 - 4.95u$, which fits all four rows (u = 4, 8, 16, 32). So the conjecture fails at every order $n = 2^{2j+1} + 1$, $j \ge 3$, checked to $j = 6$, and the expansion says the margin keeps growing; the $O(u)$ terms were not bounded rigorously.

**Smaller odd orders, by deleting design vertices instead of adding a pendant** (`small2.py`, `greedy.py`, checked again by `verify_small.py` with explicit adjacency matrices, networkx connectivity and bipartiteness checks, and direct `eigvalsh`):

- n = 127: the (64, 28, 12) design with one block deleted, H = (42, 21, 43, 21): σ = 571.0710 > 567.5117, margin 3.56. File `G127_menon64_minus_block.g6`.
- n = 125: the complement of the Sylvester Hadamard design, (63, 32, 16), with one block deleted, H = (41, 21, 42, 21): σ = 554.8170 > 554.6215, margin 0.20. File `G125_hadamard63c_minus_block.g6`. Also the (64, 28, 12) design with one point and two blocks deleted (greedy choice): margin 0.62, file `G125_menon64_minus_point_2blocks.g6`.
- n = 133 and 141: Paley designs (67 and 71 points, quadratic residues) with one block deleted: margins 0.82 and 1.47 (`small.py`).
- n = 123 and below: greedy deletion down to 109 vertices and 12,000 random deletion patterns at 123 all stay below the bound (best −1.95). Since the bound on secc(K) is not tight, this does not show 123 is safe.

So the smallest odd counterexample found is **n = 125**.

## Caveats

- The conjecture's statement is from a fetch-tool reading of arXiv 2609.29632; the abstract gives the parts as $\lceil n/2\rceil, \lfloor n/2\rfloor$. I did not read the 2012 paper itself.
- The construction is an odd-order adaptation of the even-order counterexample in 2609.29632, so the idea is theirs; what is new is that odd orders fail too. It probably works for every $n = 8u^2 + 1$ with a Menon design of order $4u^2$ and $u \ge 4$; u = 4, 8, 16, 32 were checked (see the update).
- A search found no paper on the odd case after 2609.29632.
