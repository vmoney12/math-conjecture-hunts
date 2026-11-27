# Zero forcing polynomial questions (search, held)

- Newton–Brimkov (arXiv 2611.11352) disprove unimodality of the zero forcing polynomial $Z(G;x)=\sum_i z(G;i)x^i$ with an 81-vertex graph. They ask whether $Z(T;x)$ is unimodal for every tree, and what the smallest non-unimodal graph is.
- Boyer et al. (arXiv 1801.08910), Conjecture 2: $z(G;i)\le z(P_n;i)$ for every graph $G$ on $n$ vertices and every $i$.

Results:
- Every graph on at most 10 vertices (12,005,168 graphs, connected or not) has a unimodal $Z(G;x)$ and satisfies $z(G;i)\le z(P_n;i)$ for all $i$.
- The same holds for every tree on at most 18 vertices (123,867 trees at 18).
- A disjoint union has $Z$ equal to the product of its components' polynomials. Every product of the zero forcing polynomials of two connected graphs with at most 9 vertices each is unimodal (`zfprod.c`).
- So the smallest non-unimodal graph has between 11 and 81 vertices.

Method: `zf.c` marks each vertex subset as forcing in increasing order. A set is forcing if some subset with one fewer vertex is forcing (zero forcing sets are closed upward); otherwise the colour-change closure is computed with bit operations. It agrees with a Python brute force on 590 graphs with 5 to 8 vertices.
