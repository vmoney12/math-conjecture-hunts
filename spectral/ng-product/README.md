# Counterexamples to Chen–Guo–Li–Wang Conjecture 20 (Nordhaus–Gaddum product for the k-th Laplacian eigenvalue)

**Not new.** This conjecture was already refuted before I looked: the Zenodo record 23942304, "Nordhaus–Gaddum products of Laplacian eigenvalues: a counterexample and the sharp limiting profile" (Nov 4 2026), gives a 14-vertex counterexample. Everything below is my own independent re-derivation, kept as a check.

Worked out Nov 26 2026. Computer-checked with exact integer characteristic polynomials and exact root isolation (sympy), plus an independent 50-digit eigenvalue computation (mpmath). The infinite family also has a short hand proof (section 3). Not formalised in Lean. Not posted anywhere.

## The conjecture

Q. Chen, J.-M. Guo, W.-J. Li, Z. Wang, "A conjecture on the Nordhaus–Gaddum product type inequality for Laplacian eigenvalues of a graph", Electron. J. Combin. 32(4) (2025), #P4.37 (submitted Apr 9 2025, published Nov 3 2025). I read the journal PDF through a fetch tool on Nov 26 2026.

Notation: μ₁(G) ≥ μ₂(G) ≥ … ≥ μₙ(G) = 0 are the Laplacian eigenvalues of G (L = D − A), and Ḡ is the complement.

**Conjecture 20.** For any graph G with n vertices and k ≤ 3n/4,

  μₖ(G) · μₖ(Ḡ) ≤ n(n − k),

with equality iff G or Ḡ is K_k ∨ H, where H is a disconnected graph on n − k vertices with at least k + 1 components.

What was known:
- k = 1 is the Ashraf–Tayfeh-Rezaie conjecture, proved in the same paper (Theorem 16).
- n/2 ≤ k ≤ 3n/4 is proved in the paper (Theorem 18), by AM–GM from μₖ(G) + μₖ(Ḡ) ≤ n.
- The authors say they checked Conjecture 20 for all graphs with at most 9 vertices (Remark 1).
- S. Gibson, arXiv 2609.16049 (v1, Sep 12 2026), gives 8-vertex counterexamples to the **equality** claim at the endpoint k = 3n/4 (K_{4,4} and K_{4,4} − e), and says the examples "leave the inequality for k < n/2 unresolved".

So, going by the paper and Gibson, the inequality was open for 2 ≤ k < n/2. It has since been refuted in the Zenodo record named at the top.

## Results

1. **The inequality is false for k < n/2.** Smallest example found: n = 14, k = 6, with μ₆(G)·μ₆(Ḡ) = 63 + 7√57 ≈ 115.849 > 112 = n(n − k).
2. **It fails for infinitely many n, by a margin that grows.** A self-complementary family on n = 4h vertices has μ_{n/2−1}(G) = μ_{n/2−1}(Ḡ) = 3n/4, so the product is 9n²/16, against the bound n(n/2 + 1). It breaks the inequality for every h ≥ 5 (n = 20, 24, 28, …), and the ratio product / n(n − k) tends to 9/8.
3. **The equality claim also fails for k < n/2.** At h = 4 (n = 16, k = 7) the same family gives equality, 12 · 12 = 144 = 16 · 9, but neither G nor Ḡ has a universal vertex, so neither is K_7 ∨ H. (Gibson's exceptions were only at k = 3n/4.)
4. **Small graphs are fine.** Every graph to 10 vertices satisfies the inequality, and for k < n/2 the only equality cases are the stated K_k ∨ H graphs. So do all split graphs on 12 and 13 vertices. Among 14-vertex split graphs with parts of size 7, the Fano graph and its complement are the only violations. 

## 1. The 14-vertex counterexample

Take the Fano plane with points p₀, …, p₆ and lines ℓ₀, …, ℓ₆. Let G have vertex set A ∪ B with A = points and B = lines:
- B is a clique (K₇);
- A is an independent set;
- point p is joined to line ℓ iff p is **not** on ℓ (so every vertex of A has 4 neighbours in B).

G has 14 vertices and 49 edges; G and Ḡ are both connected. Exactly:

  det(xI − L(G)) = x (x − 8) (x² − 15x + 42)⁶
  det(xI − L(Ḡ)) = x (x − 6) (x² − 13x + 28)⁶

So μ₆(G) = (15 + √57)/2 ≈ 11.2749 and μ₆(Ḡ) = (13 + √57)/2 ≈ 10.2749 (the top six eigenvalues of each are the larger root of the repeated quadratic). Their product is 63 + 7√57, which exceeds 112 because 7√57 > 49, i.e. 57 > 49.

graph6 of G: `M????|f]\Vunr^s~_` (vertices 0–6 are A, 7–13 are B). Ḡ is the same construction with incidence instead of non-incidence (each point joined to its 3 lines) and the clique on the points.

Local search also found a 15-vertex example at k = 6 (product ≈ 137.64 > 135).

## 2. The family

Fix m = 2h. Take four sets A₁, A₂, B₁, B₂ of h vertices each. Make B₁ ∪ B₂ a clique, join every vertex of Aᵢ to every vertex of Bᵢ (i = 1, 2), and add nothing else. Call it G_h; n = 4h.

- G_h is self-complementary (swap the roles of A and B and of the indices 1, 2).
- Spectrum: det(xI − L(G_h)) = x (x − 3h)^{2h−2} (x − 2h) (x − h)^{2h−2} (x² − 4hx + 2h²).
- The top 2h − 1 eigenvalues are (2 + √2)h and 3h (2h − 2 times), so μ_{2h−1}(G_h) = μ_{2h−1}(Ḡ_h) = 3h.
- With k = 2h − 1 = n/2 − 1: product 9h², bound n(n − k) = 4h(2h + 1) = 8h² + 4h. The product is larger iff h > 4, equal at h = 4.

Exact checks for h = 5 (n = 20: 225 > 220), h = 6 (n = 24: 324 > 312), and h = 4 (n = 16: 144 = 144, the equality exception) are in `verify.py`.

## 3. Why the family works (hand proof)

More generally, let A (independent) and B (clique) each have m vertices, and let the A–B edges be given by an m × m 0/1 matrix N with all row and column sums r. Then

- L(G) = [[rI, −N], [−Nᵀ, (m + r)I − J]].
- For a singular pair Nv = σu, Nᵀu = σv with u, v ⊥ 1, the plane spanned by (u, 0) and (0, v) is invariant, and L acts there as [[r, −σ], [−σ, m + r]]. Its eigenvalues are x± = (m + 2r ± √(m² + 4σ²))/2.
- On span{(1, 0), (0, 1)}, L acts as [[r, −r], [−r, r]]: eigenvalues 0 and 2r.

That accounts for all 2m eigenvalues. Since x₊ ≥ m + r ≥ 2r > x₋, the m − 1 largest are the x₊ values, so μ_{m−1}(G) = (m + 2r + s)/2 with s = √(m² + 4σ_min²), where σ_min is the smallest singular value of N on 1⊥.

Ḡ is the same construction with A and B swapped and N replaced by J − N, which is (m − r)-regular and has the same singular values on 1⊥. So μ_{m−1}(Ḡ) = (3m − 2r + s)/2, and at k = m − 1 = n/2 − 1:

  μₖ(G) μₖ(Ḡ) = (m + 2r + s)(3m − 2r + s)/4 ≥ 9m²/4 when r = m/2,

while n(n − k) = 2m(m + 1). Since 9m²/4 > 2m² + 2m for m > 8, every such graph with r = m/2 and m ≥ 10 is a counterexample. The Fano example (m = 7, r = 4, σ_min² = 2) wins at a smaller size because σ_min > 0.

## 4. Exhaustive and local searches

- `search/ngp.cpp` reads graph6, computes the Laplacian spectrum once (Eigen) and gets μₖ(Ḡ) = n − μ_{n−k}(G), checks every k ≤ 3n/4, and flags violations and equality cases, testing each equality case against the K_k ∨ H shape. The product is symmetric in G and Ḡ, so only graphs with at most half the edges are needed.
  - n ≤ 10, all graphs (n = 10: 6,002,584 graphs up to complementation): no violation. For k < n/2 every equality case has the K_k ∨ H shape. At n = 8, k = 6 it finds exactly Gibson's 5 endpoint graphs, which is a check on the code.
  - n = 11: started, then stopped once I found the conjecture was already refuted.
- `search/anneal.cpp`: simulated annealing on edge flips, maximising μₖ(G)μₖ(Ḡ)/(n(n − k)) for 2 ≤ k < n/2. It found the n = 14 and n = 15 examples; best values at n = 12, k = 5 and n = 13, k = 5 were 0.9994 and 0.9887.
- `search/ngps.cpp` + `nauty-genbg`: every split graph (clique plus independent set, all bipartite graphs between them) on 12 and 13 vertices (6,228,054 graphs): no violation, and for k < n/2 every equality case has the K_k ∨ H shape. The closest non-equality case is n = 12, k = 5 at ratio 0.99937.
  - Split graphs on 14 vertices with a 7-vertex clique and a 7-vertex independent set (33,642,660 graphs, `nauty-genbg -q 7 7`): exactly two violations, both at k = 6 with gap 7√57 − 49 ≈ 3.8488. By `nauty-labelg` they are the Fano graph of section 1 and its complement. Log: `search/split_n14_7x7.log`.

## Checks

`python3 verify.py` prints ALL CONFIRMED. For each example it builds the graph, computes the exact integer characteristic polynomials of L(G) and L(Ḡ) (sympy DomainMatrix over ZZ), takes the exact k-th largest real root (sympy `real_roots`, with multiplicity), compares the product with n(n − k), and repeats the comparison with mpmath 50-digit eigenvalues. For the Fano example it also checks the closed form 63 + 7√57. For h = 4 it checks exact equality and that neither G nor Ḡ has a universal vertex. Output in `verify_output.txt`.

## Caveats

- I read the conjecture through a text extraction of the journal PDF, which dropped the ≤ signs and some bars; the direction is clear from the paper's proofs and from Gibson's note, which quotes the same statement with 1 ≤ k ≤ 3n/4.
- The authors' Remark 1 (checked to 9 vertices) is consistent with everything here: the smallest violation found has 14 vertices.
