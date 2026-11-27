# Sustainable trees (Bencs–van Dijk–Guo, arXiv 2610.17078): no counterexample; data past the paper's range

Checked Nov 26 2026. Exhaustive over every tree to 24 vertices (counts) and to 18 vertices (Open Problem 6.1). Not posted anywhere.

## Setting

F. Bencs, M. van Dijk, K. Guo, "Sustainable trees", arXiv 2610.17078 (Oct 12 2026), read through a fetch tool. For a connected graph X with spectral radius $\lambda_1(X)$, an edge e is sustainable if at least one non-edge f with $X - e + f$ connected gives $\lambda_1(X-e+f) \ge \lambda_1(X)$; X is sustainable if every edge is. For a tree, $X - e + f$ must be a tree again, so f joins the two components of $X - e$.

Statements tested:

- **Theorem 1.1(b), (c)** (proved in the paper; the paper's own computer check of the Δ = n/2 case covers n ≤ 12): if $\Delta \ge n/2 + 1$ then T is not sustainable; if $\Delta = n/2$ (n ≥ 4) then T is sustainable iff $T \cong B(2, n/2, n/2-1)$, or n = 8 and $T \cong X_8$.
- **Open Problem 6.1**: is every sustainable tree reachable from $P_n$ by generalized tree shifts through sustainable trees only, and does every non-sustainable tree reach $K_{1,n-1}$ through non-sustainable trees only?
- **Open Problem 6.3**: does $\alpha_n = s_n/t_n$ (fraction of sustainable trees) converge to $1-\rho \approx 0.661$? The paper plots $\alpha_n$ for $n \le 18$ but prints no values.

## Method

- `sust.cpp`: for each tree from `nauty-gentreeg`, computes $\lambda_1$ by bisection and decides each edge by trying every admissible f, with early exit. Eigenvalue counts use the Jacobs–Trevisan diagonalization (count of eigenvalues above $\alpha$ in $O(n)$), with a tolerance of $10^{-9}$ so that ties (such as moving a leaf to an isomorphic spot) count as $\ge$.
- `check.py`: independent brute force with numpy eigenvalues; agrees with `sust.cpp` on every tree to 10 vertices (1, 2, 2, 6, 11, 25, 53 sustainable trees for n = 4..10).
- Output: `counts.txt` (all n), `poset_13_16.txt`, `poset_17_18.txt`.
- `poset.py`: canonical forms for trees (centre-rooted AHU strings), all generalized tree shifts as Csikvári defines them, then reachability inside each class. Sanity check: every tree is reachable from $P_n$ in the unrestricted order, as it must be.

## Results

| n | trees $t_n$ | sustainable $s_n$ | $\alpha_n$ |
|---|---|---|---|
| 10 | 106 | 53 | 0.500000 |
| 12 | 551 | 286 | 0.519056 |
| 14 | 3,159 | 1,682 | 0.532447 |
| 16 | 19,320 | 10,522 | 0.544617 |
| 18 | 123,867 | 68,817 | 0.555572 |
| 19 | 317,955 | 178,311 | 0.560806 |
| 20 | 823,065 | 465,173 | 0.565172 |
| 21 | 2,144,505 | 1,221,439 | 0.569567 |
| 22 | 5,623,756 | 3,224,732 | 0.573413 |
| 23 | 14,828,074 | 8,556,761 | 0.577065 |
| 24 | 39,299,897 | 22,807,588 | 0.580347 |

- **Theorem 1.1(b), (c):** hold for every tree to 24 vertices. No sustainable tree has $\Delta \ge n/2+1$, and for each even n from 10 to 24 the only sustainable tree with $\Delta = n/2$ is $B(2, n/2, n/2-1)$ (checked by isomorphism). At n = 8 the two are $B(2,4,3)$ and $X_8$, as stated.
- **Open Problem 6.1:** holds for every n ≤ 18 in both directions (n = 18: 68,817 sustainable and 55,050 non-sustainable trees, none cut off).
- **Open Problem 6.3:** $\alpha_n$ is still rising at n = 24, by about 0.004 per step. A fit $\alpha_n \approx L - c/n$ gives L between 0.64 and 0.65, drifting upward as small n are dropped, so the data are consistent with the conjectured 0.661 but cannot settle it. Note the paper's 0.661 vs $1 - 0.338 = 0.662$ is only rounding.

## Not tested

Open Problem 6.4 (characterise the vertices u maximising $\lambda_1(T_u(Y,y))$) asks for a characterisation, not a yes/no statement.
