# Switching conjecture for main eigenvalues (Akbari, França, Ghasemian, Javarsineh, de Lima, LAA 614 (2021)): held to 10 vertices, trees to 22, cubic graphs to 20

Checked Nov 26 2026, about 23:15–23:50 UTC (regular-graph runs finished later, see table). Not posted anywhere. Computer check only; no proof.

## The conjecture

An eigenvalue of a (signed) graph is main if its eigenspace is not orthogonal to the all-ones vector. For $s \in \{\pm1\}^n$, $G^s$ is the signed graph with adjacency matrix $SAS$, $S = \mathrm{diag}(s)$.

**Conjecture** (as stated in Akbari–Kumar–Mohar–Pragada, arXiv 2609.27046, Conj 1.1). For every connected graph $G \notin \{K_2, K_4 - e\}$ there is a switching $s$ such that all distinct eigenvalues of $G^s$ are main.

Since $SAS$ has eigenvectors $Sv$, this says: some $s \in \{\pm1\}^n$ has nonzero orthogonal projection onto every eigenspace of $A$.

Status as read: verified by the original authors for all connected graphs on at most 9 vertices and for several classes (Cayley, distance-regular, vertex-transitive, edge-transitive regular graphs, double stars, paths, complete bipartite graphs); Shao–Yuan (arXiv 2106.07878, AMC 423 (2022)) add complete multipartite graphs, harmonic trees and $S_{n,r}$; 2609.27046 proves that some switching makes $n - O(n/(\log n)^{1/4})$ eigenvalues main. Its **Problem 1.6** asks for a proof for trees and connected regular graphs of order $n \ge 3$.

## Results

No counterexample anywhere below. In every case some switching makes all eigenvalues main, with every eigenspace projection at least $10^{-6}$ in squared norm (far above rounding error).

| class | sizes | graphs |
|---|---|---|
| all connected graphs | $n \le 10$ | 11,716,571 at $n = 10$ (`msw10.txt`); only $K_2$ and $K_4 - e$ fail, at $n = 2, 4$ |
| trees | $n \le 22$ | 5,623,756 at $n = 22$ (`trees19_22.txt`) |
| cubic graphs | $n \le 20$ | 510,489 at $n = 20$ |
| $k$-regular, $3 \le k \le n-4$ | $n = 11, 12, 13$ | e.g. 367,860 6-regular graphs at $n = 13$ (`reg11_13.txt`) |
| 4-regular | $n = 14, 15, 16$ | 88,168 at $n = 14$; 805,491 at $n = 15$; 8,037,418 at $n = 16$ (`regrun.txt`) |
| 5-regular | $n = 14$ | 3,459,383 (`regrun.txt`) |
| cubic | $n = 18, 20$ | 41,301 and 510,489 (`regrun.txt`, threshold $10^{-6}$) |

(Regular graphs on 10 or fewer vertices are inside the first row.) The 4-regular 16-vertex run finished with no failure (largest number of random tries before a good switching: 57). A cubic 22-vertex run was started and then lost to a machine restart.

**How rare the good switchings are.** Over all $2^{n-1}$ switchings, the smallest fraction that works is $1/4$ at $n = 5$, $1/8$ at $n = 6, 7$, $1/16$ at $n = 8, 9$ (`frac.cpp`). The worst graphs have several simple eigenvalues with eigenvectors of support 2 (true or false twin pairs, eigenvalues $-1$ and $0$), each of which halves the good switchings. For trees the smallest fraction is much larger (about $0.22$ at $n = 16$).

## Method

`msw2.cpp` reads graph6, diagonalises $A$ once (Eigen), groups eigenvalues closer than $10^{-7}$, and for a candidate $s$ computes $q_\theta = \lVert P_\theta s\rVert^2$ for every eigenspace. It tries $s = \mathbf 1$, then 64 pseudo-random $s$, then all $2^{n-1}$ switchings, and accepts the first $s$ with every $q_\theta$ above the threshold ($10^{-6}$ for trees and regular graphs, $10^{-8}$ in `msw.cpp` for the 10-vertex run; the 9-vertex run was repeated at $10^{-5}$ with the same result). Most graphs succeed within a few tries.

## Caveat

Floating point only. A false pass would need two distinct eigenvalues closer than $10^{-7}$ to be merged; the smallest gap between distinct eigenvalues seen was $4.6 \times 10^{-5}$ ($n = 10$) and $6.9 \times 10^{-6}$ (cubic, $n = 20$).

## Literature check

Read: 2609.27046 (statement, Problem 1.6, cited verification to 9 vertices), 2106.07878 (classes above). The original LAA paper was not read. No later verification beyond 9 vertices found.
