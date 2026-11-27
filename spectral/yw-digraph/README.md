# Counterexamples to Yang–Wang Conjecture 2.10 (A_α spectral radius of non-strongly connected digraphs)

Found Nov 26 2026. Computer-checked with exact characteristic polynomials and rational root isolation (sympy), plus an independent 50-digit eigenvalue computation (mpmath). The smallest example also has a short hand argument (section 3). Not formalised in Lean. Not posted anywhere.

## The conjecture

X. Yang, L. Wang, "On the A_α spectral radius and A_α energy of non-strongly connected digraphs", arXiv 2109.00409 (v1, Sep 1 2021, the only version). Published with W. Xi added as a third author in Operators and Matrices 18(2) (2024), 319–333, doi 10.7153/oam-2024-18-19. I read the arXiv PDF and the published PDF through a fetch tool on Nov 26 2026.

- A_α(G) = α D⁺(G) + (1 − α) A(G), with D⁺ the diagonal of outdegrees; ρ_α is its spectral radius.
- G_n^m: digraphs on n vertices that are not strongly connected, have a unique strong component G* on m vertices, and have directed trees hung at the vertices of G*.
- v₁ is a vertex of maximum outdegree in G* (the published version notes it need not be unique).
- G'' (Definition 1.1(ii) on arXiv, 2.1(iii) published): delete all tree arcs and join v₁ to every one of the n − m tree vertices, so G'' is G* with one out-star K_{1,n−m} centred at v₁.

**Conjecture 2.10 (arXiv).** "Among all digraphs in G_n^m, for any α ∈ [0,1), G'' is a digraph which has the maximal A_α spectral radius."

What was known:
- arXiv Theorem 2.9 proves it for α = 0 and for α ∈ [d/(d + n − m − n₁ + 1), 1), with d = d⁺_{G*}(v₁) and n₁ the number of vertices of the tree at v₁.
- The published version drops Conjecture 2.10 and instead asks, in Remark 3.8: if G* and the tree sizes n_i are fixed, is ρ_α(G) ≤ ρ_α(G'') for every α ∈ [0,1)? (The extraction lost the inequality sign; at α = 0 the two are equal, and the question is whether G'' wins for α > 0.) Its main theorem (Theorem 3.7) is a different, weaker statement: over all of G_n^m, with G* free, the maximum is the complete digraph on m vertices with an out-star.
- Web searches (Nov 26 2026) found no paper that answers the question or cites the conjecture. Xu–Xi–Wang, arXiv 2501.12412, is about strongly connected digraphs and does not mention it.

## Results

1. **The conjecture is false, already on 5 vertices.** Example 1 below has ρ_α(G) > ρ_α(G'') for every α ∈ (0, α*), where α* ≈ 0.3693666272 is a root of 9α⁶ + 8α⁵ + 4α⁴ − 2α³ − 5α² − α + 1. This answers the published Remark 3.8 in the negative: G* and the tree sizes are fixed, and G'' still loses.
2. **It fails for every n ≥ 5.** Hanging t leaves at the same vertex of the same G* gives a counterexample on n = 4 + t vertices for every t ≥ 1 (section 3 proves it for small α; `family_output.txt` shows the window for t ≤ 12, from (0, 0.369) at t = 1 down to (0, 0.226) at t = 12, with the gap growing to 0.132).
3. **Larger gaps exist.** Example 2 (m = 5, n = 9) has gap 0.187 at α = 6/25; Example 3 (m = 7, n = 10) has gap 0.186 at α = 2/5.
4. **It is not rare, and it agrees with the proved range.** Of the 5,136 strong digraphs on 3 to 5 vertices, 1,410 give a counterexample with a star of t ≤ 4 leaves at some α on a 0.01 grid. Every one of the 201,010 violating (G*, t, w, α) cases has α below the Theorem 2.9 threshold d/(d + t) (largest ratio α/threshold 0.933), and for Example 1 G'' wins at α = 3/4 and 9/10, as the theorem says (`search/consist.py`, output `search/consist_output.txt`).

## 1. Example 1 (n = 5, m = 4)

G* has vertices 0, 1, 2, 3 and arcs

  0→1, 0→2, 1→0, 1→2, 1→3, 2→0, 2→3, 3→0.

It is strongly connected (0→1→3→0 and 0→2→0). Outdegrees are 2, 3, 2, 1, so v₁ = 1 is the unique vertex of maximum outdegree.

- **G:** G* plus one leaf 4 and the arc 0→4. It lies in G_5^4 (the tree at vertex 0 is the arc 0→4).
- **G'':** G* plus the arc 1→4.

At α = 1/5: ρ_α(G) = 2.068564754805898… > ρ_α(G'') = 2.047998523779182…

With leaf vertices contributing only the eigenvalue 0, ρ_α is the largest root of the 4 × 4 block's characteristic polynomial:

- G: x⁴ − 9αx³ + (27α² + 4α − 2)x² + (−29α³ − 23α² + 16α − 3)x + 6α⁴ + 32α³ − 29α² + 10α − 1
- G'': x⁴ − 9αx³ + (26α² + 4α − 2)x² + (−25α³ − 25α² + 17α − 3)x + 2α⁴ + 37α³ − 33α² + 11α − 1

Their resultant in x is −α⁴(α − 1)⁵(9α⁶ + 8α⁵ + 4α⁴ − 2α³ − 5α² − α + 1). A scan of α ∈ (0, 1) with step 0.001 finds one change of sign in ρ_α(G) − ρ_α(G''), at the resultant root α* ≈ 0.3693666272 (the other root in (0, 1), 0.6488, is where two smaller eigenvalues meet). `crossing.py`, output in `crossing_output.txt`.

## 2. Examples 2 and 3

- **Example 2:** G* on 0..4 with arcs 0→2, 0→3, 1→3, 1→4, 2→3, 3→0, 3→1, 4→0, 4→2, 4→3 (outdegrees 2, 2, 1, 2, 3, so v₁ = 4). Four leaves at vertex 3 beat four leaves at vertex 4: at α = 6/25, 2.402435… > 2.215172….
- **Example 3:** the first random find, G* on 7 vertices (adjacency in `verify.py`), v₁ = 2 with outdegree 5; three leaves at vertex 0 beat three leaves at vertex 2 at α = 2/5: 3.756371… > 3.570077….

## 3. Why it fails (hand argument)

Let G be G* with an out-star of t leaves at a vertex w. Since leaves have outdegree 0, ρ_α(G) is the spectral radius of B_w(α) = α(D⁺(G*) + t e_w e_wᵀ) + (1 − α)A(G*). At α = 0 this is A(G*) for every w, whose Perron root ρ₀ is simple because G* is strong; let x, y > 0 be its right and left Perron vectors. By first-order perturbation,

  d/dα ρ(B_w(α)) at α = 0 equals (yᵀD⁺(G*)x + t·x_w y_w) / (yᵀx) − ρ₀.

So for small α > 0, G beats G'' whenever x_w y_w > x_{v₁} y_{v₁}: what counts near α = 0 is the product of the Perron vector entries, not the outdegree. In Example 1, ρ₀ ≈ 1.94979 and, normalised, x₀y₀ ≈ 0.393 while x₁y₁ ≈ 0.237. Vertex 1 has the most out-arcs but only one in-arc, so its left Perron entry is small. The argument works for every t, which gives result 2.

## Checks

- `python3 verify.py` prints ALL CONFIRMED (output in `verify_output.txt`). For each example it checks that G* is the unique nontrivial strong component and the other components are single vertices, that w is not a maximum-outdegree vertex, and then, at each listed rational α, isolates the largest real root of both exact characteristic polynomials (sympy, intervals of width below 10⁻³⁰) and checks that the intervals are disjoint in the stated order. It repeats the comparison with mpmath 50-digit eigenvalues. Where G* has several maximum-outdegree vertices, G'' is tried at each of them (none of the three examples has a tie).
- `search/ywsmall.py`: every strong digraph on 3, 4 and 5 vertices (nauty-geng | nauty-directg; 5, 83 and 5,048 of them), a star of t = 1..4 leaves at each vertex, α on a 0.02 grid, compared with the star at the best maximum-outdegree vertex. Nothing on 3 vertices; violations on 4 and 5. So, within single stars, n = 5 is the smallest order with a counterexample (n = 4 means m = 3 and t = 1, which never fails here).
- `search/yw.py`: the first random search (m = 3..7), which found Example 3.

## Caveats

- I read both versions through text extraction. The arXiv statement of Conjecture 2.10 is clear. In the published Remark 3.8 the relation symbol and primes were lost, so I read it as asking whether G'' is maximal, which is what the arXiv conjecture says and what the surrounding text suggests.
- I read "directed trees hung on each vertex" as allowing out-trees; the papers' own G' and G'' are built from out-stars, so G (an out-star at w) is in the class under any reading.
