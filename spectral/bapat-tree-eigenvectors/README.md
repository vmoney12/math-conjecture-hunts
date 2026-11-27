# Bapat's tree eigenvector conjectures (arXiv 1411.0210, Conjectures 1 and 2): both false

Worked out Nov 26 2026, 20:38–20:48 UTC. Not posted anywhere. Literature check (below) found no earlier counterexample, but it was not exhaustive.

## The conjectures

R. B. Bapat, "Monotonicity properties of certain Laplacian eigenvectors associated with trees", arXiv 1411.0210. Read through a fetch tool (paraphrased, short quotes only). For a symmetric matrix $A$, $A^L$ has $(i,j)$ entry $-a_{ij}$ for $i \ne j$ and $(i,i)$ entry $\sum_{j \ne i} a_{ij}$; eigenvalues $0 = \lambda_1 \le \lambda_2 \le \dots \le \lambda_n$. $T$ is a tree, $d_{ij}$ its path distance.

- **Conjecture 1.** $A$ symmetric nonnegative with $a_{ij} \le a_{ik}$ "for any distinct i, j and k" whenever $j, k$ are adjacent and $d_{ij} > d_{ik}$ (entries do not grow moving away from $i$). Then some eigenvector of $A^L$ for $\lambda_2$ satisfies case (i) or (ii) of Fiedler's theorem.
- **Conjecture 2.** Same with $a_{ij} \ge a_{ik}$, for $\lambda_n$. With $A = D$ this is the Nath–Paul conjecture for the distance Laplacian.

Fiedler's cases (Theorem 1 there): (i) $f$ has no zero, there is a unique edge $u_1u_2$ with $f(u_1) > 0 > f(u_2)$, $f$ increases along every path from $u_1$ avoiding $u_2$ and decreases along every path from $u_2$ avoiding $u_1$; (ii) $f$ has a zero, there is a unique zero vertex $u$ adjacent to a nonzero vertex, and along every path from $u$ the values increase, decrease or are identically zero. In particular, along any path of $T$, $f$ changes sign at most once, and after the sign change $|f|$ does not decrease.

Bapat proved both for paths and wrote that they rest on "extensive numerical computations".

## Result

**Conjecture 1 is false on the 4-vertex star.** Centre 1, leaves 0, 2, 3, and
$$a_{01} = a_{12} = 1,\quad a_{13} = 2,\quad a_{02} = \tfrac12,\quad a_{03} = a_{23} = 0 .$$
The hypothesis holds (even in the stronger form "$a_{ij} \le a_{ik}$ whenever $d_{ij} > d_{ik}$"). $A^L$ has characteristic polynomial $x(x-2)(x^2-7x+8)$, so $\lambda_2 = (7-\sqrt{17})/2 \approx 1.4384$, simple, with eigenvector
$$f = \Big(-\tfrac{1+\sqrt{17}}{8},\ \tfrac{\sqrt{17}-3}{4},\ -\tfrac{1+\sqrt{17}}{8},\ 1\Big) \approx (-0.640,\ 0.281,\ -0.640,\ 1).$$
Along the path 0–1–2 the signs are $-,+,-$, two sign changes, so neither case holds. (Why: for vectors symmetric in the two leaves 0 and 2, $A^L$ acts like the weighted star with weights 1, 1, 2, whose symmetric eigenvector has this shape; the leaf-0/leaf-2 entry $a_{02}$ lifts the antisymmetric eigenvalue from 1 to $1 + 2a_{02} = 2$, above it.) Positive entries also work: any small $\varepsilon > 0$ in place of the two zeros.

**Conjecture 1 is false even when $A$ is a function of distance.** $T$: edges 0–1, 0–2, 1–4, 1–6, 2–3, 4–5 (the path 3–2–0–1–4–5 with a leaf 6 at vertex 1), $a_{ij} = g(d_{ij})$ with $g = (2, 1, 1, 1, 0)$ for $d = 1, \dots, 5$ (or $g + c$ for any constant $c$, e.g. $(3,2,2,2,1)$, all positive: adding $c$ changes $A^L$ by $c(nI - J)$ and keeps the eigenvectors). Characteristic polynomial $x(x-9)(x^5 - 43x^4 + 730x^3 - 6112x^2 + 25218x - 40978)$; $\lambda_2 \approx 5.677778$, simple (gap 1.93), eigenvector
$$f \approx (-0.0793,\ 0.0615,\ -0.3249,\ -1,\ 0.3187,\ 0.9974,\ 0.0265).$$
The only sign change is on edge 0–1, with $f(1) > 0$, but along the path 1–6 the value drops from 0.0615 to 0.0265. Checked at 60 digits (residual $4 \times 10^{-60}$) and with the exact algebraic root through the adjugate column. A random search at 4–6 vertices with continuous decreasing $g$ found no distance-function example there; small integer $g$ with ties do give degenerate cases with two zero vertices, which are not counted.

**Conjecture 2 is false too.** For $c \ge \max_{i \ne j} a_{ij}$, $A' = cJ - A$ (off the diagonal) is nonnegative and satisfies Conjecture 2's hypothesis exactly when $A$ satisfies Conjecture 1's, and $(A')^L = c(nI - J) - A^L$, so $\lambda_n(A'^L) = cn - \lambda_2(A^L)$ with the same eigenvector. The two conjectures are equivalent. From the star example with $c = 2$: $a'_{01} = a'_{12} = 1$, $a'_{13} = 0$, $a'_{02} = \tfrac32$, $a'_{03} = a'_{23} = 2$, $\lambda_4 = (9+\sqrt{17})/2$, same $f$. From the 7-vertex example: $a'_{ij} = g'(d_{ij})$ with the increasing $g' = (1, 2, 2, 2, 3)$.

**The Nath–Paul case ($A = D$) holds** on every tree to 20 vertices (823,065 trees at $n = 20$; `np_4_14.txt`, `np_15_20.txt`): the $\lambda_n$ eigenvector of $D^L$ is always Fiedler-type, and where $\lambda_n$ is multiple (509 trees at 20) the eigenspace contains a Fiedler-type vector. So the failure needs a distance function that is not linear.

## Checks

- `exact.py`, `exact_out.txt`: the star examples for both conjectures in sympy, hypothesis checked, exact eigenvectors.
- `exact7.py`, `exact7_out.txt`: the 7-vertex example, hypothesis checked, 60-digit eigenvector, exact root.
- `bp.py`: random matrices satisfying the hypothesis (decreasing functions of distance, products of edge weights along paths, nonnegative sums of $\mathbf 1_S \mathbf 1_S^{\mathsf T}$ over subtrees $S$, $e^{-s \cdot \text{weighted distance}}$, mixtures, adjacency plus a few subtree blocks), hypothesis asserted every time, Fiedler-type test of the simple $\lambda_2$ eigenvector. `bykind.py`, `bykind_out.txt`: violations by kind on every tree with 4 to 9 vertices. No violation ever came from products of edge weights or from $e^{-s \cdot \text{weighted distance}}$ (736 cases); `prodk.py`, `prodk_out.txt` pushed products of edge weights $a_{ij} = \prod_{e \in P_{ij}} w_e$ further (every tree to 11 vertices and 400 random trees each at 14, 16, 20, 25, four weight ranges, 8,132 cases): no violation. That sub-case may be true.
- `pathcheck.py`, `pathcheck_out.txt`: on paths (Bapat's theorem) 5,791 random cases, one flag, a numerical underflow case (entries near $10^{-7}$ read as zero), so the checker agrees with the theorem.
- `np_dl.py`, `np_4_14.txt`: the Nath–Paul case over all trees to 14 vertices; 15–18 in the log (19 and 20 were running).
- `gdist.py`: the random search for distance-function examples per order.

## Literature check

Read: 1411.0210 (statements above); 1412.8215 (da Silva Jr–Nikiforov, cites Nath–Paul for paths only); 2207.12402, 2303.09742, 2009.05996 (no mention). Searches found no paper refuting or proving Bapat's conjectures. Treat novelty as likely but unconfirmed. The statements were read through a fetch tool in paraphrase; the counterexamples satisfy the hypothesis even in the stronger "whenever $d_{ij} > d_{ik}$" reading, and break any reading of Fiedler's cases, since a path carries two sign changes (star) or $|f|$ falls after the sign change (7 vertices).
