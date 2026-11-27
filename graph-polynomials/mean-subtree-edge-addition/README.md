# Mean subtree order under edge addition

**Conjecture** (Cameron–Mol, arXiv 1911.05794, Conj 1.2; Cambie–Jooken–Wagner, arXiv 2508.20593, Conj 1.4(ii)): if $G\ne K_n$ is connected, then some non-edge $uv$ has $\mu(G+uv)>\mu(G)$, where $\mu$ is the mean order of the subtrees of $G$.

**Status Nov 26:** held on everything searched. No counterexample.

## Method
`msub.c` counts subtrees exactly by order for a "blow-up" graph. The graph is given as classes; each class is a clique of true twins, and two classes are either fully joined or not at all. For a used class set with $s_c$ vertices from class $c$, and $d_c$ the number of used neighbours outside $c$,
$$\tau(G[S])=\prod_c (s_c+d_c)^{s_c-1}\sum_{T}\prod_c s_c^{\deg_T(c)-1},$$
where $T$ runs over spanning trees of the class graph on the used classes. This comes from the twin eigenvalue $s_c+d_c$ of the Laplacian plus the weighted matrix-tree theorem on the quotient. Each non-edge type (a pair of non-adjacent classes) is evaluated by splitting one vertex out of each class and joining the two. `brute.py` checks the counts against brute force on random small blow-ups; they agree to 15 digits.

## Results
- **Barbells** $K_a$, then a path with $l$ internal vertices, then $K_b$ ($2\le b\le a\le12$, $l\le6$, plus samples up to $a=40$): exactly two non-edge types raise $\mu$. They join a clique vertex to the path vertex next to that clique's attachment, so each closes a triangle. All other types lower $\mu$ by at least about 0.2. The gain depends only on that clique's size: $5.5\times10^{-4}$ at $a=10$, $1.4\times10^{-4}$ at 15, $5.5\times10^{-5}$ at 20, $2.7\times10^{-5}$ at 25, roughly like $a^{-3}$. It stays positive. This matches the near miss Cambie–Jooken–Wagner report.
- **Variations** (lollipops, extra attachments $j$ between the path and the clique, pendant leaves): all worse. Lollipops raise $\mu$ for every non-edge.
- **Hill climbs** over blow-up graphs with at most 13 classes and a fixed total size (`climb.py`). The smallest largest-gain found was $2.3\times10^{-3}$ at 16 vertices (barbell $1.2\times10^{-2}$), $1.26\times10^{-3}$ at 18 to 20 (barbell $3.3\times10^{-3}$ at 18), and $5.5\times10^{-4}$ at 22 (barbell $8.1\times10^{-4}$). A second 9-minute run from the best graphs found no further gain.

These are local searches on a special class of graphs, not a proof.
