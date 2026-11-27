# Cazenave Conjecture 2 is false: λ₂ ≤ μ₁ − 2 fails on 11 vertices

Worked out Nov 26 2026. Exact certificate plus computer search. Not posted anywhere.

**Status: already refuted by others.** The GitHub repo Sulayman22S/gap-is-one shows Conjecture 2 is false (with a Lean proof) and that the best constant in $\lambda_2 \le \mu_1 - c$ is 1. This same counterexample was first found earlier in the night (see LOG section 2 and folder `lam2-mu1`) and then rediscovered here by mistake. The only addition below is the 10-vertex exhaustive check, which shows 11 vertices is the smallest order; I have not checked whether gap-is-one already says that.

## The conjecture

T. Cazenave, "Lemmas and Conjectures in Spectral Graph Theory", arXiv 2611.03879 (Nov 2026), Section 7 ("The most interesting unrefuted conjectures"), Conjecture 2, corpus number #20829. For a connected graph with adjacency eigenvalues $\lambda_1 \ge \cdots \ge \lambda_n$ and Laplacian eigenvalues $\mu_1 \ge \cdots \ge \mu_n = 0$:

$$\lambda_2 \le \mu_1 - 2 .$$

The paper says it is asymptotically tight on paths and that all Section 7 conjectures were tested on every connected graph with at most 9 vertices, on structured families up to n = 2000 and on closed-form families up to n = 10¹⁵. It gives no proof.

## Counterexample

Take two copies of the diamond $K_4 - e$ and join a vertex of degree 2 in one copy to a vertex of degree 2 in the other by a path with 4 edges. The graph has n = 11 vertices, m = 14 edges and maximum degree 3 (graph6 `J?`CQGoiAg?`).

Exact spectra (sympy):

- adjacency: $\chi_A(x) = x(x+1)^2(x+2)(x^3-3x^2-x+5)(x^4-x^3-5x^2+x+2)$, so $\lambda_1 \approx 2.675131$ (cubic) and $\lambda_2 \approx 2.641186$, the largest root of $g(x) = x^4-x^3-5x^2+x+2$;
- Laplacian: $\chi_L(x) = x(x-4)^2(x^2-7x+11)(x^2-4x+2)(x^4-9x^3+25x^2-22x+2)$, so $\mu_1 = \frac{7+\sqrt5}{2} \approx 4.618034$.

Then $\mu_1 - 2 = \frac{3+\sqrt5}{2} = \varphi^2$, and $g(\varphi^2) = \frac{1-\sqrt5}{2} < 0$, so g has a root above $\varphi^2$. Hence

$$\lambda_2 \approx 2.641186 > 2.618034 \approx \mu_1 - 2,$$

a gap of 0.0232. As an independent certificate, `exact_dd.py` builds the graph from an explicit edge list and uses exact Sturm root counts at a rational point q: the adjacency characteristic polynomial has 2 roots above q = 528237/200000 and the Laplacian one has none above q + 2.

## A family

The same construction with a path of L edges (n = L + 7):

| L | n | λ₂ | μ₁ | μ₁ − 2 − λ₂ |
|---|---|---|---|---|
| 3 | 10 | 2.618034 | 4.655442 | +0.0374 |
| 4 | 11 | 2.641186 | 4.618034 | −0.0232 |
| 5 | 12 | 2.651093 | 4.599421 | −0.0517 |
| 6 | 13 | 2.655442 | 4.590215 | −0.0652 |
| 20 | 27 | 2.65897 | 4.58155 | −0.0774 |

L = 4, 5, 6 are certified exactly as above. So the conjecture fails for every n ≥ 11 in this family, with the gap tending to about 0.0774.

The mechanism: the two lobes make λ₂ almost equal to λ₁ of one lobe, while attaching the path at a degree-2 vertex keeps the maximum degree at 3, which keeps μ₁ small. The same dumbbell with triangles or with $K_4$ as lobes approaches equality but never crosses (slack → 0 from above), which is probably why family tests missed it.

## Computer search

`caz.cpp` reads graph6 and computes adjacency and Laplacian spectra with Eigen. It checks Conjecture 2 and the other purely spectral items of the paper (Conj 5, $\mu_2 + \operatorname{rk}A \le 2m$; Conj 6(ii), $\mu_2^2 \ge 4\lambda_2+1$; Conj 6(iii), $\mu_1^2 \ge 4\lambda_2+8$; and the strengthening $2m \ge \lambda_1^2+(\lambda_2+1)^2$ of Conj 1).

- Every connected graph to 9 vertices: no violation of any of them (agrees with the paper). The smallest slack in Conj 2 falls with n: 0.796, 0.618, 0.485, 0.388, 0.228, 0.133 for n = 4, …, 9.
- 11 vertices, maximum degree ≤ 3 (5,524 graphs) and ≤ 4 (739,335 graphs): the diamond dumbbell above is the only violation of Conj 2, and nothing else is violated. Outputs `n11_D3.txt`, `n11_D4.txt`.
- All 11,716,571 connected graphs on 10 vertices: no violation of any of the five. The smallest Conj 2 slack is +0.0374, at the same diamond dumbbell with a 3-edge path (graph6 `ICOcaQoR?`). So 11 vertices is the smallest order for a Conj 2 counterexample. Smallest slacks at n = 10 for the others: Conj 5 3.83, Conj 6(ii) 0 (the star, its equality case), Conj 6(iii) 0.496, Conj 1 strengthening 0.742. Outputs `n10_0.txt`, `n10_1.txt`.

## Caveats

- The conjecture's statement and conventions come from the paper read through a fetch tool (its text extraction, not the PDF itself). I checked that $\mu_1$ means the largest Laplacian eigenvalue: Conjecture 2 is said to be asymptotically tight on paths, which matches $\lambda_2(P_n) \to 2$ and $\mu_1(P_n) \to 4$.
- The conjecture comes from an automatically generated corpus, so it may matter mostly to that project.
- Not new: see the status note at the top.
