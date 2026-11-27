# Counterexamples to Lew's Conjecture 7.1 (ε_k(G) ≤ ex(k+1; H) for H-free G)

Found Nov 26 2026. Computer-checked in exact arithmetic (sympy root isolation and exact rational Rayleigh quotients) plus an exhaustive screen of all graphs on up to 9 vertices (nauty geng + Eigen). The general construction has a short hand proof (below). Not formalised in Lean. Not posted anywhere.

## The conjecture

Alan Lew, "An approximate version of Brouwer's Laplacian conjecture", arXiv 2601.17575 (v1, Jan 24 2026, the only version; no journal reference).

Notation in the paper: λ_1 ≥ … ≥ λ_n are the Laplacian eigenvalues, ε_k(G) = Σ_{i≤k} λ_i(L(G)) − |E|. "A graph G is called H-free if it does not contain a copy of the graph H as a subgraph." ex(n; H) is the maximum number of edges of an n-vertex H-free graph.

Conjecture 7.1 (verbatim): "Let k ≥ 1, and let H be a graph. Then, for every H-free graph G = (V, E) with |V| ≥ k, ε_k(G) ≤ ex(k+1;H)."

For H = K_{k+2} this is Brouwer's conjecture (ex(k+1; K_{k+2}) = C(k+1, 2)), which Kothari–Tudose (arXiv 2606.12197) report proving. The paper proves only the approximate bound ε_k(G) ≤ ex(k; H) + (4k−2)√k (its Theorem 1.2, Section 7) and the K_{r+1}-free bound (1 − 1/r)k²/2 + (4k−2)√k (Theorem 1.5); the counterexamples below do not contradict either. It says the conjectured bound "cannot be improved", because an extremal H-free graph on k+1 vertices plus isolated vertices gives equality. The counterexamples are exactly that equality graph plus one edge.

## Smallest counterexample

H = K_3 (triangle), k = 2, G = P_4 (the path on 4 vertices, triangle-free and connected).

L(P_4) has eigenvalues 2+√2, 2, 2−√2, 0, so

ε_2(P_4) = (2+√2) + 2 − 3 = 1 + √2 ≈ 2.4142 > 2 = ex(3; K_3).

## A construction that breaks it for every H with minimum degree ≥ 2

Let H have δ(H) ≥ 2 and let k ≥ |V(H)| − 1. Take F an extremal H-free graph on k+1 vertices (so |E(F)| = ex(k+1; H)), pick a vertex v with deg_F(v) ≤ k − 1 (one exists: otherwise F = K_{k+1} ⊇ H), and let G = F plus a new vertex ℓ joined only to v.

- G is H-free: a copy of H cannot use ℓ, which has degree 1 < δ(H), so it would sit inside F.
- G has n = k+2 vertices and m = ex(k+1; H) + 1 edges. The Laplacian eigenvalues sum to 2m and the smallest is 0, so ε_k(G) = 2m − a(G) − m = ex(k+1; H) + 1 − a(G), where a(G) = λ_{n−1} is the algebraic connectivity.
- a(G) < 1. Use the test vector x with x_ℓ = 1, x_v = 0 and x_u = −1/(n−2) on the other n−2 vertices (it sums to 0). Then xᵀLx = 1 + d/(n−2)² and ‖x‖² = 1 + 1/(n−2), where d = deg_F(v) ≤ n − 3. So

  a(G) ≤ [(n−2)² + d] / [(n−2)² + (n−2)] < 1.

Hence ε_k(G) > ex(k+1; H). This covers every complete graph K_{r+1} with r ≥ 2 and every k ≥ r (take F = T(k+1, r), the Turán graph), every cycle, K_{2,3}, K_{3,3}, the wheels, and so on. For H = K_{k+2} (Brouwer's case) the only candidate F is K_{k+1}, where no vertex of degree ≤ k − 1 exists; K_{k+1} plus a pendant edge has a(G) = 1 and gives equality, as it must.

The margin 1 − a(G) shrinks as k grows (about 0.0055 at the end of the checked Turán range r = 2..6, k ≤ 30), but it is strictly positive for every k.

## Trees H fail too (the construction does not apply, other graphs do)

- H = P_3: G = 2K_2, k = 2: ε_2 = 2 > 1 = ex(3; P_3).
- H = P_4: G = 2K_3, k = 4: ε_4 = 6 > 4 = ex(5; P_4).
- H = K_{1,3} (claw), connected G: C_7 and P_7, k = 4, ex(5; K_{1,3}) = 5.
  - ε_4(C_7) = 1 + 4(cos π/7 + cos 3π/7) ≈ 5.4940 > 5.
  - ε_4(P_7) = 2 + 2cos(π/7) + 2cos(2π/7) ≈ 5.0489 > 5.
  - Paths and cycles keep breaking it for larger k, by about 0.27k.

## Exhaustive screen (all graphs on up to 9 vertices, 288,266 graphs)

`lewh.cpp` reads every graph from nauty geng for n = 1..9, computes ex(n; H) from the same stream, and the largest ε_k over H-free graphs, for 24 small H. Results in `n9.txt`.

| H | conjecture on ≤ 9 vertices | first failure (k, max ε_k vs ex(k+1; H)) |
|---|---|---|
| 2K_2, P_3 + K_2, 3K_2 | holds, equality only | — |
| P_3 | fails | k = 2: 2 vs 1 |
| P_4 | fails | k = 3: 4 vs 3 |
| K_{1,3} | fails | k = 4: 6 vs 5 |
| P_5, chair, K_{1,4} | fails | k = 4: 7 or 7.24 vs 6 or 7 |
| K_3 | fails | k = 2: 2.6728 vs 2 (double star S(3,4)) |
| C_4 | fails | k = 3: 5 vs 4 (bowtie) |
| K_4 | fails | k = 3: 5.7446 vs 5 |
| K_5 | fails | k = 4: 9.739 vs 9 |
| every other H in the list (paw, diamond, C_5, bull, banner, house, K_{2,3}, bowtie, W_4, K_3 + K_2, 2K_3) | fails | see `n9.txt` |

So among the 24 graphs tested only the matchings 2K_2, 3K_2 and P_3 + K_2 survive to 9 vertices. The excess over ex(k+1; H) can be larger than 1 (C_4, k = 5: 9.17 vs 7), so replacing the bound by ex(k+1; H) + 1 does not rescue it either.

## Status as far as I can find

- Only v1 of 2601.17575 exists; it states the conjecture as open and claims no case of it.
- Later papers on Brouwer's conjecture that I could read (Kothari–Tudose 2606.12197, Lu–Yang 2607.08452, Huang–Qin 2607.07118) do not mention Conjecture 7.1.
- Searches found no refutation.
- Semantic Scholar and Crossref were blocked from here, so I could not list citing papers.

## How it was checked

`python3 -I verify.py` (about 2 s, prints ALL CONFIRMED):
1. P_4 against K_3: exact eigenvalues, ε_2 = 1 + √2.
2. The construction for H = K_3, K_4, K_5, C_4, C_5, C_6, diamond, K_{2,3}, W_4, K_{3,3} and every k from |V(H)| − 1 to 5: ex(k+1; H) by brute force over networkx's atlas of all graphs on ≤ 7 vertices, H-freeness of G by subgraph monomorphism, the exact rational bound on a(G), and an exact lower bound on ε_k from isolated roots of the integer characteristic polynomial.
3. Turán graphs plus a pendant edge, r = 2..6, k = r..30 (numeric).
4. C_7 and P_7 against the claw, exact.
5. 2K_2 against P_3 and 2K_3 against P_4.
6. Sanity check: K_{k+1} plus a pendant edge gives equality, k = 1..6.

This path shares no code with `lewh.cpp` (C++, own subgraph search, own Turán numbers).

## Files
- `verify.py`: exact checks above.
- `lewh.cpp`: exhaustive screen (compile with g++ -O2 -I/usr/include/eigen3; feed graph6 from nauty geng).
- `n9.txt`: screen output for all graphs on 1..9 vertices.
