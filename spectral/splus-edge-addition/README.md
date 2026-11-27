# Guo's edge-addition conjecture for $s^+$: false, but already in print

Worked out Nov 27 2026, about 01:15–01:21 UTC. Not posted anywhere.

## The conjecture

AIM workshop report "Spectral graph and hypergraph theory" (Cioabă, Guo, Srivastava, Dec 2021), Conjecture 0.2, posed by K. Guo: "If G is a graph and uv ∉ E(G), then s+(G+uv) ≥ s+(G)." Here $s^+$ is the sum of squares of the positive adjacency eigenvalues. (Read through a fetch tool.)

## What we found

`sp2.cpp` checks every graph on $n$ vertices (connected or not, from `geng`) and every non-edge. Smallest value of $s^+(G+uv) - s^+(G)$: $n = 3$: 1; 4: 0.806; 5: 0.707; 6: 0.480; 7: 0.308; 8: 0.114; **9: $-0.0307$**, with exactly 5 violating pairs (`sp2_9.txt`), all connected.

Exact check (`ex.py`, sympy characteristic polynomials, roots to 60 digits):
- `HQzV]zn` (9 vertices, 25 edges), adding edge 2–3: $\det(xI - A) = x^2(x+1)(x+2)^3(x^3-7x^2+6x+6)$ becomes $x^2(x+2)^2(x^5-4x^4-14x^3+14x^2+18x-6)$; $s^+$ drops from 36.66589215 to 36.63514976.
- `HTm~vvz`: $K_7$ plus a vertex joined to 4 of its vertices and another joined to the other 3; joining the two outside vertices drops $s^+$ from 44.84759214 to 44.84247079.

## Already known

Abiad, de Lima, Desai, Guo, Hogben, Madrid, "Positive and negative square energies of graphs", Electron. J. Linear Algebra 39 (2023) 307–326, Example 2.6: "Clive Elphick raised this issue in 2011 and Chris Godsil found 5 graphs of order 9 with this property", with $s^+(G) = 44.8424707858$ and $s^+(G - e) = 44.8475921409$, which is exactly our `HTm~vvz` pair. So the conjecture was answered (Guo is a coauthor) and our count of 5 on 9 vertices matches Godsil's. The paper's figure was not seen. The $p > 2$ version is also false (Afrasyab, arXiv 2609.13476, tally row 99).
