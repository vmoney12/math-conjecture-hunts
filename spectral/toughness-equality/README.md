# Equality in Haemers' toughness bound (probably not new)

Worked out Nov 26 2026. Not formalised in Lean. Not posted anywhere.

**Status: probably already done by others.** A web search on Nov 26 listed arXiv 2611.18193, "Graphs attaining Haemers' toughness bound" (Li–Ku). I could not read it (arXiv rate-limited every fetch), so I can't say whether its answer matches mine, but the title says it answers exactly this question. Treat everything below as an independent check, not a new result.

## The question

Notation: Laplacian eigenvalues 0 = μ₁ ≤ μ₂ ≤ … ≤ μₙ, minimum degree δ, toughness t(G).

Greaves–Zhu, "A proof of Haemers' toughness conjecture" (arXiv 2605.15738, May 2026), prove that every connected non-complete graph satisfies

$$t(G) \ge \frac{\mu_2}{\mu_n - \delta},$$

and say that "a complete characterisation of the equality cases remains open".

## Answer (my derivation)

Equality holds if and only if

$$G = H \vee \overline{K_{n-\delta}}, \qquad |H| = \delta, \qquad a(H) \ge 2\delta - n,$$

where a(H) is the algebraic connectivity of H (a(H) = 0 if H is disconnected or a single vertex). This is the same class that Huang–Das–Zhu (arXiv 2301.02981, Thm 1.3) found for the weaker Gu–Haemers bounds.

Why these graphs attain it: by the join formula the spectrum of G is 0, n, δ (n − δ − 1 times) and μᵢ(H) + n − δ, so μₙ = n and μ₂ = min(δ, a(H) + n − δ), which equals δ exactly when a(H) ≥ 2δ − n. Removing H leaves n − δ isolated vertices, so t(G) ≤ δ/(n − δ) = μ₂/(μₙ − δ), and the bound gives equality.

Why nothing else does (sketch, following the structure of the Greaves–Zhu proof). Take a tough set U with components H₁, …, H_c after removing it, and write eᵢ for the number of edges from Hᵢ to U.

1. Their argument splits into Case A (every eᵢ/|Hᵢ| ≥ μ₂) and Case B (some eᵢ/|Hᵢ| < μ₂). In Case B the chain of inequalities has a strict step, so equality is impossible.
2. In Case A, equality forces equality in eᵢ/|Hᵢ| ≥ δ − |Hᵢ| + 1 and in their Lemma 2.3 chain. That makes every Hᵢ a single vertex of degree δ, and gives μ₂ = δ.
3. For two of these singletons h₁, h₂, the vector x = e_{h₁} − e_{h₂} has Rayleigh quotient δ = μ₂, so it is an eigenvector for μ₂. That forces h₁ and h₂ to have the same neighbourhood S, with |S| = δ.
4. Minimality of |U|/c forces U = S. Then every vertex of S is adjacent to all n − δ singletons, so μₙ = n, and μ₂ = δ gives a(H) ≥ 2δ − n for H = G[S].

The sketch has not been checked line by line.

## Computer check

`tough2.cpp` reads graph6 from `nauty-geng -c n`. For each connected non-complete graph it computes t(G) exactly by brute force over vertex cuts and the Laplacian spectrum with Eigen. It then compares Haemers' bound, the two Gu–Haemers bounds and the Huang–Das–Zhu normalized Laplacian bound, and tests each equality case against the characterisation above.

- No graph to 10 vertices violates Haemers' bound (11,716,570 connected non-complete graphs at n = 10).
- Equality cases for n = 3, …, 10: 1, 3, 5, 10, 15, 29, 48, 97.
- Every equality case has the stated shape, and every graph of that shape attains equality (0 mismatches either way).

Outputs: `t2_n9.txt`, `t2_n10.txt`. Equality graphs to 8 vertices: `eq_upto8.g6`.
