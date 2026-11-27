# Counterexample to the λ₂ part of the k-path conjecture of de Paula, Justel, Oliveira and Carauba

Found Nov 26 2026. Computer-checked: exhaustive screen (C++/Eigen, nauty for deduplication), an independent Python path that builds the graphs from the paper's definition with no nauty, exact sympy arithmetic for the key cases, and a short hand proof for an infinite family. Not formalised in Lean. Not posted anywhere.

## The conjecture

R. L. de Paula, C. M. Justel, C. S. Oliveira, M. S. Carauba, "k-path graphs: experiments and conjectures about algebraic connectivity and α-index", arXiv 2511.21524 (v1 Nov 27 2025, v2 Apr 6 2026; no journal reference shown).

A_α(G) = αD(G) + (1−α)A(G); the α-index is λ₁(A_α); λ₂(A_α) is the second-largest eigenvalue (their Section 2). k-path graphs follow Proskurowski–Telle: K_k is a k-path graph, and adding a new vertex joined to a k-clique that contains at least one simplicial vertex of a k-path graph gives a k-path graph.

Conjecture 4.2 (verbatim fragments): "Given fixed $n \ge k+1$ and $k \ge 2$ the unique k-path graph that maximizes $\alpha$-index for $\alpha \in [0,1]$ is $K_{k-1} \vee P_{n-k+1}$. Moreover, in the same conditions, the unique k-path graph that maximizes $\lambda_2(A_{\alpha})$ is the k-weak-generalized-fan."

The paper describes the k-weak-generalized-fan W as the k-path graph with a vertex v such that G − v = K_{k−1} ∨ P_{n−k}; its tables give it the color sequence 1 2 1 2 … 1 3, i.e. K_{k−1} ∨ P_{n−k} plus a vertex joined to all but one clique vertex and to the first two path vertices. Two k-path graphs actually have a vertex v with G − v = K_{k−1} ∨ P_{n−k}: W and the fan K_{k−1} ∨ P_{n−k+1} itself. The checks below beat both, so the result does not depend on which one is meant.

## Counterexample

For k = 2 the λ₂ maximiser is never W or the fan once n ≥ 8, for any α ∈ [0, 1], and at α = 0 the conjecture fails for every n ≥ 7.

- n = 7, α = 0: λ₂(A(P_7²)) = √3 ≈ 1.7321, but λ₂(A(W)) ≈ 1.5930 and λ₂(A(fan)) ≈ 1.2470. (P_n² is the square of the path, a 2-path graph.)
- n = 8, α = 0: λ₂(A(P_8²)) ≈ 2.1149 > 1.7885 ≈ λ₂(A(W)) and > 1.4142 ≈ λ₂(A(fan)).
- n = 8, α = 1/2: the "double fan" G?hTrk (two adjacent hubs of degree 5; triangles 046, 246, 267, 367, 357, 157) has λ₂(A_{1/2}) ≥ 2.6714 > 2.4610 ≥ λ₂(A_{1/2}(W)).
- n = 8, α = 1: λ₂(A₁) = λ₂(D) is the second-largest degree: 5 for the double fan, 4 for W, 3 for the fan.
- n = 8, every α ∈ [0, 1]: on a grid of step 0.001 the best 2-path beats both W and the fan by at least 0.2104; Weyl's inequality (each eigenvalue moves at most |α−β|·‖L‖ ≤ |α−β|·n) covers the gaps between grid points.

### Hand proof for k = 2, α = 0, every n ≥ 10

Let W_n be the weak fan: hub h joined to the path p₁ … p_{n−2}, plus v adjacent to p₁, p₂.

1. Interlacing (remove h): λ₂(A(W_n)) ≤ λ₁(A(W_n − h)). W_n − h is a triangle v p₁ p₂ with a pendant path. With t = (√5 − 1)/2, the positive vector y = 1/(2t) on v and p₁, y = t^j on the j-th vertex from p₂ satisfies Ay ≤ √5·y entrywise (equality everywhere except the last tail vertex), so λ₁ ≤ √5 ≈ 2.2361 by Collatz–Wielandt.
2. For the fan, removing the hub leaves P_{n−1}, so λ₂ < 2.
3. P_n² contains the two induced, non-adjacent copies of P_4² on vertices 1–4 and 7–10. P_4² = K_4 − e has λ₁ = (1 + √17)/2 ≈ 2.5616, so by Cauchy interlacing λ₂(A(P_n²)) ≥ 2.5616.

So λ₂(A(P_n²)) > √5 ≥ λ₂(A(W_n)) > λ₂(A(fan)) for all n ≥ 10. n = 7, 8, 9 are done exactly in `verify.py`.

## Exhaustive screen (all k-path graphs, 16 values of α from 0 to 1)

| k | n | λ₂ maximiser is not W at |
|---|---|---|
| 2 | 7 | α ≤ 0.6 (min gap 0.0118); W wins for α ≥ 0.7 |
| 2 | 8 … 18 | all 16 α (min gap 0.21 at n = 8, growing to 1.59 at n = 18); the fan is below W throughout |
| 3 | 8 … 14 | α ≤ 0.3 even against both W and the fan (P_n³ wins); for α ≥ 0.5 the fan wins, so the named W loses there too |
| 4 | 9 … 12 | α ≤ 0.4 against both W and the fan (P_n⁴ wins) |

## Why the paper's data suggested W

The numbers the paper tabulates as λ₂ for the claimed maximiser (its Table 10, 2-paths, α = 0.1 … 0.9) are λ₁(A_α) of W, not λ₂. For example n = 7, graph6 FzKgW (W): λ₁(A_{0.1}) = 3.4208, λ₁(A_{0.5}) = 3.6286, λ₁(A_{0.9}) = 4.5346, which are the table's entries; the actual λ₂ values are 1.7139, 2.3018, 3.6124. The same holds for n = 6, 8, 9, 10. In the screen W is the runner-up for the α-index (second-largest λ₁ among k-path graphs) for k = 2, n = 8, 10, 12; k = 3, n = 9, 11; k = 4, n = 10, at α = 0, 0.3, 0.5, 0.7, 0.9. So the intended statement was probably "second-largest α-index", which is a different conjecture; I did not test it beyond those cases.

## The other parts of Conjecture 4.1/4.2 held

- K_{k−1} ∨ P_{n−k+1} uniquely maximises algebraic connectivity and P_n^k uniquely minimises it (every case screened).
- K_{k−1} ∨ P_{n−k+1} uniquely maximises the α-index for α < 1. At α = 1 uniqueness fails trivially for k ≥ 3: λ₁(D) = Δ = n − 1 for every k-path graph with a dominating vertex (6 such graphs at n = 9, k = 3).
- The paper's own checks covered 2-paths up to n = 26, 3-paths up to 19, 4-paths up to 18, α ∈ {0.1, …, 0.9}.

## Status as far as I can find

Two web searches (Nov 26 2026) found only the paper itself and its listings; no erratum, follow-up or refutation.

## Files

- `verify.py`: independent check (networkx construction from the definition, exact sympy root isolation, Weyl grid, hand-proof ingredients). Runs in about 2 s and prints ALL CONFIRMED.
- `gen.cpp`: k-path generator (graph6 out). `scr.cpp`: Eigen screen of λ₁, λ₂ and algebraic connectivity. `special.py`: the fan, P_n^k and W. `run.sh n k`: the screen pipeline. `cmp.py`: λ₂ of P_n^k against both W and the fan for k = 3, 4.
