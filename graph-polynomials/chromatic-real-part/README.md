# Real part and modulus of chromatic roots: held up to 10 vertices

**Sources.**
- Dong, Koh and Teo, *Chromatic Polynomials and Chromaticity of Graphs* (2005), Conjecture 1.2 as numbered in Brown–Erey: every chromatic root $z$ of a graph of order $n$ has $\operatorname{Re} z\le n-1$.
- Brown and Erey, "A note on the real part of complex chromatic roots" (arXiv 1611.10140). They disproved the tree-width version, proved Conjecture 1.2 when $\chi(G)\ge n-3$, and asked two questions:
  - **Question 3.1:** what is the largest real part of a non-real chromatic root at order $n$? They believe it is $n-\tfrac52$, attained by $K_n-2K_2$.
  - **Question 3.2:** is $|z|\le n-1$ for every chromatic root?

**What we did.**
- `chrompart.c` computes, for every connected graph on 3 to 10 vertices (from nauty's geng), the number of partitions into $k$ independent sets. Then $P(G,q)=\sum_k a_k\,q(q-1)\cdots(q-k+1)$. That gives 23,073 distinct chromatic polynomials up to 9 vertices and 584,432 at 10 vertices.
- `reroots.py` finds their roots in floating point. A root counts as non-real when $|\operatorname{Im} z|>10^{-3}$, which avoids false complex pairs from repeated real roots.
- Disconnected graphs need no separate check, since their roots are those of smaller components.

**Result** (every order from 3 to 10):
- $\max\operatorname{Re} z=n-1$ and $\max|z|=n-1$, reached only by $K_n$, up to $10^{-11}$ rounding.
- The largest real part of a non-real root is $n-\tfrac52$, reached by $K_n-2K_2$.

So Conjecture 1.2 and both questions hold through 10 vertices, with Brown–Erey's guessed value $n-\tfrac52$.
