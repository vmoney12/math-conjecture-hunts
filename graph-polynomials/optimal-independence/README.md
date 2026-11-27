# Optimally-least independence polynomials (Brown–Cox): holds for every graph up to 11 vertices

Brown and Cox (Graphs Combin. 2018, arXiv 1710.03249) write that they believe, for every order $n$ and size $m$, some graph $G$ has $i(G,x)\le i(H,x)$ for all $x\ge0$ and every graph $H$ of the same order and size. They prove it only for some ranges of $m$. No computation is reported.

**Result.** It holds for every $n\le 11$ and every $m$ (all 1,018,997,864 graphs at $n=11$, via nauty's geng).

**Method.**
- `indpolyu.c` lists the distinct pairs (size, independence polynomial). There were 28,356 such pairs at $n=11$.
- `analyze.py` handles each $m$ as follows. Any least graph must have the polynomial that is lexicographically smallest from the constant term up, since that is what decides near $x=0$. It must also have the polynomial that is smallest from the top coefficient down (degree first), since that is what decides as $x\to\infty$.
- The two always coincided. Every other polynomial minus that one was then checked to be $\ge0$ on $[0,\infty)$ exactly, using sympy real-root isolation and sign tests between roots.
- The same check for optimally greatest polynomials also found no failure up to 10 vertices.
