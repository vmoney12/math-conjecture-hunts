# Hong's 1993 question: are spectral-radius minimisers almost regular?

Checked Nov 26 2026. Computer search only. Not formalised in Lean. Not posted anywhere.

## The question

Source: the survey arXiv 2305.10290v3 (30 Jul 2023), Problem 5, credited to Hong (1993, its ref [84]).

Let G be a connected graph with n vertices and m edges that minimises λ(G) − d(G), where λ is the adjacency spectral radius and d = 2m/n the average degree. Is Δ(G) − δ(G) ≤ 1?

For fixed n and m, d is fixed, so this asks whether every connected minimiser of λ with n vertices and m edges has Δ − δ ≤ 1.

The survey lists it as true for m = n − 1, m = n and m = n + 1, and says Cioabă claimed it when 2m/n is an integer.

## Result

**No counterexample on up to 11 vertices.** For every n ≤ 11 and every m, the least λ among connected graphs with Δ − δ ≥ 2 is strictly larger than the least λ among connected graphs with Δ − δ ≤ 1.

| n | connected graphs searched | smallest gap λ(best with Δ−δ ≥ 2) − λ(best with Δ−δ ≤ 1) |
|---|---|---|
| 10 | 11,716,571 | 0.0185 (m = 43) |
| 11 | 1,006,700,565 | 0.0153 (m = 53) |

The gaps are far above floating-point error (eigenvalues by Eigen in double precision, tolerance 1e-9), so no exact recheck was needed.

## How it was checked

- `hong.cpp`: reads graph6 from `nauty-geng -c n` and, for each m, keeps the least λ in each class (Δ − δ ≤ 1 and Δ − δ ≥ 2) with up to 20 tied graphs.
- `hong2.cpp`: the same with a safe pruning step. Since λ ≥ √(Σd²/n), a graph whose bound already exceeds its class's best so far is skipped. It matches `hong.cpp` exactly at n = 9.
- n = 11 ran in three nauty parts (`geng -c 11 r/3`). `merge.py` takes the per-m minimum of each class across parts; the part counts add up to 1,006,700,565, the number of connected graphs on 11 vertices. Merged output: `n11_merged.txt`.
