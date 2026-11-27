# Jackson's conjecture on flow roots in $(2,\tau^2)$: holds for every cubic graph up to 22 vertices

## The conjecture

B. Jackson, J. Combin. Theory Ser. B 97 (2007); restated as Conjecture 5.3 in F. Dong, "A survey on the study of real zeros of flow polynomials", arXiv 2007.05195:

> Let $G$ be a cyclically 4-edge-connected cubic graph. Then $G$ has at most one flow root in $(2,\tau^2)$.

Here $\tau=\tfrac{1+\sqrt5}{2}$, so $\tau^2\approx2.618034$. The survey also states Conjecture 5.2: for every $\varepsilon>0$, only finitely many cyclically 4-edge-connected cubic graphs have a flow root in $(2,\tau^2-\varepsilon)$.

## Result

Conjecture 5.3 holds for every connected cubic graph up to 22 vertices, 7,876,000 graphs in all. Every cyclically 4-edge-connected one has at most one flow root in $(2,21/8)\supset(2,\tau^2)$, counting multiplicity.

| $n$ | graphs | cyclically 4-edge-connected with a root in $(2,21/8)$ | with two or more |
|---|---|---|---|
| 12 | 85 | 2 | 0 |
| 14 | 509 | 2 | 0 |
| 16 | 4,060 | 10 | 0 |
| 18 | 41,301 | 24 | 0 |
| 20 | 510,489 | 87 | 0 |
| 22 | 7,319,447 | 313 | 0 |

Some graphs do have two roots in that interval: 44 at 18 vertices, 427 at 20 and 4,627 at 22. Every one of them has cyclic edge-connectivity 2 or 3, so none is in the conjecture's class. The 44 at 18 were all checked exactly, and each has a double root at $2.5466023\ldots$, the flow root of the cube (Woodall's constant $\alpha_1$). It comes once from each side of a 2- or 3-edge cut.

The data also fit Conjecture 5.2. The smallest flow root in $(2,\tau^2)$ found for a cyclically 4-edge-connected graph creeps up towards $\tau^2$:

| $n$ | smallest root |
|---|---|
| 8 | 2.5466 (the cube, $C_4\times K_2$) |
| 12 | 2.5948 (the hexagonal prism, $C_6\times K_2$) |
| 14 | 2.6100 |
| 16 | 2.6091 (the $C_8$ prism) |
| 18 | 2.6151 |
| 20 | 2.6145 (the $C_{10}$ prism) |
| 22 | 2.6166 |

The roots in that table come from floating-point root finding, and some polynomials did not converge. Only the counts in the first table are exact. Odd prisms behave differently. The pentagonal prism's root is $2.67781$ (Woodall's constant), and $C_{11}\times K_2$ has a root at $2.62036$, just above $\tau^2$.

## How it was checked

- `flowpoly.c` computes the full flow polynomial $F_G(q)=\sum_{A\subseteq E}(-1)^{|E|-|A|}q^{\,|A|-n+c(A)}$, with exact 64-bit coefficients, by the same frontier DP as the golden-inequality code. It matched networkx's Tutte polynomial, via $F_G(q)=(-1)^{|E|-n+1}T_G(0,1-q)$, on 15 test graphs, including the Petersen graph and the cube.
- Integer roots 1 to 4 are divided out exactly.
- Descartes' rule of signs is then applied to $(8(1+x))^d\,F\!\left(\frac{16+21x}{8(1+x)}\right)$, computed exactly in 128-bit integers. This gives a rigorous upper bound $V$ on the number of roots in $(2,21/8)$, with the right parity. $V\le1$ settles a graph.
- Cyclic edge-connectivity is found by brute force over every edge set of size at most 3, keeping the sets that leave two components which both contain a cycle. The C version agreed with an independent networkx version on all 81 bridgeless cubic graphs at 12 vertices, and on 25 sampled candidates at 22.
- `verify_jackson.py` checks candidates exactly, with sympy factorisation and real-root isolation, comparing against $\tau^2=\tfrac{3+\sqrt5}{2}$ exactly.
- Bridge counts match the golden-inequality run, for example 131,820 at 22 vertices.

The files with two or more roots in the interval are `fp20_cand.txt` and `fp22_cand.txt`, which hold each graph's graph6, its cyclic edge-connectivity and its polynomial.
